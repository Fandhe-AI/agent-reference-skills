---
source: https://docs.expo.dev/eas/observe/reference/troubleshooting/
---

# Expo Observe: Troubleshooting

## Signature / Usage

Time to first render needs the root wrapper (SDK 56 and later; `AppMetricsRoot` on SDK 55):

```jsx
import { ObserveRoot } from 'expo-observe';

function RootLayout() {
  return (/* your layout */);
}

export default ObserveRoot.wrap(RootLayout);
```

Migrating from the private-preview `expo-eas-observe` package:

```sh
npx expo install expo-observe
npm uninstall expo-eas-observe
```

```diff
- import AppMetrics from 'expo-eas-observe';
+ import { AppMetrics } from 'expo-observe';
```

## Options / Props

| Symptom | Check |
| --- | --- |
| No metrics | Create a new build after installing; check the project; enable `dispatchInDebug` for debug builds |
| No TTR | Wrap the root layout with the root HOC |
| No TTI | Call `markInteractive()` after the splash screen is hidden, and confirm the call runs |

## Notes

- When migrating, replace manual `markFirstRender()` with the root HOC and create a new build. A separate `expo-eas-client` dependency can be removed.
- Source: https://docs.expo.dev/eas/observe/reference/troubleshooting/ (docs/pages/eas/observe/reference/troubleshooting.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Get started](./get-started.md)
- [Configuration](./configuration.md)
