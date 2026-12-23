---
source: https://docs.expo.dev/eas/simulators/reference/cli/
---

# eas simulator CLI reference

The `simulator:*` commands are experimental; check `eas simulator:start --help`. Aliases: `eas simulator`, `eas sim:*`.

> **Warning**: `--public-link` makes the preview usable without an Expo login. `remoteConfig` and `.env.eas-simulator` contain controller tokens.

## Signature / Usage

```sh
eas simulator:availability --json
```
```sh
eas simulator:start --platform ios --type agent-device --name "Checkout flow screenshots" --non-interactive
```
```json
{
  "version": 1,
  "start": { "device": "iPhone 17 Pro", "type": "web-preview-only" },
  "actions": [{ "action": "appearance.set", "params": { "value": "dark" } }]
}
```
```sh
eas simulator:start --import ./simulator-session.json
```
```sh
eas simulator:events --json
```

## Options / Props

| Command | Purpose |
| --- | --- |
| `simulator:availability`, `simulator:devices` | account access, device values (no session created) |
| `simulator:start`, `get`, `list`, `stop` | session lifecycle |
| `simulator:control`, `control:connection` | iOS actions; `--keep-alive`, `--idle-timeout` (120 s default) |
| `simulator:exec` | run a command with the dotenv loaded |
| `simulator:events` | activity timeline; `-f` / `--follow`, `--json` (not together) |
| `simulator:logs` | app logs; `--limit` (100), `--scope all`, `--output`, `--artifact` |
| `simulator:network-requests`, `crashes` | iOS; EAS CLI 28.1.0 or later |
| `simulator:egress` | local egress client |

| `simulator:start` flag | Note |
| --- | --- |
| `-p, --platform`, `--type`, `--name`, `--tag`, `--device`, `--system-image` | platform required when non-interactive |
| `--build-id`, `--build-fingerprint`, `--application-archive-url`, `--expo-go`, `--sdk-version` | application source (one) |
| `--launch-arg`, `--open-url` | need a source |
| `--max-duration-minutes`, `--max-idle-time-minutes` | 115 max and default; no idle timeout by default |
| `--public-link`, `--frame-ancestor`, `--cors-origin` | preview access |
| `--egress`, `--egress-allow`, `--network-capture`, `--network-capture-recording`, `--network-capture-field`, `--log-source` | network and logs |
| `--import` | JSON file with `version`, `start`, `actions` (iOS actions only) |
| `--out-config-type` (`dotenv` / `env`), `--[no-]force`, `--non-interactive`, `--json`, `--package-version` | output and behavior |

## Notes

- With `--out-config-type env` the exports omit `EAS_SIMULATOR_SESSION_ID`; pass `--id`. `--json` still writes the dotenv by default.
- If an `--import` action fails, the remaining ones are skipped and the session stops.
- Source: https://docs.expo.dev/eas/simulators/reference/cli/ (docs/pages/eas/simulators/reference/cli.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [EAS CLI controls](./control-with-eas-cli.md)
- [EAS CLI for Submit, Workflows, and Hosting](../eas-submit-workflows/eas-cli.md)
