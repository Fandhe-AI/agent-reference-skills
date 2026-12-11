# updateTag

`updateTag` updates cached data on-demand for a specific cache tag from within Server Actions, designed for read-your-own-writes scenarios.

## Signature / Usage

```ts
'use server'

import { updateTag } from 'next/cache'
import { redirect } from 'next/navigation'

export async function createPost(formData: FormData) {
  const post = await db.post.create({
    data: { title: formData.get('title'), content: formData.get('content') },
  })
  updateTag('posts')
  updateTag(`post-${post.id}`)
  redirect(`/posts/${post.id}`)
}
```

```tsx
updateTag(tag: string): void
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `tag` | `string` (≤ 256 chars, case-sensitive) | Cache tag to invalidate immediately. Assigned via `fetch`'s `next.tags` option or `cacheTag()` inside a `use cache` scope. |

## Notes

- Callable **only** within Server Actions — throws an error (`updateTag can only be called from within a Server Action`) in Route Handlers, Client Components, or other contexts; use `revalidateTag` there instead.
- Immediately expires cached data for the tag — the next request waits for fresh data rather than serving stale content.
- Differs from `revalidateTag`: `revalidateTag` (with `profile="max"`) serves stale content while revalidating in the background; `updateTag` blocks for fresh data, ensuring the acting user sees their own change immediately.

### Client cache behavior

- When a Server Action calls `updateTag`, Next.js re-renders the current route and sends the updated UI in the action's response, whether or not the route uses the tag. Uncached data is fetched again; server-side cached data without the tag is reused.
- The client re-renders the current route from the action's response and clears every prefetched route and the route data kept for back/forward navigation, not only routes that use the tag. Eligible visible links may prefetch again as a result. Pages preserved by Activity stay mounted and keep their React state; their server data refreshes when you navigate back to them.
- `revalidateTag` has the same effects in a Server Action when its profile resolves to `expire: 0` (`{ expire: 0 }`, a named profile with `expire: 0`, or the deprecated single-argument form). With a nonzero `expire`, such as `'max'`, it marks tagged data as stale and skips the re-render and client cache clearing. Other calls in the action, such as `refresh`, can still trigger a re-render.

## Related

- [revalidateTag](./revalidateTag.md)
- [revalidatePath](./revalidatePath.md)
- [cacheTag](./cacheTag.md)
