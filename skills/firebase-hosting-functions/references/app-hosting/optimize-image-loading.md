---
source: https://firebase.google.com/docs/app-hosting/optimize-image-loading
---

# Optimize image loading on Next.js

Built-in Next.js image optimization is disabled on App Hosting unless you explicitly set `images.unoptimized` to `false` or use a custom image loader.

## Signature / Usage

Turn on the built-in optimization in `next.config.js`, and allow only the image sources that you use. Replace `example.com` and `/account123/**` with your own host and path.

Adapted (not in the official docs): `unoptimized: false`, which the App Hosting page names, is added to the `remotePatterns` example.

Snippet taken from https://nextjs.org/docs/app/api-reference/components/image

```javascript
module.exports = {
  images: {
    unoptimized: false,
    remotePatterns: [
      {
        protocol: 'https',
        hostname: 'example.com',
        port: '',
        pathname: '/account123/**',
        search: '',
      },
    ],
  },
}
```

Commit and push to the live branch, then wait for the rollout.

## Options / Props

| `images` option | Description |
| --- | --- |
| `unoptimized` | `false` optimizes the source image; `true` serves it as is |
| `remotePatterns` | Allowed external sources. Any other protocol, hostname, port, or path gets `400` Bad Request |
| `localPatterns` | Allowed local paths; all others are blocked |

## Notes

- Set `protocol`, `port`, `pathname`, and `search` in each pattern. An omitted one implies the wildcard `**`, which the Next.js documentation does not recommend because it may let malicious actors optimize URLs you did not intend.
- With `isrFlushToDisk: false` in Next.js 15.3 and later, images not served from the CDN are optimized again; see [Configure server caching on Next.js](./configure-server-caching.md).
- Omitted: the official steps that install the [Image Processing Extension](https://extensions.dev/extensions/invertase/image-processing-api) and call it from a custom image loader. The function is also reachable directly, and the loader sends each `src` as a `url` input. In the 0.2.1 source linked from the Extensions Hub, no parameter limits which full URLs that input fetches: `CLOUD_STORAGE_BUCKET` is checked only for the `gcs` input type, `HOSTNAME` is only prepended to `src` values that start with `/`, and `CORS_ORIGIN_ALLOW_LIST` does not stop non-browser requests. Anyone who finds the URL could therefore make your project fetch and process images at your cost.
- Extension parameters and source: https://github.com/invertase/firebase-extensions/tree/26f6ebcd0cc6c6888c371dc5f87c7dab20504c87/extensions/image-processing-api (retrieved 2026-12-23).
- Source: https://firebase.google.com/docs/app-hosting/optimize-image-loading (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://nextjs.org/docs/app/api-reference/components/image (retrieved 2026-12-23; Next.js is MIT licensed)

## Related

- [Configure server caching on Next.js](./configure-server-caching.md)
- [Cache app content](./optimize-cache.md)
