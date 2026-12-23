# Preventing Flash Before Hydration

Use a synchronous inline `<script>` (via `dangerouslySetInnerHTML`) that runs during HTML parsing to correct server-rendered content — dates, themes, persisted UI state — before the browser's first paint, avoiding hydration errors and visible flashes.

## Signature / Usage

```tsx filename="app/events/page.tsx"
<p id="event-date" suppressHydrationWarning>
  {new Date(event.date).toLocaleDateString()}
</p>
<script
  dangerouslySetInnerHTML={{
    __html: `document.getElementById("event-date").textContent=new Date("${event.date}").toLocaleDateString()`,
  }}
/>
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `suppressHydrationWarning` | boolean prop | Tells React to keep the DOM value (set by the inline script) instead of the server-rendered payload for that element |
| `dangerouslySetInnerHTML` on `<script>` | prop | Injects an inline script the browser executes synchronously while parsing, before first paint |

## Notes

- Without `suppressHydrationWarning`, React treats a mismatch as a hydration error and client-renders from the nearest error/Suspense boundary, discarding other inline-script corrections within that boundary.
- Reusable component pattern uses `useId()` for stable per-instance IDs, and toggles `type="text/javascript"` (server) vs `type="text/plain"` (client, ignored) so soft navigations format directly in the browser instead.
- Theme preference: read `localStorage` (or a cookie, for SSR-visible values) in a `<script>` inside `<head>` and set a `data-theme` attribute on `<html>` before paint; reading a cookie via `cookies()` in the root layout opts the whole app out of static prerendering.
- Correcting server-rendered HTML after the browser has painted produces a flash of unstyled content (FOUC).
- `useServerInsertedHTML` (in a Client Component, guarded by a `useRef` flag so it inserts once) can also return the theme script and avoids the script warning, but it inserts ahead of the component's markup, so it cannot replace the inline script for elements like `<time>` that must exist first; the script runs on the initial document only.
- Sync React state (e.g. an accordion's open section) with a **lazy `useState` initializer** reading the same source (`localStorage`) as the inline script so initial state matches the DOM.
- In development, React Strict Mode's remount resets `<html>`/`<head>`/`<body>` to only JSX-managed attributes, clearing what the script set — re-apply in a `useLayoutEffect` (no-op in production).
- Inline scripts with `dangerouslySetInnerHTML` are blocked by strict CSPs without `'unsafe-inline'`; use a nonce.
- Use `headers()`/`cookies()` server-side instead when the date depends on request data. For live-updating clocks/timers, use the same initial value on server and client, then update it in an effect (v16.5 guide; previously `useEffect` + `suppressHydrationWarning`).
- The reusable `InlineScript` helper (sets `type="text/javascript"` on the server, `type="text/plain"` on the client) is marked `'use client'` (v16.5) so it also works when imported directly by a Server Component.
- Use the inline-script approach only when the browser-formatted value must be visible before React loads. If the browser can reuse a server-generated value, pass it as a prop; if browser-specific content can wait until hydration, show a server-rendered fallback; for UI subscribing to a changing browser value (e.g. network status) use `useSyncExternalStore` with a server snapshot so hydration starts with the server-rendered value.
- Rendering client-specific content (v16.5): compute the label once on the server, pass it as `serverLabel`, and render it as the `<Suspense>` fallback of a Client Component that calls `use(browser())` (`browser` from `react-dom`) before formatting the date in the browser. The date can change when React replaces the fallback. A component loaded and first rendered after a click has no server-rendered content to hydrate. The `browser()` API is taken from the official guide and was not checked against `react-dom` types.
- Why not `useEffect`: React's two-pass rendering example uses the same placeholder on server and during hydration, then updates it in an effect, so the user can see the placeholder first; setting state synchronously in the effect adds a render and triggers the `react-hooks/set-state-in-effect` lint.
- Source: https://nextjs.org/docs/app/guides/preventing-flash-before-hydration (v16.5.3)
- Stylesheets (v16.5.3 guide): imported CSS is linked in the `<head>` of the server-rendered HTML and the browser waits for it before painting; on client navigation React waits for the new route's stylesheets. CSS-in-JS needs a style registry with `useServerInsertedHTML`, otherwise the page can paint unstyled.
- Fonts: `next/font` serves font files with the other static assets, preloads them for the routes that use them, and generates a metric-adjusted fallback font; the default `display` is `swap`. Font files under `/_next/static/` are sent with `Cache-Control: public, max-age=31536000, immutable`; behind a CDN or reverse proxy check that the header is forwarded.

## Related

- [Public Static Pages](./public-static-pages.md)
- [Internationalization](./internationalization.md)
