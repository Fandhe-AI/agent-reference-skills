---
source: https://tanstack.com/router/latest/docs/framework/react/devtools
---

# Devtools

Dedicated devtools to visualize the router's inner workings and assist debugging. Available as a separate package.

## Signature / Usage

```tsx
import { TanStackRouterDevtools } from '@tanstack/react-router-devtools'
// or for Solid: '@tanstack/solid-router-devtools'

function App() {
  return (
    <>
      <Outlet />
      <TanStackRouterDevtools />
    </>
  )
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| position | `'top-left' \| 'top-right' \| 'bottom-left' \| 'bottom-right'` | Corner placement in floating mode |
| shadowDOMTarget | `ShadowRoot` | Shadow root to add the devtools styles to; by default the styles go to the shadow root the devtools render in, or to the document when they do not render in a shadow root |
| trustedTypesPolicy | `{ createHTML: (html: string) => unknown }` | Trusted Types policy the devtools use to create their HTML templates; pass one when the page enforces `require-trusted-types-for 'script'` |
| containerElement | Element | Custom container for embedded mode |

## Notes

- **Floating Mode**: fixed, floating element with toggleable corner button; state persists via localStorage
- **Fixed Mode**: use `TanStackRouterDevtoolsPanel` with a Shadow DOM target for precise positioning
- **Embedded Mode**: integrate the panel as a regular component with standard `style`/`className` props
- `TanStackRouterDevtools` hides by default in production; use `TanStackRouterDevtoolsInProd` (same config options) to show in `NODE_ENV === 'production'`
- `trustedTypesPolicy`: the devtools only pass the policy their own markup, so it can return the HTML unchanged:

```tsx
const policy = window.trustedTypes?.createPolicy('devtools', {
  createHTML: (html) => html,
})
```

- Source: https://github.com/TanStack/router/blob/release-2026-12-05-1858/docs/router/devtools.md (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [Overview](./overview.md)
