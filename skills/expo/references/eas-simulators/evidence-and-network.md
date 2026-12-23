---
source: https://docs.expo.dev/eas/simulators/how-to/capture-evidence/
---

# Capture evidence and inspect network traffic

Screenshots, recordings, session activity, logs, crash reports, and captured requests.

## Signature / Usage

```sh
eas simulator:exec npx agent-device@latest open com.example.app --platform ios
eas simulator:exec npx agent-device@latest record start ./artifacts/flow.mp4
# Use the app
eas simulator:exec npx agent-device@latest record stop
```
```sh
eas simulator:events --follow
```
```sh
eas simulator:logs --follow
```

iOS network capture (HTTP Archive):

```sh
eas simulator:start --platform ios --type web-preview-only --build-id <build-id> --network-capture --non-interactive
```
```sh
eas simulator:network-requests --id <session-id> --follow --timestamp
```

Local egress routes device traffic through your computer:

```sh
eas simulator:start --platform ios --type agent-device --egress local --egress-allow localhost:3000 --name "Local API checks"
```

## Options / Props

| Need | Command |
| --- | --- |
| Screenshot | `eas simulator:control screenshot.capture`, or agent-device `screenshot` |
| Crash reports (iOS) | `eas simulator:crashes`, `--report-id`, `--output` |
| Requests (iOS) | `eas simulator:network-requests`, `--follow`, `--request-id`, `--output` |
| Saved artifacts | `eas simulator:get --json` (`artifacts[].downloadUrl`) |

| `--network-capture-field` | Also keeps |
| --- | --- |
| `header` | headers, usual credential headers redacted |
| `query` | query values (redacted by default) |
| `request-body`, `response-body` | bodies |

## Notes

- `--network-capture` decrypts HTTPS; recordings (`--network-capture-recording`) can hold credentials in cleartext. Treat HAR files, logs, and screenshots as secrets. Capture covers app-created `URLSession` traffic only.
- App logs cover the first 30 minutes (artifact), 20 MiB. Android records only emulator output unless `--log-source device-logcat`, which is unredacted and device-wide.
- Artifacts are kept 30 days after upload; download links need no Expo login.
- Local egress is experimental (enabled per account), refuses local and private addresses except each exact `--egress-allow host:port`, and fails while the client (`eas simulator:egress` with `--non-interactive`) is disconnected.
- Recordings may miss frames; Argent recordings are watermarked.
- Source: https://docs.expo.dev/eas/simulators/how-to/capture-evidence/ (docs/pages/eas/simulators/how-to/capture-evidence.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/how-it-works/network-inspection/ (docs/pages/eas/simulators/how-it-works/network-inspection.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Security](./security.md)
- [CLI reference](./cli.md)
