#!/usr/bin/env python3
"""
GitHub Notifications Interactive Management Tool
Simplified version for easy use
"""

import datetime as datetime
from typing import List, Dict

import requests


class GitHubNotifications:
    """Simplified GitHub Notifications Manager"""
    
    def __init__(self, token: str):
        self.token = token
        self.headers = {
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github.v3+json",
            "User-Agent": "GitHub-Notification-Tool"
        }
        self.base_url = "https://api.github.com"
    
    def get_notifications(self, unread_only: bool = True, limit: int = 20) -> List[Dict]:
        """Get notifications list"""
        url = f"{self.base_url}/notifications"
        params = {
            "all": "false" if unread_only else "true",
            "per_page": limit
        }

        try:
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"❌ Failed to get notifications: {e}")
            return []
    
    def mark_as_read(self, notification_id: str) -> bool:
        """Mark notification as read"""
        url = f"{self.base_url}/notifications/threads/{notification_id}"

        try:
            response = requests.patch(url, headers=self.headers)
            response.raise_for_status()
            return True
        except Exception as e:
            print(f"❌ Failed to mark as read: {e}")
            return False
    
    def mark_all_as_read(self) -> bool:
        """Mark all notifications as read"""
        url = f"{self.base_url}/notifications"
        data = {"last_read_at": datetime.datetime.now(datetime.UTC).isoformat() + "Z"}

        try:
            response = requests.put(url, headers=self.headers, json=data)
            response.raise_for_status()
            return True
        except Exception as e:
            print(f"❌ Failed to mark all as read: {e}")
            return False
    
    def show_notifications(self, notifications: List[Dict]):
        """Display notifications list"""
        if not notifications:
            print("📭 No notifications")
            return

        print(f"\n📬 Found {len(notifications)} notifications:\n")

        for i, notif in enumerate(notifications, 1):
            title = notif.get('subject', {}).get('title', 'No title')
            repo = notif.get('repository', {}).get('full_name', 'Unknown repo')
            reason = notif.get('reason', 'Unknown')
            updated = notif.get('updated_at', '')
            notif_id = notif.get('id', '')
            unread = notif.get('unread', False)

            # Format time
            if updated:
                try:
                    dt = datetime.datetime.fromisoformat(updated.replace('Z', '+00:00'))
                    updated = dt.strftime('%m-%d %H:%M')
                except:
                    updated = updated[:10]

            status = "🔴" if unread else "✅"
            print(f"{i:2d}. {status} [{notif_id}]")
            print(f"    📝 {title}")
            print(f"    📁 {repo}")
            print(f"    🏷️  {reason} | ⏰ {updated}")
            print()


def main():
    """Interactive main program"""
    print("🚀 GitHub Notifications Manager")
    print("=" * 50)

    # Get Token
    token = input("Please enter your GitHub Token: ").strip()
    if not token:
        print("❌ Token cannot be empty")
        return

    gh = GitHubNotifications(token)

    while True:
        print("\n📋 Choose an action:")
        print("1. 📬 View unread notifications")
        print("2. 📄 View all notifications")
        print("3. ✅ Mark specific notification as read")
        print("4. 🔄 Mark all notifications as read")
        print("5. 🚪 Exit")

        choice = input("\nPlease choose (1-5): ").strip()

        if choice == "1":
            print("\n🔍 Getting unread notifications...")
            notifications = gh.get_notifications(unread_only=True)
            gh.show_notifications(notifications)

        elif choice == "2":
            print("\n🔍 Getting all notifications...")
            notifications = gh.get_notifications(unread_only=False)
            gh.show_notifications(notifications)

        elif choice == "3":
            notif_id = input("\nPlease enter notification ID: ").strip()
            if notif_id:
                print(f"⏳ Marking notification {notif_id} as read...")
                if gh.mark_as_read(notif_id):
                    print("✅ Marked successfully!")
                else:
                    print("❌ Failed to mark!")
            else:
                print("❌ Notification ID cannot be empty")

        elif choice == "4":
            confirm = input("⚠️  Are you sure you want to mark all notifications as read? (y/N): ").strip().lower()
            if confirm == 'y':
                print("⏳ Marking all notifications as read...")
                if gh.mark_all_as_read():
                    print("✅ All notifications marked as read!")
                else:
                    print("❌ Operation failed!")
            else:
                print("❌ Operation cancelled")

        elif choice == "5":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice, please try again")


if __name__ == "__main__":
    main()
