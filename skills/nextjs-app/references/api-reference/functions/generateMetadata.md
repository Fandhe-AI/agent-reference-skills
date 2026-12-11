# generateMetadata

Defines page/layout `<head>` metadata for SEO and shareability, either via a static `metadata` object export or a dynamic `generateMetadata` function export.

## Signature / Usage

```tsx
import type { Metadata, ResolvingMetadata } from 'next'

type Props = {
  params: Promise<{ id: string }>
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}

export async function generateMetadata(
  { params, searchParams }: Props,
  parent: ResolvingMetadata
): Promise<Metadata> {
  const { id } = await params
  const product = await fetch(`https://.../${id}`).then((res) => res.json())
  const previousImages = (await parent).openGraph?.images || []

  return {
    title: product.title,
    openGraph: { images: ['/some-specific-page-image.jpg', ...previousImages] },
  }
}
```

## Options / Props

### Parameters

| Name | Type | Description |
| --- | --- | --- |
| `params` | object | Dynamic route parameters from root segment down to this segment. |
| `searchParams` | object | Current URL's search params (only in `page.js` segments). |
| `parent` | `Promise<Metadata>` | Resolved metadata from parent route segments. |

### Common Metadata fields

The same fields are available to the static `metadata` object and the object returned by `generateMetadata`. All are optional.

| Field | Description |
| --- | --- |
| `title` | String, or `{ default, template, absolute }` object for child-segment title composition. |
| `description` | Meta description. |
| `applicationName`, `generator`, `creator`, `publisher` | `string`. |
| `authors` | `{ name?: string, url?: string \| URL }` or an array of these objects. |
| `keywords` | `string` or `string[]`; arrays are joined with commas. |
| `referrer` | `'no-referrer'`, `'origin'`, `'no-referrer-when-downgrade'`, `'origin-when-cross-origin'`, `'same-origin'`, `'strict-origin'`, or `'strict-origin-when-cross-origin'`. |
| `metadataBase` | Absolute URL string or `URL` instance used as the base prefix for URL-based fields. |
| `formatDetection` | Boolean `telephone`, `date`, `address`, `email`, `url`; `false` adds the `key=no` directive, `true`/omitted adds none. |
| `openGraph` | Open Graph metadata; `type` adds type-specific fields (see Notes). |
| `robots` | `index`/`follow` and other crawler directives (booleans, `unavailable_after`, `'max-video-preview'`, `'max-image-preview'`, `'max-snippet'`); `googleBot` takes a string or directive object. |
| `icons` | `icon`/`shortcut`/`apple`/`other` icon links; descriptors take `url` (required), `type`, `sizes`, `color`, `rel`, `media`, `fetchPriority`. |
| `manifest` | Web app manifest URL (string or `URL`). |
| `twitter` | Twitter Card metadata (`card`: `'summary'`, `'summary_large_image'`, `'player'`, `'app'`). |
| `alternates` | `canonical` (string, `URL`, or `{ url, title? }`), `languages` (including `'x-default'`), `media`, `types`; map values are a URL or descriptor array `{ url, title? }`. |
| `verification` | `google`, `yahoo`, `yandex`, `me` (string, number, or array); `other` maps additional meta names. |
| `pagination` | `{ previous?, next? }` (string or `URL`); renders `<link rel="prev">` / `<link rel="next">`. |
| `appleWebApp` | `true`, `false`, or `{ capable, title, startupImage, statusBarStyle }`. |
| `itunes` | `{ appId, appArgument? }`; renders `apple-itunes-app` (Smart App Banner). |
| `appLinks` | Native app destinations per platform (`ios`, `iphone`, `ipad`, `android`, `windows_phone`, `windows`, `windows_universal`, `web`); emits `al:<platform>:<field>`. |
| `archives`, `assets`, `bookmarks` | `string` or `string[]`. |
| `abstract`, `classification`, `category` | `string`; `abstract` is superseded by `description`. |
| `facebook` | `appId` (string) or `admins` (string or string array). |
| `pinterest` | `richPin` (boolean or string); renders `<meta property="pinterest-rich-pin">`. |
| `other` | Custom named meta tags; values are strings, numbers, or arrays of either (arrays emit multiple tags with the same name). |

`themeColor`, `colorScheme`, and viewport settings are configured through `viewport` / `generateViewport`; the corresponding `metadata` fields are deprecated.

## Notes

- Only supported in Server Components; cannot export both `metadata` and `generateMetadata` from the same segment.
- `fetch` calls inside `generateMetadata` are memoized across `generateMetadata`, `generateStaticParams`, layouts, pages, and Server Components; use React `cache()` when `fetch` isn't available.
- File-based metadata (icons, OG images, etc.) overrides the `metadata` object / `generateMetadata` function, except that a page's explicit `openGraph.images` or `twitter.images` from `metadata` / `generateMetadata` overrides the corresponding file-based images in the same segment or inherited from parent segments.
- `redirect()` and `notFound()` can be called inside `generateMetadata`.
- Metadata from multiple segments is shallowly merged (root to leaf); duplicate keys are replaced, nested objects like `openGraph` are overwritten wholesale by the last segment defining them. The `other` field is an exception: its custom tag names are merged across segments, and when two segments provide the same custom tag name the later value replaces the earlier one.
- Since `v15.2.0`, unresolved metadata streams after initial HTML for JS-executing bots; for HTML-limited bots (configurable via `htmlLimitedBots`) Next.js waits for `generateMetadata` before starting the response, so metadata is in `<head>`; after it resolves the remaining page content can stream.
- With Cache Components enabled, metadata using runtime data (`cookies()`, `headers()`, `params`, `searchParams`) or uncached fetches defers to request time; wrap in `use cache` if the data isn't request-specific, or add a dynamic marker component if it genuinely needs runtime data (the official example wraps the marker in `<Suspense fallback={null}>`; the empty fallback lets static content prerender without adding loading UI for the marker).
- When `generateMetadata` uses `'use cache'`, its return value must be serializable: `URL` instances are not supported by Cache Functions, so return values such as `metadataBase` as strings (for example `url.toString()`).
- `metadataBase`: set it explicitly when using relative URLs. Without it, social images use a fallback origin and can produce a warning; other URL fields can remain relative. Relative `openGraph` / `twitter` image URLs resolve against it; use absolute URLs for Open Graph audio and video.
- `openGraph` types: all types accept the common fields (`title`, `description`, `siteName`, `locale`, `countryName`, `url`, `alternateLocale`, `emails`, `phoneNumbers`, `faxNumbers`, `determiner`, `ttl`, `images`, `audio`, `videos`). Media descriptors take required `url` and optional `secureUrl`, `type`, `width`, `height` (images/video), `alt` (images). Type-specific fields: `'article'` = `publishedTime`, `modifiedTime`, `expirationTime`, `authors`, `section`, `tags`; `'book'` = `isbn`, `releaseDate`, `authors`, `tags`; `'profile'` = `firstName`, `lastName`, `username`, `gender`; `'music.song'` = `duration`, `albums`, `musicians`; `'music.album'` = `songs`, `musicians`, `releaseDate`; `'music.playlist'` = `songs`, `creators`; `'music.radio_station'` = `creators`; `'video.movie'` = `actors`, `directors`, `writers`, `duration`, `releaseDate`, `tags`; `'video.episode'` = the movie fields plus `series`; `'website'`, `'video.tv_show'`, `'video.other'` add none.
- `twitter`: if `card` is omitted, `'summary_large_image'` is used when the supplied `images` resolve to a non-empty list, otherwise `'summary'`. `card: 'player'` requires `players` (`playerUrl`, `streamUrl`, `width`, `height`; all four required); `card: 'app'` takes an `app` object (`id` map required with `iphone`/`ipad`/`googleplay` keys, optional `url` map, optional `name`). When `openGraph` is configured, its title, description, and images can populate missing Twitter fields; missing social titles and descriptions can also inherit the document's `title` and `description`.
- `robots`: for `index` and `follow`, `false` emits `noindex` / `nofollow`; other boolean fields emit their directive only when `true`. The deprecated object keys `noindex` / `nofollow` are not accepted. Only the `robots` object accepts `googleBot`.
- `icons`: default `rel` per category is `icon` = `icon`, `shortcut` = `shortcut icon`, `apple` = `apple-touch-icon`, `other` = `icon`; an explicit `rel` overrides it; `other` accepts descriptors only. Prefer file-based icons where possible.
- The legacy top-level keys `apple-touch-fullscreen` and `apple-touch-icon-precomposed` are deprecated and do not accept values; use `appleWebApp` and `icons.apple` respectively.
- `facebook`: Source inconsistency: the official page says to supply both `appId` and an array of `admins` to emit both sets of tags, but the `next@16.5.1` type definitions (`dist/lib/metadata/types/extra-types.d.ts`) declare `Facebook` as `FacebookAppId` (`appId: string`, `admins?: never`) or `FacebookAdmins` (`admins: string | string[]`, `appId?: never`), so TypeScript accepts only one of the two. The table above follows the type definitions.
- Version history: `v14.0.0` deprecated the `viewport`, `themeColor`, and `colorScheme` fields in `metadata` in favor of `generateViewport`; `v13.2.0` introduced `metadata` and `generateMetadata`.

## Related

- [generateViewport](./generateViewport.md)
- [Metadata Files](https://nextjs.org/docs/app/api-reference/file-conventions/metadata)
- [generateImageMetadata](./generateImageMetadata.md)
