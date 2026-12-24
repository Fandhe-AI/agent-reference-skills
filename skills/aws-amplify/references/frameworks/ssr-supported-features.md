---
source: https://docs.aws.amazon.com/amplify/latest/userguide/ssr-supported-features.html
---

# SSR supported features

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

With AWS Amplify, you can deploy server-side rendered (SSR) Next.js, Nuxt, Astro, and SvelteKit apps without managing servers. A framework adapter converts your app’s build output into a deployment. Amplify serves static files and prerendered pages from the edge, and runs server-rendered routes in a compute function. Before you deploy, use this page to check that the framework features your app uses work on Amplify.

To set up the adapter for your framework, see [Frameworks](https://docs.aws.amazon.com/amplify/latest/userguide/frameworks.html). For compute limits such as memory, timeout, and package size, see [Quotas](https://docs.aws.amazon.com/amplify/latest/userguide/quotas-chapter.html).

### Supported framework versions

The following table lists the framework versions that each adapter supports.

| Framework | Supported versions | Notes | 
| --- | --- | --- | 
| Next.js | 15.5.15 and later | Next.js 16.2 and later is the recommended version. Next.js 16.0 and 16.1 build with a warning, and on these versions middleware must use the edge runtime (see [Middleware](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-supported-features.html#ssr-supported-features-middleware)). The adapter fails the build on versions earlier than 15.5.15. | 
| Nuxt | Nuxt 4 | The adapter is a Nitro preset. | 
| Astro | 5.0 and later | ISR and on-demand revalidation require Astro 7 or later. | 
| SvelteKit | 2 and 3 | None | 

### Feature support by framework

The following table shows which features Amplify supports for each framework. **Yes** means the feature works on Amplify. **No** means the feature isn’t supported. **Not applicable** means the framework doesn’t provide the feature. For more information about a feature, see the notes after the table.

| Feature | Next.js | Nuxt | Astro | SvelteKit | 
| --- | --- | --- | --- | --- | 
| Server-side rendering (SSR) | Yes | Yes | Yes | Yes | 
| Response streaming | Yes | Yes | Yes | Yes | 
| Prerendering and static site generation (SSG) | Yes | Yes | Yes | Yes | 
| Static assets cached at the edge | Yes | Yes | Yes | Yes | 
| Incremental static regeneration (ISR) | Yes | Yes | Yes, Astro 7 and later | No | 
| On-demand revalidation | Yes | Not applicable | Yes, Astro 7 and later | No | 
| Middleware | Yes | Yes, in the app server | Yes | Not applicable | 
| Image optimization | Yes | Yes | Yes | No | 
| Redirects from framework configuration | Yes | Yes | Yes | No | 
| Rewrites from framework configuration | Yes | Yes, in the app server | Yes | No | 
| Custom response headers from framework configuration | Yes | Yes | No | No | 
| Internationalization (i18n) and locale routing | Yes | Yes | Yes | No | 
| Trailing slash handling | Yes | Yes, in the app server | Yes | No | 
| Base path | Yes | Yes | Yes | No | 
| Edge runtime for routes | No | No | No | No | 

### Feature notes

The following sections describe how each feature in the table works for each framework.

#### ISR and on-demand revalidation

 **Next.js**   
- Amplify supports time-based revalidation (`revalidate`) and on-demand revalidation by tag and by path (`revalidateTag` and `revalidatePath`).
- On Next.js 16.2 and later, you can revalidate in the background, serving the cached page while it regenerates, or expire the cached page immediately. On earlier versions, on-demand revalidation expires the cached page immediately.

 **Nuxt**   
Amplify supports time-based ISR through the `isr` and `swr` route rules in `nuxt.config`. The adapter converts `swr` rules to ISR. Nuxt and Nitro don’t provide a cache-tag invalidation API, so on-demand revalidation isn’t available for Nuxt apps.

 **Astro**   
ISR and on-demand revalidation use the Astro cache provider API, which requires Astro 7 or later. On Astro 5 and 6, your app deploys and server-renders normally, but Amplify doesn’t cache pages with ISR and you can’t revalidate them on demand. If you configure your own cache provider, Amplify uses yours instead.

 **SvelteKit**   
ISR and on-demand revalidation aren’t supported. Server-rendered routes run on every request. To cache a response, set a `Cache-Control` header in your route.

For more information about caching, see [Caching](https://docs.aws.amazon.com/amplify/latest/userguide/caching.html).

#### Middleware

Before you write middleware, check where it runs for your framework. Where it runs determines which requests it can act on. Middleware in a separate compute function runs before the cache serves a response, so it can act on prerendered pages and static files. Middleware that runs inside your app’s server runs only on requests that reach the server.

The following table summarizes where middleware runs for each framework.

| Framework | Where middleware runs | How you configure it | 
| --- | --- | --- | 
| Next.js | Separate compute function | The `matcher` setting in your middleware’s `config` export | 
| Astro | Your app’s server (default), or a separate compute function | The `middlewareMode` and `middlewareMatch` adapter options | 
| Nuxt | Your app’s server | Not configurable | 
| SvelteKit | Not applicable | Not applicable | 

 **Next.js**   
Your middleware always runs in a separate compute function. `proxy.ts` needs Next.js 16.2 or later. On an earlier version, Node.js-runtime middleware fails the build, so use a `middleware.ts` file that runs on the edge runtime. Use the `matcher` configuration to choose which requests it runs for. These can include requests for prerendered pages and static files.

 **Astro**   
Use the `middlewareMode` option of the adapter in `astro.config` to control where your middleware runs. Choose one of the following values:  
- `classic` (default) – Your middleware runs inside your app’s server, for server-rendered routes only. For prerendered pages, it runs once at build time instead of on each request.
- `edge` – Your middleware runs in a separate compute function before every request, including requests for prerendered pages.
With `edge`, use the `middlewareMatch` option to control which requests reach your middleware. Choose one of the following values:  
- `all` (default) – All requests reach your middleware, including requests for static files and optimized images. Use `all` when your middleware should run for every request.
- `routes` – Only requests for your app’s routes and for paths that don’t match a file reach your middleware. Requests for build assets, such as files in `/_astro/`, skip your middleware.
The following example sets both options in `astro.config.mjs`:  

```js
import { defineConfig } from "astro/config"
import amplify from "@aws-amplifygen3/adapter-astro"

export default defineConfig({
  output: "server",
  adapter: amplify({
    middlewareMode: "edge",
    middlewareMatch: "all",
  }),
})
```
The example uses the following settings:  
- `middlewareMode: "edge"` runs your middleware in a separate compute function.
- `middlewareMatch: "all"` sends every request to your middleware, including requests for static files and optimized images.

 **Nuxt**   
Route middleware and Nitro server middleware run inside your app’s server, on requests that reach the server. They don’t run for prerendered pages or static files, which the edge serves directly.

 **SvelteKit**   
SvelteKit has no middleware. Use the `handle` hook in `src/hooks.server.js`, which runs inside your app’s server for server-rendered routes.

Middleware that runs in a separate compute function has a shorter timeout than server-rendered routes. For the limit, see [Quotas](https://docs.aws.amazon.com/amplify/latest/userguide/quotas-chapter.html).

##### Keep authorization out of middleware

Don’t use middleware as your only check for who can see your app or its data. Middleware only sees the requests that reach it, so it doesn’t run for any route that your matcher misses.

Check the user in the server code that touches the data, such as route handlers, server actions, and server components. For how to read the user there, see [Server-side rendering](https://docs.aws.amazon.com/amplify/latest/userguide/backend-auth-server-side.html).

#### Redirects, rewrites, and headers

Amplify reads the redirects, rewrites, and headers that you define in your framework’s configuration file and applies them at the edge, before the request reaches your app.

 **Next.js**   
Amplify reads `redirects()`, `rewrites()`, and `headers()` in `next.config`. Header rules apply to static files and prerendered pages as well as server-rendered responses. If a `headers()` rule uses an invalid header name or a `has` or `missing` condition that Amplify can’t apply, the build fails.

 **Nuxt**   
Amplify applies `redirect` and `headers` route rules in `nuxt.config` at the edge. `proxy` route rules run inside your app’s server instead of at the edge, and the build prints a warning for each one.

 **Astro**   
Amplify reads `redirects` and rewrites in `astro.config`. To set custom response headers, set them in middleware or in your page’s response.

 **SvelteKit**   
Amplify doesn’t read redirects or headers from SvelteKit configuration. Set them in a `handle` hook or in your route. These apply to server-rendered responses only.

You can also define redirects in `amplify.jsonc`. For more information, see [Redirects and rewrites](https://docs.aws.amazon.com/amplify/latest/userguide/redirects.html) and [Response headers](https://docs.aws.amazon.com/amplify/latest/userguide/custom-headers.html).

#### Image optimization

 **Next.js**   
Amplify optimizes images from the `next/image` component.

 **Nuxt**   
Amplify optimizes images from `@nuxt/image` when you add the adapter’s module to `nuxt.config`: `modules: ['@aws-amplifygen3/adapter-nuxt/module']`. The Nitro preset alone doesn’t set it up.

 **Astro**   
Amplify optimizes images from `astro:assets`.

 **SvelteKit**   
Amplify doesn’t optimize images for SvelteKit apps. Serve images that are already optimized, or optimize them at build time.

#### Internationalization

 **Next.js**   
Next.js handles locale detection and locale redirects. Prerendered locale pages, such as `/en`, take priority over dynamic locale routes, such as `/[locale]`.

 **Nuxt**   
Your app’s server serves the locale routes that `@nuxtjs/i18n` generates, and Amplify serves prerendered locale pages from the edge.

 **Astro**   
Amplify supports `i18n` routing in `astro.config`, including `fallback` locales. You can use `Astro.currentLocale` and `Astro.preferredLocale` in middleware.

 **SvelteKit**   
Amplify doesn’t provide locale routing for SvelteKit. Implement locale handling in your app.

### Runtime and compute

All server-side code runs on Node.js 24, in the same AWS Region where you deploy your app. The following apply to every framework:
- Your app’s server-rendered pages, API routes, and server actions run in one compute function. Amplify doesn’t split routes across multiple functions.
- You can’t select a runtime for each route. The edge runtime isn’t supported for routes. For Next.js, middleware runs separately from your app’s server. For Astro, middleware runs separately only when `middlewareMode` is `edge`. For Nuxt, middleware runs inside your app’s server.
- To prevent a deployment that can’t run, Amplify checks the size of your compute bundle and static files during the build. If a bundle or file is larger than the limit, the build fails. For the limits, see [Quotas](https://docs.aws.amazon.com/amplify/latest/userguide/quotas-chapter.html).

To diagnose a failed build, see [View your build logs](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-your-app-build-logs.html).

### Supported Regions

Server-side rendering is available in the following AWS Regions:
- US East (N. Virginia)
- US East (Ohio)
- US West (Oregon)
- Asia Pacific (Mumbai)
- Asia Pacific (Sydney)
- Asia Pacific (Tokyo)
- Europe (Ireland)
- Europe (London)
- Europe (Stockholm)

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/ssr-supported-features.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/ssr-supported-features.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.
- Source inconsistency: this page says that the build fails on a `headers()` rule with a `has` or `missing` condition that Amplify can’t apply; https://docs.aws.amazon.com/amplify/latest/userguide/custom-headers.html (retrieved 2026-12-24) says "If a `headers()` rule includes a `has` or `missing` condition, Amplify skips it, and the build prints a warning that names the rule."

## Related

- [README](./README.md)
- [Frameworks](./frameworks.md)
- [Redirects and rewrites](../customize-your-app/redirects.md)
- [Set response headers](../customize-your-app/custom-headers.md)
- [View your build logs](../create-and-deploy-an-app/deploy-your-app-build-logs.md)
