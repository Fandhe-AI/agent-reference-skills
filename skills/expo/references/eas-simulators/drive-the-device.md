---
source: https://docs.expo.dev/eas/simulators/how-to/drive-the-device/
---

# Drive the device with a controller

The `--type` of the session selects the controller. Run controller commands through `eas simulator:exec`, which loads the session's connection variables.

## Signature / Usage

```sh
eas simulator:exec npx agent-device@latest apps --platform ios
eas simulator:exec npx agent-device@latest open com.example.app --platform ios
```
```sh
eas simulator:exec npx agent-device@latest snapshot -i
```
```sh
eas simulator:exec npx agent-device@latest press @e2
eas simulator:exec npx agent-device@latest press 'label="Continue"'
```
```sh
eas simulator:exec npx agent-device@latest fill @e4 "hello@example.com"
eas simulator:exec npx agent-device@latest scroll down
eas simulator:exec npx agent-device@latest gesture swipe left
```

## Options / Props

| Controller | Loaded variables | Command pattern |
| --- | --- | --- |
| agent-device | `AGENT_DEVICE_DAEMON_BASE_URL`, `AGENT_DEVICE_DAEMON_AUTH_TOKEN` | `eas simulator:exec npx agent-device@latest <command>` |
| Argent | `ARGENT_TOOLS_URL`, `ARGENT_AUTH_TOKEN` | `eas simulator:exec argent run <tool>` |
| Appium | `APPIUM_URL`, `APPIUM_CAPS` | `eas simulator:exec <appium-client>` |

## Notes

- There is no `simulator:tap`; a `web-preview-only` session has no controller (use `eas simulator:control` on iOS).
- iOS snapshots can take tens of seconds. After a timeout take a new snapshot before retrying: the action may already have run.
- Deep links can show an **Open in** dialog; accept with `alert accept`. Do not open the browser preview URL on the device.
- Argent tools need `--udid` and take coordinates from 0.0 to 1.0; `argent link` needs `--yes` to replace an old token.
- Browser input in the preview resets the idle timer; watching does not.
- Source: https://docs.expo.dev/eas/simulators/how-to/drive-the-device/ (docs/pages/eas/simulators/how-to/drive-the-device.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [EAS CLI controls](./control-with-eas-cli.md)
- [Session types and devices](./session-types-and-devices.md)
