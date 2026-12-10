# sitemap.xml

`sitemap.(xml|js|ts)` is a special file matching the Sitemaps XML format to help crawlers index a site more efficiently.

## Signature / Usage

```ts filename="app/sitemap.ts"
import type { MetadataRoute } from 'next'

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    { url: 'https://acme.com', lastModified: new Date(), changeFrequency: 'yearly', priority: 1 },
    { url: 'https://acme.com/about', lastModified: new Date(), changeFrequency: 'monthly', priority: 0.8 },
  ]
}
```

## Options / Props

Return type (`MetadataRoute.Sitemap`) — array of:

| Field | Type | Description |
|------|------|-------------|
| `url` | `string` | Page URL. |
| `lastModified` (optional) | `string \| Date` | Last modified timestamp. |
| `changeFrequency` (optional) | `'always' \| 'hourly' \| 'daily' \| 'weekly' \| 'monthly' \| 'yearly' \| 'never'` | Expected update frequency. |
| `priority` (optional) | `number` | Relative priority. |
| `alternates.languages` (optional) | `Languages<string>` | Localized URL variants. |
| `images` (optional) | `string[]` | Image sitemap entries. |
| `videos` (optional) | `Videos[]` | Video sitemap entries. |

## Notes

- Can be a static `app/sitemap.xml`, or generated dynamically via `sitemap.js`/`.ts` default-exporting an array (or the `MetadataRoute.Sitemap` type in TS); `sitemap.js` is a specialized cached Route Handler.
- For large apps, split sitemaps by nesting `sitemap.(xml|js|ts)` in multiple route segments, or use `generateSitemaps` to emit numbered sitemaps (generated sitemaps are available at `/.../sitemap/[id].xml`, for example `/product/sitemap/1.xml`); Google's limit is 50,000 URLs per sitemap.
- Version history: `v16.0.0` made the `id` prop passed to `sitemap()` a promise; `v14.2.0` added localization support; `v13.4.14` added `changeFrequency`/`priority`; `v13.3.0` introduced `sitemap`.
- Source: https://nextjs.org/docs/app/api-reference/file-conventions/metadata/sitemap (v16.5.1)

### Prerendering with Cache Components

When Cache Components is enabled, a sitemap that sets `lastModified` with `new Date()` is generated on every request instead of being prerendered at build time. To prerender it, make the function `async`, add the `use cache` directive, and set how often it is regenerated with `cacheLife`:

```ts filename="app/sitemap.ts"
import type { MetadataRoute } from 'next'
import { cacheLife } from 'next/cache'

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  'use cache'
  cacheLife('max')

  return [
    {
      url: 'https://acme.com',
      lastModified: new Date(),
      changeFrequency: 'yearly',
      priority: 1,
    },
  ]
}
```

With the `max` profile, Next.js reuses the date for 30 days, then regenerates the sitemap in the background on the next request. Choose a shorter preset profile if your URLs change more often.

The current date is one of the random values and timestamps that are not prerendered, along with `Date.now()`, `Math.random()`, and `crypto.randomUUID()`. A sitemap is also generated on every request when it fetches data without caching it (e.g. a list of posts from a CMS). The `use cache` directive covers all of these cases.

The build succeeds without a warning in each case, so check the route table that `next build` prints. A prerendered sitemap is marked `○` (Static), and a sitemap generated on every request is marked `ƒ` (Dynamic):

```bash filename="Terminal"
Route (app)       Revalidate  Expire
┌ ○ /
├ ○ /_not-found
└ ○ /sitemap.xml         30d      1y


○  (Static)  prerendered as static content
```

## Related

- [generateSitemaps](../../functions/generateSitemaps.md)
- [robots.txt](./robots.md)
