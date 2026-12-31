---
source:
  - https://docs.slack.dev/tools/python-slack-sdk/socket-mode
  - https://docs.slack.dev/apis/events-api/using-socket-mode
---

# Connect with Socket Mode

Receive events over a WebSocket with an app-level token, acknowledging each envelope.

The Python client fetches the WebSocket URL itself. From <https://docs.slack.dev/tools/python-slack-sdk/socket-mode>:

Adapted (not in the official docs): the sample tokens in two comments are replaced with placeholders.

```python
import os
from slack_sdk.web import WebClient
from slack_sdk.socket_mode import SocketModeClient

# Initialize SocketModeClient with an app-level token + WebClient
client = SocketModeClient(
    # This app-level token will be used only for establishing a connection
    app_token=os.environ.get("SLACK_APP_TOKEN"),  # xapp-your-token
    # You will be using this WebClient for performing Web API calls in listeners
    web_client=WebClient(token=os.environ.get("SLACK_BOT_TOKEN"))  # xoxb-your-token
)

from slack_sdk.socket_mode.response import SocketModeResponse
from slack_sdk.socket_mode.request import SocketModeRequest

def process(client: SocketModeClient, req: SocketModeRequest):
    if req.type == "events_api":
        # Acknowledge the request anyway
        response = SocketModeResponse(envelope_id=req.envelope_id)
        client.send_socket_mode_response(response)

        # Add a reaction to the message if it's a new message
        if req.payload["event"]["type"] == "message" \
            and req.payload["event"].get("subtype") is None:
            client.web_client.reactions_add(
                name="eyes",
                channel=req.payload["event"]["channel"],
                timestamp=req.payload["event"]["ts"],
            )
    if req.type == "interactive" \
        and req.payload.get("type") == "shortcut":
        if req.payload["callback_id"] == "hello-shortcut":
            # Acknowledge the request
            response = SocketModeResponse(envelope_id=req.envelope_id)
            client.send_socket_mode_response(response)
            # Open a welcome modal
            client.web_client.views_open(
                trigger_id=req.payload["trigger_id"],
                view={
                    "type": "modal",
                    "callback_id": "hello-modal",
                    "title": {
                        "type": "plain_text",
                        "text": "Greetings!"
                    },
                    "submit": {
                        "type": "plain_text",
                        "text": "Good Bye"
                    },
                    "blocks": [
                        {
                            "type": "section",
                            "text": {
                                "type": "mrkdwn",
                                "text": "Hello!"
                            }
                        }
                    ]
                }
            )

    if req.type == "interactive" \
        and req.payload.get("type") == "view_submission":
        if req.payload["view"]["callback_id"] == "hello-modal":
            # Acknowledge the request and close the modal
            response = SocketModeResponse(envelope_id=req.envelope_id)
            client.send_socket_mode_response(response)

# Add a new listener to receive messages from Slack
# You can add more listeners like this
client.socket_mode_request_listeners.append(process)
# Establish a WebSocket connection to the Socket Mode servers
client.connect()
# Just not to stop this process
from threading import Event
Event().wait()
```

Without an SDK, request the URL and open it with a WebSocket library. From <https://docs.slack.dev/apis/events-api/using-socket-mode>:

Adapted (not in the official docs): the token is replaced with `$SLACK_APP_TOKEN` in double quotes.

```bash
curl -X POST "https://slack.com/api/apps.connections.open" \
-H "Content-type: application/x-www-form-urlencoded" \
-H "Authorization: Bearer $SLACK_APP_TOKEN"
```

## Notes

- The Python example expects an app-level token with `connections:write`, the `message.im` bot event, the `im:history` and `reactions:write` scopes and a global shortcut with callback ID `hello-shortcut`.
- No signature verification is needed on the socket, but each event must be acknowledged with its `envelope_id`. The example acknowledges only the requests it handles; in your app, acknowledge every envelope, including those you ignore.
- Connections refresh regularly, so be ready to connect to a new URL. Up to 10 connections can be open at once.
- Socket Mode apps are not currently allowed in the public Slack Marketplace.
