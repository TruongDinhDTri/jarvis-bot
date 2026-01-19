# Jarvis Bot (Cục cưng) 🤖🌸

A friendly, automated Slack bot deployed on **Firebase Cloud Functions** designed to help developers generate weekly timesheets from their daily report threads.

**"Cục cưng"** (Vietnamese for "Darling" or "Baby") parses your daily updates in Slack and compiles them into a formatted CSV ready for payroll or administrative reporting.

## ✨ Features

- **📅 Automated Timesheet Generation:** Parses daily threads (e.g., `12/25 (Thu)`) to find your tasks.
- **📝 Smart Parsing:** Extracts tasks from the "Today:" section of your daily reports, cleaning up Slack formatting and extracting project codes (e.g., `BCLIST-123`).
- **📂 CSV Export:** Generates a Japanese-formatted CSV timesheet compatible with Excel/Google Sheets.
- **💬 Natural Language Commands:** Supports date ranges, "this week", and "last week".
- **🏠 Slack Home Tab:** Provides a friendly welcome screen with usage instructions.

## 🛠️ Tech Stack

- **Python 3.11+**
- **Firebase Cloud Functions (2nd Gen)**
- **Slack Bolt** (Python SDK)
- **Flask**

## 🤖 Commands

Mention the bot `@Cục cưng` (or your bot's name) in a channel:

| Command | Description |
| :--- | :--- |
| `@Bot timesheet 12/1 to 12/29` | Generate timesheet for a specific date range. |
| `@Bot timesheet this week` | Generate timesheet for the current week (Mon-Sun). |
| `@Bot timesheet last week` | Generate timesheet for the previous week. |

## 🚀 Setup & Deployment

### Prerequisites
- **Google Cloud / Firebase Project** with billing enabled.
- **Slack App** configured with proper scopes.
- **Firebase CLI**.

### 1. Slack App Configuration
Create a new app at [api.slack.com](https://api.slack.com/apps) and configure:

*   **OAuth & Permissions (Bot Token Scopes):**
    *   `app_mentions:read`
    *   `channels:history`
    *   `groups:history`
    *   `im:history`
    *   `mpim:history`
    *   `users:read`
    *   `files:write`
    *   `chat:write`
    *   `reactions:write`
*   **Event Subscriptions:**
    *   Enable Events.
    *   Subscribe to `app_mention` and `app_home_opened`.
    *   Set Request URL to your Firebase Function URL (e.g., `https://us-central1-YOUR-PROJECT.cloudfunctions.net/slack_events`).

### 2. Local Development

```bash
cd functions
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Deployment to Firebase

Ensure you have the Firebase CLI installed and logged in.

```bash
# Set secrets (One-time setup)
firebase functions:secrets:set SLACK_BOT_TOKEN
firebase functions:secrets:set SLACK_SIGNING_SECRET

# Deploy
firebase deploy --only functions
```

## 📝 Configuration

The bot uses the following environment variables (managed via Firebase Secrets):
- `SLACK_BOT_TOKEN`: Bot User OAuth Token (`xoxb-...`)
- `SLACK_SIGNING_SECRET`: App Signing Secret

## 🧩 How it Works

1.  **Listen:** The bot listens for `@mentions` via the Slack Events API.
2.  **Search:** It searches the channel history for daily threads matching the date pattern (e.g., `12/25 (Thu)`).
3.  **Extract:** It looks inside the thread for a reply from the *requesting user*.
4.  **Parse:** It finds the "Today:" section in the user's reply and extracts task codes.
5.  **Generate:** It compiles the data into a CSV file.
6.  **Deliver:** It uploads the CSV file directly to the user via Direct Message (DM).

---
*Built with ❤️ for automation.*
