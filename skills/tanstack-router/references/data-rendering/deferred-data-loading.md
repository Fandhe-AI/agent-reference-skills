---
source: https://tanstack.com/router/latest/docs/framework/react/guide/deferred-data-loading
---

# Deferred Data Loading

Render critical data immediately while slower, non-critical loader data resolves in the background (or streams from the server), via unresolved promises and the `Await` component.

## Signature / Usage

```tsx
// src/routes/posts.$postId.tsx
import { createFileRoute, Await } from '@tanstack/react-router'

export const Route = createFileRoute('/posts/$postId')({
  loader: async () => {
    const slowDataPromise = fetchSlowData() // not awaited
    const fastData = await fetchFastData()
    return { fastData, deferredSlowData: slowDataPromise }
  },
  component: PostIdComponent,
})

function PostIdComponent() {
  const { deferredSlowData, fastData } = Route.useLoaderData()

  return (
    <Await promise={deferredSlowData} fallback={<div>Loading...</div>}>
      {(data) => <div>{data}</div>}
    </Await>
  )
}
```

### Early promise rejections during SSR on Node.js

TanStack Router handles rejections from promises your loader awaits or returns directly. The raw `slowDataPromise` above is nested in the returned object. It can reject while a parent loader is still running, before the serializer attaches a rejection handler. Node.js may treat the rejection as unhandled and exit.

If you want to log all unhandled rejections, register a listener once in your Node.js server's startup code, not per request:

```ts
process.on('unhandledRejection', (reason) => {
  console.error('Unhandled rejection:', reason)
})
```

In the [default `throw` mode](https://nodejs.org/api/cli.html#--unhandled-rejectionsmode), this process-wide listener stops Node.js from raising unhandled rejections as uncaught exceptions, even for unrelated code. With `--unhandled-rejections=strict`, Node.js raises the exception first, so the listener alone can't prevent the process from exiting.

To handle just `slowDataPromise` without a global listener, import `defer` from the same package as `createFileRoute` and call it when you start the fetch, before awaiting anything else:

```ts
const slowDataPromise = defer(fetchSlowData())
const fastData = await fetchFastData()
```

`defer()` attaches a rejection handler immediately and returns the same promise without waiting for it. You can also attach a handler yourself in the loader:

```ts
const noop = () => undefined

async function loader() {
  const slowDataPromise = fetchSlowData()
  void slowDataPromise.catch(noop)

  const fastData = await fetchFastData()
  return { fastData, deferredSlowData: slowDataPromise }
}
```

The separate `.catch(noop)` observes the rejection without changing `slowDataPromise`. Return the original promise in your loader data because the one returned by `.catch(noop)` fulfills with `undefined` on error.

If the server serializes the rejected promise for hydration, `<Await>` can still throw the error to the nearest error boundary on the client.

## Notes

- In React 19 you can use the `use()` hook instead of `Await`.
- With an external cache like TanStack Query, don't use `defer`/`Await` — instead call `void queryClient.query(slowDataOptions()).catch(noop)` (`noop` imported from `@tanstack/react-query`) for non-awaited prefetch and `await queryClient.query({ ...fastDataOptions(), staleTime: 'static' })` for awaited fetch in `loader`, then read via `useSuspenseQuery` in the component.
- `Await` triggers the nearest suspense boundary until resolved; a rejected promise throws the serialized error to the nearest error boundary.
- Streamed promises follow the same lifecycle as their associated loader data and can be preloaded.
- SSR streaming requires a server configured for it — see the SSR guide's "Streaming SSR" section.
- On the server, once the matched loaders finish, TanStack Router serializes their data for hydration, including placeholders for deferred promises; the route then begins to render.
- Source: https://github.com/TanStack/router/blob/release-2026-12-23-1819/docs/router/guide/deferred-data-loading.md (pinned release-2026-12-23-1819, retrieved 2026-12-26)

## Related

- [Data Loading](./data-loading.md)
- [External Data Loading](./external-data-loading.md)
- [SSR](./ssr.md)
