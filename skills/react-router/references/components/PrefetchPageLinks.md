# PrefetchPageLinks

Renders `<link rel="prefetch">` and `<link rel="modulepreload">` tags for all modules and data of a target page, enabling instant navigation. Used internally by `<Link prefetch>` but can be rendered standalone. Framework mode only.

## Signature / Usage

```tsx
function PrefetchPageLinks({ page, ...linkProps }: PageLinkDescriptor)

import { PrefetchPageLinks } from "react-router";

// Prefetch a page as the user types in a search field
function SearchBar({ query, setQuery }) {
  const topResult = useTopSearchResult(query);
  return (
    <>
      <input value={query} onChange={(e) => setQuery(e.target.value)} />
      {topResult && <PrefetchPageLinks page={topResult.href} />}
    </>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `page` | `string` | Absolute path of the page to prefetch (e.g., `"/dashboard"`). |
| `...linkProps` | `HTMLLinkElement` props | Additional HTML `<link>` attributes (e.g., `crossOrigin`, `integrity`, `rel`) spread onto rendered tags. |

## Notes

- **Framework mode only** — not available in Data or Declarative modes.
- `page` must be an **absolute** path (starts with `/`).
- `<Link prefetch="intent|render|viewport">` uses this component internally. Use `PrefetchPageLinks` directly only when you need custom prefetch timing beyond what `Link` provides.
- For a route's `links`, the prefetch links inherit `<Links crossOrigin>`; `<PrefetchPageLinks crossOrigin>` or a link descriptor's own `crossOrigin` takes precedence
- 8.5.5 ([CHANGELOG](https://github.com/remix-run/react-router/blob/react-router@8.5.5/CHANGELOG.md), [PR #15927](https://github.com/remix-run/react-router/pull/15927)): `<Links crossOrigin>` applies to the prefetch links rendered for a route's `links`

## Related

- [Link](./Link.md)
- [Links](./Links.md)
