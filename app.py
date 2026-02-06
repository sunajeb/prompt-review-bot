import os
import requests
import traceback
from datetime import datetime
from pathlib import Path
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
import anthropic
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Slack app
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

# Initialize Anthropic client
anthropic_client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# Paths
BASE_DIR = Path(__file__).parent
CHECKLIST_PATH = BASE_DIR / "config" / "checklist.md"
SYSTEM_PROMPT_PATH = BASE_DIR / "prompts" / "system_prompt.md"

# Track processed events to prevent duplicates
processed_events = set()


def get_user_friendly_error(error, logger=None):
    """Convert technical errors to user-friendly messages. Log full error for debugging."""
    error_str = str(error)
    error_type = type(error).__name__

    # Log full error details for debugging
    if logger:
        logger.error(f"[{error_type}] {error_str}")
        logger.error(traceback.format_exc())
    else:
        print(f"[ERROR] [{error_type}] {error_str}")
        print(traceback.format_exc())

    # Specific error for file size/content issues
    if isinstance(error, anthropic.APIStatusError) and error.status_code == 400:
        return "The prompt file may be too large or contain invalid content. Please check and try again."

    # Generic message for all other errors
    return "I am facing some difficulties right now. Please try again after some time."


def load_checklist():
    """Load the editable checklist from config."""
    with open(CHECKLIST_PATH, "r") as f:
        return f.read()


def load_system_prompt():
    """Load system prompt and inject checklist."""
    with open(SYSTEM_PROMPT_PATH, "r") as f:
        system_prompt = f.read()

    checklist = load_checklist()
    return system_prompt.replace("{{CHECKLIST}}", checklist)


def download_slack_file(file_url, token):
    """Download file content from Slack."""
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(file_url, headers=headers)
    return response.text


def review_prompt(prompt_content, filename):
    """Call Anthropic API to review the prompt with streaming."""
    system_prompt = load_system_prompt()

    user_message = f"""Review this voice agent prompt and generate a complete report.

Filename: {filename}
Review Date: {datetime.now().strftime("%Y-%m-%d")}

---

PROMPT CONTENT:

{prompt_content}
"""

    # Use streaming for long requests
    result_text = ""
    with anthropic_client.messages.stream(
        model="claude-opus-4-20250514",
        max_tokens=16000,
        system=system_prompt,
        messages=[
            {"role": "user", "content": user_message}
        ]
    ) as stream:
        for text in stream.text_stream:
            result_text += text

    return result_text


def split_message(text, max_length=3900):
    """Split long messages for Slack (max 4000 chars per message)."""
    if len(text) <= max_length:
        return [text]

    messages = []
    current = ""

    # Split by sections (---)
    sections = text.split("\n---\n")

    for section in sections:
        if len(current) + len(section) + 5 < max_length:
            current += section + "\n---\n"
        else:
            if current:
                messages.append(current.strip())
            current = section + "\n---\n"

    if current:
        messages.append(current.strip())

    return messages


# @mention trigger: @BotName with file attachment
@app.event("app_mention")
def handle_mention(event, client, logger):
    """Handle when bot is @mentioned with file attachment."""
    # Deduplicate events (Slack sometimes sends same event twice)
    event_id = event.get("client_msg_id") or event.get("ts")
    if event_id in processed_events:
        print(f"[DEBUG] Skipping duplicate event: {event_id}")
        return
    processed_events.add(event_id)

    # Keep set from growing forever (max 1000 events)
    if len(processed_events) > 1000:
        processed_events.clear()

    print(f"[DEBUG] Processing review request")

    channel_id = event["channel"]
    thread_ts = event["ts"]  # Use original message as thread parent

    files = event.get("files", [])

    if not files:
        client.chat_postMessage(
            channel=channel_id,
            thread_ts=thread_ts,
            text="Please attach a prompt file (.md, .txt, or .xml) when mentioning me."
        )
        return

    file_data = files[0]
    filename = file_data["name"]
    file_url = file_data["url_private"]

    print(f"[DEBUG] Processing file: {filename}")

    # Check file type
    if not filename.endswith((".md", ".txt", ".xml")):
        client.chat_postMessage(
            channel=channel_id,
            thread_ts=thread_ts,
            text="Please attach a .md, .txt, or .xml file."
        )
        return

    # Post "reviewing" message in thread
    client.chat_postMessage(
        channel=channel_id,
        thread_ts=thread_ts,
        text=f":hourglass_flowing_sand: Reviewing `{filename}`... This may take a minute."
    )

    try:
        # Download file content
        print(f"[DEBUG] Downloading file...")
        token = os.environ.get("SLACK_BOT_TOKEN")
        prompt_content = download_slack_file(file_url, token)
        print(f"[DEBUG] File downloaded, length: {len(prompt_content)} chars")

        # Review the prompt
        print(f"[DEBUG] Calling Anthropic API...")
        report = review_prompt(prompt_content, filename)
        print(f"[DEBUG] Got response, length: {len(report)} chars")

        # Split and send the report - ALL in the same thread
        messages = split_message(report)
        print(f"[DEBUG] Sending {len(messages)} message(s) to Slack thread")

        for msg in messages:
            client.chat_postMessage(
                channel=channel_id,
                thread_ts=thread_ts,
                text=msg,
                unfurl_links=False,
                unfurl_media=False
            )

        print(f"[DEBUG] Done!")

    except Exception as e:
        user_message = get_user_friendly_error(e, logger)
        client.chat_postMessage(
            channel=channel_id,
            thread_ts=thread_ts,
            text=f"Unable to complete review: {user_message}"
        )


if __name__ == "__main__":
    import subprocess
    import sys

    # Kill any existing bot processes to prevent duplicates
    try:
        current_pid = os.getpid()
        result = subprocess.run(['pgrep', '-f', 'app.py'], capture_output=True, text=True)
        if result.stdout:
            pids = [int(p) for p in result.stdout.strip().split('\n') if p and int(p) != current_pid]
            for pid in pids:
                try:
                    os.kill(pid, 9)
                    print(f"Killed existing bot process: {pid}")
                except:
                    pass
    except:
        pass

    # Use Socket Mode for easy local development
    handler = SocketModeHandler(app, os.environ.get("SLACK_APP_TOKEN"))
    print("Bot is running! Press Ctrl+C to stop.")
    handler.start()
