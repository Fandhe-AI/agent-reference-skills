---
source: https://docs.expo.dev/eas/simulators/reference/rest-api/
---

# Expo Simulators REST API

Base URL `https://api.expo.dev`; bearer Expo access token; responses wrap results in `data`.

> **Warning**: responses can include controller and preview tokens. Do not log, cache, or expose them; keep `EXPO_TOKEN` server-side.

## Signature / Usage

```sh
curl -X POST "https://api.expo.dev/v2/device-run-sessions" \
    -H "Authorization: Bearer $EXPO_TOKEN" \
    -H "Content-Type: application/json" \
    -d '{
      "appId": "a415eac6-231a-4b38-b481-3255a59f13b8",
      "platform": "ios",
      "type": "agent-device",
      "name": "Checkout flow screenshots",
      "tags": ["checkout"],
      "buildId": "f9609423-5072-4ea2-a0a5-c345eedf2c2a",
      "maxDurationMinutes": 30,
      "maxIdleTimeMinutes": 5
    }'
```
```sh
curl "https://api.expo.dev/v2/device-run-sessions/$SESSION_ID" \
    -H "Authorization: Bearer $EXPO_TOKEN"
```
```sh
curl -X POST "https://api.expo.dev/v2/device-run-sessions/$SESSION_ID/stop" \
    -H "Authorization: Bearer $EXPO_TOKEN"
```

## Options / Props

| Endpoint | Purpose |
| --- | --- |
| `POST /v2/device-run-sessions` | create (returns before ready) |
| `GET /v2/device-run-sessions/:deviceRunSessionId` | status, `remoteConfig`, `artifacts`, `errors` |
| `GET /v2/device-run-sessions?appId=` | list (`tags`, `statuses`, `platforms`, `types`, `name`, `limit` 25 by default, `cursor` from `nextCursor`) |
| `POST /v2/device-run-sessions/:deviceRunSessionId/stop` | stop (idempotent) |

| Create field | Note |
| --- | --- |
| `appId`, `platform` | required |
| `name`, `tags`, `type`, `packageVersion`, `deviceIdentifier` | session options |
| `maxDurationMinutes`, `maxIdleTimeMinutes` | up to 115 |
| `buildId`, `buildFingerprint`, `applicationArchiveUrl`, `expoGo`, `sdkVersion` | at most one source (`400` otherwise) |
| `launchArgs`, `openUrl` | need a source |
| `publicPreview`, `frameAncestors`, `corsOrigins` | preview access |
| `networkCapture`, `networkCaptureRecording`, `networkCaptureFields` | iOS only |
| `android.logSources` | `emulator-output` (default), `device-logcat` |

## Notes

- Poll every five seconds until `status` is `in-progress` and `remoteConfig` is not `null`, with a timeout; stop on success, error, and timeout.
- Unknown top-level fields are ignored (unknown `android` fields return `400`). Local egress is CLI only.
- Private preview link: `<url>/preview`. A public link adds `webPreviewToken` to `webPreviewUrl` (`#token=` when `previewApiUrl` is present, otherwise `?token=`).
- Errors: `400` validation or not enabled (also a missing `Authorization` header), `401` bad token, `403` permission, `404` not found.
- Source: https://docs.expo.dev/eas/simulators/reference/rest-api/ (docs/pages/eas/simulators/reference/rest-api.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Security](./security.md)
- [CLI reference](./cli.md)
