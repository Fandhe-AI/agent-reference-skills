---
source: https://docs.expo.dev/eas/observe/integrations/expo-image/
---

# Expo Observe: expo-image, Reanimated, and expo-updates integrations

Opt-in integrations that report library problems. Enable once with `Observe.configure()` at module scope.

## Signature / Usage

### expo-image (SDK 59 and later)

```tsx src/app/_layout.tsx
import { Observe } from 'expo-observe';

Observe.configure({
  integrations: {
    'expo-image': {
      oversizeThreshold: 2,
      reportErrors: true,
      ignoredCodes: ['NetworkUnreachable', 'NetworkTimeout'],
    },
  },
});
```

### react-native-reanimated (SDK 58 and later)

```tsx src/app/_layout.tsx
import { Observe } from 'expo-observe';
import { ReanimatedLogLevel } from 'react-native-reanimated';

Observe.configure({
  integrations: {
    'react-native-reanimated': {
      level: ReanimatedLogLevel.warn,
      strict: true,
      reportWarnings: true,
    },
  },
});
```

### expo-updates (SDK 59 and later)

```tsx src/app/_layout.tsx
import { Observe } from 'expo-observe';

Observe.configure({
  integrations: {
    'expo-updates': {
      reportWarnings: true,
      ignoredCodes: ['UpdateServerUnreachable'],
      ignoredKeys: ['remote.assetDownloadFailed'],
    },
  },
});
```

## Options / Props

| Integration | Option (default) | Description |
| --- | --- | --- |
| expo-image | `oversizeThreshold` (`1.5`) | Report `expo-image.oversized` when decoded area exceeds the screen pixels by this factor |
| expo-image | `includeUrlParams` (`false`) | Keep query and fragment in URLs |
| expo-image | `reportErrors` (`false`), `ignoredCodes` (`[]`) | Report load failures as `image.error` |
| reanimated | `level` (`warn`), `strict` (`true`), `reportWarnings` (`false`) | Logger options; errors are `reanimated.error` |
| expo-updates | `reportWarnings` (`false`), `ignoredCodes`, `ignoredKeys` (`[]`) | Errors are `updates.error` and `updates.error_recovery` |

## Notes

- Versions: expo-image and expo-updates need `expo-image` / `expo-updates` and `expo-observe` from SDK 59; Reanimated needs `expo-observe` 58.0.16+ (SDK 58+) and Reanimated 4.7.0+.
- Don't call `configureReanimatedLogger` when the Reanimated integration is on. Reanimated messages are reported at most once per distinct message, up to 20 errors and 20 warnings per 15 minutes.
- Image URLs are sanitized (credentials always removed; only `http(s)`, `file`, `android.resource`). `useImage` and `Image.loadAsync` failures aren't reported.
- `expo-updates` runs natively, so it also sees entries logged before JavaScript runs. A fatal JS error can appear twice; skip with `ignoredKeys: ['errorRecovery.jsException']`.
- Source: https://docs.expo.dev/eas/observe/integrations/expo-image/ (docs/pages/eas/observe/integrations/expo-image.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/observe/integrations/react-native-reanimated/ (docs/pages/eas/observe/integrations/react-native-reanimated.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/observe/integrations/expo-updates/ (docs/pages/eas/observe/integrations/expo-updates.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Third-party integrations](./integrations-third-party.md)
- [Error reporting](./errors.md)
