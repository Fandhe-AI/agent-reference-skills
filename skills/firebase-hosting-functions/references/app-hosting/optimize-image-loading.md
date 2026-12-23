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

- The loader passes any `src` to an image-processing endpoint that is also reachable directly. Restrict the accepted source hosts in the extension configuration, so that the endpoint cannot be used to fetch arbitrary URLs.
- Extensions are a beta feature.
- Source: https://firebase.google.com/docs/app-hosting/optimize-image-loading (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure server caching on Next.js](./configure-server-caching.md)
- [Cache app content](./optimize-cache.md)
