---
source: https://developers.cloudflare.com/pages/how-to/use-worker-for-ab-testing-in-pages/
---

# Use Pages Functions for A/B testing

Split traffic between `/` and `/test` with a Pages Functions middleware and a sticky cookie.

## Signature / Usage

Create `functions/_middleware.js` (runs for all routes). It exports `onRequest` as an array of handlers.

Adapted (not in the official docs): this version parses the Cookie header and compares the cookie name and value exactly instead of the official `cookie.includes(...)` substring matching. See Notes.

```js
const cookieName = "ab-test-cookie";
const newHomepagePathName = "/test";

const getCookie = (header, name) => {
	for (const part of header.split(";")) {
		const trimmed = part.trim();
		const eq = trimmed.indexOf("=");
		if (eq === -1) continue;
		if (trimmed.slice(0, eq) === name) return trimmed.slice(eq + 1);
	}
	return null;
};

const abTest = async (context) => {
	const url = new URL(context.request.url);
	// if homepage
	if (url.pathname === "/") {
		// if cookie ab-test-cookie=new, serve /test
		// if cookie ab-test-cookie=current, serve the default homepage
		// if no cookie is set, split 50% of traffic and set a cookie value to "current" or "new"

		const group = getCookie(context.request.headers.get("cookie") ?? "", cookieName);
		if (group === "new") {
			// pass the request to /test
			url.pathname = newHomepagePathName;
			return context.env.ASSETS.fetch(url);
		}
		if (group === "current") {
			// keep returning visitors in the control group
			return context.next();
		}

		const percentage = Math.floor(Math.random() * 100);
		let version = "current"; // default version
		// change pathname and version name for 50% of traffic
		if (percentage < 50) {
			url.pathname = newHomepagePathName;
			version = "new";
		}
		// get the static file from ASSETS, and attach a cookie
		const asset = await context.env.ASSETS.fetch(url);
		const response = new Response(asset.body, asset);
		response.headers.append("Set-Cookie", `${cookieName}=${version}; path=/`);
		return response;
	}
	return context.next();
};

export const onRequest = [abTest];
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `cookieName` | string | `"ab-test-cookie"` | Cookie that stores the group. |
| `newHomepagePathName` | string | `"/test"` | Path served to the `new` group. |
| `context.env.ASSETS` | binding | — | Default Functions binding to the Pages asset-serving resource; `fetch()` returns the asset. |
| `context.next()` | function | — | Passes the request on to Pages. |

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- The official final example now handles `ab-test-cookie=current` by calling `context.next()` (the earlier version re-randomized those visitors; the local `Corrected` note about that is no longer needed). The middleware handler is documented as `onRequest` receiving the request `context` (`request`, `env`, `next`).
- Adapted from the official docs: the source detects the group with `cookie.includes(...)` on the whole Cookie header, which also matches `other-ab-test-cookie=new` or `ab-test-cookie=newer`. This page splits the header on `;`, splits each pair at the first `=`, and compares the name and value exactly.
- The cookie is set without `Secure` or `SameSite` attributes in the source; add them if appropriate for your site.
- `env.ASSETS.fetch(url)` serves the modified path. In Workers static assets the equivalent binding must be configured explicitly (`assets.binding`, see the cloudflare-workers skill).
- Review deployed functions at **Settings** > **Functions**.
- Source: https://developers.cloudflare.com/pages/how-to/use-worker-for-ab-testing-in-pages/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [Middleware](../functions/middleware.md)
- [Functions bindings](../functions/bindings.md)
