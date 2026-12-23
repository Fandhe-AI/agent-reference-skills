---
source: https://docs.expo.dev/eas/simulators/how-it-works/sessions/
---

# Session states, lifetime, and billing

A session is a time-limited job: device, controller, browser preview, and a record that stays after it stops.

## Signature / Usage

```sh
eas simulator:availability --json
```

## Options / Props

| State (REST) | expo.dev label |
| --- | --- |
| `new`, `queued`, `starting` | Starting |
| `in-progress` | Live |
| `stopped` | Finished |
| `errored` | Failed |

| Limit | Value |
| --- | --- |
| Maximum duration | 115 minutes (default), timer starts when ready; job hard limit adds 5 |
| Idle timeout | off unless `--max-idle-time-minutes` |
| Startup timeout | 15 minutes, queue time excluded |

## Notes

- Starter, Production, and Enterprise plans. Sessions share the account's job concurrency and queue when none is free.
- Controller activity and browser input (some iOS `simulator:control` actions too) reset the idle timer; watching does not.
- A returned `--non-interactive` command, finished CI job or agent task, second start, or egress disconnect does not stop a session. You cannot extend or reuse one.
- After `ERR_NGROK_3200` or `Remote daemon is unavailable` the app state and snapshot references are lost: stop and start a new session.
- Source: https://docs.expo.dev/eas/simulators/how-it-works/sessions/ (docs/pages/eas/simulators/how-it-works/sessions.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/how-it-works/session-lifetime/ (docs/pages/eas/simulators/how-it-works/session-lifetime.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/reference/usage-and-billing/ (docs/pages/eas/simulators/reference/usage-and-billing.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Start a session](./start-a-session.md)
- [Troubleshooting](./troubleshooting.md)
