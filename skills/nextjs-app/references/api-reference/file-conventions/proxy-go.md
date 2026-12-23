# proxy.go (experimental)

Runs Go code before a request is routed, using Go's `net/http` APIs. Experimental (`experimental.goRoutes`); distinct from the JavaScript/TypeScript [proxy.js](./proxy.md).

## Signature / Usage

```go filename="proxy.go"
package proxy

import (
  "net/http"
  "nextjs.org/go/proxy"
)

func Proxy(w http.ResponseWriter, r *http.Request) {
  w.Header().Set("x-proxy", "go")
  proxy.Next(w)
}
```

Enable `experimental.goRoutes`, follow the Go setup in [route.go](./route-go.md) (Go toolchain and Go module), and create `proxy.go` next to `app` (or inside `src`). Declare the `Proxy` function with the signature above; it can call helpers in compiled sibling `.go` files. A project can have only one Proxy file, so `proxy.go` cannot be combined with `proxy.ts` or `proxy.js`.

## Options / Props

Import `nextjs.org/go/proxy` for the helpers (requires a Go module; `next dev` / `next build` add the `nextjs.org/go` requirement and a replacement pointing to the SDK in the installed `next` package).

| Helper | Behavior |
| --- | --- |
| `proxy.Next(w, options...)` | Continue routing the request. |
| `proxy.Rewrite(w, destination, options...)` | Route the request to another URL. |
| Return without calling either | Send the response written to `w` directly. |

Use standard Go APIs for everything else, such as `http.Redirect` for redirects and `http.SetCookie` for cookies. When the request continues or is rewritten, cookies set with `http.SetCookie` are available through `cookies()` in the page or route that handles it. Relative destinations passed to `http.Redirect` or `proxy.Rewrite` resolve against the incoming request URL.

`proxy.WithRequestHeaders(headers)` (option for `proxy.Next` / `proxy.Rewrite`) replaces the downstream request headers. Omit it or pass `nil` to keep them unchanged; an empty `http.Header{}` removes them all. Hop-by-hop headers (`Connection`, `Keep-Alive`, `Upgrade`, `Transfer-Encoding`, and headers named by `Connection`) are ignored. Cloning `r.Header` also forwards `X-Forwarded-Proto` downstream; delete it from the clone if the downstream request should not receive it.

`Config` (declared in `proxy.go`) chooses which requests run the proxy; without a matcher it runs on every request. Static configuration is read only from `proxy.go`; a `Config` in a sibling file is ignored.

```go
var Config = proxy.Config{
  Matcher: []proxy.Matcher{
    {Source: "/account/:path*"},
    {
      Source: "/special",
      Has: []proxy.Condition{{Type: "header", Key: "x-special"}},
    },
  },
}
```

Use `Has` or `Missing` to test headers, cookies, query parameters, or the host. Values must be literals (calls and computed values are not supported).

## Notes

- Go Proxy requires Turbopack, runs as a compiled Go executable, and is App Router only: a build fails when the project also contains Pages Router routes (pages or API routes in `pages`) or sets `i18n` (custom `_app`, `_document`, `_error` are allowed). Only one proxy file is supported; Go and JavaScript proxies cannot be combined.
- Sibling `.go` files in the same directory compile with `proxy.go` and must use the same importable package name (e.g. `package proxy`), never `package main`; Go build constraints and platform filename suffixes apply and `_test.go` is excluded. Do not create `zz_next_route_*.go` files (reserved). If the project root already contains Go code, put the proxy in `src/proxy.go` and shared code in packages it imports.
- Query conditions follow `proxy.ts` semantics (v16.5.3): with a repeated key every value is tested. A `Has` condition matches when any value matches, a `Missing` condition finds the key only when every value matches, and an empty value never matches. For `?resource=private&resource=public`, a `Has` condition with `Key: "resource", Value: "private"` runs the proxy. The header and cookie ambiguity checks do not cover query parameters. With an adapter, the platform evaluates query conditions.
- Header and cookie conditions are supported when self-hosting and with adapters. Requests whose condition headers have ambiguous values (e.g. repeated header fields that JavaScript joins but Go reads separately) receive `400`. Cookie conditions also send repeated cookie names to validation (`400`) even when the original condition would skip the proxy and the destination runs JavaScript. Repeated `Cookie` header fields are combined with `; ` before forwarding to Go (code reading `r.Header["Cookie"]` directly receives one element).
- `r.URL` matches what a JavaScript Proxy receives, except: query values ending in `.rsc` and parameters whose names start with `nxtP` / `nxtI` are kept as sent; segment prefetch requests use the URL of their page. Requests whose path still ends in `.rsc` after RSC suffix removal (including `%2Ersc`) get `404` before Go Proxy runs, as do requests with a literal `#` in the request target (`%23` is supported). A query string larger than 64 KiB or with more than 4,096 parameters (empty ones count) gets `414 URI Too Long`.
- Go Proxy supports gzip, zlib-wrapped deflate, and Brotli response compression. Self-hosting uses `next build` + `next start`, or `output: 'standalone'` with `node .next/standalone/server.js`; `output: 'export'` is unsupported; platform deployments need an adapter that supports Go middleware.
- Source: https://nextjs.org/docs/app/api-reference/file-conventions/proxy-go (v16.5.3)

### Rewriting a request

```go filename="proxy.go"
package proxy

import (
  "net/http"
  "nextjs.org/go/proxy"
)

func Proxy(w http.ResponseWriter, r *http.Request) {
  if r.URL.Path == "/old-path" {
    proxy.Rewrite(w, "/new-path")
    return
  }

  proxy.Next(w)
}
```

### Modifying request headers

Clone the incoming headers, change them, and pass them with `proxy.WithRequestHeaders`. Go keeps the host in `r.Host` instead of `r.Header`, so set it explicitly when you clone the headers.

```go filename="proxy.go"
package proxy

import (
  "net/http"
  "nextjs.org/go/proxy"
)

func Proxy(w http.ResponseWriter, r *http.Request) {
  headers := r.Header.Clone()
  headers.Set("Host", r.Host)
  headers.Set("x-proxy", "go")
  headers.Del("x-example")
  proxy.Next(w, proxy.WithRequestHeaders(headers))
}
```

## Related

- [route.go (experimental)](./route-go.md)
- [proxy.js](./proxy.md)
