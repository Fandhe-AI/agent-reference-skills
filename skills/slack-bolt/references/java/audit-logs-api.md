---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/audit-logs-api
---

# Audit Logs API

Query Enterprise Grid audit events with `AuditClient` or `AsyncAuditClient`.

## Signature / Usage

```java
Slack slack = Slack.getInstance();
String token = System.getenv("SLACK_ADMIN_ACCESS_TOKEN"); // `auditlogs:read` scope required
AuditClient audit = slack.audit(token);
```

```java
LogsResponse response = audit.getLogs(req -> req
  .oldest(1521214343) // Unix timestamp of the least recent audit event to include (inclusive)
  .action(Actions.User.user_login) // A team member logged in
  .limit(10) // Number of results to optimistically return
);
```

```java
AsyncAuditClient audit = Slack.getInstance().auditAsync(token);
```

## Options / Props

| Method | Endpoint | Authentication |
| --- | --- | --- |
| `getLogs()` | `GET /logs` | Required |
| `getSchemas()` | `GET /schemas` | Not required |
| `getActions()` | `GET /actions` | Not required |

## Notes

- The app must be installed at the Enterprise Grid org level, not on a single workspace.
- All methods are Tier 3 (up to 50 calls per minute, with some burst allowance).
- The async client queues calls and may delay them; the sync client sends immediately.

## Related

- [Client configuration and rate limits](./client-configuration.md)
- [SCIM API](./scim-api.md)
