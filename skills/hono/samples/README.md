# samples

| Name | Description | Path |
|------|-------------|------|
| Basic App | Minimal Hono application with text, JSON, and path parameter routes. | [basic-app.md](./basic-app.md) |
| CORS and JWT Authentication | Applying CORS and JWT middleware to protect API routes. | [cors-jwt-auth.md](./cors-jwt-auth.md) |
| JSX Server-Side Rendering | Rendering HTML responses with server-side JSX components using `hono/jsx`. | [jsx-ssr.md](./jsx-ssr.md) |
| Custom Middleware | Creating reusable middleware with typed context variables using `createMiddleware` (deprecated in v5 in favour of `defineMiddleware`). | [middleware-custom.md](./middleware-custom.md) |
| Routing | Path parameters, optional segments, wildcards, chained routes, and modular route grouping. | [routing.md](./routing.md) |
| RPC | Type-safe client-server communication by sharing API types via `hono/client`. | [rpc.md](./rpc.md) |
| Streaming and Server-Sent Events | Streaming text responses and Server-Sent Events (SSE) using `hono/streaming`. | [streaming-sse.md](./streaming-sse.md) |
| Testing | Testing Hono routes with `app.request()` — no HTTP server required. | [testing.md](./testing.md) |
| Validation with Zod | Request body and query validation using `@hono/zod-validator`. | [validation-zod.md](./validation-zod.md) |
| WebSocket | Upgrading HTTP connections to WebSocket with a unified event-handler API. | [websocket.md](./websocket.md) |
