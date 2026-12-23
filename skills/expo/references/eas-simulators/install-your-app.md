---
source: https://docs.expo.dev/eas/simulators/how-to/install-your-app/
---

# Install your app and choose a build

A new session is blank. Pass one application source at start, or install a local build through the controller.

## Signature / Usage

```json eas.json
{
  "build": {
    "remote-device": {
      "ios": {
        "simulator": true
      },
      "android": {
        "buildType": "apk"
      }
    }
  }
}
```
```sh
eas build --platform ios --profile remote-device --non-interactive
```
```sh
eas simulator:start --platform ios --type agent-device --build-id <build-id> --name "Release build review" --non-interactive
```
```sh
eas simulator:start --platform ios --type agent-device --build-id <build-id> \
    --launch-arg "-UITestMode" --launch-arg "1" \
    --open-url "myapp://profile/42" \
    --name "Profile screen review" --non-interactive
```

Local build into a blank agent-device session:

```sh
eas simulator:start --platform ios --type agent-device --name "Local build review" --non-interactive
eas simulator:exec npx agent-device@latest install com.example.app ./path/to/MyApp.app --platform ios
eas simulator:exec npx agent-device@latest open com.example.app --platform ios
```

## Options / Props

| Source | Flag | Notes |
| --- | --- | --- |
| Expo Build ID | `--build-id` | one specific build |
| Fingerprint | `--build-fingerprint` | newest finished, unexpired match; get the hash with `eas fingerprint:generate` |
| Archive URL | `--application-archive-url` | iOS `.tar.gz`/`.tgz` of the `.app`, Android `.apk` |
| Expo Go | `--expo-go` | projects without custom native code |

## Notes

- Android needs an `.apk` (native libraries with an emulator ABI such as `x86_64`), not `.aab`. iOS needs a simulator `.app`, not a device `.ipa` or a `.zip`. Simulator builds are not signed.
- A release build keeps its embedded bundle even when connected to Metro; development builds and Expo Go load from Metro. A matching fingerprint does not mean matching JavaScript.
- `--launch-arg` (repeat; up to 100, 64,000 bytes total) and `--open-url` require an application source.
- Build before starting a session: a build can outlast the session limits. The **Upload build file** limit on expo.dev is 1 GB.
- A local Argent install uses `argent run reinstall-app` (Argent 0.16.0 or later); iOS `.app` can also use `eas simulator:control app.install`.
- The `npx agent-device@latest` examples are as published; pin a version in CI.
- Source: https://docs.expo.dev/eas/simulators/how-to/install-your-app/ (docs/pages/eas/simulators/how-to/install-your-app.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/how-it-works/builds-and-bundles/ (docs/pages/eas/simulators/how-it-works/builds-and-bundles.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Expo, React Native, and Expo Go](./works-with-expo.md)
- [Drive the device](./drive-the-device.md)
