# Images and Assets

> **Note:** This page has moved to `/docs/configure/integration/images-and-assets` in the current documentation.

Three approaches for loading images, fonts, and other static assets in Storybook stories.

## Overview

Components often require images, videos, fonts, and other assets. Storybook supports direct imports, static directory serving, and CDN references.

## Configuration

### 1. Import Assets Directly

```typescript
import imageFile from './static/image.png';

export const WithAnImage: Story = {
  render: () => <img src={imageFile} alt="my image" />,
};
```

Works automatically with Storybook's default configuration. Custom webpack setups may require the file loader.

### 2. Serve Static Files via `staticDirs`

```typescript
// .storybook/main.ts
const config: StorybookConfig = {
  staticDirs: ['../public', '../static'],
};
```

Reference files with root-relative paths in stories:

```typescript
export const WithAnImage: Story = {
  render: () => <img src="/image.png" alt="my image" />,
};
```

Map directories to custom URL paths:

```typescript
staticDirs: [{ from: '../my-custom-assets/images', to: '/assets' }],
```

### 3. Reference Assets from CDN

```typescript
<img src="https://example.com/images/placeholder.png" alt="CDN asset" />
```

### Configuring Fonts

```html
<!-- .storybook/preview-head.html -->
<link rel="preload" href="/fonts/my-font.woff2" />

<!-- External font service -->
<script src="https://use.typekit.net/xxxyyy.js"></script>
<script>
  try { Typekit.load(); } catch (e) {}
</script>
```

## Notes

- When deploying Storybook to a subpath, use relative paths for static assets; imported assets handle this automatically
- Static directory assets require relative path syntax or the `<base>` element for subpath deployments
- Vite-based frameworks: the files in Vite's `publicDir` are served and copied automatically, as if it were the first entry of `staticDirs`. Storybook's own files, such as `index.json`, and your `staticDirs` take precedence when file names conflict
- Source: https://storybook.js.org/docs/configure/integration/images-and-assets (Storybook v11.0.3, retrieved 2026-12-10)

## Related

- [Story Rendering](./story-rendering.md)
- [Styling and CSS](./styling-and-css.md)
