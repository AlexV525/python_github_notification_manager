#!/usr/bin/env python3
"""
GitHub Notifications Management Usage Examples
Demonstrates how to use GitHub notifications functionality in code
"""

from github_notifications_interactive import GitHubNotifications


def example_basic_usage():
    """Basic usage example"""
    # Replace with your GitHub Token
    TOKEN = "your_github_token_here"

    # Create notification manager
    gh = GitHubNotifications(TOKEN)

    print("=== Basic Usage Example ===")

    # 1. Get unread notifications
    print("\n1. Get unread notifications:")
    unread_notifications = gh.get_notifications(unread_only=True, limit=10)
    gh.show_notifications(unread_notifications)

    # 2. Get all notifications (including read)
    print("\n2. Get all notifications:")
    all_notifications = gh.get_notifications(unread_only=False, limit=5)
    gh.show_notifications(all_notifications)

    # 3. Mark specific notification as read (requires real notification ID)
    if unread_notifications:
        first_notification_id = unread_notifications[0].get('id')
        print(f"\n3. Mark notification {first_notification_id} as read:")
        success = gh.mark_as_read(first_notification_id)
        if success:
            print("✅ Marked successfully!")
        else:
            print("❌ Failed to mark!")


def example_batch_operations():
    """Batch operations example"""
    TOKEN = "your_github_token_here"
    gh = GitHubNotifications(TOKEN)

    print("\n=== Batch Operations Example ===")

    # Get unread notifications
    notifications = gh.get_notifications(unread_only=True)

    if not notifications:
        print("📭 No unread notifications")
        return

    print(f"📬 Found {len(notifications)} unread notifications")

    # Batch mark first few as read
    batch_size = min(3, len(notifications))
    print(f"\nBatch marking first {batch_size} notifications as read:")

    for i in range(batch_size):
        notif = notifications[i]
        notif_id = notif.get('id')
        title = notif.get('subject', {}).get('title', 'No title')

        print(f"  Marking: {title[:50]}...")
        success = gh.mark_as_read(notif_id)
        if success:
            print("    ✅ Success")
        else:
            print("    ❌ Failed")


def example_filter_notifications():
    """Filter notifications example"""
    TOKEN = "your_github_token_here"
    gh = GitHubNotifications(TOKEN)

    print("\n=== Filter Notifications Example ===")

    # Get all notifications
    notifications = gh.get_notifications(unread_only=False, limit=50)

    if not notifications:
        print("📭 No notifications")
        return

    # Group by repository
    repo_groups = {}
    for notif in notifications:
        repo_name = notif.get('repository', {}).get('full_name', 'Unknown repo')
        if repo_name not in repo_groups:
            repo_groups[repo_name] = []
        repo_groups[repo_name].append(notif)

    print("📊 Notifications grouped by repository:")
    for repo, notifs in repo_groups.items():
        unread_count = sum(1 for n in notifs if n.get('unread', False))
        total_count = len(notifs)
        print(f"  📁 {repo}: {unread_count}/{total_count} unread")

    # Group by reason
    reason_groups = {}
    for notif in notifications:
        reason = notif.get('reason', 'Unknown')
        if reason not in reason_groups:
            reason_groups[reason] = 0
        reason_groups[reason] += 1

    print("\n📊 Notifications grouped by reason:")
    for reason, count in reason_groups.items():
        print(f"  🏷️  {reason}: {count} notifications")


def example_notification_details():
    """Notification details example"""
    TOKEN = "your_github_token_here"
    gh = GitHubNotifications(TOKEN)

    print("\n=== Notification Details Example ===")

    # Get notifications
    notifications = gh.get_notifications(unread_only=True, limit=5)

    if not notifications:
        print("📭 No unread notifications")
        return

    # Show detailed information
    for i, notif in enumerate(notifications[:3], 1):  # Only show first 3
        print(f"\n📋 Notification {i} details:")
        print(f"  ID: {notif.get('id', 'N/A')}")
        print(f"  Title: {notif.get('subject', {}).get('title', 'N/A')}")
        print(f"  Repository: {notif.get('repository', {}).get('full_name', 'N/A')}")
        print(f"  Type: {notif.get('subject', {}).get('type', 'N/A')}")
        print(f"  Reason: {notif.get('reason', 'N/A')}")
        print(f"  Unread: {'Yes' if notif.get('unread', False) else 'No'}")
        print(f"  Updated: {notif.get('updated_at', 'N/A')}")

        # If there's a URL, show related link
        subject_url = notif.get('subject', {}).get('url')
        if subject_url:
            print(f"  Related URL: {subject_url}")


if __name__ == "__main__":
    print("🚀 GitHub Notifications Management Usage Examples")
    print("=" * 50)
    print("⚠️  Please set your GitHub Token in the code first")
    print()

    # Run examples (need to set TOKEN first)
    try:
        example_basic_usage()
        example_batch_operations()
        example_filter_notifications()
        example_notification_details()
    except Exception as e:
        print(f"❌ Error running examples: {e}")
        print("Please make sure you have set the GitHub Token correctly")
