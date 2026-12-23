# CSS

Different ways to add CSS to a Next.js application: Tailwind CSS, CSS Modules, Global CSS, and external stylesheets.

## Signature / Usage

```css
/* app/globals.css */
@import 'tailwindcss';
```

```tsx
// app/layout.tsx
import './globals.css'

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

```css
/* app/blog/blog.module.css */
.blog {
  padding: 24px;
}
```

```tsx
// app/blog/page.tsx — CSS Modules import
import styles from './blog.module.css'

export default function Page() {
  return <main className={styles.blog}></main>
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| Tailwind CSS | utility-first framework | Installed via `tailwindcss` + `@tailwindcss/turbopack` (loader registered in `turbopack.rules`); with webpack (`--webpack`) or Rspack use `@tailwindcss/postcss` instead; imported with `@import 'tailwindcss'` in global CSS |
| CSS Modules | `*.module.css` | Locally scoped class names, avoids naming collisions |
| Global CSS | `*.css` imported in root layout | Applies to every route; recommended only for truly global styles |
| External stylesheets | npm package CSS | Importable anywhere in `app`, e.g. `bootstrap/dist/css/bootstrap.css` |
| `cssChunking` | `next.config.js` option | Controls how CSS is chunked in production |

## Notes

- CSS order follows import order in code; keep imports in a single entry file for predictable ordering
- Global styles don't get removed on route navigation (React/Suspense stylesheet integration), which can cause conflicts — prefer Tailwind/CSS Modules for scoped styling
- In development, CSS updates apply instantly via Fast Refresh; in production, CSS is concatenated into minified, code-split files
- Sass and CSS-in-JS are supported via separate guides

### Tailwind CSS setup (v16.5)

`create-next-app` generates the Turbopack setup by default, and the PostCSS setup when you choose Rspack. Install `tailwindcss` and `@tailwindcss/turbopack` (for example `npm install -D tailwindcss @tailwindcss/turbopack`), then add the loader to `turbopack.rules` in your `next.config` file:

```ts filename="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  turbopack: {
    rules: {
      '*.css': {
        loaders: ['@tailwindcss/turbopack'],
      },
    },
  },
}

export default nextConfig
```

If you build with webpack (`--webpack`) or Rspack, install `@tailwindcss/postcss` instead of `@tailwindcss/turbopack`, skip the `turbopack.rules` entry, and add the PostCSS plugin to a `postcss.config.mjs` file:

```js filename="postcss.config.mjs"
export default {
  plugins: {
    '@tailwindcss/postcss': {},
  },
}
```

- Source: https://nextjs.org/docs/app/getting-started/css (v16.5.3)
- Imported stylesheets are linked in the `<head>` of the server-rendered HTML, so the browser applies them before the first paint (see [Preventing flash before hydration](../guides/preventing-flash-before-hydration.md))

## Related

- [layouts-and-pages](./layouts-and-pages.md)
- [fonts](./fonts.md)
