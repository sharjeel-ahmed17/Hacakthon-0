"""Gmail Watcher - Monitors Gmail for important unread emails."""
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from base_watcher import BaseWatcher
from datetime import datetime
from pathlib import Path
import os.path
import pickle


SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


class GmailWatcher(BaseWatcher):
    """Watches Gmail for important unread emails."""

    def __init__(self, vault_path: str, credentials_path: str = 'credentials.json'):
        super().__init__(vault_path, check_interval=120)
        self.credentials_path = credentials_path
        self.token_path = 'token.pickle'
        self.service = None
        self.processed_ids = set()
        self._authenticate()

    def _authenticate(self):
        """Authenticate with Gmail API."""
        creds = None

        # Load token if exists
        if os.path.exists(self.token_path):
            with open(self.token_path, 'rb') as token:
                creds = pickle.load(token)

        # If no valid credentials, authenticate
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists(self.credentials_path):
                    self.logger.error(f'Credentials file not found: {self.credentials_path}')
                    self.logger.info('Please download credentials.json from Google Cloud Console')
                    self.logger.info('Visit: https://console.cloud.google.com/apis/credentials')
                    return

                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_path, SCOPES)
                creds = flow.run_local_server(port=0)

            # Save credentials
            with open(self.token_path, 'wb') as token:
                pickle.dump(creds, token)

        self.service = build('gmail', 'v1', credentials=creds)
        self.logger.info('Gmail authentication successful')

    def check_for_updates(self) -> list:
        """Check for new important unread emails."""
        if not self.service:
            self.logger.warning('Gmail service not initialized')
            return []

        try:
            results = self.service.users().messages().list(
                userId='me',
                q='is:unread is:important',
                maxResults=10
            ).execute()

            messages = results.get('messages', [])
            new_messages = [m for m in messages if m['id'] not in self.processed_ids]

            self.logger.info(f'Found {len(new_messages)} new important emails')
            return new_messages

        except Exception as e:
            self.logger.error(f'Error checking Gmail: {e}')
            return []

    def create_action_file(self, message) -> Path:
        """Create action file for email."""
        try:
            msg = self.service.users().messages().get(
                userId='me',
                id=message['id'],
                format='full'
            ).execute()

            # Extract headers
            headers = {h['name']: h['value'] for h in msg['payload']['headers']}

            # Get email body
            snippet = msg.get('snippet', '')

            content = f'''---
type: email
from: {headers.get('From', 'Unknown')}
subject: {headers.get('Subject', 'No Subject')}
received: {datetime.now().isoformat()}
priority: high
status: pending
message_id: {message['id']}
---

## Email Content
{snippet}

## Suggested Actions
- [ ] Reply to sender
- [ ] Forward to relevant party
- [ ] Archive after processing

## Instructions
Review this email and take appropriate action based on Company_Handbook.md guidelines.
'''

            filepath = self.needs_action / f'EMAIL_{message["id"]}.md'
            filepath.write_text(content, encoding='utf-8')

            self.processed_ids.add(message['id'])
            self.logger.info(f'Created action file: {filepath.name}')

            return filepath

        except Exception as e:
            self.logger.error(f'Error creating action file: {e}')
            return None


if __name__ == '__main__':
    # For testing
    import sys

    if len(sys.argv) < 2:
        print('Usage: python gmail_watcher.py <vault_path>')
        sys.exit(1)

    vault_path = sys.argv[1]
    watcher = GmailWatcher(vault_path)

    print(f'Gmail Watcher started. Monitoring every {watcher.check_interval} seconds.')
    print('Press Ctrl+C to stop.')

    try:
        watcher.run()
    except KeyboardInterrupt:
        print('\nWatcher stopped.')
