# revalidatePath

`revalidatePath` invalidates cached data on-demand for a specific path (page, layout, or Route Handler).

## Signature / Usage

```ts
import { revalidatePath } from 'next/cache'
revalidatePath('/blog/post-1')
```

```tsx
revalidatePath(path: string, type?: 'page' | 'layout'): void
```

```ts
// Correct: include the route group when passing `type`
revalidatePath('/(shop)/product/[slug]', 'layout')
revalidatePath('/(shop)/product/[slug]', 'page')

// Incorrect: without the route group, these don't invalidate the layout or page above
revalidatePath('/product/[slug]', 'layout')
revalidatePath('/product/[slug]', 'page')

// Correct: a literal path without `type` is matched against the URL,
// so it does not include the route group
revalidatePath('/product/shoes')
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `path` | `string` (≤ 1024 chars, case-sensitive) | Without `type`: a literal URL path (`/product/123`), leaving out route groups. With `type`: the route file path inside `app` (`/(shop)/product/[slug]`), including dynamic segments and route groups, without `/page` or `/layout`. Trailing slash is optional. |
| `type` | `'page' \| 'layout'` (optional) | `page`: the page at `path` only. `layout`: that layout plus all nested layouts and pages. Required when `path` has a dynamic segment; without it the call has no effect. |

## Notes

- Callable only in Server Functions and Route Handlers — not in Client Components or Proxy.
- In Server Functions: updates UI immediately if viewing the affected path (currently also refreshes all previously visited pages on next navigation — temporary behavior).
- In Route Handlers: marks the path for revalidation on its *next* visit (does not immediately trigger many revalidations).
- Invalidating a layout also invalidates all nested layouts and pages beneath it.
- With rewrites, pass the **destination** path (actual route file location), not the source path shown in the browser.
- `revalidatePath('/', 'layout')` purges the client cache and invalidates all cached data.
- Distinct from `revalidateTag`/`updateTag`, which invalidate by cache tag across all pages using that tag rather than by route path — often used together for full consistency.
- When passing `type`, include route groups in `path`; if a group is left out, that page or layout is not invalidated.
- Source: https://nextjs.org/docs/app/api-reference/functions/revalidatePath (v16.5.3)

## Related

- [revalidateTag](./revalidateTag.md)
- [updateTag](./updateTag.md)
- [refresh](./refresh.md)
