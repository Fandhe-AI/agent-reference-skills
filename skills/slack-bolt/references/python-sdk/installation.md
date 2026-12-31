---
source:
  - https://docs.slack.dev/tools/python-slack-sdk
  - https://docs.slack.dev/tools/python-slack-sdk/installation
---

# Installation

`slack_sdk` (PyPI `slack-sdk`) provides one module per Slack API, usable alone or together, and supports Python 3.7+.

## Signature / Usage

```bash
pip install slack-sdk
```

```python
import os
import logging
from slack_sdk import WebClient
logging.basicConfig(level=logging.DEBUG)
client = WebClient(token=os.environ["SLACK_BOT_TOKEN"])
res = client.api_test()
```

## Options / Props

| Module | Covers |
| --- | --- |
| `slack_sdk.web`, `slack_sdk.web.async_client` | [Web API](./web-client-messages.md) |
| `slack_sdk.webhook`, `slack_sdk.webhook.async_client` | [Incoming webhooks and `response_url`](./webhook-client.md) |
| `slack_sdk.socket_mode` | [Socket Mode](./socket-mode.md) |
| `slack_sdk.oauth` | [OAuth V2 and OpenID Connect](./oauth.md) |
| `slack_sdk.audit_logs` | [Audit Logs API](./audit-logs.md) |
| `slack_sdk.scim` | [SCIM API](./scim.md) |
| `slack_sdk.rtm_v2` | [Legacy RTM API](./rtm.md) |
| `slack_sdk.signature` | Request signature verification |
| `slack_sdk.models` | UI builders |

## Notes

- Pass tokens through environment variables or a database read at runtime; never hardcode them, commit them or share them.
- For a single workspace, install from the **Install App** page; reinstall after adding scopes or features. Multiple workspaces require [OAuth](./oauth.md).
- The `slack` package is deprecated. On `AttributeError: module 'slack' has no attribute 'WebClient'`, run `pip list`; if both `slack_sdk` and `slack` appear, `pip uninstall slack` and reinstall `slack_sdk`.
- Module reference (auto-generated, not copied here): [https://docs.slack.dev/tools/python-slack-sdk/reference](https://docs.slack.dev/tools/python-slack-sdk/reference).

## Related

- [Migrating from slackclient](./v3-migration.md)
- [OAuth scopes](./oauth-scopes.md)
