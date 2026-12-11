# Image Component (`next/image`)

The Next.js `<Image>` component extends the HTML `<img>` element for automatic image optimization (resizing, format conversion, lazy loading, layout-shift prevention).

## Signature / Usage

```jsx
import Image from 'next/image'

export default function Page() {
  return (
    <Image
      src="/profile.png"
      width={500}
      height={500}
      alt="Picture of the author"
    />
  )
}
```

## Options / Props

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `src` | String (path, absolute URL, or static import) | Yes | Image source. External URLs must be allowed via `remotePatterns` |
| `alt` | String | Yes | Accessible description; empty string `""` for purely decorative images |
| `width` / `height` | Integer (px) | Yes unless `fill` or static import | Intrinsic size used to infer aspect ratio; does not control rendered size (use CSS) |
| `fill` | Boolean | - | Expands image to fill the parent (which must be `position: relative/fixed/absolute`) |
| `loader` | Function | - | Custom function `({src, width, quality}) => url` to generate the image URL. Most `images` options in `next.config.js` (including `remotePatterns`, `localPatterns`, `dangerouslyAllowLocalIP`, `dangerouslyAllowSVG`, `contentDispositionType`, `contentSecurityPolicy`) configure the built-in Image Optimization API and do not apply to images served by a custom loader; the loader must implement similar protections |
| `sizes` | String | - | Breakpoint sizes used to pick the best `srcset` entry; recommended when using `fill` or responsive CSS. A `fill` image without `sizes` gets a `srcset` built from `deviceSizes` only, as if it spans the full viewport |
| `quality` | Integer (1-100) | - | Optimized image quality. Default `75`. If `qualities` is configured, a value outside the list is not rejected: it is coerced to the closest allowed entry (e.g. with `[50, 75, 100]`, `80` is served as `75`) and dev logs a warning |
| `preload` | Boolean | - | Preloads the image via `<link>` in `<head>`. Default `false`. Use it for a known LCP image (e.g. a hero image) to start loading before the `<img>` is discovered in the `<body>`. Does not set a fetch priority; if `fetchPriority` is also set, it is forwarded to both the `<img>` and the preload hint. Not for multiple LCP candidates depending on viewport, or with `loading`. Replaces deprecated `priority` (since v16) |
| `placeholder` | String | - | `'empty'` (default), `'blur'` (needs `blurDataURL`), or a `data:image/...` URL |
| `style` | Object | - | Inline CSS styles for the underlying image element |
| `onLoad` | Function | - | Callback invoked once the image finishes loading (Client Component required) |
| `onError` | Function | - | Callback invoked if the image fails to load (Client Component required) |
| `loading` | String | - | `'lazy'` (default) or `'eager'` |
| `blurDataURL` | String | - | Data URL used as blur placeholder; auto-set for static imports of jpg/png/webp/avif |
| `unoptimized` | Boolean | - | Skips the Image Optimization API and serves the source as-is. Default `false`. `images` options such as `contentDispositionType` and `contentSecurityPolicy` do not apply to unoptimized images |
| `overrideSrc` | String | - | Overrides the generated `src` attribute while keeping the generated `srcset` |
| `decoding` | String | - | `'async'` (default), `'sync'`, or `'auto'` |
| `onLoadingComplete` | Function | Deprecated (use `onLoad`) | Callback with a reference to the `<img>` element |

Other props are passed through to the underlying `<img>` element except `srcSet` (use `deviceSizes` config instead).

## `next.config.js` image options

