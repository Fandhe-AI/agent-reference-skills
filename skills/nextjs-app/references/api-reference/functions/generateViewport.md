# generateViewport

Customizes the initial viewport of a page via the static `viewport` object or the dynamic `generateViewport` function.

## Signature / Usage

```tsx
import type { Viewport } from 'next'

export const viewport: Viewport = {
  themeColor: 'black',
}

export default function Page() {}
```

## Options / Props

| Field | Type | Description |
| --- | --- | --- |
| `themeColor` | `string \| { color: string, media?: string } \| { color: string, media?: string }[]` | Sets `<meta name="theme-color">`, optionally per media query. |
| `width`, `height` | `string \| number` | Viewport meta tag values (rarely need manual configuration). |
| `initialScale`, `minimumScale`, `maximumScale` | `number` | Viewport meta tag scale values. |
| `userScalable` | `boolean` | Emits `yes` or `no`. |
| `viewportFit` | `'auto' \| 'contain' \| 'cover'` | Sets the `viewport-fit` directive; use `'cover'` to fill the display and CSS safe-area inset variables to avoid cutouts. |
| `colorScheme` | `'normal' \| 'light' \| 'dark' \| 'light dark' \| 'dark light' \| 'only light'` | Sets `<meta name="color-scheme">`. |
| `interactiveWidget` | `'resizes-visual' \| 'resizes-content' \| 'overlays-content'` | Less common viewport option. |

## Notes

- Only supported in Server Components; cannot export both `viewport` object and `generateViewport` function from the same segment.
- If viewport doesn't depend on request info, prefer the static `viewport` object over `generateViewport`.
- With Cache Components enabled, unlike metadata, viewport cannot be streamed (it affects initial page load UI) — if it needs runtime data (`cookies()`, `headers()`, `params`, `searchParams`), wrap the document `<body>` in `<Suspense>` to make the whole route dynamic, or use `use cache` if the data is external but not runtime-specific.
- Next.js sets `width: 'device-width'` and `initialScale: 1` by default. A `viewport` export or `generateViewport` return value overrides only the fields it provides; omitted fields retain inherited or default values. To remove the default `initial-scale` directive, set `initialScale: undefined`.
- The official `<Suspense>` example around `<body>` uses `<Suspense fallback={null}>`: the empty fallback accepts a blank initial loading state while the viewport resolves.
- Use multiple root layouts to isolate fully dynamic viewport to specific routes while other routes stay static.
- `themeColor`, `colorScheme`, and `viewport` were previously part of `metadata` but are deprecated there as of v14 in favor of this export.
- A `metadata-to-viewport-export` codemod is available for migration.
- Introduced in `v14.0.0`.

## Related

- [generateMetadata](./generateMetadata.md)
- [Metadata Files](https://nextjs.org/docs/app/api-reference/file-conventions/metadata)
