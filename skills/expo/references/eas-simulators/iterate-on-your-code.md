---
source: https://docs.expo.dev/eas/simulators/how-to/iterate-on-your-code/
---

# Fast Refresh and working without a Mac

Run a development build on the remote device, connected to local Metro through a public tunnel. This also gives Linux, Windows, and cloud sandboxes an iOS Simulator.

## Signature / Usage

```json eas.json
{
  "build": {
    "development-simulator": {
      "developmentClient": true,
      "ios": {
        "simulator": true
      }
    }
  }
}
```
```sh
eas build --platform ios --profile development-simulator --non-interactive
```
```sh
EXPO_UNSTABLE_TUNNEL_V2=1 npx expo start --tunnel
```
```sh
eas simulator:start --platform ios --type agent-device --build-id <build-id> \
    --launch-arg "-EXDevMenuIsOnboardingFinished" --launch-arg "1" \
    --launch-arg "-EXDevMenuShowsAtLaunch" --launch-arg "0" \
    --open-url "<scheme>://expo-development-client/?url=<encoded-public-metro-url>" \
    --name "Checkout live edits" --non-interactive
```

## Notes

- Use a development build (`expo-dev-client`), not a release build. Start Metro before the session when you pass `--open-url`, and run exactly one Metro process.
- From SDK 58 `npx expo start --tunnel` uses the signed tunnel by default and ignores `EXPO_UNSTABLE_TUNNEL_V2`.
- The tunnel URL is public and unauthenticated while it runs; stop Metro when done.
- `-EXDevMenu*` launch arguments are iOS only. On SDK 58 and later the URL query parameters `__expo_disable_onboarding=1`, `__expo_disable_fab=1`, `__expo_disable_auto_launch=1` work on both platforms.
- The start command installs only Expo Build, fingerprint, or archive URL builds; for a local development build, install and open it through agent-device.
- Windows shells set the variable differently (PowerShell `$env:NAME=1;`, cmd `set NAME=1&&`); line continuations with `\` also fail there.
- Source: https://docs.expo.dev/eas/simulators/how-to/iterate-on-your-code/ (docs/pages/eas/simulators/how-to/iterate-on-your-code.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/how-to/work-without-a-mac/ (docs/pages/eas/simulators/how-to/work-without-a-mac.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Install your app](./install-your-app.md)
- [Security](./security.md)
