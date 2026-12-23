---
source: https://docs.expo.dev/eas/simulators/how-to/start-a-session/
---

# Start and organize sessions

Start from EAS CLI, the REST API, expo.dev (**New simulator**), or a create session link.

## Signature / Usage

```sh
eas simulator:start --platform ios --type agent-device --name "Checkout flow screenshots" --non-interactive
```
```sh
eas simulator:start --platform ios --type agent-device --name "Checkout flow screenshots" --no-force --non-interactive
```
```sh
eas simulator:list --status new --status queued --status starting --status in-progress
eas simulator:stop --id <session-id>
```

## Options / Props

| Goal | Flags |
| --- | --- |
| Install and launch an app | one of `--build-id`, `--build-fingerprint`, `--application-archive-url`, `--expo-go` |
| Device and image | `--device`, `--system-image` |
| Automatic stop | `--max-duration-minutes`, `--max-idle-time-minutes` |
| Name and group | `--name`, `--tag` (repeat) |
| Route traffic through your computer | `--egress local` |

| `eas simulator:list` filter | Values |
| --- | --- |
| `--status` | `new`, `queued`, `starting`, `in-progress`, `stopped`, `errored` |
| `--platform`, `--type` | `android`/`ios`, session types |
| `--name`, `--tag` | name prefix (one value), every listed tag |
| `--limit`, `--after` | page size (10 default, 100 max), `endCursor` of the previous page |

## Notes

- Interactive mode stays attached and Ctrl + C stops the session. `--non-interactive` (default when `CI` is set or there is no terminal) and `--json` return when ready.
- `--non-interactive` does not stop the session. The device runs until `eas simulator:stop`, the maximum duration, or the idle limit.
- A new start replaces `.env.eas-simulator` but does not stop the earlier session; `--no-force` makes it fail instead.
- Names: up to 255 characters (3 to 6 words reads best). Tags: up to 16 of up to 64 characters, stored lowercase.
- Startup timeout is 15 minutes, not counting queue time. The expo.dev dialog defaults to a 15-minute idle timeout and no maximum duration (so 115 minutes).
- Starting needs the Runner role; deleting a finished session needs Developer and also deletes recordings and screenshots.
- Source: https://docs.expo.dev/eas/simulators/how-to/start-a-session/ (docs/pages/eas/simulators/how-to/start-a-session.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/how-to/organize-sessions/ (docs/pages/eas/simulators/how-to/organize-sessions.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Install your app](./install-your-app.md)
- [Sessions and billing](./sessions-and-billing.md)
- [REST API](./rest-api.md)
