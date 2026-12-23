# Links

Renders all `<link>` tags collected from each route module's `links` export. Must be placed inside the `<head>` of the root document. Framework mode only.

## Signature / Usage

```tsx
function Links({ nonce, crossOrigin }: LinksProps): React.JSX.Element

import { Links } from "react-router";

export default function Root() {
  return (
    <html>
      <head>
        <Links />
      </head>
      <body>...</body>
    </html>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `nonce` | `string` | A `nonce` attribute applied to each rendered `<link>` element (for CSP). Defaults to the `<ServerRouter nonce>` prop if not provided. |
| `crossOrigin` | `string` | A `crossOrigin` attribute applied to each rendered `<link>` element, and to the preload and prefetch links described in Notes. |

## Notes

- **Framework mode only** — not available in Data or Declarative modes.
- Must be rendered inside `<head>`. Placing it elsewhere will result in invalid HTML.
- Works in conjunction with the `links` export of each route module to inject stylesheets and other link tags.
- `crossOrigin` is also applied to the stylesheet preload links React Router adds during client-side navigations, and to the prefetch links that `<Link prefetch>` and `<PrefetchPageLinks>` render for a route's `links`, unless a link descriptor or `<PrefetchPageLinks crossOrigin>` specifies its own
- 8.5.5 ([CHANGELOG](https://github.com/remix-run/react-router/blob/react-router@8.5.5/CHANGELOG.md), [PR #15927](https://github.com/remix-run/react-router/pull/15927)): `<Links crossOrigin>` is applied to those preload and prefetch links
- Source: https://reactrouter.com/api/components/Links (docs/api/components/Links.md at tag react-router@8.5.5: https://github.com/remix-run/react-router/blob/react-router@8.5.5/docs/api/components/Links.md)

## Related

- [Meta](./Meta.md)
- [Scripts](./Scripts.md)
- [ScrollRestoration](./ScrollRestoration.md)
