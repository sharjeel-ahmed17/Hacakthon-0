---
name: create-approval-request
description: |
  Create approval request files for sensitive actions that require human review.
  Used for payments, new contacts, social media posts, and other high-risk actions.
---

# Create Approval Request

This skill creates structured approval request files for actions requiring human review.

## What This Skill Does

1. Identifies actions requiring approval per Company_Handbook.md
2. Creates detailed approval request in Pending_Approval/
3. Includes all context and parameters
4. Sets expiration time for urgent requests
5. Logs the approval request

## Usage

```bash
# Create payment approval request
/create-approval-request --type payment --amount 500 --recipient "Client A"

# Create email approval request
/create-approval-request --type email --to "newcontact@example.com" --subject "Proposal"

# Create social media post approval
/create-approval-request --type social_post --platform linkedin --content "..."
```

## Approval Request Types

### Payment Approval
Required for:
- Payments over $100
- New recipients
- Unusual transactions

Template includes:
- Amount and currency
- Recipient details
- Purpose/reference
- Account information
- Risk assessment

### Email Approval
Required for:
- New contacts
- Bulk sends
- Sensitive topics

Template includes:
- Recipient email
- Subject line
- Email body
- Attachments
- Context

### Social Media Approval
Required for:
- All posts (per Bronze tier)
- Replies to public comments
- Direct messages

Template includes:
- Platform (LinkedIn, Twitter, etc.)
- Post content
- Scheduled time
- Target audience

### File Operation Approval
Required for:
- File deletions
- Moves outside vault
- Bulk operations

Template includes:
- File paths
- Operation type
- Reason
- Backup status

## Approval File Format

```markdown
---
type: approval_request
action: payment
amount: 500.00
recipient: Client A
reason: Invoice #1234 payment
created: 2026-02-24T02:17:00Z
expires: 2026-02-25T02:17:00Z
status: pending
---

## Payment Details
- Amount: $500.00
- To: Client A (Bank: XXXX1234)
- Reference: Invoice #1234
- Purpose: Monthly service fee

## Risk Assessment
- Known recipient: Yes
- Amount within limits: No (requires approval)
- Unusual activity: No

## To Approve
Move this file to /Approved folder.

## To Reject
Move this file to /Rejected folder.

## To Modify
Edit the details above and leave in this folder for re-review.
```

## Approval Workflow

1. Claude creates approval request
2. File appears in Pending_Approval/
3. Human reviews and decides:
   - Approve: Move to Approved/
   - Reject: Move to Rejected/
   - Modify: Edit and leave in Pending_Approval/
4. Claude monitors Approved/ folder
5. When approved, Claude executes action
6. Moves completed approval to Done/

## Expiration Handling

- Urgent requests: 24 hour expiration
- Standard requests: 7 day expiration
- Expired requests: Moved to Rejected/ automatically
- User notified of expirations

## Safety Features

- All sensitive actions require approval by default
- Clear risk assessment included
- Easy approve/reject mechanism
- Audit trail maintained
- Expiration prevents stale approvals

## Verification

After creating approval request:
1. File exists in Pending_Approval/
2. Contains all required information
3. Properly formatted frontmatter
4. Clear instructions for human
5. Logged in Logs/
