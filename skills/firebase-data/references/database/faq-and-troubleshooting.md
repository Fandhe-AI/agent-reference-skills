---
source: https://firebase.google.com/docs/database/faq-and-troubleshooting
---

# FAQ and troubleshooting

How to find the database URL, when to update the Firebase config and what happens at the limits.

## Signature / Usage

List all instances of the active project with their URLs:

```bash
firebase database:instances:list
```

Add `--location REGION_NAME` to filter by region. You can also find the URL on the **Data** tab of the console, or in the `databaseUrl` field returned by `projects.locations.instances.list` of the Realtime Database Management REST API.

## Options / Props

| Question | Answer |
| --- | --- |
| URL format | `https://DATABASE_NAME.firebaseio.com` in `us-central1`, `https://DATABASE_NAME.REGION.firebasedatabase.app` elsewhere |
| Name of the default instance | `PROJECT_ID-default-rtdb`; `PROJECT_ID` in older projects |
| Name of additional instances | Globally unique name that you choose; requires the Blaze plan |
| What is a simultaneous connection | One device, browser tab or server app |
| Connection limit | 100 on Spark (cannot be raised), 200,000 per database on Blaze |
| Write limit | About 1,000 small writes per second and instance |
| Backups | Once a day on the Blaze plan; no hourly backups |

| Over the limit | What happens | What to do |
| --- | --- | --- |
| Storage or download on Spark | The app is turned off for the rest of the month | Upgrade, or wait for the next billing cycle (downloads) |
| Connections on Spark | New connections are rejected until others close | Upgrade; use REST for users who need no realtime updates |
| Downloads | — | Limit queries, add indexes, keep listeners instead of repeated reads, tighten Security Rules |
| Storage | — | Delete old and duplicate data; the change can take a while to show |

## Notes

- If you registered the app before creating the default database, download the Firebase config again and replace it. For Web, the new config adds `databaseURL`. Without it, the SDK cannot find the default instance on its own, especially outside `us-central1`.
- The config contains only the default instance. Pass the URL of other instances in code, see [Scale with multiple databases](./usage-sharding.md).
- Source: https://firebase.google.com/docs/database/faq-and-troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Limits](./usage-limits.md)
- [Billing](./usage-billing.md)
- [Backups](./backups.md)
