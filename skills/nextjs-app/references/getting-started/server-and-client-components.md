# Server and Client Components

Use React Server and Client Components to render parts of an application on the server or the client.

## Signature / Usage

```tsx
// app/ui/counter.tsx — Client Component
'use client'

import { useState } from 'react'

export default function Counter() {
  const [count, setCount] = useState(0)
  return (
    <div>
      <p>{count} likes</p>
      <button onClick={() => setCount(count + 1)}>Click me</button>
    </div>
  )
}
```

```tsx
// app/[id]/page.tsx — Server Component fetching data, passing props to a Client Component
import LikeButton from '@/app/ui/like-button'
import { getPost } from '@/lib/data'

export default async function Page({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params
  const post = await getPost(id)
  return <LikeButton likes={post.likes} />
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `"use client"` | directive | Declares a boundary between Server and Client module graphs; applies to a file's direct imports/renders, not to Server Components passed as children/props |
| `server-only` / `client-only` | npm packages | Optional guards causing a build-time error if server-only or client-only code is imported into the wrong environment |

## Notes

- Layouts and pages are Server Components by default; use Client Components for state, event handlers, lifecycle hooks, browser-only APIs, and custom hooks
- Props passed from Server to Client Components must be serializable; stream non-serializable data with React's `use` API instead
- React context is not supported in Server Components — wrap providers in a Client Component and render them as deep as possible in the tree
- Props are serialized into the RSC Payload, which is inlined in the page's HTML on the initial load and fetched on client-side navigations; pass Client Components only the fields they use (like `post.likes` above) instead of the whole `post` object
- Third-party client-only components must be wrapped in your own `"use client"` file before use inside a Server Component
- Only environment variables prefixed with `NEXT_PUBLIC_` are exposed to the client bundle
- Add `"use client"` at the top of the file, above your imports, to create a Client Component; to reduce client JavaScript, add it only to the files that define interactive components rather than marking large parts of the UI as Client Components
- For where each component type runs and how the boundary works, see the Server and Client Boundary guide (`guides/server-and-client-boundary.md`)

## Related

- [layouts-and-pages](./layouts-and-pages.md)
- [fetching-data](./fetching-data.md)
