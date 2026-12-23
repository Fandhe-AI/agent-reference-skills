---
source: https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/@tailwindcss-turbopack/README.md
---

# Using Turbopack

`@tailwindcss/turbopack` is a Turbopack loader for Tailwind CSS v4.

## Signature / Usage

Install the package.

```sh
npm install @tailwindcss/turbopack
```

Add the loader to the Turbopack rules.

```javascript
// next.config.js
module.exports = {
  turbopack: {
    rules: {
      '*.css': {
        loaders: ['@tailwindcss/turbopack'],
      },
    },
  },
}
```

Create a CSS file that imports Tailwind.

```css
/* src/index.css */
@import 'tailwindcss';
```

## Options / Props

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `base` | `string` | current working directory | The base directory to scan for class candidates |
| `optimize` | `boolean \| { minify?: boolean }` | `true` in production mode | Whether to optimize and minify the output CSS |

Loader options example for `optimize`:

```javascript
{
  loader: '@tailwindcss/turbopack',
  options: {
    optimize: true, // or { minify: true }
  },
}
```

## Notes

- Added in v4.3.4 (CHANGELOG 4.3.4).
- The v4.3.4 README set `as: '*.css'` in the rule; v4.3.5 removed it because it breaks CSS modules (CHANGELOG 4.3.5).
- The pinned docs commit has no installation page for this loader, and the official Next.js guide uses `@tailwindcss/postcss` (see [Framework guides](./framework-guides.md)).
- Turbopack and Next.js APIs are out of scope; the nextjs-app skill covers Next.js.
- Source: https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/@tailwindcss-turbopack/README.md (fetched 2026-12-24)
- Source: https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/@tailwindcss-turbopack/src/index.ts (`LoaderOptions` types, fetched 2026-12-24)
- Source: https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/CHANGELOG.md (fetched 2026-12-24)

## Related

- [Using PostCSS](./using-postcss.md)
- [Framework guides](./framework-guides.md)
- [Compatibility](./compatibility.md)
