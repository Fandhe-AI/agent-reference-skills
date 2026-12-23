# Link Component (`next/link`)

`<Link>` is a React component that extends the HTML `<a>` element to provide prefetching and client-side navigation between routes. It is the primary way to navigate between routes in Next.js.

## Signature / Usage

```tsx
import Link from 'next/link'

export default function Page() {
  return <Link href="/dashboard">Dashboard</Link>
}
```

## Options / Props

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `href` | `string` or `object` | Yes | Path or URL to navigate to; object form supports `{ pathname, query }` |
| `replace` | `boolean` | - | Replace current history state instead of pushing. Default `false` |
| `scroll` | `boolean` | - | Controls scroll behavior on navigation. Default `true` (maintains/relocates scroll like browser back/forward) |
| `prefetch` | `boolean`, `"auto"`, `"shell"`, `"prefetch"`, `"navigation"`, or `null` | - | `"auto"`/`"shell"`/`null` (default): full prefetch for static routes, partial (to nearest `loading.js` boundary) for dynamic routes. `true`/`"prefetch"`: always full prefetch; with Partial Prefetching enabled, the App Shell plus cached content that depends on the link's URL data (per-link prefetching). `"navigation"`: with Partial Prefetching enabled, the prefetch also renders content deferred with `navigation()`, so it appears as soon as the user navigates (when that content reads request data such as cookies, each prefetch is a server render for one user and one link); without Partial Prefetching it behaves like `true`. `false`: never prefetch. With `partialPrefetching: true`, `auto` prefetches the per-route App Shell instead of the full page |
| `onNavigate` | `function` | - | Event handler called during client-side navigation only; receives event with `preventDefault()` to cancel |
| `transitionTypes` | `string[]` | - | Transition types passed to `React.addTransitionType` for use with `<ViewTransition>` |

`<a>` tag attributes such as `className` or `target="_blank"` can be added to `<Link>` as props and are passed to the underlying `<a>` element.

## Notes

- Prefetching only happens in production and triggers when the link enters the viewport or on hover; expired prefetch data is refetched on hover.
- `onNavigate` differs from `onClick`: it does not fire for modifier-key clicks (new tab), external URLs, or `download` links.
- Scroll behavior skips sticky/fixed and non-visible elements when locating the scroll target; use CSS `scroll-padding-top` to offset for sticky headers.
- In the official Proxy rewrite example for a `/dashboard` route, the `proxy` argument is typed `NextRequest` and the cookie is checked with `request.cookies.has('authToken')` (v16.4.6 docs; v16.4.2 docs read `request.cookies.authToken`).
- When used behind a Proxy that rewrites routes, pass both the displayed `href` and use the underlying route for prefetching correctness.
- Since `v13.0.0`, `<Link>` no longer requires a child `<a>` tag (codemod available). Since `v10.0.0`, dynamic route `href`s are automatically resolved without an `as` prop.
- `"shell"` and `"prefetch"` are aliases for the default and `true`; each name matches the navigation stage the prefetch loads (like the `prefetch()` and `navigation()` functions). Only `"navigation"` adds new behavior. Added in `v16.5.0` (App Router).
- `transitionTypes` apply when following the link; returning through browser Back or Forward does not trigger view transition animations.
- `<Link>` assumes `href` points to a page. When it points to a Route Handler, Next.js may request the URL during prefetching and before navigating on click, which runs the handler (possibly more than once for file downloads; side-effects such as logging out can run before the user clicks). Use a plain `<a>` element for Route Handlers, file downloads, and other non-page URLs (e.g. `<a href="/reports/export" download>Download CSV</a>`). A `<Link>` with the `download` attribute skips client-side navigation and lets the browser download the file. `GET` Route Handlers should be safe to run at any time; use a `POST` (e.g. a Server Action from a form) for actions like logging out.
- Source: https://nextjs.org/docs/app/api-reference/components/link (v16.5.1)
- `transitionTypes` added in `v16.2.0`; `onNavigate` added in `v15.3.0`; `"auto"` alias added in `v15.4.0`.
- Security (GHSA-v7pf-f7p7-pj9g): on `next` 16.0.0 through 16.5.1, a `<Link>` whose `href` is influenced by attacker-controlled input could lead to cross-site scripting through link prefetching, with no click needed; fixed in 16.5.2 (15.5.31). Validate such values against the application's own routes.

## Related

- [Form Component](./form.md)
