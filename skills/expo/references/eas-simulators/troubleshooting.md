---
source: https://docs.expo.dev/eas/simulators/troubleshooting/
---

# Troubleshooting and limitations

## Signature / Usage

```sh
eas simulator:list --status in-progress
eas simulator:stop --id <old-session-id>
```

## Options / Props

| Symptom | Action |
| --- | --- |
| `simulator:start` not found or rejects a flag | update EAS CLI, read `eas simulator:start --help` |
| Not enabled for account | `eas simulator:availability --json`; do not retry |
| Queued | free concurrency by stopping unused sessions |
| `Remote daemon is unavailable` | stop, start fresh, reinstall |
| Screenshots show a local device | verify the session ID with `eas simulator:get --json` |
| `Launch options require an application source` | pass one application source |
| Old code on screen | release build; rebuild or use a development build |
| Fast Refresh not working | development build, one Metro on port 8081, tunnel connected |
| iframe blank / hub-client `connecting` | exact `--frame-ancestor` or `--cors-origin`, correct URL and token |
| Requests fail | keep the egress client running; allow servers with `--egress-allow` |

## Notes

- Limits: paid plans only, experimental commands, 115-minute sessions, no physical devices, one controller and one dotenv session per directory, React features only for React Native with Metro.
- Artifacts and job logs expire after 30 days.
- Source: https://docs.expo.dev/eas/simulators/troubleshooting/ (docs/pages/eas/simulators/troubleshooting.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/limitations/ (docs/pages/eas/simulators/limitations.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Sessions and billing](./sessions-and-billing.md)
- [Security](./security.md)
