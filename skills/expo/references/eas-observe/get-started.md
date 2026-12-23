---
source: https://docs.expo.dev/eas/observe/get-started/
---

# Set up Expo Observe

Requires an Expo account, SDK 55 or later, and `extra.eas.projectId` in the app config (create one with `eas init`).

## Signature / Usage

### 1. Install

```sh
npx expo install --fix

npx expo install expo-observe
```

### 2. Wrap the root layout (SDK 56 and later)

The higher-order component measures Time to First Render.

```tsx app/_layout.tsx
import { Stack } from 'expo-router';
import { ObserveRoot } from 'expo-observe';

function RootLayout() {
  return <Stack />;
}

export default ObserveRoot.wrap(RootLayout);
```

### 3. Mark interactive (SDK 56 and later)

Call `markInteractive()` after the work behind the splash screen (update check, authentication, initial data) completes:

```tsx app/_layout.tsx
import { Stack } from 'expo-router';
import * as SplashScreen from 'expo-splash-screen';
import { ObserveRoot, useObserve } from 'expo-observe';
import { useEffect, useState } from 'react';

// Keep the splash screen visible while we fetch resources
SplashScreen.preventAutoHideAsync();

function RootLayout() {
  const [isReady, setIsReady] = useState(false);
  const { markInteractive } = useObserve();

  useEffect(() => {
    async function prepare() {
      try {
        await authenticateUser();
        await fetchInitialData();
      } catch (e) {
        console.warn(e);
      } finally {
        setIsReady(true);
      }
    }

    prepare();
  }, []);

  useEffect(() => {
    if (isReady) {
      SplashScreen.hide();
      markInteractive();
    }
  }, [isReady, markInteractive]);

  if (!isReady) {
    return null;
  }

  return <Stack />;
}

export default ObserveRoot.wrap(RootLayout);
```

### 4. Build and view

```sh
eas build
```

Open the **Observe** tab of the project in the Expo dashboard, or use `eas observe:metrics-summary`, `observe:metrics`, `observe:routes`, `observe:session`, `observe:events`, and `observe:versions`.

## Options / Props

| SDK | Root wrapper | Mark interactive |
| --- | --- | --- |
| 56 and later | `ObserveRoot.wrap` | `markInteractive` from `useObserve()` |
| 55 | `AppMetricsRoot.wrap` | `AppMetrics.markInteractive()` |

## Notes

- `markInteractive()` can be called many times; only the first call per session records. Call it on every entry screen (onboarding, login, deep link targets), or Time to Interactive is missing for deep links.
- To test in a debug build, enable `dispatchInDebug` (see configuration.md).
- Source: https://docs.expo.dev/eas/observe/get-started/ (docs/pages/eas/observe/get-started.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Configuration](./configuration.md)
- [Expo Router and React Navigation](./integrations-navigation.md)
- [Troubleshooting](./troubleshooting.md)
