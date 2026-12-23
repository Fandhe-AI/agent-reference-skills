---
source: https://firebase.google.com/docs/app-hosting/optimize-image-loading
---

# Optimize image loading on Next.js

Built-in Next.js image optimization is disabled on App Hosting unless you set `images.unoptimized` to `false` or use a custom image loader. The Image Processing Firebase Extension gives on-demand optimization. It needs an App Hosting backend, Cloud Storage, and Cloud Functions.

## Signature / Usage

Install the [Image Processing Extension](https://extensions.dev/extensions/invertase/image-processing-api). To optimize local images, set its "Hostname" parameter to the backend's default domain (ending in `.hosted.app`). Copy the trigger URL of the deployed function from the Functions dashboard, then add to `next.config.js`:

```javascript
// @ts-check

/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    loader: "custom",
    loaderFile: "./loader.js",
  },
  async rewrites() {
    return [
      {
        source: "/_fah/image/:path*",
        destination:
          "<CLOUD_FUNCTIONS_URL>/:path*",
      },
    ];
  },
}

module.exports = nextConfig;
```

Create `loader.js` in the root directory:

```javascript
"use client"

export default function myImageLoader({ src, width, quality }) {
  if (process.env.NODE_ENV === "development") {
    return src;
  }

  const operations = [
    {
      operation: "input",
      type: "url",
      url: src,
    },
    { operation: "resize", width: width },
    { operation: "output", format: "webp", quality: quality || 75 },
  ];

  const encodedOperations = encodeURIComponent(JSON.stringify(operations));

  return `/_fah/image/process?operations=${encodedOperations}`;
}
```

Commit and push to the live branch.

## Notes

- The image-processing endpoint is also reachable directly, and the loader sends each `src` as a `url` input. Do not assume that the extension parameters limit which URLs it fetches:
  - `CLOUD_STORAGE_BUCKET` (bucket for images) is described as dropping requests whose input URLs or paths are not inside the bucket. In the 0.2.1 source linked from the Extensions Hub, only the `gcs` input type checks the bucket; the `url` input type fetches the given URL without that check.
  - `HOSTNAME` is the host prepended to `src` values that start with `/`. It is not an allowlist for full URLs.
  - `CORS_ORIGIN_ALLOW_LIST` restricts browser origins only; it does not prevent non-browser requests.
- Extension parameters and source: https://github.com/invertase/firebase-extensions/tree/26f6ebcd0cc6c6888c371dc5f87c7dab20504c87/extensions/image-processing-api (retrieved 2026-12-23).
- Extensions are a beta feature.
- Source: https://firebase.google.com/docs/app-hosting/optimize-image-loading (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure server caching on Next.js](./configure-server-caching.md)
- [Cache app content](./optimize-cache.md)
