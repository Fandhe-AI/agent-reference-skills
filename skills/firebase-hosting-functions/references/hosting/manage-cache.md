---
source: https://firebase.google.com/docs/hosting/manage-cache
---

# Manage cache behavior

Static content is cached on the CDN automatically; responses from Cloud Functions and Cloud Run are not cached by default and are controlled with `Cache-Control`.

## Signature / Usage

Any requested ***static content* is automatically cached on the CDN** . If you
redeploy your site's content, Firebase Hosting automatically clears all your
cached content across the CDN until the next request.

However, because Cloud Functions and Cloud Run services generate
content dynamically, the content for a given URL can vary based on such things
as user input or the user's identity. To account for this, requests that are
handled by backend code do *not* cache on the CDN by default.

The exception is requests that return 404 errors. The CDN caches your service's 404 response to a nonexistent URL for 10 minutes. If a 404 response already contains caching headers, they override the default and fully determine the CDN behavior.

### Set Cache-Control

In your function:

```
res.set('Cache-Control', 'public, max-age=300, s-maxage=600');
```

> [!NOTE]
> **Note:** By default, Firebase Hosting sets `Cache-Control` to `private` for dynamic content. Without an explicit `public`, only the browser of the requesting user may cache it.

For `max-age` and `s-maxage`, use the longest time that you're comfortable with users receiving stale content. To prevent caching entirely, use the `headers` setting in `firebase.json`:

```
"hosting": {
  // ...

  // Disables caching for the /posts route
  "headers": [ {
    // Change source to match your dynamically-rendered routes
    "source": "/posts/**",
    "headers": [ {
      "key": "Cache-Control",
      "value": "no-cache, no-store"
    } ]
  } ]
}
```

### When is cached content served?

The browser and the CDN cache content based on the hostname, path, query string, and the request headers named in the `Vary` header.

### Vary headers

Firebase Hosting sets an appropriate `Vary` header for common situations. To let other request headers affect the cache:

```
res.set('Vary', 'Accept-Encoding, X-My-Custom-Header');
```

The resulting header is:

```
vary: X-My-Custom-Header, x-fh-requested-host, accept-encoding, cookie, authorization
```

Hosting adds `Cookie` and `Authorization` to `Vary` for dynamic content, which prevents accidental leaks of content. Only `GET` and `HEAD` requests can be cached. `Vary` is based on **request** headers, and each added value reduces cache hits.

### Using cookies

With Cloud Functions or Cloud Run, cookies are generally stripped from incoming requests to allow efficient CDN caching. Only the specially named `__session` cookie is passed to your app, and it is automatically part of the cache key, so users with different cookies cannot receive each other's cached responses. Use it only if your app serves different content depending on user authorization.

## Options / Props

| Directive | Effect |
|---|---|
| `public` | Browsers and intermediate caches (including the CDN) may cache the response. |
| `max-age` | Seconds before revalidation; applies to browsers, and to shared caches without `s-maxage`. |
| `s-maxage` | Overrides `max-age` for shared caches such as the CDN. |
| `no-cache, no-store` | Disables caching. |

## Notes

- Never set `public` or `s-maxage` on a personalized or authenticated response: the cache key does not include arbitrary ways of identifying a user, such as a custom header or client IP, and the response could be served to another user. Use `private` or `no-store`.
- In the official example, `public, max-age=300, s-maxage=600` lets browsers cache for 5 minutes and the CDN for 10 minutes.
- Source: https://firebase.google.com/docs/hosting/manage-cache (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure hosting behavior](./full-config.md)
- [Serve dynamic content with Cloud Functions](./functions.md)
- [Serve dynamic content with Cloud Run](./cloud-run.md)
