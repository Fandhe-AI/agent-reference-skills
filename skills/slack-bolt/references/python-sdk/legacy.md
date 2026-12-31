---
source:
  - https://docs.slack.dev/tools/python-slack-sdk/legacy
  - https://docs.slack.dev/tools/python-slack-sdk/legacy/basic_usage
---

# Legacy slackclient

`slackclient` is in maintenance mode; `slack-sdk` is its successor, so use `slack_sdk` for new code.

## Signature / Usage

Recognize legacy code by its package and `slack` imports:

```bash
pip install slackclient
```

```python
from slack import WebClient
from slack.errors import SlackApiError
```

## Options / Props

| Legacy | Successor |
| --- | --- |
| PyPI `slackclient` | PyPI [`slack-sdk`](https://pypi.org/project/slack-sdk/) |
| `from slack import ...` | `from slack_sdk import ...` |
| `run_async=True` | `AsyncWebClient` |

## Notes

- v3 adds Socket Mode, OAuth flow, SCIM and Audit Logs clients, better async support and retry handlers.
- Follow [Migrating from slackclient](./v3-migration.md) to convert existing code.
- The legacy pages (auth, basic usage, conversations, RTM, FAQ, changelog) describe the old package and are not reproduced here: [legacy docs](https://docs.slack.dev/tools/python-slack-sdk/legacy).

## Related

- [Migrating from slackclient](./v3-migration.md)
- [Installation](./installation.md)
