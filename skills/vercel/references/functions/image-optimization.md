# Image Optimization

Dynamically transforms and caches images on the Vercel CDN to reduce file size while maintaining quality. Works with Next.js `Image` component, Nuxt, Astro, and other frameworks.

## Image Transformation URL Format

```
# Next.js
/_next/image?url={source-url}&w=3840&q=75

# Nuxt, Astro, etc.
/_vercel/image?url={source-url}&w=3840&q=75
```

### Query Parameters

| Parameter | Description |
|-----------|-------------|
| `url` | Source image URL (relative for local, absolute for remote) |
| `w` | Width in pixels; aspect ratio preserved |
| `q` | Quality 1–100 (lowest–highest) |

## Configuration (Next.js)

### Local Patterns

```ts
// next.config.ts
const nextConfig = {
  images: {
    localPatterns: [
      { pathname: '/assets/images/**', search: '' },
    ],
  },
};
```

### Remote Patterns

```ts
// next.config.ts
const nextConfig = {
  images: {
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
};
```

## Cache Behavior

| Status | Behavior | Billing |
|--------|----------|---------|
| HIT | Served from CDN cache (regional or global) | Image cache read (global hit only; regional hits incur no read) |
| MISS | Fetched, transformed, cached, served | Image transformation + cache write |
| STALE | Served from cache while revalidating in background | Image transformation + cache write |

### Local Image Cache

| Property | Value |
|----------|-------|
| Cache key | Project ID + query params (`q`, `w`, content hash) + normalized `Accept` header |
| Cache expiration | Up to 31 days on Vercel CDN |
| Cache invalidation | Replace image content and redeploy; or manually/programmatically purge |

### Remote Image Cache

| Property | Value |
|----------|-------|
| Cache key | Project ID + query params (`q`, `w`, absolute URL) + normalized `Accept` header |
| Cache expiration | Longer of upstream `Cache-Control: max-age` or the configured minimum cache lifetime (Next.js 16 `images.minimumCacheTTL` default: 14,400s) |
| Cache invalidation | Manual/programmatic purge; or wait for TTL expiry |

## When to Use

**Ideal for:**
- Responsive layouts (different device sizes)
- Large, high-quality images (product photos, hero images)
- User-uploaded images

**Not recommended for:**
- Small icons/thumbnails under 10 KB
- Animated GIFs
- SVG vectors
- Frequently changing images (caching may serve outdated content)

## Modern Format Support

Vercel optimizes images to modern formats including **WebP** and **AVIF** based on browser `Accept` headers.

## Notes

- Source: https://vercel.com/docs/image-optimization (fetched 2026-12-26)
- A plain HTML `img` element bypasses optimization; a framework `Image` component (e.g. `next/image`) uses the pipeline. In Next.js, the `unoptimized` prop bypasses per image, and an optimization-disabled setting in `next.config.ts` applies to all images and overrides the prop
- Allowed `url` / `w` / `q` values are determined by the framework config (e.g. `next.config.js`); frameworks without an `Image` component can configure the API through the Build Output API `images` configuration
- Image Optimization is available on all plans
- Redeploying does **not** invalidate the image cache; replace image content or purge manually
- Each request counts towards Fast Data Transfer and CDN Request usage ("Edge Request" was renamed "CDN Request"; naming only, changelog 2026-09-30)
- Write-time optimization into Vercel Blob: `vercel blob put-image ./hero.jpg --pathname images/hero.webp --width 1200 --format webp --access public` (CLI) or `putImage()` from the `@vercel/blob` SDK. No deployed app or allowlist configuration needed; only the optimized output is stored and served like any other blob. Each write is billed as one image transformation plus a regular blob upload; serving the stored image incurs no transformation charges
- Use `unoptimized` prop on Next.js `Image` component to bypass optimization per image
- Remote image `hostname` should include account-specific path segment to prevent abuse
- Opt into transformation-based pricing: **Team Settings → Billing → Image Optimization**

## Related

- [overview.md](./overview.md)
- [regions.md](./regions.md)
