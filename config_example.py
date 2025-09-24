#!/usr/bin/env python3
"""
Configuration example for GitHub Notifications Manager
Copy this file to config.py and set your GitHub token
"""

# Your GitHub Personal Access Token
# Get it from: https://github.com/settings/tokens
GITHUB_TOKEN = "your_github_token_here"

# Default settings
DEFAULT_SETTINGS = {
    "per_page": 50,  # Number of notifications per page
    "show_details": False,  # Show detailed information by default
    "include_read": False,  # Include read notifications by default
    "participating_only": False,  # Only show participating notifications
}

# Example usage with config
if __name__ == "__main__":
    from github_notifications_interactive import GitHubNotifications
    
    if GITHUB_TOKEN == "your_github_token_here":
        print("⚠️  Please set your GitHub token in config.py first!")
        print("1. Copy this file to config.py")
        print("2. Replace 'your_github_token_here' with your actual token")
        print("3. Get token from: https://github.com/settings/tokens")
    else:
        # Create notification manager with config
        gh = GitHubNotifications(GITHUB_TOKEN)
        
        # Get notifications with default settings
        notifications = gh.get_notifications(
            unread_only=not DEFAULT_SETTINGS["include_read"],
            limit=DEFAULT_SETTINGS["per_page"]
        )
        
        # Display notifications
        gh.show_notifications(notifications)
        
        print(f"\nShowing {len(notifications)} notifications")
        print("Use the interactive tool for more options:")
        print("python github_notifications_interactive.py")
