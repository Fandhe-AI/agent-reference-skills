---
source: https://docs.expo.dev/eas/simulators/reference/session-types/
---

# Session types and devices

## Signature / Usage

```sh
eas simulator:start --platform android --device pixel_9 --system-image "system-images;android-35-ext15;google_apis_playstore;x86_64" --non-interactive
```
```sh
eas simulator:start --platform ios --type agent-device --device "iPhone 17 Pro" --name "Checkout on iPhone 17 Pro" --non-interactive
```

## Options / Props

| `--type` (default `agent-device`) | Controller | Use |
| --- | --- | --- |
| `agent-device` | agent-device daemon | agent-driven control, install, recordings |
| `argent` | Argent tool server | Argent tools and MCP |
| `appium` | Appium server | existing Appium suites |
| `web-preview-only` | none | browser preview; iOS `simulator:control` |

| Platform | Devices |
| --- | --- |
| Android | `medium_phone` (default), `pixel_9`, `pixel_9_pro`, `pixel_9_pro_xl`, `pixel_9a`; default image `system-images;android-35;google_apis;x86_64` |
| iOS | `iPhone 17` (default), 17 Pro, 17 Pro Max, Air, 17e, iPhone 18 Pro / Pro Max and iPhone Duo (Xcode 27.1), iPads, Apple Vision Pro, Apple TV |

## Notes

- All types include a browser preview; `web-preview-only` records no activity events. The old name `serve-sim` is rejected.
- List names with `eas simulator:devices`, or with `agent-device devices` in a live session. You cannot choose an iOS version. `--resource-class` is hidden and experimental.
- Compared with other devices: no physical hardware (camera, sensors, real performance need a physical device; many real models need a device cloud), and startup is slower than local.
- Source: https://docs.expo.dev/eas/simulators/reference/session-types/ (docs/pages/eas/simulators/reference/session-types.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/reference/devices/ (docs/pages/eas/simulators/reference/devices.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/how-it-works/devices-compared/ (docs/pages/eas/simulators/how-it-works/devices-compared.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Drive the device](./drive-the-device.md)
- [CLI reference](./cli.md)
