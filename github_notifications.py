#!/usr/bin/env python3
"""
GitHub Notifications Management Tool
Features:
1. Get GitHub notifications
2. Display notification details
3. Mark specific notifications as read
4. Batch mark notifications as read
"""

import requests
import json
from datetime import datetime
from typing import List, Dict, Optional
import argparse


class GitHubNotificationManager:
    """GitHub Notifications Manager"""
    
    def __init__(self, token: str):
        """
        Initialize GitHub Notifications Manager

        Args:
            token: GitHub Personal Access Token
        """
        self.token = token
        self.base_url = "https://api.github.com"
        self.headers = {
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github.v3+json",
            "User-Agent": "GitHub-Notification-Manager"
        }
    
    def get_notifications(self, all_notifications: bool = False,
                         participating: bool = False,
                         since: Optional[str] = None,
                         before: Optional[str] = None,
                         per_page: int = 50) -> List[Dict]:
        """
        Get GitHub notifications

        Args:
            all_notifications: Whether to include read notifications
            participating: Whether to only get participating notifications
            since: Get notifications after this time (ISO 8601 format)
            before: Get notifications before this time (ISO 8601 format)
            per_page: Number of notifications per page

        Returns:
            List of notifications
        """
        url = f"{self.base_url}/notifications"
        params = {
            "all": str(all_notifications).lower(),
            "participating": str(participating).lower(),
            "per_page": per_page
        }
        
        if since:
            params["since"] = since
        if before:
            params["before"] = before
            
        try:
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Failed to get notifications: {e}")
            return []
    
    def get_notification_details(self, notification_id: str) -> Optional[Dict]:
        """
        Get detailed information for a single notification

        Args:
            notification_id: Notification ID

        Returns:
            Notification details or None
        """
        url = f"{self.base_url}/notifications/threads/{notification_id}"

        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Failed to get notification details: {e}")
            return None
    
    def mark_notification_as_read(self, notification_id: str) -> bool:
        """
        Mark a single notification as read

        Args:
            notification_id: Notification ID

        Returns:
            Whether successfully marked as read
        """
        url = f"{self.base_url}/notifications/threads/{notification_id}"

        try:
            response = requests.patch(url, headers=self.headers)
            response.raise_for_status()
            return True
        except requests.exceptions.RequestException as e:
            print(f"Failed to mark notification as read: {e}")
            return False
    
    def mark_all_notifications_as_read(self, last_read_at: Optional[str] = None) -> bool:
        """
        Mark all notifications as read

        Args:
            last_read_at: Mark notifications before this time as read (ISO 8601 format)

        Returns:
            Whether successfully marked
        """
        url = f"{self.base_url}/notifications"
        data = {}

        if last_read_at:
            data["last_read_at"] = last_read_at
        else:
            data["last_read_at"] = datetime.utcnow().isoformat() + "Z"

        try:
            response = requests.put(url, headers=self.headers, json=data)
            response.raise_for_status()
            return True
        except requests.exceptions.RequestException as e:
            print(f"Failed to mark all notifications as read: {e}")
            return False
    
    def mark_repository_notifications_as_read(self, owner: str, repo: str,
                                            last_read_at: Optional[str] = None) -> bool:
        """
        Mark all notifications for a specific repository as read

        Args:
            owner: Repository owner
            repo: Repository name
            last_read_at: Mark notifications before this time as read

        Returns:
            Whether successfully marked
        """
        url = f"{self.base_url}/repos/{owner}/{repo}/notifications"
        data = {}

        if last_read_at:
            data["last_read_at"] = last_read_at
        else:
            data["last_read_at"] = datetime.utcnow().isoformat() + "Z"

        try:
            response = requests.put(url, headers=self.headers, json=data)
            response.raise_for_status()
            return True
        except requests.exceptions.RequestException as e:
            print(f"Failed to mark repository notifications as read: {e}")
            return False
    
    def display_notifications(self, notifications: List[Dict], show_details: bool = False):
        """
        Display notifications list

        Args:
            notifications: List of notifications
            show_details: Whether to show detailed information
        """
        if not notifications:
            print("No notifications found")
            return

        print(f"\nFound {len(notifications)} notifications:")
        print("-" * 80)

        for i, notification in enumerate(notifications, 1):
            # Basic information
            title = notification.get('subject', {}).get('title', 'N/A')
            repo_name = notification.get('repository', {}).get('full_name', 'N/A')
            reason = notification.get('reason', 'N/A')
            updated_at = notification.get('updated_at', 'N/A')
            notification_id = notification.get('id', 'N/A')
            unread = notification.get('unread', False)

            # Format time
            if updated_at != 'N/A':
                try:
                    dt = datetime.fromisoformat(updated_at.replace('Z', '+00:00'))
                    updated_at = dt.strftime('%Y-%m-%d %H:%M:%S')
                except:
                    pass

            status = "🔴 Unread" if unread else "✅ Read"

            print(f"{i}. [{notification_id}] {status}")
            print(f"   Title: {title}")
            print(f"   Repository: {repo_name}")
            print(f"   Reason: {reason}")
            print(f"   Updated: {updated_at}")

            if show_details:
                subject_type = notification.get('subject', {}).get('type', 'N/A')
                url = notification.get('subject', {}).get('url', 'N/A')
                print(f"   Type: {subject_type}")
                print(f"   URL: {url}")

            print("-" * 80)


def main():
    """Main function"""
    parser = argparse.ArgumentParser(description='GitHub Notifications Management Tool')
    parser.add_argument('--token', required=True, help='GitHub Personal Access Token')
    parser.add_argument('--action', choices=['list', 'read', 'read-all', 'read-repo'],
                       default='list', help='Action to perform')
    parser.add_argument('--notification-id', help='Notification ID (for marking single notification as read)')
    parser.add_argument('--owner', help='Repository owner (for marking repository notifications as read)')
    parser.add_argument('--repo', help='Repository name (for marking repository notifications as read)')
    parser.add_argument('--all', action='store_true', help='Include read notifications')
    parser.add_argument('--participating', action='store_true', help='Only show participating notifications')
    parser.add_argument('--details', action='store_true', help='Show detailed information')
    parser.add_argument('--per-page', type=int, default=50, help='Number of notifications per page')
    
    args = parser.parse_args()

    # Create notification manager
    manager = GitHubNotificationManager(args.token)

    if args.action == 'list':
        # Get and display notifications
        notifications = manager.get_notifications(
            all_notifications=args.all,
            participating=args.participating,
            per_page=args.per_page
        )
        manager.display_notifications(notifications, show_details=args.details)

    elif args.action == 'read':
        # Mark single notification as read
        if not args.notification_id:
            print("Error: --notification-id parameter is required")
            return

        success = manager.mark_notification_as_read(args.notification_id)
        if success:
            print(f"Notification {args.notification_id} marked as read")
        else:
            print(f"Failed to mark notification {args.notification_id} as read")

    elif args.action == 'read-all':
        # Mark all notifications as read
        success = manager.mark_all_notifications_as_read()
        if success:
            print("All notifications marked as read")
        else:
            print("Failed to mark all notifications as read")

    elif args.action == 'read-repo':
        # Mark repository notifications as read
        if not args.owner or not args.repo:
            print("Error: --owner and --repo parameters are required")
            return

        success = manager.mark_repository_notifications_as_read(args.owner, args.repo)
        if success:
            print(f"All notifications for repository {args.owner}/{args.repo} marked as read")
        else:
            print(f"Failed to mark repository {args.owner}/{args.repo} notifications as read")


if __name__ == "__main__":
    main()
