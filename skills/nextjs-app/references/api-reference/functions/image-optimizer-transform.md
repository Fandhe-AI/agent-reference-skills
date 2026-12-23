# next/experimental/image-optimizer-transform

`next/experimental/image-optimizer-transform` exposes the transformation step of Next.js Image Optimization (sharp-based resizing and format conversion) as a standalone Node.js module with a small dependency graph, so it can run outside the main server process.

## Signature / Usage

```ts
import { imageOptimizerTransform } from 'next/experimental/image-optimizer-transform'

const result = await imageOptimizerTransform(
  {
    buffer: upstreamBuffer, // Buffer of the source image
    contentType: null,
    cacheControl: 'public, max-age=120',
    etag: 'source-etag',
  },
  { href: '/me.png', width: 64, quality: 75, mimeType: 'image/webp' },
  { minimumCacheTTL: 60 }
)
// result.contentType === 'image/webp'
```

```ts
async function imageOptimizerTransform(
  imageUpstream: ImageUpstream,
  paramsResult: ImageOptimizerTransformParams,
  opts?: ImageOptimizerTransformOptions
): Promise<ImageOptimizerResult>
```

Other exports: `getMaxAge(cacheControl: string | null | undefined): number` (returns `s-maxage`, else `max-age`, else `0`), `getSharp(concurrency, operationCache)` (loads and memoizes `sharp`), and `class ImageError extends Error { statusCode: number }`.

## Options / Props

### `imageUpstream`

| Field | Type | Description |
| --- | --- | --- |
| `buffer` | `Buffer` | The source image bytes. |
| `contentType` | `string \| null \| undefined` | Content type reported upstream. Not trusted; the type is detected from the buffer. |
| `cacheControl` | `string \| null \| undefined` | Upstream `Cache-Control` header. Used to compute `maxAge`. |
| `etag` | `string` | Upstream ETag. Returned as `upstreamEtag`, and as `etag` when optimization is skipped. |

### `paramsResult`

| Field | Type | Description |
| --- | --- | --- |
| `href` | `string` | Source URL of the image. Used in log and error messages. |
| `width` | `number` | Target width in pixels. |
| `quality` | `number` | Target quality, an integer between 1 and 100. |
| `mimeType` | `string` | Requested output MIME type. An empty string means no preference. |

### `opts` (all optional)

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `dangerouslyAllowSVG` | `boolean` | `false` | Allows SVG sources. When `false`, an SVG source throws an `ImageError`. |
| `minimumCacheTTL` | `number` | `0` | Minimum `maxAge` of the result, in seconds. |
| `concurrency` | `number \| null` | `undefined` | With sharp, libvips threads per image. With `safeImageOptimization`, max images optimized in parallel. Default derived from CPU cores. |
| `operationCache` | `boolean \| null` | `undefined` | Enables or disables the libvips operation cache (sharp only). |
| `maxInputPixels` | `number` | `undefined` | Max pixels in a source image. When omitted, sharp's default of `268402689` is used. |
| `sequentialRead` | `boolean \| null` | `undefined` | Passed to sharp as `sequentialRead` (sharp only). |
| `timeoutInSeconds` | `number` | `7` | Per-image processing timeout. |
| `mozjpeg` | `boolean` | `true` | Encodes JPEG output with mozjpeg (slower, smaller files). |
| `safeImageOptimization` | `boolean` | `false` | Optimizes with `@next/safe-image-optimization` instead of sharp. |
| `logger` | `object` | `undefined` | Logger with `error(...args)` and `warnOnce(message)`. When omitted, no logging occurs. |

### Returns: `ImageOptimizerResult`

| Field | Type | Description |
| --- | --- | --- |
| `buffer` | `Buffer` | The optimized image, or the upstream image when optimization is skipped or failed. |
| `contentType` | `string` | MIME type of `buffer`. |
| `maxAge` | `number` | Cache lifetime in seconds. |
| `etag` | `string` | ETag for the returned buffer. |
| `upstreamEtag` | `string` | ETag of the upstream image. |
| `optimized` | `boolean` | `true` when `buffer` was transformed, `false` when the upstream image was returned. |
| `error` | `unknown` | Present only when optimization failed and the upstream image was returned instead. |

## Notes

- Source: https://nextjs.org/docs/app/api-reference/functions/image-optimizer-transform (v16.5.3)
- Experimental. The module's file location and exports are described as a stable public contract; it intentionally imports very little so it loads quickly in a separate process (worker or child process).
- Steps: `maxAge` is the greater of `minimumCacheTTL` and the upstream `s-maxage`/`max-age`; the content type is detected from magic bytes; throws `ImageError` with `statusCode` 400 for an unrecognized image, or SVG when `dangerouslyAllowSVG` is `false`; animated WebP/PNG/GIF are returned unoptimized (and `logger.warnOnce` is called); SVG, ICO, ICNS, BMP, JXL, HEIC, and TIFF are returned unmodified; output type is `mimeType` when non-empty, `image/jpeg` for WebP/AVIF sources with no requested type, otherwise the detected source type; output is auto-rotated per EXIF orientation.
- Optimization failures do not throw: the upstream buffer and content type are returned with `maxAge` set to `minimumCacheTTL` and the caught value on `result.error`.
- `sharp` is required and loaded lazily on first use; it is not used when `safeImageOptimization` is enabled. `getSharp` restricts libvips loaders to HEIF (AVIF), JPEG, GIF, PNG, SVG, and WebP, and throws a message suggesting `npm install --cpu=wasm32 sharp` if `sharp` is missing. Default `getSharp` concurrency is the current concurrency divided by 4 in development or 2 in production, minimum 1.
- With `safeImageOptimization: true`, only WebP, PNG, JPEG, and GIF output are supported (another type returns the upstream image with `error` set); `operationCache` and `sequentialRead` are ignored.
- Options correspond to the `images` and `experimental.imgOpt*` options in `next.config.js` but defaults differ (e.g. `images.minimumCacheTTL` defaults to `14400`); `safeImageOptimization` corresponds to `experimental.imgOptSafeMode.nextImage`.
- `ImageError.statusCode` is preserved when 400 or greater; lower values become 500.
- The signatures above match the `next@16.5.1` type definitions (`dist/server/image-optimizer/transform.d.ts`).
- TIFF handling changed in 16.5.2, a security fix (GHSA-8887-pcm3-cj28: a crafted TIFF could kill a self-hosted server).

## Related

- [Image Component](../components/image.md)
