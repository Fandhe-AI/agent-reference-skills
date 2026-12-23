---
source: https://docs.expo.dev/eas/simulators/how-to/hand-off-a-session/
---

# Share and embed a session

Share a running session's browser preview, start one from a link, or show it on your own page.

> **Warning**: a public link or a page holding the preview token lets anyone who reaches it view and control the device without an Expo login. Share it only with people who should control it, and set a maximum duration.

## Signature / Usage

```sh
eas simulator:start --platform ios --type web-preview-only --name "Design review" --max-duration-minutes 30 --non-interactive
```
```text
https://expo.dev/accounts/acme/projects/my-app/simulator-sessions/create?buildId=BUILD_UUID&name=PR%20preview&deviceIdentifier=iPhone%2017%20Pro
```

Allow one exact origin, then load the preview host URL in an iframe:

```sh
eas simulator:start --platform ios --frame-ancestor https://tools.example.com --max-duration-minutes 30 --json
```
```html
<iframe
  src="https://<preview-host>/?token=<preview-token>"
  title="Expo Simulators preview"
  referrerpolicy="no-referrer"
  allow="clipboard-read; clipboard-write; fullscreen"
  style="width: 100%; height: 80vh; border: 0"></iframe>
```

## Options / Props

| Create link parameter | Notes |
| --- | --- |
| `buildId`, `buildFingerprint`, `applicationArchiveUrl`, `expoGo` | exactly one application source |
| `platform`, `sdkVersion` | `platform` required for fingerprint and Expo Go |
| `launchArgs` (repeat), `openUrl`, `deviceIdentifier`, `name` | URL-encode values |
| `maxDurationMinutes`, `maxIdleTimeMinutes` | 1 to 115 |

| Flag | Method |
| --- | --- |
| `--public-link` (REST `publicPreview`) | public **Share** link; cannot be changed after start |
| `--frame-ancestor <origin>` | iframe embedding (REST `frameAncestors`) |
| `--cors-origin <origin>` | `@expo/hub-client` rendering (REST `corsOrigins`) |

## Notes

- Private links (default) require an Expo login with project access. Opening a create link starts a session without confirmation and is not idempotent. Links start `web-preview-only` sessions.
- Origins are scheme, host, and port; `https` only except `localhost`, `127.0.0.1`, `[::1]`; up to 10 each. Prefer exact origins over wildcards such as `https://*.example.com`.
- The preview host URL is `remoteConfig.previewApiUrl`; `simulator:get` omits it for private-link sessions, so keep the start output.
- With `@expo/hub-client`, give `DeviceClientProvider` the URL without `token` and pass the token separately; append `/vendor/serve-emu` for Android.
- Source: https://docs.expo.dev/eas/simulators/how-to/hand-off-a-session/ (docs/pages/eas/simulators/how-to/hand-off-a-session.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/how-to/embed-a-session/ (docs/pages/eas/simulators/how-to/embed-a-session.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Security](./security.md)
- [REST API](./rest-api.md)
