---
source: https://docs.expo.dev/router/advanced/protected/
---

# Protected routes

Prevent users from accessing certain routes with client-side navigation using `Stack.Protected` (and `Tabs.Protected`, Drawer equivalents).

## Signature / Usage

```tsx
import { Stack } from 'expo-router';

const isLoggedIn = false;

export function AppLayout() {
  return (
    <Stack>
      <Stack.Protected guard={!isLoggedIn}>
        <Stack.Screen name="login" />
      </Stack.Protected>

      <Stack.Protected guard={isLoggedIn}>
        <Stack.Screen name="private" />
      </Stack.Protected>
      {/* Expo Router includes all routes by default. Adding Stack.Protected creates exceptions for these screens. */}
    </Stack>
  );
}
```

Nesting (`/private` requires logged in and admin; `/about` any logged-in user):

```tsx
<Stack>
  <Stack.Protected guard={isLoggedIn}>
    <Stack.Protected guard={isAdmin}>
      <Stack.Screen name="private" />
    </Stack.Protected>

    <Stack.Screen name="about" />
  </Stack.Protected>
</Stack>
```

A navigation to a screen whose guard fails and has no `redirectTo` does nothing when the navigator that contains the `Protected` component is already mounted.

Redirect to a specific route (SDK 58 and later). Set `redirectTo` to the name of a route in the same navigator, such as `login`:

```tsx
<Stack>
  <Stack.Protected guard={isLoggedIn} redirectTo="login">
    <Stack.Screen name="private" />
  </Stack.Protected>

  <Stack.Screen name="login" />
</Stack>
```

When protected screens are nested, the outermost guard that fails decides the redirect. If that guard has no `redirectTo`, the router uses the default redirect, even if an inner guard has a `redirectTo`:

```tsx
import { Stack } from 'expo-router';

const isLoggedIn = false;
const isSubscribed = false;

export default function AppLayout() {
  return (
    <Stack>
      <Stack.Protected guard={isLoggedIn} redirectTo="login">
        <Stack.Protected guard={isSubscribed} redirectTo="upgrade">
          <Stack.Screen name="premium" />
        </Stack.Protected>
      </Stack.Protected>

      <Stack.Screen name="login" />
      <Stack.Screen name="upgrade" />
    </Stack>
  );
}
```

In this example both guards fail, so the router redirects **premium** to **login**. If you set `isLoggedIn` to `true`, only the inner guard fails, so the router redirects to **upgrade**. If you remove `redirectTo` from the outer `Stack.Protected` and both guards fail, the router uses the default redirect and ignores `upgrade`.

Tabs:

```tsx
import { Tabs } from 'expo-router/js-tabs';

export default function TabLayout() {
  return (
    <Tabs>
      <Tabs.Screen name="index" options={{ tabBarLabel: 'Home' }} />
      <Tabs.Protected guard={isLoggedIn}>
        <Tabs.Screen name="private" options={{ tabBarLabel: 'Private' }} />
        <Tabs.Screen name="profile" options={{ tabBarLabel: 'Profile' }} />
      </Tabs.Protected>

      <Tabs.Protected guard={!isLoggedIn}>
        <Tabs.Screen name="login" options={{ tabBarLabel: 'Login' }} />
      </Tabs.Protected>
    </Tabs>
  );
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `guard` | boolean | When false the contained screens are inaccessible |
| `redirectTo` | route name, or `{ name, params }` | SDK 58 and later. Route of the same navigator to redirect to when access is denied (for example `login`). Passing route params with the object form needs `expo-router` 58.1.0 or later |

## Notes

- Without `redirectTo` (since `expo-router` 58.1.0): a navigation to a protected screen does nothing while its navigator is mounted. If the app opens at a protected route, the navigator shows its anchor route or the first available screen. If a guard changes while the protected screen shows (for example the user is on `/private/page` and `guard` becomes false), the stack returns to the nearest available screen below it, or to the anchor route or first available screen when none remains. A navigation into a layout that is not mounted yet (including a push that adds a new copy of a layout to the stack) opens the anchor route of that layout.
- A link in `redirectTo`, such as `/login`, is deprecated: since `expo-router` 58.1.0 the router warns in development and a future release will remove support for links; use a route name of the same navigator. Links still type-check: the published `expo-router` 58.1.2 type definitions (`build/views/Protected.d.ts`) declare `redirectTo?: Href | (string & {}) | ProtectedRedirectRoute`, where `ProtectedRedirectRoute` is `{ name: string; params?: object }`.
- Limitations (official): on the first render of the replacement screen, route hooks such as `usePathname` can still return the values of the removed screen; if a handler changes a guard and then navigates, the guard change applies first (for example a following `router.push('/settings')` places the settings screen above the replacement screen); `usePreventRemove` cannot stop a guard from removing a screen; in a tab navigator, declare a tab for the replacement route, otherwise the navigator briefly shows no screen before it switches to the first visible tab, if one is available.
- When a screen's guard changes from true to false, all of its history entries are removed from navigation history.
- A screen can only exist in one active route group at a time. Declare a screen once; use a conditional group instead of duplicating (duplicate `Stack.Screen name="profile"` is not allowed).
- Protected routes are also available for Tabs and Drawer navigators.
- Navigators created with `createStandardRouterNavigator` or `integrateWithRouter` include a `.Protected` child (stable custom navigator APIs are SDK 58 and later).
- A static export generates an HTML file for each protected route. If the guard fails at build time, that file contains the screen that the app opens at that URL (such as the anchor route); if it passes, the file contains the protected screen's content. After the app loads, Expo Router evaluates guards in the browser. Users can request the exported files directly, so protected routes are not a replacement for server-side authentication or access control.
- Source: https://docs.expo.dev/router/advanced/protected/ (docs/pages/router/advanced/protected.mdx at main commit 6c77f16 (retrieved 2026-12-23)).

## Related

- [Authentication](./authentication.md)
- [Common navigation patterns](./common-navigation-patterns.md)
- [Tabs](./tabs.md)
- [Drawer](./drawer.md)
