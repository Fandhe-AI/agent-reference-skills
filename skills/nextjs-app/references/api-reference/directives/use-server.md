# use server

Designates a function or file to execute on the server side. Used at the top of a file to mark all exported functions as server-side, or inline at the top of a function to mark it as a Server Function. This is a React feature; Next.js builds Server Actions on top of it.

## Signature / Usage

```tsx filename="app/actions.ts"
'use server'
import { db } from '@/lib/db'
import { auth } from '@/lib/auth'

export async function createUser(data: { name: string; email: string }) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }
  const user = await db.user.create({ data })
  return { id: user.id, name: user.name }
}
```

Inline usage inside a Server Component, marking a single function as a Server Function passed to a Client Component:

```tsx filename="app/posts/[id]/page.tsx"
export default async function PostPage({ params }: PageProps<'/posts/[id]'>) {
  const { id } = await params // params is a Promise

  async function updatePost(formData: FormData) {
    'use server'
    await savePost(id, formData)
  }

  return <EditPost updatePostAction={updatePost} />
}
```

To call a Server Function from a Client Component, define it in a dedicated file with a file-level `'use server'` directive, then import it.

## Notes

- Place `'use server'` at the top of a file to cover every export, or at the top of a function to cover only that function. Server Functions must be `async` (every export covered by a file-level directive must be `async`). Declare it in server modules, not in a `'use client'` module.
- Always authenticate/authorize inside the Server Function (read auth from cookies/headers rather than accepting tokens as parameters).
- Return values are serialized and sent to the client — return only the data the UI needs, not raw database records.
- For Next.js-specific Server Action behaviors (response model, security, configuration, deployment), see [Server Actions and Mutations](https://nextjs.org/docs/app/guides/server-actions).
- A file with top-level `use server` can only export async functions at runtime; exporting other values causes an "Invalid `use server` Value" error. TypeScript `export type` exports and re-exports such as `export type { ActionResult } from './types'` are erased during compilation and are allowed.
- Proxy does not apply directive transforms, so `use server` has no effect in Proxy: a function that is a Server Function elsewhere runs as an ordinary function when Proxy imports it.

## Related

- [use client](./use-client.md)
