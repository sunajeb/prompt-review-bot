# Prompt Review Bot

A Slack bot that reviews voice agent prompts and generates quality reports.

## How It Works

1. User @mentions the bot with a file attached
2. Bot downloads the file and reviews it against the checklist
3. Bot posts a detailed report in the thread

## Setup Instructions

### Step 1: Create a Slack App

1. Go to [api.slack.com/apps](https://api.slack.com/apps)
2. Click **Create New App** → **From scratch**
3. Name: `Prompt Review Bot`
4. Select your workspace
5. Click **Create App**

### Step 2: Configure Bot Permissions

1. In your app settings, go to **OAuth & Permissions**
2. Scroll to **Scopes** → **Bot Token Scopes**
3. Add these scopes:
   - `channels:history` - Read messages
   - `channels:read` - View channels
   - `chat:write` - Send messages
   - `files:read` - Read files
   - `groups:history` - Read private channel messages (if needed)
   - `groups:read` - View private channels (if needed)

### Step 3: Enable Socket Mode

1. Go to **Socket Mode** in left sidebar
2. Toggle **Enable Socket Mode** ON
3. Create an app-level token:
   - Name: `socket-token`
   - Scope: `connections:write`
4. Click **Generate**
5. Copy the token (starts with `xapp-`) → save as `SLACK_APP_TOKEN`

### Step 4: Enable Events

1. Go to **Event Subscriptions** in left sidebar
2. Toggle **Enable Events** ON
3. Under **Subscribe to bot events**, add:
   - `app_mention`

### Step 5: Install App to Workspace

1. Go to **Install App** in left sidebar
2. Click **Install to Workspace**
3. Review permissions and click **Allow**
4. Copy the **Bot User OAuth Token** (starts with `xoxb-`) → save as `SLACK_BOT_TOKEN`

### Step 6: Get Anthropic API Key

1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Create an API key
3. Copy it → save as `ANTHROPIC_API_KEY`

### Step 7: Set Up Environment

```bash
cd prompt-review-bot

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
```

Edit `.env` and add your tokens:
```
SLACK_BOT_TOKEN=xoxb-your-actual-token
SLACK_APP_TOKEN=xapp-your-actual-token
ANTHROPIC_API_KEY=sk-ant-your-actual-key
```

### Step 8: Run the Bot

```bash
python app.py
```

You should see: `Bot is running! Press Ctrl+C to stop.`

### Step 9: Test It

1. Invite the bot to a channel: `/invite @Prompt Review Bot`
2. @mention the bot with a file attached: `@Prompt Review Bot` + attach file
3. Wait for the report!

## Usage

**In any channel where the bot is invited:**

1. @mention the bot: `@Prompt Review Bot`
2. Attach a prompt file (.md, .txt, or .xml)

The bot will:
1. Download your file
2. Review it against 99 checks
3. Post a detailed report in the thread

## Updating the Checklist

Edit `config/checklist.md` to add/remove/modify checks. Changes take effect immediately on the next review (no restart needed).

## File Structure

```
prompt-review-bot/
├── app.py                    # Main bot logic
├── config/
│   └── checklist.md          # Editable checklist (update anytime)
├── prompts/
│   └── system_prompt.md      # LLM instructions
├── requirements.txt
├── .env                      # Your tokens (don't commit!)
└── README.md
```

## Troubleshooting

**Bot doesn't respond:**
- Make sure the bot is invited to the channel
- Check that Socket Mode is enabled
- Verify all tokens in `.env` are correct

**"Not authorized" errors:**
- Re-check bot permissions in Slack app settings
- Reinstall the app to workspace after changing permissions

**File download fails:**
- Ensure `files:read` scope is added
- The bot needs to be in the channel where the file is shared

## Deploy to Render

### Step 1: Create Render Account
1. Go to [render.com](https://render.com) and sign up

### Step 2: Create New Web Service
1. Click **New +** → **Web Service**
2. Connect your GitHub account
3. Select repository: `sunajeb/prompt-review-bot`
4. Configure:
   - **Name:** `prompt-review-bot`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`
   - **Instance Type:** Free (or paid for better reliability)

### Step 3: Add Environment Variables
In Render dashboard, go to **Environment** tab and add:
- `SLACK_APP_TOKEN` = your xapp- token
- `SLACK_BOT_TOKEN` = your xoxb- token
- `ANTHROPIC_API_KEY` = your sk-ant- token

### Step 4: Deploy
Click **Create Web Service**. Render will:
1. Pull your code from GitHub
2. Install dependencies
3. Start the bot
4. Keep it running 24/7

The bot will automatically restart if it crashes and redeploy on git push.
