---
source: https://raw.githubusercontent.com/TanStack/router/main/docs/router/api/router/deferFunction.md
---

# defer

Wraps a promise with a deferred state object that can be inspected and passed to `useAwaited` or `<Await>` for suspending until the promise resolves or rejects.

## Signature / Usage

```tsx
import { defer } from '@tanstack/react-router'

const route = createRoute({
  loader: () => {
    const deferredPromise = defer(fetch('/api/data'))
    return { deferredPromise }
  },
  component: MyComponent,
})

function MyComponent() {
  const { deferredPromise } = Route.useLoaderData()
  const data = useAwaited({ promise: deferredPromise })
  return <div>{JSON.stringify(data)}</div>
}
```

During SSR on Node.js, call `defer` when you start the fetch, before awaiting anything else:

```ts
const slowDataPromise = defer(fetchSlowData())
const fastData = await fetchFastData()
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `promise` | `Promise<T>` | The promise to wrap with a deferred state object (required) |

## Notes

- You don't need to call `defer` manually anymore — promises returned from a loader are handled automatically.
- Exception: TanStack Router handles rejections from promises your loader awaits or returns directly, but a raw promise nested in the returned object can reject while a parent loader is still running, before the serializer attaches a rejection handler. Node.js may treat the rejection as unhandled and exit. `defer()` attaches a rejection handler immediately and returns the same promise without waiting for it. See [Deferred Data Loading](../data-rendering/deferred-data-loading.md).
- Source: https://github.com/TanStack/router/blob/release-2026-12-23-1819/docs/router/guide/deferred-data-loading.md (pinned release-2026-12-23-1819, retrieved 2026-12-26)

## Related

- [Await](./await.md)
- [useAwaited](./use-awaited.md)
