# opengraph-image and twitter-image

Sets Open Graph and Twitter share images for a route segment via static image files or code-generated images.

## Signature / Usage

```tsx filename="app/about/opengraph-image.tsx"
import { ImageResponse } from 'next/og'

export const alt = 'About Acme'
export const size = { width: 1200, height: 630 }
export const contentType = 'image/png'

export default async function Image() {
  return new ImageResponse(
    (
      <div
        style={{
          fontSize: 128,
          background: 'white',
          width: '100%',
          height: '100%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        About Acme
      </div>
    ),
    { ...size }
  )
}
```

## Options / Props

| Convention | Supported file types |
|------|------|
| `opengraph-image` | `.jpg`, `.jpeg`, `.png`, `.gif` (static, max 8MB) or `.js`, `.ts`, `.tsx` (dynamic) |
| `twitter-image` | `.jpg`, `.jpeg`, `.png`, `.gif` (static, max 5MB) or `.js`, `.ts`, `.tsx` (dynamic) |
| `opengraph-image.alt.txt` / `twitter-image.alt.txt` | `.txt` — alt text accompanying the static image |

Dynamic config exports:

| Name | Type | Description |
|------|------|-------------|
| `alt` | `string` | Image alt text. |
| `size` | `{ width: number; height: number }` | Image dimensions. |
| `contentType` | `string` | Image MIME type. |
| `params` (function arg, optional) | `Promise<object>` | Dynamic route params for the segment the image is colocated in. |

## Notes

- If the static image file exceeds the size limit (8MB for `opengraph-image`, 5MB for `twitter-image`), the build fails.
- Default export must return `Blob | ArrayBuffer | TypedArray | DataView | ReadableStream | Response` (`ImageResponse` satisfies this).
- Dynamic images are specialized cached Route Handlers, statically optimized by default unless using Request-time APIs or uncached data; use `generateImageMetadata` to emit multiple images per file.
- Uses the same [Route Segment Config](../route-segment-config.md) options as pages/layouts.
- Passing a raw `ArrayBuffer` to `<img src>` in `next/og` JSX works at runtime (via Satori) but is outside the HTML spec — requires a `@ts-expect-error` in TypeScript.
- `v16.0.0`: `params` became a promise. Introduced in `v13.3.0`.
- Source: https://nextjs.org/docs/app/api-reference/file-conventions/metadata/opengraph-image (v16.5.1)

### Precedence with metadata exports

These rules apply to both static image files and generated images, following `generateMetadata` ordering.

- Page metadata: a page's explicit `openGraph.images` or `twitter.images` (from its `metadata` object or `generateMetadata`) overrides the corresponding `opengraph-image` / `twitter-image` file, including files in the same segment and images inherited from parent segments.
- Layout metadata: a page's colocated image file can replace images configured by a layout in the same or a parent segment, when the page omits the corresponding `images` property.

For example, if `app/blog/page.tsx` sets `openGraph.images` to `['/custom-og.png']`, the page uses `/custom-og.png` even when `app/blog/opengraph-image.png` exists.

### Troubleshooting

- A file-based image isn't used: inspect the page's rendered `og:image` / `twitter:image` meta tag to find the selected image URL (a file-based image route can still serve an image even when the page's metadata points elsewhere); check for `openGraph.images` / `twitter.images` in the page's metadata export, including properties copied from shared objects; omit the corresponding `images` property entirely to use the colocated file. Setting `images` to `[]`, `null`, or `undefined` still overrides the file-based image; for Twitter, only `[]` also suppresses fallback to resolved Open Graph images.
- An inherited image disappears: when a child route defines `openGraph` or `twitter` without `images` and has no colocated image file, it can lose inherited images. See `generateMetadata` merging to retain inherited fields.
- Catch-all segments: `opengraph-image` and `twitter-image` files can't be placed inside a catch-all (`[...slug]`) or optional catch-all (`[[...slug]]`) segment (a catch-all must be the last segment, so `/blog/[...slug]/opengraph-image` can never be matched; Next.js reports an error). Serve the image from a Route Handler outside the catch-all segment and reference it from `generateMetadata`:

```tsx filename="app/og/[...slug]/route.tsx"
import { ImageResponse } from 'next/og'

export async function GET(
  request: Request,
  { params }: { params: Promise<{ slug: string[] }> }
) {
  const { slug } = await params

  return new ImageResponse(
    <div style={{ fontSize: 64, display: 'flex' }}>{slug.join(' / ')}</div>,
    { width: 1200, height: 630 }
  )
}
```

```tsx filename="app/blog/[...slug]/page.tsx"
import type { Metadata } from 'next'

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string[] }>
}): Promise<Metadata> {
  const { slug } = await params
  const image = `/og/${slug.map(encodeURIComponent).join('/')}`

  return {
    openGraph: { images: [image] },
    twitter: { images: [image] },
  }
}
```

## Related

- [favicon, icon, and apple-icon](./app-icons.md)
- [ImageResponse](../../functions/ImageResponse.md)
- [generateImageMetadata](../../functions/generateImageMetadata.md)
