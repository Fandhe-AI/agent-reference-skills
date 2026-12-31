---
source: https://docs.slack.dev/tools/python-slack-sdk/audit-logs
---

# Audit Logs API client

`AuditLogsClient` reads activity logs of an Enterprise Grid organization, e.g. for SIEM tools.

## Signature / Usage

```python
import os
from slack_sdk.audit_logs import AuditLogsClient

client = AuditLogsClient(token=os.environ["SLACK_ORG_ADMIN_USER_TOKEN"])

api_response = client.logs(action="user_login", limit=1)
api_response.typed_body  # slack_sdk.audit_logs.v1.LogsResponse
api_response = client.schemas()
api_response = client.actions()
```

### asyncio

Adapted (not in the official docs): the call runs inside `async def main()` with `asyncio.run`, and the imports are added.

```python
import asyncio
import os
from slack_sdk.audit_logs.async_client import AsyncAuditLogsClient

async def main():
    client = AsyncAuditLogsClient(token=os.environ["SLACK_ORG_ADMIN_USER_TOKEN"])
    api_response = await client.logs(action="user_login", limit=1)

asyncio.run(main())
```

## Options / Props

| Method | Endpoint |
| --- | --- |
| `logs(action=..., limit=...)` | `/logs` |
| `schemas()` | Schema listing |
| `actions()` | `/actions` |

## Notes

- Requires a user token with the `auditlogs:read` scope, from an app installed on the Enterprise Grid organization rather than a single workspace.
- `AsyncAuditLogsClient` needs `aiohttp`.
- The guide writes the schema path as `/schemes` while the client method is `schemas()`.
- Query parameters: [Audit Logs API](https://docs.slack.dev/admins/audit-logs-api). Response shape: [logs.py](https://github.com/slackapi/python-slack-sdk/blob/main/slack_sdk/audit_logs/v1/logs.py).
- Module reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/audit_logs](https://docs.slack.dev/tools/python-slack-sdk/reference/audit_logs).
- Corrected from the official docs: the SDK guide names the `admin` scope; the [Audit Logs API guide](https://docs.slack.dev/admins/audit-logs-api) requires `auditlogs:read`.

## Related

- [Retry handlers](./retry-handlers.md)
- [SCIM client](./scim.md)
