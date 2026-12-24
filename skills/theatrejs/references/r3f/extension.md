# extension

The r3f extension object that registers React Three Fiber support with Theatre Studio. Must be passed to `studio.extend()` to enable the snapshot editor and r3f-specific tooling in development.

## Signature / Usage

```tsx
import studio from '@theatre/studio'
import extension from '@theatre/r3f/dist/extension'

if (import.meta.env.DEV) {
  studio.initialize()
  studio.extend(extension)
}
```

## Notes

- Import path is `@theatre/r3f/dist/extension` (separate entry point from the main `@theatre/r3f`)
- Should only be called in development; guard with an env check to avoid bundling Studio in production
- Enables the visual snapshot editor panel in Theatre Studio for r3f scenes
- Import form: the API reference shows a named `{ extension }` import, while the React Three Fiber getting-started guide and the type declaration use the default export.
- Source: https://www.theatrejs.com/docs/latest/api/r3f (fetched 2026-12-24), https://www.theatrejs.com/docs/latest/getting-started/with-react-three-fiber and https://unpkg.com/@theatre/r3f@0.7.2/dist/extension/index.d.ts

## Related

- [SheetProvider.md](./SheetProvider.md)
- [refreshSnapshot.md](./refreshSnapshot.md)
