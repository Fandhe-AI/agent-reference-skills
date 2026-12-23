---
source: https://docs.expo.dev/eas/simulators/works-with/native-ios-and-android/
---

# Native, Flutter, Unity, Appium, and Maestro

Non React Native apps are installed from an archive URL or a local build and driven with device-level commands.

## Signature / Usage

```sh
./gradlew assembleDebug
xcodebuild -project MyApp.xcodeproj -scheme MyApp -configuration Debug -sdk iphonesimulator -derivedDataPath ./build
tar -czf MyApp.app.tar.gz -C ./build/Build/Products/Debug-iphonesimulator MyApp.app
```
```sh
eas simulator:start --platform ios --type agent-device --application-archive-url "https://example.com/MyApp.app.tar.gz" --name "Native build review" --non-interactive
```
```sh
flutter build apk --debug
```
```sh
flutter build ios --simulator
tar -czf Runner.app.tar.gz -C build/ios/iphonesimulator Runner.app
```

Appium and Maestro:

```sh
eas simulator:start --platform ios --type appium --name "Checkout flow tests" --max-duration-minutes 30 --non-interactive
```
```sh
eas simulator:start --platform ios --type agent-device --build-id <build-id> --name "Maestro login flow" --non-interactive
eas simulator:exec npx agent-device@latest test --maestro <flow.yaml> --platform ios
```

## Options / Props

| Framework | Notes |
| --- | --- |
| Native | REST API needs only the project ID; `--build-id` works only for Expo Build artifacts |
| Flutter | no hot reload; rebuild and start a new session |
| Unity | build `x86_64` APK or Simulator SDK export; no accessibility tree by default, use `press <x> <y>` |
| Appium | `appium` session sets `APPIUM_URL` and `APPIUM_CAPS`; treat them as secrets |
| Maestro | agent-device runs a subset of Maestro YAML; the Expo Workflows `maestro` job is not a Simulators session |

## Notes

- `eas simulator:start` still needs `package.json` and an app config with the Expo Services project ID.
- Hybrid apps work if they produce an emulator `.apk` or simulator `.app`.
- Source: https://docs.expo.dev/eas/simulators/works-with/native-ios-and-android/ (docs/pages/eas/simulators/works-with/native-ios-and-android.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/works-with/flutter/ (docs/pages/eas/simulators/works-with/flutter.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/works-with/unity-and-hybrid/ (docs/pages/eas/simulators/works-with/unity-and-hybrid.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/works-with/appium/ (docs/pages/eas/simulators/works-with/appium.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/works-with/maestro/ (docs/pages/eas/simulators/works-with/maestro.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Drive the device](./drive-the-device.md)
- [Run in CI and review pull requests](./ci-and-pull-requests.md)
