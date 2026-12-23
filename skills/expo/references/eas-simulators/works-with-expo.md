---
source: https://docs.expo.dev/eas/simulators/works-with/overview/
---

# Expo, React Native, and Expo Go on Expo Simulators

Any simulator or emulator build runs; React Native features (Fast Refresh, component inspection, render profiling) need a React Native app and Metro.

## Signature / Usage

React Native project without Expo needs `package.json` and an app config with the project ID:

```json app.json
{
  "expo": {
    "name": "my-app",
    "slug": "my-app",
    "extra": {
      "eas": {
        "projectId": "<project-id>"
      }
    }
  }
}
```

Expo Go (projects without custom native code):

```sh
EXPO_UNSTABLE_TUNNEL_V2=1 npx expo start --tunnel
```
```sh
eas simulator:start --platform ios --type agent-device --expo-go \
    --open-url "exp://<metro-host>" \
    --name "Expo Go live preview" --non-interactive
```

## Options / Props

| Toolchain | Application sources | React Native features |
| --- | --- | --- |
| Expo and React Native | build ID, fingerprint, archive URL, local build | Yes |
| Expo Go | `--expo-go` | Yes |
| Native Android and iOS | archive URL, local build, Expo Build ID for Expo artifacts | No |
| Flutter, Unity and hybrid | archive URL, local build | No |

## Notes

- `--sdk-version` works only with `--expo-go` and defaults to the project SDK; create links do not read it from the project.
- Use an `exp://` URL (the tunnel host without port) for `--open-url`, and start Metro first.
- On React Native 0.87 and later, component inspection needs `agent-react-devtools` (dev dependency, `npx agent-react-devtools init` once).
- Source: https://docs.expo.dev/eas/simulators/works-with/overview/ (docs/pages/eas/simulators/works-with/overview.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/works-with/expo-and-react-native/ (docs/pages/eas/simulators/works-with/expo-and-react-native.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/works-with/expo-go/ (docs/pages/eas/simulators/works-with/expo-go.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Install your app](./install-your-app.md)
- [Other frameworks and tools](./works-with-other-tools.md)
