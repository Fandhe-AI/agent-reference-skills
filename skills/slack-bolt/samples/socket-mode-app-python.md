---
source: https://docs.slack.dev/tools/bolt-python/creating-an-app
---

# Socket Mode app with Bolt for Python

The Python version of the "hello" button app, connected through `SocketModeHandler`.

```sh
pip install slack_bolt
```

Adapted (not in the official docs): the token is a quoted placeholder.

```sh
export SLACK_BOT_TOKEN="xoxb-your-bot-token"
```

Adapted (not in the official docs): the token is a quoted placeholder.

```sh
export SLACK_APP_TOKEN="xapp-your-app-token"
```

`app.py`:

```python
import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

# Initializes your app with your bot token and socket mode handler
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

# Listens to incoming messages that contain "hello"
@app.message("hello")
def message_hello(message, say):
    # say() sends a message to the channel where the event was triggered
    say(
        blocks=[
            {
                "type": "section",
                "text": {"type": "mrkdwn", "text": f"Hey there <@{message['user']}>!"},
                "accessory": {
                    "type": "button",
                    "text": {"type": "plain_text", "text": "Click Me"},
                    "action_id": "button_click"
                }
            }
        ],
        text=f"Hey there <@{message['user']}>!"
    )

@app.action("button_click")
def action_button_click(body, ack, say):
    # Acknowledge the action
    ack()
    say(f"<@{body['user']['id']}> clicked the button")

# Start your app
if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()
```

Run it:

```sh
python3 app.py
```

## Notes

- Enable Socket Mode and event subscriptions, and give the app-level token `connections:write`. The bot needs `chat:write` plus the history scope of each message event below.
- Subscribe to the message events you need (`message.channels`, `message.groups`, `message.im`, `message.mpim`; scopes `channels:history`, `groups:history`, `im:history` and `mpim:history` respectively), reinstall the app, and add the bot to the conversation.
- A signing secret is not needed for Socket Mode.
