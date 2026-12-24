---
source: https://developers.cloudflare.com/pages/functions/api-reference/
---

# API reference: onRequest handlers and env.ASSETS.fetch()

The exported handler functions that configure a Pages Function, plus the `env.ASSETS.fetch()` method for static assets.

## Signature / Usage

```js
export function onRequest(context) {
	return new Response("Hello, world!");
}
```

## Options / Props

### Handler exports

All handlers have the signature `(context: EventContext) => Response | Promise<Response>`.

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `onRequest` | function | — | Invoked on all requests regardless of method, as long as no specific verb handler is exported. |
| `onRequestGet` | function | — | Invoked on all `GET` requests. |
| `onRequestPost` | function | — | Invoked on all `POST` requests. |
| `onRequestPatch` | function | — | Invoked on all `PATCH` requests. |
| `onRequestPut` | function | — | Invoked on all `PUT` requests. |
| `onRequestDelete` | function | — | Invoked on all `DELETE` requests. |
| `onRequestHead` | function | — | Invoked on all `HEAD` requests. |
| `onRequestOptions` | function | — | Invoked on all `OPTIONS` requests. |

### env.ASSETS.fetch()

| Name | Type | Default | Description |
|------|------|---------|-------------|
| input | Request \| string \| URL | — | Request, URL string or URL object. Must be the pretty path (`/users/`), not the asset file (`/users/index.html`). Runs header and redirect rules and modifies the returned response. |

## Notes

- Cloudflare recommends Workers (with static assets) for new projects — see the cloudflare-workers skill (static-assets, including migrate-from-pages).
- If both `onRequest` and `onRequestGet` are exported, only `onRequestGet` is called for `GET` requests.
- A method-specific handler runs only for its own method, so a `HEAD` request does not invoke `onRequestGet`. If you export neither `onRequestHead` nor `onRequest`, the request falls back to [static assets](../configuration/serving-pages.md): Pages returns the asset at that path if one exists; otherwise it returns your `404.html` with a `404` status, or your root `index.html` if the project has no top-level `404.html`.
- To answer `HEAD` requests, export `onRequestHead` or `onRequest` (`onRequest` is invoked for every method that has no method-specific handler).
- Source: https://developers.cloudflare.com/pages/functions/api-reference/ (fetched 2026-12-23, cloudflare-docs 41582ade5)
- `env.ASSETS` is the binding to the asset-serving behavior; it is present on `EnvWithFetch`.

## Related

- [event-context.md](./event-context.md)
- [middleware.md](./middleware.md)
- [advanced-mode.md](./advanced-mode.md)
