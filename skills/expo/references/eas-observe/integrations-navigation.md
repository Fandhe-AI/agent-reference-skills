---
source: https://docs.expo.dev/eas/observe/integrations/expo-router/
---

# Expo Observe: Expo Router and React Navigation integrations

Opt-in per-route metrics (SDK 56 and later). Use the Expo Router integration if the app uses Expo Router.

## Signature / Usage

### Expo Router

Enable at module scope, before any screen mounts:

```tsx src/app/_layout.tsx
import { Observe } from 'expo-observe';

Observe.configure({
  integrations: { 'expo-router': true },
});
```

Scope `markInteractive` to the screen:

```tsx src/app/(tabs)/index.tsx
import { useObserve } from 'expo-observe';
import { useEffect } from 'react';

export default function Home() {
  const { markInteractive } = useObserve();

  useEffect(() => {
    markInteractive();
  }, [markInteractive]);

  return (/* your screen content */);
}
```

Keep sensitive URL parameters out (SDK 57 and later):

```tsx src/app/_layout.tsx
import { Observe } from 'expo-observe';

Observe.configure({
  integrations: {
    'expo-router': {
      filteredParams: ['userId', 'token'],
    },
  },
});
```

### React Navigation

Dynamic configuration replaces `NavigationContainer`:

```tsx App.tsx
import { Observe } from 'expo-observe';
import { ObserveNavigationContainer } from 'expo-observe/integrations/react-navigation';

Observe.configure({
  integrations: { 'react-navigation': true },
});

export default function App() {
  return <ObserveNavigationContainer>{/* your navigators */}</ObserveNavigationContainer>;
}
```

Static configuration wraps the element in a provider:

```tsx App.tsx
import { createStaticNavigation, useNavigationContainerRef } from '@react-navigation/native';
import { Observe } from 'expo-observe';
import { ObserveNavigationProvider } from 'expo-observe/integrations/react-navigation';

import { RootStack } from './navigation';

Observe.configure({
  integrations: { 'react-navigation': true },
});

const Navigation = createStaticNavigation(RootStack);

export default function App() {
  const navigationRef = useNavigationContainerRef();

  return (
    <ObserveNavigationProvider navigationRef={navigationRef}>
      <Navigation ref={navigationRef} />
    </ObserveNavigationProvider>
  );
}
```

## Options / Props

| Config | Description |
| --- | --- |
| `true` | Enable |
| `filteredParams` | Keys removed from `routeParams`; the event has `urlHidden: true` |
| `experimental_totalBlockingTime` | Enables `tbt` (`expo-observe` 58.1.0+, may change in a patch release) |

| Metric | Measures |
| --- | --- |
| `cold_ttr` / `warm_ttr` | Navigation action to first focus (`warm_ttr` for already-rendered screens) |
| `tti` | Navigation action to `markInteractive()` on the destination |
| `tbt` | Time over 50 ms per long task within 2 seconds after a navigation |

## Notes

- Enable before mount; toggling later throws. Without `expo-router` / `@react-navigation/native` (7.0.0+) the integration is a no-op, though `ObserveNavigationContainer` / `ObserveNavigationProvider` throw without the latter.
- `routeName` is a pattern (`/(tabs)/sessions/[sessionId]`, or `/Tabs/Sessions`), never parameter values; `url` and `routeParams` carry them.
- `router.prefetch()` doesn't count as a navigation. With React Navigation v7 lazy tabs, the first focus of a tab is `cold_ttr`.
- A warning about an unmounted screen means `markInteractive()` ran outside the screen; call it in a `useEffect` inside it.
- Source: https://docs.expo.dev/eas/observe/integrations/expo-router/ (docs/pages/eas/observe/integrations/expo-router.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/observe/integrations/react-navigation/ (docs/pages/eas/observe/integrations/react-navigation.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Metrics](./metrics.md)
- [Get started](./get-started.md)
