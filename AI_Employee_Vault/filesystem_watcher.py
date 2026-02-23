"""Filesystem Watcher - Monitors a drop folder for new files."""
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path
from datetime import datetime
import shutil
import logging


class DropFolderHandler(FileSystemEventHandler):
    """Handles file system events in the drop folder."""

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.inbox = self.vault_path / 'Inbox'
        self.logger = logging.getLogger(self.__class__.__name__)

        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.vault_path / 'Logs' / 'filesystem_watcher.log'),
                logging.StreamHandler()
            ]
        )

    def on_created(self, event):
        """Handle file creation events."""
        if event.is_directory:
            return

        source = Path(event.src_path)

        # Ignore temporary files
        if source.name.startswith('.') or source.name.startswith('~'):
            return

        self.logger.info(f'New file detected: {source.name}')

        try:
            # Copy file to Inbox
            dest = self.inbox / source.name
            shutil.copy2(source, dest)

            # Create metadata file in Needs_Action
            self.create_metadata(source, dest)

            self.logger.info(f'File processed: {source.name}')

        except Exception as e:
            self.logger.error(f'Error processing file {source.name}: {e}')

    def create_metadata(self, source: Path, dest: Path):
        """Create metadata file for the dropped file."""
        meta_content = f'''---
type: file_drop
original_name: {source.name}
size: {source.stat().st_size} bytes
location: {dest.relative_to(self.vault_path)}
received: {datetime.now().isoformat()}
status: pending
---

## File Information
A new file has been dropped for processing.

**File**: {source.name}
**Size**: {source.stat().st_size:,} bytes
**Location**: {dest.relative_to(self.vault_path)}

## Suggested Actions
- [ ] Review file contents
- [ ] Process according to file type
- [ ] Move to appropriate folder when done

## Instructions
Review this file and take appropriate action based on its content and type.
'''

        meta_path = self.needs_action / f'FILE_{source.stem}.md'
        meta_path.write_text(meta_content, encoding='utf-8')


class FileSystemWatcher:
    """Watches a folder for new files."""

    def __init__(self, vault_path: str, watch_folder: str = None):
        self.vault_path = Path(vault_path)
        self.watch_folder = Path(watch_folder) if watch_folder else self.vault_path / 'Inbox'
        self.observer = Observer()
        self.handler = DropFolderHandler(vault_path)

        # Ensure watch folder exists
        self.watch_folder.mkdir(parents=True, exist_ok=True)

    def start(self):
        """Start watching the folder."""
        self.observer.schedule(self.handler, str(self.watch_folder), recursive=False)
        self.observer.start()
        print(f'Watching folder: {self.watch_folder}')
        print('Press Ctrl+C to stop.')

        try:
            while self.observer.is_alive():
                self.observer.join(1)
        except KeyboardInterrupt:
            self.observer.stop()
            print('\nWatcher stopped.')

        self.observer.join()


if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        print('Usage: python filesystem_watcher.py <vault_path> [watch_folder]')
        sys.exit(1)

    vault_path = sys.argv[1]
    watch_folder = sys.argv[2] if len(sys.argv) > 2 else None

    watcher = FileSystemWatcher(vault_path, watch_folder)
    watcher.start()
