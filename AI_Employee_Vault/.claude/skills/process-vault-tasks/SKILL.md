---
name: process-vault-tasks
description: |
  Process tasks from the AI Employee vault. Reads tasks from Needs_Action folder,
  follows Company_Handbook.md guidelines, creates plans, and moves completed tasks
  to Done folder. Updates Dashboard.md with current status.
---

# Process Vault Tasks

This skill enables Claude to autonomously process tasks in the AI Employee vault.

## What This Skill Does

1. Reads all tasks from the Needs_Action/ folder
2. Reviews Company_Handbook.md for decision guidelines
3. Processes each task according to priority and type
4. Creates detailed plans in Plans/ folder
5. Executes approved actions
6. Moves completed tasks to Done/
7. Updates Dashboard.md with current status

## Usage

```bash
# Process all pending tasks
/process-vault-tasks

# Process specific task
/process-vault-tasks --task EMAIL_12345.md

# Dry run (no actions, just report)
/process-vault-tasks --dry-run
```

## Task Processing Workflow

### Step 1: Read Tasks
- Scan Needs_Action/ for .md files
- Parse frontmatter metadata (type, priority, status)
- Sort by priority (urgent > high > medium > low)

### Step 2: Review Guidelines
- Read Company_Handbook.md for rules
- Check for specific handling instructions
- Identify approval requirements

### Step 3: Create Plan
- For each task, create a plan in Plans/
- Include specific actions and checkboxes
- Note any approval requirements

### Step 4: Execute or Request Approval
- If task requires approval: create file in Pending_Approval/
- If task is safe to execute: proceed with actions
- Log all actions in Logs/

### Step 5: Complete
- Move processed task to Done/
- Update Dashboard.md
- Log completion

## Task Types

### Email Tasks
- Read email content
- Draft appropriate response
- If new contact or sensitive: require approval
- If known contact: can auto-respond per handbook

### File Drop Tasks
- Identify file type
- Process according to type (invoice, document, etc.)
- Move file to appropriate folder
- Create summary

### Manual Tasks
- Read task description
- Follow instructions
- Complete checklist items
- Report results

## Example Prompts

After invoking this skill, Claude will:

1. Report current vault status
2. List all pending tasks
3. Process each task following the workflow
4. Update Dashboard.md
5. Provide summary of actions taken

## Safety Features

- Always checks Company_Handbook.md before acting
- Requires approval for financial actions
- Requires approval for new contacts
- Logs all actions
- Never deletes files (only moves them)

## Output

The skill provides:
- Summary of tasks processed
- Actions taken for each task
- Approvals requested
- Updated dashboard status
- Any errors or warnings

## Files Modified

- Needs_Action/*.md (moved to Done/)
- Plans/*.md (created)
- Pending_Approval/*.md (created if needed)
- Dashboard.md (updated)
- Logs/*.json (appended)

## Verification

After running, check:
1. Needs_Action/ should be empty or reduced
2. Done/ should contain processed tasks
3. Dashboard.md should show updated status
4. Plans/ should contain task plans
5. Logs/ should contain action records
