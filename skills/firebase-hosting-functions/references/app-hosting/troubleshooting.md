---
source: https://firebase.google.com/docs/app-hosting/troubleshooting
---

# FAQ and troubleshooting

Frequent questions and known limitations of App Hosting.

## Signature / Usage

If instances restart with `Memory limit exceeded` on Next.js, keep the cache in memory:

Snippet taken from https://firebase.google.com/docs/app-hosting/configure-server-caching
```javascript
// @ts-check

/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    isrFlushToDisk: false,
  },
};

module.exports = nextConfig;
```

- **Frameworks**: Next.js and Angular are preconfigured; others use community adapters, and any Node.js app with build and start scripts is attempted without a guarantee.
- **Git providers**: only GitHub.
- **Repository not listed**: click **Refresh list**, or **Grant access to a new repository in GitHub**, or manage the Firebase App Hosting GitHub app under GitHub **Settings > Applications**.
- **Change the repository**: **Settings > Deployment > GitHub repository**.
- **Change the GitHub account**: in [Developer Connect](https://console.cloud.google.com/developer-connect/connections), delete `firebase-app-hosting-github-oauth` and the connections starting with `apphosting-github-conn-`, then connect again.
- **Errors in App Hosting but not Cloud Build**: they may come from Cloud Run; check the rollout status.
- **Headers**: configure them through your framework. `Set-Cookie` works.
- **Local development**: use the [emulator](./emulate.md).

## Options / Props

| Problem | Action |
| --- | --- |
| Android WebView fails on a custom domain added before Q3 2025 | Remove and re-add the domain; use the new A, TXT, and `_acme-challenge` CNAME records |
| Angular 19 to 21 returns HTTP 400 (host or proxy trust) | `npm update @angular/core @angular/ssr`, or set `trustProxyHeaders: true` after reading [trusted proxy headers](https://angular.dev/best-practices/security#configuring-trusted-proxy-headers) |
| Angular 22 may return 400 on the first build of a new backend | Run a second build |
| Slow deployments in some regions such as `us-central1` | [Known Cloud Run issue](https://docs.cloud.google.com/run/docs/known-issues#deployment-latency); try another region |
| Next.js images not optimized | See [image loading](./optimize-image-loading.md) |

## Notes

- Setting `trustProxyHeaders` changes which forwarded headers are trusted; follow the Angular security guidance.
- The CDN cache key includes only a fixed set of headers; a response with another `Vary` value is not cached ([cache](./optimize-cache.md)). Uncached static files are served from Cloud Run.
- Next.js with middleware has limited caching. Cloud Run decodes percent-encoded URL paths, which can affect features such as parallel routing.
- Angular limits: direct navigation to SSR pages with I18n can fail, per-locale builds are unsupported, only the Application builder works, and projects with more than one application target fail (use Nx).
- All backends in a project share one GitHub account or organization; use separate projects for different accounts.
- The console may intermittently report "build was not found and is invalid" during backend creation.
- Source: https://firebase.google.com/docs/app-hosting/troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure server caching on Next.js](./configure-server-caching.md)
- [Connect a custom domain](./custom-domain.md)
- [Frameworks and tooling](./frameworks-tooling.md)