| Name | Description |
|------|-------------|
| `localPatterns` | Allowlist of local `pathname`/`search` patterns permitted for optimization |
| `remotePatterns` | Allowlist of `protocol`/`hostname`/`port`/`pathname`/`search` for external images (supports `*`/`**` wildcards); recommended over `domains` |
| `loaderFile` | Path to a custom loader module exporting a default `({src,width,quality}) => url` function |
| `path` | URL that `next/image` uses for optimized images (renders e.g. `/my-prefix/_next/image?url=...&w=...&q=...`). Default `/_next/image`. Does not change where Next.js serves the API (always `/_next/image`, prefixed with `basePath` if set; `basePath` is not added to a custom `path`), so a reverse proxy or CDN must route the custom path to `/_next/image` with the same query string, otherwise requests return `404` |
| `deviceSizes` | Device width breakpoints used with `sizes`. Default `[640,750,828,1080,1200,1920,2048,3840]` |
| `imageSizes` | Additional image widths for `srcset` generation. Default `[32,48,64,96,128,256,384]` |
| `qualities` | Allowlist of quality values. Default `[75]`; required explicitly since v16. A `quality` prop outside the list is coerced to the closest allowed value; a direct `/_next/image` request with a non-matching quality returns 400 |
| `formats` | Output formats in priority order, e.g. `['image/avif','image/webp']`. Default `['image/webp']` |
| `minimumCacheTTL` | Cache TTL (seconds) for optimized images. Default `14400` (4 hours) |
| `disableStaticImages` | Disables static image imports (`import img from './x.png'`) |
| `maximumRedirects` | Max HTTP redirects followed when fetching local or remote images. Default `3`; `0` disables following redirects |
| `maximumDiskCacheSize` | Max bytes for the on-disk optimized-image cache; `0` disables disk caching |
| `maximumResponseBody` | Max source image size fetched (bytes). Default `50_000_000` |
| `dangerouslyAllowLocalIP` | Allow optimizing images from local network IPs. Default `false` |
| `dangerouslyAllowSVG` | Enable SVG pass-through in the Image Optimization API (SVGs are proxied through your domain without alteration). Default `false`. Keep the default `contentDispositionType` and `contentSecurityPolicy` when enabling |
| `contentDispositionType` | `Content-Disposition` header value, `'attachment'` (default, forces download when visiting directly) or `'inline'`. Applies only to the Image Optimization API, not to `unoptimized` images or a custom `loader` |
| `contentSecurityPolicy` | CSP header value applied to optimized images. Default `"script-src 'none'; frame-src 'none'; sandbox;"` (prevents SVGs served with `dangerouslyAllowSVG` from running scripts or iframes). Applies only to the Image Optimization API, not to `unoptimized` images or a custom `loader` |
| `domains` | Deprecated in favor of `remotePatterns` |

## Notes

- Must set both `width` and `height` unless the image is statically imported or uses `fill`.
- `getImageProps()` (stable since v14.1.0) returns the props that would go on `<img>`, useful for `<picture>`/art-direction or CSS `image-set()` backgrounds; incompatible with `placeholder`.
- Next.js never resizes or compresses SVG images (a vector format needs no server-side rasterization). SVG can contain inline `<script>`, and the default loader serves images from your application's origin, so an untrusted SVG can introduce vulnerabilities without proper `contentDispositionType` and CSP headers. Instead of `dangerouslyAllowSVG`, use `unoptimized` (automatic when `src` ends in `.svg`), which serves the SVG directly from the source and does not proxy remote untrusted images through your domain; do not serve untrusted SVGs from your own domain. Only if `unoptimized` is not possible and you accept the risks, enable `dangerouslyAllowSVG: true` (default `false`) and keep the default `contentDispositionType: 'attachment'` and `contentSecurityPolicy`.
- Above-the-fold images: in most cases use `loading="eager"` to disable lazy loading, and add `fetchPriority="high"` to ask the browser to prioritize the request (`fetchPriority` alone does not disable lazy loading). React may also automatically preload eagerly loaded images during server rendering.
- Known browser quirks: Safari 15–16.3 shows a gray border while lazy-loading; Firefox 67+ shows a white background while loading (mitigate with `placeholder` or AVIF `formats`).
- `priority` prop is deprecated since v16: use `preload` to preserve the same preloading behavior, or `loading="eager"` if you only need to disable lazy loading.
- Source: https://nextjs.org/docs/app/api-reference/components/image (v16.5.1)

## Related

- [Font Module](./font.md)
