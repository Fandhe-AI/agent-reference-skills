---
source: https://docs.expo.dev/eas/simulators/introduction/
---

# Get started with Expo Simulators

Expo Simulators runs a remote Android Emulator or iOS Simulator on Expo infrastructure, for coding agents, Linux or Windows users, and shareable browser previews. It needs a paid plan, a project linked to Expo Services, and a recent EAS CLI.

## Signature / Usage

```sh
eas simulator:availability --json
```
```sh .gitignore
.env.eas-simulator
```
```sh
eas simulator:start --platform ios --type agent-device --name "Checkout flow screenshots" --non-interactive
```
```sh
eas simulator:get --json --non-interactive
```
```sh
eas simulator:stop
```

## Notes

- A session has four stages: start, install the app, drive the device, stop. `eas init` links an unlinked project; in CI or headless agents set `EXPO_TOKEN` instead of `eas login`.
- `.env.eas-simulator` holds the session ID and controller token: add it to `.gitignore` and never commit or share it.
- The session is live when `status` is `IN_PROGRESS` and `remoteConfig` is present; a stale dotenv file is not proof.
- It does not replace local Xcode or Android Studio when you already have the device runtime, and it has no physical devices.
- Source: https://docs.expo.dev/eas/simulators/introduction/ (docs/pages/eas/simulators/introduction.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/get-started/ (docs/pages/eas/simulators/get-started.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Start a session](./start-a-session.md)
- [Install your app](./install-your-app.md)
- [iOS simulator builds](../eas-build/simulators.md) (building the app, not running it in the cloud)
