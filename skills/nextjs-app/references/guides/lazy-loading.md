# Lazy Loading

Defers loading of Client Components and imported libraries until they're needed, reducing the JavaScript required to render a route, via `next/dynamic` (a composite of `React.lazy()` + Suspense).

## Signature / Usage

```jsx filename="app/page.js"
'use client'

import dynamic from 'next/dynamic'

const ComponentA = dynamic(() => import('../components/A'))
const ComponentC = dynamic(() => import('../components/C'), { ssr: false })

export default function Page() {
  return (
    <div>
      <ComponentA />
      <ComponentC />
    </div>
  )
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `dynamic(() => import(...))` | function | Lazily imports a Client (or Server) Component |
| `ssr` | `boolean` | `false` lazy loads the component and leaves its module out of the server render (suits libraries that read `window` / `document` on import); only valid inside Client Components, not Server Components |
| `loading` | `() => ReactNode` | Custom fallback rendered while the dynamic import loads |
| magic comment `webpackIgnore` / `turbopackIgnore` | comment | Skips bundling a dynamic `import()`/`require()`; left as-is for runtime resolution |
| magic comment `turbopackOptional` | comment | Suppresses build errors for a possibly-missing module (Turbopack only); still throws at runtime if missing |

## Notes

- Server Components are automatically code-split; lazy loading via `next/dynamic` applies to Client Components.
- Dynamically importing a Server Component only lazy-loads its Client Component children, not the Server Component itself; `ssr: false` is not allowed inside Server Components (move it into a Client Component).
- External libraries can be loaded on demand with plain `await import('lib')` inside an event handler, without `next/dynamic`.
- Import a named export via `.then((mod) => mod.Hello)`.
- Magic comments only work with dynamic expressions (`import()`, `require()`, `require.resolve()`, `new Worker()`, and `new URL()`), not static `import` statements.
- Source: https://nextjs.org/docs/app/guides/lazy-loading (v16.5.1)

### Choosing what to lazy load

Next.js already splits Client Component code by route; lazy loading splits code within a route. Each lazy loaded component adds a network request, so lazy load code that is large or that few visitors need and import small components normally.

| The component is | Approach |
|------------------|----------|
| Visible when the page loads | Import it normally (prerendered with the page) |
| Visible when the page loads, but can only render in the browser | `use(browser())` inside `<Suspense>` (see the single-page-applications guide, "Rendering components only in the browser") |
| Likely to be opened (reply box, next tab) | Preload before the interaction |
| Opened by few visitors (modal, chat box) | Load on interaction |
| Visible on load and built on a module that reads `window` / `document` on import | `next/dynamic` with `ssr: false` |

- A component that renders only after an interaction, or from browser-only state, is not part of prerendering, so it does not need `ssr: false` even if it depends on a module that reads `window` / `document` on import. If the gate can be open during prerendering, it renders on the server like any other.
- With `loading` or `ssr: false`, `next/dynamic` renders its own `<Suspense>` boundary with `loading` as the fallback; React spaces out reveals of suspended content, so the component can appear later than its code loads.

### Loading on interaction

Load with `next/dynamic` and update state in a transition so React keeps the current UI until the component is ready (`isPending` shows the click registered). Without a transition, the closest `<Suspense>` boundary above shows its fallback; use a transition even if no boundary exists today, since a later `loading.js` / `<Suspense>` would otherwise replace the wrapped UI.

```jsx filename="app/page.js"
'use client'

import { useState, useTransition } from 'react'
import dynamic from 'next/dynamic'

const ChatBox = dynamic(() => import('../components/chat-box'))

export default function Page() {
  const [open, setOpen] = useState(false)
  const [isPending, startTransition] = useTransition()

  return (
    <div>
      <button
        disabled={isPending}
        onClick={() => startTransition(() => setOpen(true))}
      >
        {isPending ? 'Opening…' : 'Open chat'}
      </button>
      {open && <ChatBox />}
    </div>
  )
}
```

### Preloading before interaction

Render the component inside a hidden `<Activity>` so React loads its code in the background (the code downloads on every visit, shortly after hydration), or start the download on hover / focus by sharing one loader function between the preload and `next/dynamic`:

```jsx filename="app/page.js"
'use client'

import { startTransition, useState } from 'react'
import dynamic from 'next/dynamic'

const loadReplyBox = () => import('../components/reply-box')
const ReplyBox = dynamic(loadReplyBox)

export default function Page() {
  const [open, setOpen] = useState(false)

  return (
    <div>
      <button
        onMouseEnter={loadReplyBox}
        onFocus={loadReplyBox}
        onClick={() => startTransition(() => setOpen(true))}
      >
        Reply
      </button>
      {open && <ReplyBox />}
    </div>
  )
}
```

The same loader can run at other moments, for example from `setTimeout` or `requestIdleCallback`.

### `new URL()` and `new Worker()` magic comments

Turbopack treats `new URL('./file', import.meta.url)` as a reference to a project file: it includes the file in the build output and rewrites the URL; for `new Worker(new URL(...))` it also bundles the worker script. `turbopackIgnore` leaves the expression as written (file not included, not checked at build time); `turbopackOptional` avoids a build error for an unresolvable file. A comment on `new Worker()` applies to the worker only; the nested `new URL()` still includes `./worker.js` as an asset unless it has its own comment.

```js
// Resolved at runtime, the file is not included in the build output
const url = new URL(/* turbopackIgnore: true */ './data.txt', import.meta.url)

// No build error if './maybe-missing.txt' doesn't exist
const optional = new URL(
  /* turbopackOptional: true */ './maybe-missing.txt',
  import.meta.url
)

// The worker script is not bundled
const worker = new Worker(
  /* turbopackIgnore: true */ new URL('./worker.js', import.meta.url)
)
```

## Related

- [Third Party Libraries](./third-party-libraries.md)
- [Scripts](./scripts.md)
