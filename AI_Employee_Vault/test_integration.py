"""Test script to verify Claude Code can read and write to the vault."""
from pathlib import Path
from datetime import datetime


def test_vault_integration(vault_path: str = '.'):
    """Test Claude Code integration with the vault."""
    vault = Path(vault_path)

    print("=" * 60)
    print("AI Employee Vault Integration Test")
    print("=" * 60)

    # Test 1: Read Dashboard
    print("\n[Test 1] Reading Dashboard.md...")
    dashboard = vault / 'Dashboard.md'
    if dashboard.exists():
        content = dashboard.read_text(encoding='utf-8')
        print(f"[OK] Dashboard.md found ({len(content)} characters)")
    else:
        print("[FAIL] Dashboard.md not found")
        return False

    # Test 2: Read Company Handbook
    print("\n[Test 2] Reading Company_Handbook.md...")
    handbook = vault / 'Company_Handbook.md'
    if handbook.exists():
        content = handbook.read_text(encoding='utf-8')
        print(f"[OK] Company_Handbook.md found ({len(content)} characters)")
    else:
        print("[FAIL] Company_Handbook.md not found")
        return False

    # Test 3: Check folder structure
    print("\n[Test 3] Checking folder structure...")
    required_folders = [
        'Inbox', 'Needs_Action', 'Done', 'Plans',
        'Logs', 'Pending_Approval', 'Approved', 'Rejected', 'Accounting'
    ]

    for folder in required_folders:
        folder_path = vault / folder
        if folder_path.exists() and folder_path.is_dir():
            print(f"[OK] {folder}/ exists")
        else:
            print(f"[FAIL] {folder}/ missing")
            return False

    # Test 4: Create a test task
    print("\n[Test 4] Creating test task in Needs_Action/...")
    test_task = vault / 'Needs_Action' / 'TEST_TASK.md'
    test_content = f'''---
type: test_task
created: {datetime.now().isoformat()}
priority: low
status: pending
---

## Test Task
This is a test task created by the integration test script.

## Actions
- [ ] Claude should read this task
- [ ] Claude should update Dashboard.md
- [ ] Claude should move this to Done/ when complete

## Instructions
This is a test to verify Claude Code can read and process tasks.
'''

    try:
        test_task.write_text(test_content, encoding='utf-8')
        print(f"[OK] Test task created: {test_task.name}")
    except Exception as e:
        print(f"[FAIL] Failed to create test task: {e}")
        return False

    # Test 5: Update Dashboard
    print("\n[Test 5] Updating Dashboard.md...")
    try:
        dashboard_content = dashboard.read_text(encoding='utf-8')

        # Update the last_updated timestamp
        updated_content = dashboard_content.replace(
            'last_updated: 2026-02-23',
            f'last_updated: {datetime.now().date()}'
        )

        # Update the status
        updated_content = updated_content.replace(
            'Last Check: 2026-02-23',
            f'Last Check: {datetime.now().date()}'
        )

        # Update pending actions count
        updated_content = updated_content.replace(
            '**Pending Actions**: 0',
            '**Pending Actions**: 1'
        )

        # Add recent activity
        activity_line = f"- [{datetime.now().strftime('%Y-%m-%d %H:%M')}] Integration test completed successfully"
        updated_content = updated_content.replace(
            '*No activity yet*',
            activity_line
        )

        dashboard.write_text(updated_content, encoding='utf-8')
        print("[OK] Dashboard.md updated successfully")
    except Exception as e:
        print(f"[FAIL] Failed to update Dashboard: {e}")
        return False

    # Test 6: List files in Needs_Action
    print("\n[Test 6] Listing files in Needs_Action/...")
    needs_action = vault / 'Needs_Action'
    files = list(needs_action.glob('*.md'))
    print(f"[OK] Found {len(files)} file(s) in Needs_Action/")
    for f in files:
        print(f"  - {f.name}")

    print("\n" + "=" * 60)
    print("All tests passed!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Run a watcher script (gmail_watcher.py or filesystem_watcher.py)")
    print("2. Use Claude Code to process tasks in Needs_Action/")
    print("3. Ask Claude to update Dashboard.md with current status")
    print("\nExample Claude prompt:")
    print('  "Please check Needs_Action folder and process any pending tasks"')

    return True


if __name__ == '__main__':
    import sys

    vault_path = sys.argv[1] if len(sys.argv) > 1 else '.'
    success = test_vault_integration(vault_path)

    sys.exit(0 if success else 1)
