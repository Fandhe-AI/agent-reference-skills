---
source: https://developers.cloudflare.com/workers/runtime-apis/fetch/
---

# Fetch

The Fetch API provides an interface for asynchronously fetching resources via HTTP requests inside of a Worker.

## Signature / Usage

Adapted (not in the official docs): `return` dropped because a `scheduled()` handler does not return a Response; see Notes.

```js
export default {
	async scheduled(controller, env, ctx) {
		const response = await fetch("https://example.com", {
			headers: {
				"X-Source": "Cloudflare-Workers",
			},
		});
		console.log(response.status);
	},
};
```

- `fetch(resource, options optional)` : Promise `<Response>`
- Fetch returns a promise to a Response.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `resource` | Request \| string \| URL | The resource to fetch. |
| `options` | options | An object that defines the content and behavior of the request. See `Request` options in request.md for all supported properties. |
| `options.redirect` | `'follow' \| 'manual' \| 'error'` (optional) | Controls how `fetch()` handles redirect responses (`301`, `302`, `303`, `307`, `308`). With `follow`, `fetch()` attempts to follow `Location` if the header is present and returns the redirect response otherwise. With `manual`, it returns the redirect response without following it. With `error`, it rejects with a `TypeError` without contacting the redirect destination, even if the response has no `Location` header. If you pass a URL, the default is `follow`; if you pass an existing `Request`, `fetch()` uses its redirect mode unless you override it. Workers enables `error` by default for compatibility dates on or after `2026-12-22`; to use it on earlier dates, add the `fetch_redirect_error` compatibility flag. |
| `options.cache` | `undefined \| 'no-store' \| 'no-cache'` (optional) | Standard HTTP `cache` header. Only `cache: 'no-store'` and `cache: 'no-cache'` are supported. Any other `cache` header will result in a `TypeError` with the message `Unsupported cache mode: <attempted-cache-mode>`. For all requests this forwards the `Pragma: no-cache` and `Cache-Control: no-cache` headers to the origin. For `no-store`, requests to origins not hosted by Cloudflare bypass the use of Cloudflare's caches. For `no-cache`, requests to origins not hosted by Cloudflare are forced to revalidate with the origin before responding. |

### Outbound `fetch()` IP protections

When a deployed Worker calls global `fetch()`, Cloudflare always protects against requests to non-public or internal IP targets, whether or not `global_fetch_strictly_public` is on:

| Target | Result |
| --- | --- |
| Direct IPv4 / IPv6 literal (private or public, except Cloudflare's `1.1.1.1` resolver endpoints) | HTTP `403` (error `1003`); use a hostname |
| Hostname resolving to `0.0.0.0/8`, `10.0.0.0/8`, `127.0.0.0/8`, `169.254.0.0/16`, `172.16.0.0/12`, `192.168.0.0/16`, `255.255.255.255/32`, `::1/128`, `fc00::/7`, or `fe80::/10` | HTTP `530` (error `1016`) |
| Hostname resolving to internal Cloudflare infrastructure IP ranges | HTTP `409` (error `1024` or `1001`) |

`global_fetch_strictly_public` controls same-zone routing, not IP blocking: it sends same-zone global `fetch()` calls through Cloudflare's front door so WAF, Access, and Worker routes apply instead of going straight to the origin. It has no effect on bindings or local `workerd`.

When fetching untrusted URLs, set `redirect: "error"` to reject redirects, or `redirect: "manual"` to inspect the target before following it. For compatibility dates before `2026-12-22`, `redirect: "error"` requires the `fetch_redirect_error` flag.

## Notes

- Adapted from the official docs: the official `scheduled()` example returns the `fetch()` result, but `scheduled()` handlers return nothing useful (a `Response` is ignored); the example logs the status instead.
- Asynchronous tasks such as `fetch` must be executed within a handler. If you try to call `fetch()` within global scope, your Worker will throw an error.
- Cache Rules can also affect `fetch()` requests to external APIs; see "Workers and Cache Rules" (https://developers.cloudflare.com/cache/interaction-cloudflare-products/workers-cache-rules/) for precedence and compatibility requirements.
- Worker-to-Worker `fetch` requests are possible with Service bindings or by enabling the `global_fetch_strictly_public` compatibility flag.
- Fetch a hostname in a Partial (CNAME) zone: with default routing, a global `fetch()` to a hostname in the Worker's own Partial (CNAME) zone can return HTTP `530` with Cloudflare error `1016` when the hostname resolves publicly through your authoritative DNS provider but has no matching record in Cloudflare DNS.
  - For another Worker in the same account, use an HTTP service binding and call `env.BACKEND.fetch(request)`; the binding selects the target Worker, so no DNS record or `global_fetch_strictly_public` flag is needed.
  - To keep using global `fetch()`, add a matching DNS record in Cloudflare with proxy status **DNS only**, and leave the authoritative record unchanged (update the Cloudflare record if the authoritative target changes).
  - If you cannot add the record and the hostname resolves publicly, enable `global_fetch_strictly_public` on the Worker that makes the request (for Workers for Platforms, on the user Worker, or on the Outbound Worker if it forwards the request using its own global `fetch()`). This flag applies to all global `fetch()` calls in the Worker, not just the affected hostname, and does not change requests made through bindings; requests to proxied hostnames in the same zone can be subject to Cloudflare rules or loop back to the same Worker. Test other same-zone requests on a deployed Worker before enabling it in production. The flag has no effect in local `workerd`.
- Service Workers are deprecated, but still supported. Module Workers are recommended. New features may not be supported for Service Workers.
- Workers supports both the gzip and brotli compression algorithms. Usually it is not necessary to specify `Accept-Encoding` or `Content-Encoding` headers in production; brotli or gzip compression is automatically requested when fetching from an origin and applied to the response when returning data to the client, depending on the capabilities of the client and origin server.
- Brotli (`br`) content encoding support in `fetch()` is enabled by default for compatibility dates on or after `2024-04-29`. For earlier dates, add the `brotli_content_encoding` flag to opt in; on or after that date, add `no_brotli_content_encoding` to opt out. The flag controls only whether the runtime supports Brotli on `fetch()`; compression negotiation (`Accept-Encoding` / `Content-Encoding`) and Compression Rules are configured separately.
- Passthrough behavior: as long as you do not read the body of a compressed response prior to returning it to the client and keep the `Content-Encoding` header intact, it passes through without being decompressed and then recompressed. Recompression is still needed when the response uses an encoding not supported by the client (for example, origin returns brotli but client supports only gzip); it is applied automatically and may vary based on compression rules.

Passthrough example (from the same page):

```typescript
export default {
	async fetch(request) {
		// Accept brotli or gzip compression
		const headers = new Headers({
			"Accept-Encoding": "br, gzip",
		});
		let response = await fetch("https://developers.cloudflare.com", {
			method: "GET",
			headers,
		});

		// As long as the original response body is returned and the Content-Encoding header is
		// preserved, the same encoded data will be returned without needing to be compressed again.
		return new Response(response.body, {
			status: response.status,
			statusText: response.statusText,
			headers: response.headers,
		});
	},
};
```

- Source: https://developers.cloudflare.com/workers/runtime-apis/fetch/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [Request](./request.md)
- [Response](./response.md)
- [Headers](./headers.md)
- [Streams](./streams.md)
