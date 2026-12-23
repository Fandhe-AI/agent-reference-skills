---
source: https://tanstack.com/query/latest/docs/framework/react/devtools
---

# Devtools

Dedicated devtools to visualize queries and mutations, provided as a separate package `@tanstack/react-query-devtools`.

## Signature / Usage

```tsx
import { ReactQueryDevtools } from '@tanstack/react-query-devtools'

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      {/* The rest of your application */}
      <ReactQueryDevtools initialIsOpen={false} />
    </QueryClientProvider>
  )
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `initialIsOpen` | `boolean` | Set `true` to default the devtools panel to open |
| `buttonPosition` | `"top-left" \| "top-right" \| "bottom-left" \| "bottom-right" \| "relative"` | Position of the toggle button (default `bottom-right`) |
| `position` | `"top" \| "bottom" \| "left" \| "right"` | Position of the devtools panel (default `bottom`) |
| `client` | `QueryClient` | Custom `QueryClient` instance; otherwise nearest context is used |
| `errorTypes` | `{ name: string; initializer: (query: Query) => TError }[]` | Predefined errors that can be toggled on from the UI |
| `styleNonce` | `string` | Deprecated. The devtools no longer add a `<style>` element, so this option does nothing |
| `shadowDOMTarget` | `ShadowRoot` | The shadow root to add the devtools styles to. By default, the styles go to the shadow root the devtools render in, or to the document when they do not render in a shadow root |
| `trustedTypesPolicy` | `{ createHTML: (html: string) => unknown }` | Trusted Types policy used to create the devtools HTML templates. Pass one when the page enforces `require-trusted-types-for 'script'` |
| `hideDisabledQueries` | `boolean` | Set `true` to hide disabled queries from the devtools panel (default `false`) |
| `theme` | `"light" \| "dark" \| "system"` | Devtools panel theme. Defaults to the theme selected in the devtools Settings menu, or `system` if none is selected; setting it overrides the Settings menu |

`ReactQueryDevtoolsPanel` (Embedded Mode) additionally accepts `style` (default `{ height: '100%', display: 'flex', flexDirection: 'column' }`; the panel fills its container's height, or is `500px` tall when the container has no set height) and `onClose`.

## Notes

- By default only included in bundles when `process.env.NODE_ENV === 'development'`; excluded automatically from production builds
- Next.js 13+ App Dir: install as a dev dependency for it to work
- For production, lazy-load via `@tanstack/react-query-devtools/production` (or `/build/modern/production.js` for non-package-exports bundlers)
- Since v5, devtools also support observing mutations
- Third-party browser extensions exist for Chrome/Firefox/Edge; a third-party native macOS app (`rn-better-dev-tools`) supports React Native
- Data Explorer: select a query or mutation and use **Search data** to search nested property names and primitive values (case-insensitive, special characters treated as plain text). Up to 1,000 matches are highlighted at a time; **Clear** or **Escape** restores manual expansion, and selecting another query or mutation clears the search, unless the filter scope is **Data** or **All** (then the search starts with the filter text)
- Filter: the **Filter** input above the query and mutation lists uses the **Key** scope by default; the scope button inside the input switches between **Key** (query hash, or mutation key and submission time), **Data** (query data, or mutation variables or data) and **All** (either). The selected scope is remembered across reloads
- `styleNonce`, `shadowDOMTarget` and `trustedTypesPolicy` match the `@tanstack/react-query-devtools` 5.108.9 type definitions (`styleNonce` is marked `@deprecated`)
- As of 5.108.8, removing the `buttonPosition` or `position` prop after mount resets the devtools to the default, instead of keeping the removed value ([react-query-devtools CHANGELOG](https://raw.githubusercontent.com/TanStack/query/release-2026-12-18-1846/packages/react-query-devtools/CHANGELOG.md))
- Source: https://raw.githubusercontent.com/TanStack/query/release-2026-12-18-1846/docs/framework/react/devtools.md (tag `release-2026-12-18-1846`, fetched 2026-12-23)

## Related

- [Installation](./installation.md)
- [React Native](./react-native.md)
