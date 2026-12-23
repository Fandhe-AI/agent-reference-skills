# refreshSnapshot / RefreshSnapshot

Utilities that refresh the snapshot editor state from code. Use when dynamically loaded scene content (e.g., models loaded via `Suspense`) needs to be reflected in Theatre Studio's snapshot.

## Signature / Usage

```tsx
import { refreshSnapshot, RefreshSnapshot } from '@theatre/r3f'

// Function — call imperatively after dynamic content loads
refreshSnapshot()

// Component — triggers refresh on mount; pair with Suspense
<Suspense fallback={<Fallback />}>
  <RefreshSnapshot />
  <MyModel />
</Suspense>
```

## Notes

- `refreshSnapshot()` is a plain function; call it after any async scene update
- `RefreshSnapshot` is a React component with no props that calls `refreshSnapshot()` on mount
- Neither checks whether Studio is loaded: `refreshSnapshot()` clones the current r3f scene for the snapshot editor (a no-op only when no scene is bound)
- Primarily relevant during development with `@theatre/studio` active
- Source: https://www.theatrejs.com/docs/latest/api/r3f (fetched 2026-12-24) and https://github.com/theatre-js/theatre/blob/0.7.1/packages/r3f/src/main/store.ts (the 0.7.2 build differs from 0.7.1 only in the version string)

## Related

- [SheetProvider.md](./SheetProvider.md)
- [extension.md](./extension.md)
