---
source: https://firebase.google.com/docs/database/usage/limits
---

# Limits

Limits of a single database instance. To go beyond them, use several instances.

## Signature / Usage

By default, a write that would trigger more than 1,000 functions or an event larger than 1 MB fails. Before a large operation, such as deleting a whole database, turn this check off:

Adapted (not in the official docs): the Firebase CLI setting replaces a `curl` call that puts a database secret in the URL, and the command that restores the check is added.

```bash
firebase database:settings:set strictTriggerValidation false --instance <DATABASE_NAME>

# Turn the check on again afterwards
firebase database:settings:set strictTriggerValidation true --instance <DATABASE_NAME>
```

## Options / Props

| Operation | Limit |
| --- | --- |
| Simultaneous connections | 200,000 (Spark plan: 100) |
| Simultaneous responses | About 100,000/second sustained |
| Functions triggered by one write | 1,000; for Cloud Functions v2, 500 per region |
| Size of an event triggered by a write | 1 MB (existing data plus the change) |
| Data transfer to Cloud Functions | 10 MB/s sustained |

| Data | Limit |
| --- | --- |
| Depth of child nodes | 32 levels |
| Key | 768 bytes, UTF-8; no new lines, `.` `$` `#` `[` `]` `/` or ASCII control characters |
| String value | 10 MB |

| Read | Limit |
| --- | --- |
| Single response | 256 MB; otherwise paginate, use `shallow` or a backup |
| Nodes below a listener or query | 75 million (console data viewer: 30,000) |
| Duration of one query | 15 minutes (console: 5 seconds) |

| Write | Limit |
| --- | --- |
| Rate | 1,000 writes/second; not a hard limit, but sustained excess may be rate-limited |
| Size of one write | 256 MB with REST, 16 MB with the SDKs; also for multi-path updates |
| Bytes written | 64 MB/minute in total |

## Notes

- One connection is one device, browser tab or server app, not one user.
- With the check turned off, a write above 1 MB succeeds but does not trigger functions. The limits table of the official page describes that behavior without mentioning the default check.
- `firebase database:settings:set` also manages `defaultWriteSizeLimit` (`small`, `medium`, `large`, `unlimited`).
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/database/settings.ts (CLI settings, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/usage/limits (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Scale with multiple databases](./usage-sharding.md)
- [Billing](./usage-billing.md)
- [Trigger Cloud Functions](./extend-with-functions.md)
