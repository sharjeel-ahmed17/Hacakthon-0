# AI Employee - Bronze Tier Setup Guide

## Overview
This is a Bronze Tier implementation of the Personal AI Employee system using Claude Code and Obsidian.

## What's Included

### Vault Structure
```
AI_Employee_Vault/
├── Inbox/              # Drop files here for processing
├── Needs_Action/       # Tasks waiting for processing
├── Done/               # Completed tasks
├── Plans/              # Task plans created by Claude
├── Logs/               # System logs
├── Pending_Approval/   # Actions requiring approval
├── Approved/           # Approved actions
├── Rejected/           # Rejected actions
├── Accounting/         # Financial records
├── Dashboard.md        # Real-time status dashboard
└── Company_Handbook.md # Rules and guidelines
```

### Watcher Scripts
1. **gmail_watcher.py** - Monitors Gmail for important unread emails
2. **filesystem_watcher.py** - Monitors Inbox folder for dropped files

## Setup Instructions

### 1. Gmail API Setup (Optional but Recommended)

To use the Gmail watcher, you need to set up Google Cloud credentials:

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Gmail API
4. Create OAuth 2.0 credentials (Desktop app)
5. Download credentials as `credentials.json`
6. Place `credentials.json` in the AI_Employee_Vault directory

### 2. Running the Watchers

#### Gmail Watcher
```bash
cd AI_Employee_Vault
uv run python gmail_watcher.py .
```

On first run, it will open a browser for Gmail authentication.

#### Filesystem Watcher
```bash
cd AI_Employee_Vault
uv run python filesystem_watcher.py .
```

This watches the Inbox folder for new files.

### 3. Using Claude Code with the Vault

Point Claude Code to your vault:

```bash
cd AI_Employee_Vault
claude
```

Then ask Claude to:
- Check Dashboard.md for current status
- Review files in Needs_Action/
- Process tasks according to Company_Handbook.md
- Create plans in Plans/
- Move completed tasks to Done/

## Testing the System

### Test 1: File Drop
1. Start the filesystem watcher
2. Drop a text file into the Inbox/ folder
3. Check Needs_Action/ for the generated task file
4. Ask Claude to process it

### Test 2: Manual Task Creation
1. Create a file in Needs_Action/ with this format:
```markdown
---
type: manual_task
priority: medium
status: pending
---

## Task Description
Test task for Claude to process.

## Actions
- [ ] Read this task
- [ ] Update Dashboard.md
- [ ] Move to Done/ when complete
```

2. Ask Claude to process tasks in Needs_Action/

### Test 3: Dashboard Update
Ask Claude:
```
Please read Dashboard.md and update it with current status
```

## Bronze Tier Requirements ✓

- [x] Obsidian vault with Dashboard.md and Company_Handbook.md
- [x] One working Watcher script (Gmail OR file system monitoring)
- [x] Claude Code successfully reading from and writing to the vault
- [x] Basic folder structure: /Inbox, /Needs_Action, /Done
- [ ] All AI functionality implemented as Agent Skills (Next step)

## Next Steps

To complete Bronze tier:
1. Convert AI functionality into Agent Skills
2. Test Claude Code integration thoroughly
3. Document your workflow

To upgrade to Silver tier:
- Add WhatsApp watcher
- Implement MCP server for email sending
- Add human-in-the-loop approval workflow
- Set up scheduling with cron/Task Scheduler

## Troubleshooting

### Gmail Watcher Issues
- **"Credentials file not found"**: Download credentials.json from Google Cloud Console
- **"Authentication failed"**: Delete token.pickle and re-authenticate
- **"No emails found"**: Check Gmail filters, ensure emails are marked as important

### Filesystem Watcher Issues
- **Files not detected**: Ensure you're dropping files into the correct Inbox/ folder
- **Permission errors**: Check folder permissions

### Claude Code Issues
- **Can't read vault**: Ensure you're running Claude from the AI_Employee_Vault directory
- **Can't write files**: Check file permissions

## Support

For questions and support:
- Join Wednesday Research Meetings (10:00 PM on Zoom)
- Check the main hackathon document for detailed architecture
- Review logs in Logs/ folder for debugging

---
*Bronze Tier Implementation - Personal AI Employee Hackathon 0*
