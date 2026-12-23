---
source: https://docs.aws.amazon.com/amplify/latest/userguide/custom-headers.html
---

# Set response headers

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

With response headers, you can protect your app from common web attacks and let browsers on other sites call your app. To add response headers, such as security headers or Cross-Origin Resource Sharing (CORS) headers, set them in your framework. AWS Amplify reads the header rules that Next.js and Nuxt define in their configuration. It applies them at edge locations close to your users. For Astro and SvelteKit, you set headers in your app’s code.

You can’t set custom response headers through a separate Amplify setting. You can’t set them with the `routes` field in `amplify.jsonc` either.

### Next.js

Define `headers()` in `next.config.js`. For more information about the `headers()` syntax, see [headers](https://nextjs.org/docs/app/api-reference/config/next-config-js/headers) on the Next.js website. With Amplify, each rule is applied at the edge, before the request reaches your app. As a result, a rule also reaches static files, prerendered pages, and optimized images.

The following Next.js configuration code example sets security headers for all routes. Replace the `key` and `value` fields with the headers that your app requires:

```javascript
// next.config.js
module.exports = {
  async headers() {
    return [
      {
        source: "/(.*)",
        headers: [
          { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains" },
          { key: "X-Content-Type-Options", value: "nosniff" },
        ],
      },
    ]
  },
}
```

If a `headers()` rule includes a `has` or `missing` condition, Amplify skips it, and the build prints a warning that names the rule. To set a header conditionally, set it in middleware instead.

### Nuxt

Set `headers` in a route rule in `nuxt.config`. For more information about route rule options, see [Rendering modes](https://nuxt.com/docs/4.x/guide/concepts/rendering) on the Nuxt website. Amplify applies the headers at the edge. `cors: true` in a route rule adds CORS headers that allow all origins.

The following Nuxt configuration code example shows a route rule that sets a header for all routes and turns on CORS for API routes:

```javascript
// nuxt.config.ts
export default defineNuxtConfig({
  routeRules: {
    "/**": { headers: { "X-Content-Type-Options": "nosniff" } },
    "/api/**": { cors: true },
  },
})
```

### Astro

Set headers in your middleware or on the response that your page or endpoint returns. For more information about middleware, see [Middleware](https://docs.astro.build/en/guides/middleware/) on the Astro website.

By default, Astro middleware runs only for server-rendered requests, so headers that it sets don’t reach prerendered pages or static files. To set headers on every response, set `middlewareMode` to `edge` in the adapter options. For details, see [Configuring where middleware runs](https://docs.aws.amazon.com/amplify/latest/userguide/astro-support.html#astro-support-middleware).

The following Astro middleware code example sets a header on each response that the middleware handles:

```javascript
// src/middleware.js
export function onRequest(context, next) {
  return next().then((response) => {
    response.headers.set("X-Content-Type-Options", "nosniff")
    return response
  })
}
```

### SvelteKit

Set headers in the `handle` hook in `src/hooks.server.js` or in your route. These headers apply only to server-rendered responses. For more information about the `handle` hook, see [Hooks](https://svelte.dev/docs/kit/hooks) on the SvelteKit website.

The following SvelteKit `handle` hook code example shows how to set a header on server-rendered responses:

```javascript
// src/hooks.server.js
export async function handle({ event, resolve }) {
  const response = await resolve(event)
  response.headers.set("X-Content-Type-Options", "nosniff")
  return response
}
```

### Static sites

If your static site doesn’t use one of these frameworks, you can’t set custom response headers.

For the headers that control caching, see [Caching](https://docs.aws.amazon.com/amplify/latest/userguide/caching.html). For framework support in detail, see [SSR supported features](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-supported-features.html).

### Coming from Amplify Hosting

With Amplify, you can’t use `customHttp.yml` or headers set in the Amplify Hosting console. Move each header rule to your framework, as shown on this page.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/custom-headers.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/custom-headers.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.
- Source inconsistency: this page says that Amplify skips a `headers()` rule with a `has` or `missing` condition and the build prints a warning; https://docs.aws.amazon.com/amplify/latest/userguide/ssr-supported-features.html (retrieved 2026-12-24) says "If a `headers()` rule uses an invalid header name or a `has` or `missing` condition that Amplify can’t apply, the build fails."

## Related

- [README](./README.md)
- [Astro](../frameworks/astro-support.md)
- [SSR supported features](../frameworks/ssr-supported-features.md)
