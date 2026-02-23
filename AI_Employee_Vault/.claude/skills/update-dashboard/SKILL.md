---
name: update-dashboard
description: |
  Update the AI Employee Dashboard.md with current vault status, pending tasks,
  recent activity, and system metrics. Provides real-time overview of the AI Employee's work.
---

# Update Dashboard

This skill updates the Dashboard.md file with current vault status and metrics.

## What This Skill Does

1. Scans all vault folders for current state
2. Counts pending tasks, completed tasks, approvals
3. Lists recent activity from logs
4. Updates Dashboard.md with fresh data
5. Adds timestamp for last update

## Usage

```bash
# Update dashboard with current status
/update-dashboard

# Update with detailed activity log
/update-dashboard --detailed
```

## Dashboard Sections Updated

### Current Status
- System status indicator (🟢 Active / 🟡 Warning / 🔴 Error)
- Last check timestamp

### Today's Summary
- Pending Actions count (from Needs_Action/)
- Completed Tasks count (from Done/ today)
- Active Alerts count

### Recent Activity
- Last 5-10 activities from logs
- Formatted with timestamps
- Includes task completions, approvals, errors

### Quick Stats
- Emails Processed (total)
- Tasks Completed (total)
- Approvals Pending (from Pending_Approval/)

### Active Projects
- Lists any ongoing multi-step projects
- Shows progress and deadlines

### Alerts & Notifications
- System errors
- Pending approvals over 24 hours
- Failed tasks requiring attention

## Data Sources

- Needs_Action/ - pending task count
- Done/ - completed task count
- Pending_Approval/ - approval count
- Logs/ - activity history
- Plans/ - active projects

## Example Output

```markdown
# AI Employee Dashboard

---
last_updated: 2026-02-24
status: active
---

## Current Status
🟢 System Active | Last Check: 2026-02-24 02:17

## Today's Summary
- **Pending Actions**: 3
- **Completed Tasks**: 5
- **Alerts**: 1

## Recent Activity
- [2026-02-24 02:15] Processed email from client@example.com
- [2026-02-24 02:10] Created invoice for Project Alpha
- [2026-02-24 02:05] File dropped: contract.pdf
- [2026-02-24 02:00] Updated Company Handbook
- [2026-02-24 01:55] Sent approval request for payment

## Quick Stats
| Metric | Value |
|--------|-------|
| Emails Processed | 12 |
| Tasks Completed | 8 |
| Approvals Pending | 2 |

## Active Projects
- Project Alpha - Invoice sent, awaiting payment
- Q1 Planning - In progress

## Alerts & Notifications
⚠️ Payment approval pending for 36 hours
```

## Verification

After running, verify:
1. Dashboard.md has current timestamp
2. Counts match actual folder contents
3. Recent activity is accurate
4. No formatting errors
