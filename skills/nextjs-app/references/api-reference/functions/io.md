# io

`io` marks a synchronous read (e.g. `new Date()`, `Math.random()`, a sync DB driver) as request-time data when Cache Components is enabled, excluding it from the static shell without blocking prefetches.

## Signature / Usage

```tsx
import { Suspense } from 'react'
import { io } from 'next/cache'

export default function Page() {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <CurrentTime />
    </Suspense>
  )
}

async function CurrentTime() {
  await io()
  return <p>{new Date().toISOString()}</p>
}
```

```ts
function io(): Promise<void>
```

## Notes

- Requires [Cache Components](../config/caching.md) to have any effect; during a request, inside `"use cache"` scopes, in the browser, and in apps without Cache Components, `io()` resolves immediately.
- In Client Components, pair with React's `use` hook: `use(io())`.
- Not needed when an operation already suspends prerendering, such as an uncached `fetch` or async DB query inside `<Suspense>`; no additional `io()` call is needed before it.
- Synchronous IO after request data: during build-time prerendering, awaiting `cookies()` or `headers()` suspends before the following code executes. With Partial Prefetching, these APIs can resolve during runtime prerendering, so an uncached synchronous read of time or randomness after them can still trigger a prerender error, even inside `<Suspense>`. Call `await io()` before the synchronous read (or before calling a helper that performs it). To keep the helper eligible for runtime prefetching instead, read the required request values outside a `use cache` scope, pass them as arguments, and include the synchronous read in the cached scope.
- Differs from `connection()`: `io()` also works inside a `"use cache"` scope, where it resolves immediately, so a function calling it can run in cached and uncached code alike; `connection()` inside a cache scope throws. Outside a cache scope the two behave the same: code after either is excluded from every prerender, at build time or for a prefetch. Prefer `io()` over `connection()`.
- Added in `v16.3.0`.

## Related

- [connection](./connection.md)
- [use cache](../directives/use-cache.md)
- [generateStaticParams](./generateStaticParams.md)
