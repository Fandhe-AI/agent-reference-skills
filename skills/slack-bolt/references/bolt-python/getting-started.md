---
source:
  - https://docs.slack.dev/tools/bolt-python
  - https://docs.slack.dev/tools/bolt-python/creating-an-app
  - https://docs.slack.dev/tools/bolt-python/experiments
---

# Getting started (Bolt for Python)

Set up a Python Slack app with `slack_bolt`, over Socket Mode or HTTP.

## Signature / Usage

Install the package inside a virtual environment:

```sh
$ python3 -m venv .venv
$ source .venv/bin/activate
$ pip install slack_bolt
```

Socket Mode app (needs a bot token and an app-level token):

```python
import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

@app.message("hello")
def message_hello(message, say):
    say(f"Hey there <@{message['user']}>!")

if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()
```

HTTP app (bot token and signing secret):

```python
import os
from slack_bolt import App

app = App(
    token=os.environ.get("SLACK_BOT_TOKEN"),
    signing_secret=os.environ.get("SLACK_SIGNING_SECRET")
)

if __name__ == "__main__":
    app.start(port=int(os.environ.get("PORT", 3000)))
```

## Options / Props

| Token | Prefix | Use |
| --- | --- | --- |
| Bot | `xoxb` | Tied to the bot user; same token whoever installs. Most apps use it |
| User | `xoxp` | Acts for a user; a workspace can have several |
| App-level | `xapp` | Spans an organization's installs; needed for Socket Mode with `connections:write` |

| Setup item | Value |
| --- | --- |
| Scope to post messages | `chat:write` |
| HTTP Request URL path | `/slack/events` (events, shortcuts, interactivity) |
| Message events to subscribe | `message.channels`, `message.groups`, `message.im`, `message.mpim`; they need `channels:history`, `groups:history`, `im:history` and `mpim:history` respectively, and a reinstall |
| Interactivity | Enabled by default with Socket Mode; HTTP needs a Request URL under **Interactivity & Shortcuts** |

## Notes

- The guide asks for Python 3.7 or later; 3.7 is end-of-life, so pick a release that still gets security fixes.
- Keep tokens in environment variables and out of version control.
- Socket Mode needs no public URL, which suits development or firewalls. HTTP fits hosted deployments, large organizations and Marketplace distribution.
- When sending `blocks`, also pass `text` as the fallback for notifications and accessibility.
- Experimental features ship as `semver:patch` until stable and are used at your own risk; none are active at the time of the source.
- Source issue: the guide runs `pip install -r requirements.txt` before any such file is introduced.
- Issues and release notes are on the [`slackapi/bolt-python`](https://github.com/slackapi/bolt-python) repository.

## Related

- [Events and messages](./events-and-messages.md)
- [App class](./app-class.md)
- [Socket Mode](./socket-mode.md)
