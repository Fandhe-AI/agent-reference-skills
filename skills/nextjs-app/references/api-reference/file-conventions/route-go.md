# route.go (experimental)

Defines a Go Route Handler (API endpoint) in the App Router using Go's `net/http` request and response APIs. Experimental (`experimental.goRoutes`); distinct from the JavaScript/TypeScript [route.js](./route.md).

## Signature / Usage

```go filename="app/api/hello/route.go"
package route

import (
  "encoding/json"
  "net/http"
)

func GET(w http.ResponseWriter, r *http.Request) {
  w.Header().Set("Content-Type", "application/json")
  json.NewEncoder(w).Encode(map[string]string{"message": "Hello from Go!"})
}
```

Enable the experiment:

```ts filename="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: { goRoutes: true },
}

export default nextConfig
```

Install Go 1.24 or newer on `PATH` (or set `TURBOPACK_GO` to its executable path); Go is required for `next dev` and `next build`, but `next start` runs the compiled executables without the Go compiler. To import SDK packages such as `nextjs.org/go/proxy`, the project needs a Go module (`go mod init example.com/app`, `go 1.21` or newer in `go.mod`); `next dev` and `next build` add the `nextjs.org/go` requirement and a local replacement pointing to the SDK in the installed `next` package (refreshed when the SDK moves, so commit the updated `go.mod`; this can update a committed `go.mod` during CI builds).

## Options / Props

HTTP methods: define top-level functions named `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `HEAD`, or `OPTIONS` in `route.go`. Each must accept `http.ResponseWriter` and `*http.Request`, in that order, and return no value.

| Method | Behavior |
| --- | --- |
| A method with a matching function | Invoke that function. |
| `HEAD` without a `HEAD` function | Invoke `GET` if defined, with `r.Method == "HEAD"` (body bytes are suppressed); otherwise `405`. |
| `OPTIONS` without an `OPTIONS` function | `204` with an alphabetically sorted `Allow` header (including `OPTIONS` and the `HEAD` fallback when `GET` is defined), e.g. `Allow: GET, HEAD, OPTIONS, POST`. |
| Other methods without a matching function | `405`. |

`r *http.Request`:

| API | Behavior |
| --- | --- |
| `r.Method` | Read the HTTP method. |
| `r.PathValue("id")` | Read a decoded dynamic parameter. Catch-all segments are joined with `/`. |
| `r.URL.Query()` | Read query parameters, including repeated values. |
| `r.Header`, `r.Cookie()` | Read incoming headers and cookies after Next.js proxy processing. |
| `r.Body` | Read the streamed request body. |
| `r.Context().Done()` | Observe cancellation when the client disconnects. |

`w http.ResponseWriter`: `w.Header()` sets response headers (including `Content-Type` and `Set-Cookie`); `w.WriteHeader(status)` sets the status (without it, the first body write sends `200`); `w.Write(body)` writes body bytes. Set headers before `WriteHeader` or writing the body; use `http.Flusher` for streaming.

`ParamValues(r, name)` is a helper Next.js generates in the route package. It returns a `[]string`: one value for a single dynamic segment, individual values for a catch-all segment, `nil` for an absent parameter. Use it to distinguish an encoded slash within a segment from the separator between catch-all segments.

| Route | URL | `r.PathValue("slug")` | `ParamValues(r, "slug")` |
| --- | --- | --- | --- |
| `app/items/[slug]/route.go` | `/items/a` | `"a"` | `[]string{"a"}` |
| `app/blog/[...slug]/route.go` | `/blog/a/b` | `"a/b"` | `[]string{"a", "b"}` |
| `app/blog/[...slug]/route.go` | `/blog/a%2Fb/c` | `"a/b/c"` | `[]string{"a/b", "c"}` |
| `app/blog/[[...slug]]/route.go` | `/blog` | `""` | `nil` |

Segment config: a package-level `MaxDuration` (positive integer literal in seconds, `const` or `var`, untyped or an integer type such as `int`; a `time.Duration` type is a build error) works like the `maxDuration` export of `route.ts`.

```go filename="app/api/route.go"
const MaxDuration = 30
```

## Notes

- Requires `experimental.goRoutes` and Turbopack (webpack is unsupported). Go handlers run as compiled executables; JavaScript/TypeScript handlers, React rendering, and Pages Router pages continue to use Node.js.
- Go Route Handlers always execute dynamically. JavaScript route segment config (`dynamic`, `revalidate`, `fetchCache`, `runtime`), ISR, `generateStaticParams`, Server Actions, and React execution do not apply. Only `route.go` itself is read for `MaxDuration`, statically (calls, references to other values, arithmetic, environment reads are build errors); the deprecated `preferredRegion` is not supported.
- Handler convention: each route directory is an ordinary Go package such as `package route` (never `package main`). Method functions must be declared in `route.go`; functions only in sibling `.go` files are not registered. Sibling `.go` files compile with `route.go` and must use the same package name (normal Go file selection applies: build constraints, platform suffixes, `_test.go` excluded). Do not create `zz_next_route_*.go` files (reserved for generated code). Direct `go run` / `go test` do not inject the generated wrapper or `ParamValues`; run the route through Next.js.
- `next build` compiles all route directories into one executable (every route directory must belong to the same Go module, or none may have a `go.mod`; a compile error in any Go route fails the build for all), and `next start` runs it as one process serving every Go route. Process-wide state is shared: package initialization of every route runs at process start, so registrations that must be unique per process (`http.DefaultServeMux` patterns, `flag` definitions, global metrics registries) conflict across routes; keep such state inside handlers or register once in a shared package. `next dev` compiles each route on its own.
- Go routes support `app`, `src/app`, route groups, and dynamic segments. A Go handler cannot share its URL with another Route Handler or page. In development and self-hosting, the handler selected after routing, rewrites, and `proxy.ts` sees the final destination URL (including query and `basePath`).
- Development: edits trigger recompilation; compiler failures produce errors instead of serving the previous executable. A handler panic aborts its HTTP connection; an error response can only be sent if headers have not already been sent.
- Request bodies: Go handlers read `r.Body` directly and do not use the Pages Router `bodyParser` config. Limit input with `http.MaxBytesReader`. For webhooks, read the raw body (`io.ReadAll`) before verifying a signature. For multipart forms use `r.ParseMultipartForm` (its argument limits in-memory file data; use `http.MaxBytesReader` for the total size) and `defer r.MultipartForm.RemoveAll()`; for URL-encoded forms use `r.ParseForm`.
- CORS: set headers on the response; define `OPTIONS` explicitly when a preflight response needs them (the automatic `OPTIONS` only supplies `Allow`). For multiple routes use Proxy or `next.config` `headers`.
- Cookies: read with `r.Cookie`, set with `http.SetCookie` before writing the response; delete with the same name and path and a negative `MaxAge`. Use `w.Header().Add` for multiple `Set-Cookie` headers. Redirects: `http.Redirect(w, r, "/login", http.StatusTemporaryRedirect)`.
- Deployment: self-host with Turbopack `next build` and `next start`, or `output: 'standalone'` (copies the shared Go executable into `.next/standalone`, targeting the build machine's OS and architecture; `node .next/standalone/server.js` needs no Go toolchain). Go Route Handlers cannot produce static files for `output: 'export'`. Adapter deployments need an adapter supporting `runtime: 'go'`; the platform must set `x-matched-path` and strip any client-sent value, otherwise a client could select any Go output. Work after the response completes has no completion guarantee.
- Limitations: WebSocket upgrades and HTTP trailers unsupported; runtime file reads are not traced (use `go:embed`); handlers read the process environment (`next.config` env inlining does not apply); builds target the build host OS/arch with CGO disabled; dependencies must already be in the module cache (builds do not download dependencies or modify `go.sum`); Go workspaces, versioned module replacements, directory replacements outside `turbopack.root`, vendoring, source symlinks, and cross-compilation are unsupported. Go Pages API routes, `page.go`, and `layout.go` are unsupported. The same experiment enables [proxy.go](./proxy-go.md).
- Distinct from [route.js](./route.md): Go handlers use `net/http` (`w, r`), not Web `Request`/`Response`/`NextRequest`.
- Source: https://nextjs.org/docs/app/api-reference/file-conventions/route-go (v16.5.1)

### Streaming

Write and flush each chunk with `http.Flusher`; observe the request context to stop work when the client disconnects. Platforms may apply their own buffering and timeout limits.

```go filename="app/api/stream/route.go"
package route

