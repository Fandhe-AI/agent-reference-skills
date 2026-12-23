# JSX (Server-Side)

Server-side JSX rendering for Hono applications using `hono/jsx`.

## Configuration

### tsconfig.json

```json
{
  "compilerOptions": {
    "jsx": "react-jsx",
    "jsxImportSource": "hono/jsx"
  }
}
```

Or use per-file pragma directives:

```ts
/** @jsxImportSource hono/jsx */
```

### Deno (deno.json)

```json
{
  "compilerOptions": {
    "jsx": "precompile",
    "jsxImportSource": "@hono/hono/jsx"
  }
}
```

Files must use the `.tsx` extension.

## Signature / Usage

```tsx
import { Hono } from 'hono'
import type { FC } from 'hono/jsx'

const app = new Hono()

const Layout: FC = (props) => (
  <html>
    <body>{props.children}</body>
  </html>
)

const Top: FC<{ messages: string[] }> = (props) => (
  <Layout>
    <h1>Hello Hono!</h1>
    <ul>
      {props.messages.map((message) => <li>{message}</li>)}
    </ul>
  </Layout>
)

app.get('/', (c) => {
  const messages = ['Good Morning', 'Good Evening', 'Good Night']
  return c.html(<Top messages={messages} />)
})
```

## Features

### Fragments

```tsx
import { Fragment } from 'hono/jsx'

const List = () => (
  <>
    <p>first child</p>
    <p>second child</p>
  </>
)
```

### PropsWithChildren

```tsx
import { PropsWithChildren } from 'hono/jsx'

function Component({ title, children }: PropsWithChildren<{ title: string }>) {
  return <div><h1>{title}</h1>{children}</div>
}
```

### Raw HTML

```tsx
const inner = { __html: 'JSX &middot; SSR' }
return c.html(<div dangerouslySetInnerHTML={inner} />)
```

### Memoization

```tsx
import { memo } from 'hono/jsx'

const Header = memo(() => <header>Welcome to Hono</header>)
```

### Context API

```tsx
import { createContext, useContext } from 'hono/jsx'

const ThemeContext = createContext(themes.light)

const Button: FC = () => {
  const theme = useContext(ThemeContext)
  return <button style={theme}>Push!</button>
}
```

### Async Components

```tsx
const AsyncComponent = async () => {
  await someAsyncWork()
  return <div>Done!</div>
}
```

### Streaming with Suspense (Experimental)

```tsx
import { renderToReadableStream, Suspense } from 'hono/jsx/streaming'

app.get('/', (c) => {
  const stream = renderToReadableStream(
    <html>
      <body>
        <Suspense fallback={<div>loading...</div>}>
          <AsyncComponent />
        </Suspense>
      </body>
    </html>
  )
  return c.body(stream, {
    headers: {
      'Content-Type': 'text/html; charset=UTF-8',
      'Transfer-Encoding': 'chunked',
    },
  })
})
```

### Metadata Hoisting

`<title>`, `<meta>`, and `<link>` tags are automatically hoisted to `<head>` when using `c.render()`.

```tsx
app.get('/about', (c) => {
  return c.render(
    <>
      <title>About Page</title>
      <meta name='description' content='This is the about page.' />
      <p>content here</p>
    </>
  )
})
```

### Custom Elements

```ts
declare module 'hono/jsx' {
  namespace JSX {
    interface IntrinsicElements {
      'my-custom-element': HTMLAttributes & {
        'x-event'?: 'click' | 'scroll'
      }
    }
  }
}
```

## Notes

- URL attributes: attribute values are escaped, but URLs are not validated; a value like `javascript:alert(1)` in `href`, `src`, `action`, or `formAction` is rendered as is. If a URL comes from user input, check its scheme before you pass it to an attribute.
- v5: attributes of intrinsic elements accept a signal of `hono/jsx/signal`, so an attribute type in `JSX.IntrinsicElements` is `T | SignalLike<T>`; narrow it before reading it from props (e.g. `typeof props.href === 'string'`). See guides/migrating-to-v5.md and [jsx-signal.md](./jsx-signal.md).
- Use `.tsx` file extension (not `.ts`) or JSX will fail at runtime.
- `Suspense` and `ErrorBoundary` are experimental features.
- For CSP nonce support with streaming, use `StreamingContext` from `hono/jsx/streaming`.
- Source: https://hono.dev/docs/guides/jsx (honojs/website@b82c004, retrieved 2026-12-10)
- Since v5.0.5 `Suspense` and `ErrorBoundary` escape `scriptNonce` in the scripts they write. Source: https://github.com/honojs/hono/releases/tag/v5.0.5

## Related

- [jsx-dom.md](./jsx-dom.md)
- [jsx-signal.md](./jsx-signal.md)
