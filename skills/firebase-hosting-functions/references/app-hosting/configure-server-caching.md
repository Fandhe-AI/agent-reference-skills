---
source: https://firebase.google.com/docs/app-hosting/configure-server-caching
---

# Configure server caching on Next.js

Next.js keeps ISR pages, route handler responses, and fetch results in memory and also writes them to `.next`, without removing the files. On Cloud Run the file system is in memory, so these files count toward `memoryMiB` and can make instances exceed their limit and restart (`Memory limit of 512 MiB exceeded with 515 MiB used`).

## Signature / Usage

Most apps can keep the defaults. If instances report `Memory limit exceeded`, keep the cache in memory:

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

Commit and push to the live branch, then wait for the rollout.

## Notes

- With `isrFlushToDisk: false`, the cache is limited by `cacheMaxMemorySize` (default 50 MB), evicts the least recently used entries, is per instance, and is lost on restart. Do not also set `cacheMaxMemorySize: 0`, or nothing is cached.
- `isrFlushToDisk` is experimental, is not in the Next.js documentation, and may change.
- In Next.js 15.3 and later it also turns off the disk cache of built-in image optimization; with `images.unoptimized: false`, every image not served from the CDN is optimized again. The official page recommends the Image Processing Extension instead; see [Optimize image loading](./optimize-image-loading.md) for why its setup is omitted here.
- Source: https://firebase.google.com/docs/app-hosting/configure-server-caching (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Cache app content](./optimize-cache.md)
- [Configure a backend](./configure.md)