import (
  "fmt"
  "net/http"
  "time"
)

func GET(w http.ResponseWriter, r *http.Request) {
  flusher, ok := w.(http.Flusher)
  if !ok {
    http.Error(w, "Streaming unavailable", http.StatusInternalServerError)
    return
  }

  w.Header().Set("Content-Type", "text/plain; charset=utf-8")
  ticker := time.NewTicker(200 * time.Millisecond)
  defer ticker.Stop()

  for i := 0; i < 3; i++ {
    select {
    case <-r.Context().Done():
      return
    case <-ticker.C:
      if _, err := fmt.Fprintf(w, "Chunk %d\n", i+1); err != nil {
        return
      }
      flusher.Flush()
    }
  }
}
```

### Request body

```go filename="app/items/route.go"
package route

import (
  "encoding/json"
  "net/http"
)

func POST(w http.ResponseWriter, r *http.Request) {
  var item struct {
    Name string `json:"name"`
  }
  r.Body = http.MaxBytesReader(w, r.Body, 1<<20)
  if err := json.NewDecoder(r.Body).Decode(&item); err != nil {
    http.Error(w, "Invalid request body", http.StatusBadRequest)
    return
  }
  w.Header().Set("Content-Type", "application/json")
  json.NewEncoder(w).Encode(item)
}
```

## Related

- [proxy.go (experimental)](./proxy-go.md)
- [route.js](./route.md)
- [route-segment-config](./route-segment-config.md)
- [Dynamic Segments](./dynamic-routes.md)
