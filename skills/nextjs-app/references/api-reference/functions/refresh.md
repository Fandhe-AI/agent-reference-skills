# refresh

`refresh` reruns dynamic work for the current route from a Server Action without invalidating server-side cached data.

## Signature / Usage

```ts
'use server'

import { refresh } from 'next/cache'

export async function createPost(formData: FormData) {
  const post = await db.post.create({
    data: { title: formData.get('title'), content: formData.get('content') },
  })
  refresh()
}
```

```tsx
refresh(): void
```

## Notes

- Can **only** be called from within Server Actions — throws an error if used in Route Handlers, Client Components, or any other context. Use `router.refresh()` (see useRouter) in Client Components.
- Client cache behavior: `refresh` clears the pages kept for back/forward navigation but does not invalidate other prefetched routes; a route prefetched before the Server Action can be reused until its stale time expires.
- If a mutation changes cached data used by other routes, call `updateTag` or `revalidatePath` from the Server Action: they invalidate server-side cached data and currently clear prefetched routes from the client cache.
- Does not return a value.

## Related

- [revalidatePath](./revalidatePath.md)
- [revalidateTag](./revalidateTag.md)
