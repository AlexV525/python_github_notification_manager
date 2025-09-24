# GitHub Notifications Manager

English | [中文](README_ZH.md)

A Python toolkit for managing GitHub notifications, supporting fetching notifications, viewing details, and marking as read.

This is especially helpful to deal with invisible spam notifications that the repo was set to private after they mentioned you.

## Features

- 📬 Get GitHub notifications (unread/all)
- 📋 Display notification details
- ✅ Mark individual notifications as read
- 🔄 Batch mark notifications as read
- 📊 Group notifications by repository and reason
- 🎯 Interactive command-line interface

## Installation

```bash
pip install -r requirements.txt
```

## Getting GitHub Token

1. Visit [GitHub Settings > Personal access tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Select the following permissions:
   - `notifications` - Read and mark notifications
   - `repo` - Access repository information (if needed)
4. Copy the generated token

## Usage

### 1. Interactive Interface (Recommended)

```bash
python github_notifications_interactive.py
```

This will start a friendly interactive interface, just follow the prompts.

### 2. Command Line Tool

```bash
# View unread notifications
python github_notifications.py --token YOUR_TOKEN --action list

# View all notifications (including read)
python github_notifications.py --token YOUR_TOKEN --action list --all

# Show detailed information
python github_notifications.py --token YOUR_TOKEN --action list --details

# Mark specific notification as read
python github_notifications.py --token YOUR_TOKEN --action read --notification-id NOTIFICATION_ID

# Mark all notifications as read
python github_notifications.py --token YOUR_TOKEN --action read-all

# Mark specific repository notifications as read
python github_notifications.py --token YOUR_TOKEN --action read-repo --owner OWNER --repo REPO_NAME
```

### 3. Use in Code

```python
from github_notifications_interactive import GitHubNotifications

# Create notification manager
gh = GitHubNotifications("your_github_token")

# Get unread notifications
notifications = gh.get_notifications(unread_only=True)

# Display notifications
gh.show_notifications(notifications)

# Mark notification as read
if notifications:
    notification_id = notifications[0]['id']
    success = gh.mark_as_read(notification_id)
    print("Marked successfully!" if success else "Failed to mark!")
```

## File Description

- `github_notifications.py` - Complete command-line tool with all features
- `github_notifications_interactive.py` - Simplified interactive tool, easy to use
- `example_usage.py` - Usage example code
- `requirements.txt` - Python dependency list

## Notification Types

Common GitHub notification reasons:

- `assign` - Assigned to an issue or PR
- `author` - New activity on issue or PR you created
- `comment` - Someone commented on issue or PR you're involved in
- `mention` - Someone mentioned you in a comment
- `review_requested` - Requested to review a PR
- `state_change` - Issue or PR status changed
- `subscribed` - New activity on issue or PR you're subscribed to

## Important Notes

1. **Token Security**: Don't commit GitHub Token to code repository
2. **API Limits**: GitHub API has rate limits, avoid frequent calls
3. **Permission Requirements**: Ensure Token has `notifications` permission
4. **Network Connection**: Requires stable network connection to access GitHub API

## Troubleshooting

### Common Errors

1. **401 Unauthorized**
   - Check if Token is correct
   - Confirm Token has sufficient permissions

2. **403 Forbidden**
   - May have triggered API rate limit
   - Wait a while and retry

3. **404 Not Found**
   - Check if notification ID is correct
   - Confirm repository name is correct

### Debugging Tips

- Use `--details` parameter to see more information
- Check network connection
- Verify Token permission settings

## Example Output

```
🚀 GitHub Notifications Manager
==================================================

📋 Choose an action:
1. 📬 View unread notifications
2. 📄 View all notifications
3. ✅ Mark specific notification as read
4. 🔄 Mark all notifications as read
5. 🚪 Exit

Please choose (1-5): 1

🔍 Getting unread notifications...

📬 Found 3 notifications:

 1. 🔴 [123456789]
    📝 Fix bug in user authentication
    📁 username/awesome-project
    🏷️  mention | ⏰ 12-25 14:30

 2. 🔴 [123456790]
    📝 Add new feature request
    📁 username/another-project
    🏷️  assign | ⏰ 12-25 13:15
```

## Contributing

Welcome to submit Issues and Pull Requests to improve this tool!
