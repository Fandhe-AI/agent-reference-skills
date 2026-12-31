---
source: https://docs.slack.dev/apis/events-api/using-socket-mode
---

# Socket Mode

Receive Events API and interactivity payloads over a WebSocket instead of a public request URL.

## Signature / Usage

Get a WebSocket URL with an app-level token (sent in the header, not as a parameter):

```bash
curl -X POST "https://slack.com/api/apps.connections.open" \
-H "Content-type: application/x-www-form-urlencoded" \
-H "Authorization: Bearer $SLACK_APP_TOKEN"
```

```json
{
    "ok": true,
    "url": "wss:\/\/wss.slack.com\/link\/?ticket=your-ticket"
}
```

Bolt for JavaScript:

```js
const { App } = require('@slack/bolt');

const app = new App({
  token: process.env.BOT_TOKEN,
  appToken: process.env.SLACK_APP_TOKEN,
  socketMode: true,
});

(async () => {
  await app.start();
})();
```

Bolt for Python:

```py
import os

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

app = App(token=os.environ["SLACK_BOT_TOKEN"])

if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()
```

Envelope received, and the acknowledgement to send back:

```json
{
  "payload": {
    "token": "your-verification-token",
    "team_id": "T123ABC456",
    "channel_id": "C123ABC456",
    "user_id": "U123ABC456",
    "command": "/randorilke",
    "text": ""
  },
  "envelope_id": "dbdd0ef3-1543-4f94-bfb4-133d0e6c1545",
  "type": "slash_commands",
  "accepts_response_payload": true
}
```

```json
{
  "envelope_id": "dbdd0ef3-1543-4f94-bfb4-133d0e6c1545"
}
```

Acknowledgement with a response payload (modal update):

```json
{
  "envelope_id": "dbdd0ef3-1543-4f94-bfb4-133d0e6c1545",
  "payload": {
    "response_action": "update",
    "view": {
      "type": "modal",
      "callback_id": "updated-view-id",
      "title": {
        "type": "plain_text",
        "text": "Updated view"
      },
      "blocks": [{
        "type": "section",
        "text": {
          "type": "plain_text",
          "text": "You must change your life."
        }
      }]
    }
  }
}
```

## Options / Props

| Envelope field | Description |
| --- | --- |
| `envelope_id` | Return it to acknowledge |
| `type` | For example `events_api`, `interactive`, `slash_commands` |
| `payload` | Same as the HTTP payload |
| `accepts_response_payload` | Whether the acknowledgement may carry a `payload` |

| Server message | Meaning |
| --- | --- |
| `hello` | Sent on connect; includes `num_connections` and `debug_info.approximate_connection_time` (seconds) |
| `disconnect`, `reason: "warning"` | About 10 seconds' notice; may not arrive |
| `disconnect`, `reason: "refresh_requested"` | Connection refresh |
| `disconnect`, `reason: "link_disabled"` | Socket Mode was turned off |

## Notes

- Setup: create the app, enable **Socket Mode** in app settings, then generate an app-level token (**Basic Information** > **App-level tokens**). In a manifest, set `settings.socket_mode_enabled` to `true`.
- Requires granular permissions; classic apps must migrate first.
- Not allowed in the public Slack Marketplace. Org-wide deployment is possible.
- While enabled, events and interactive payloads arrive only over WebSocket; events can be lost until a connection is open. A saved request URL is used again after disabling.
- The URL is created at runtime and refreshes regularly (every few hours); be ready to reconnect.
- Up to 10 simultaneous connections; a payload can arrive on any of them. Extra connections help with restarts and load.
- Every event needs an acknowledgement. No signature verification is needed because the socket is pre-authenticated.
- Append `&debug_reconnects=true` to the URL to shorten connections to 360 seconds for testing.
- Source errors: the `hello` sample lacks a colon after `"started"` and the App Home sample lacks a comma after `payload`. The JavaScript sample reads `BOT_TOKEN` while the Java and Python samples read `SLACK_BOT_TOKEN`.

## Related

- [Events API](./events-api.md)
- [HTTP request URLs](./http-request-urls.md)
- [`apps.connections.open`](https://docs.slack.dev/reference/methods/apps.connections.open)
