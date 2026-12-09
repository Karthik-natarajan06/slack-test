"""Send a message to Slack from code.

Setup (once):
    pip install slack_sdk
    setx SLACK_BOT_TOKEN "xoxb-your-token"    (then open a NEW terminal)

Usage:
    python send.py              -> sends "hi"
    python send.py "your text"  -> sends your text
"""
import os
import sys

from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

CHANNEL = "#bot-test"  # change to your channel name

token = os.environ.get("SLACK_BOT_TOKEN")
if not token:
    sys.exit("SLACK_BOT_TOKEN is not set. Run setx, then open a new terminal.")

text = sys.argv[1] if len(sys.argv) > 1 else "hi"

client = WebClient(token=token)

try:
    resp = client.chat_postMessage(channel=CHANNEL, text=text)
    print("Sent:", resp["ok"])
except SlackApiError as e:
    print("Slack error:", e.response["error"])
    print("not_in_channel -> invite the bot, or add the chat:write.public scope")
    print("channel_not_found -> check the channel name")
    print("invalid_auth -> check the token / open a new terminal")
    print("missing_scope -> add chat:write, then reinstall the app")
