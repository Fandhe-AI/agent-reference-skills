# studio.initialize

Sets up the Theatre.js Studio UI once per application. Subsequent calls are silently ignored.

## Signature / Usage

Declared as a member of `IStudio`; call it on the `studio` instance.

```ts
initialize(opts?: _StudioInitializeOpts): void;
```

```ts
import studio from '@theatre/studio'

studio.initialize()
```

Call `studio.initialize()` once in your index.js/index.ts module. The studio UI only appears when this is called, giving you control over when the editing interface is available (e.g., development only).

```ts
// Conditionally show Studio in development
if (process.env.NODE_ENV === 'development') {
  studio.initialize()
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `opts.persistenceKey` | `string` | see Notes | localStorage key used to persist the state |
| `opts.usePersistentStorage` | `boolean` | `true` | Whether to persist changes in the browser's storage |
| `opts.__experimental_rafDriver` | `IRafDriver` | core driver | rafDriver used by Studio |

## Notes

- Call order relative to `studio.initialize()`: the Authoring extensions manual calls `studio.extend()` first, while the React Three Fiber getting-started guide calls `studio.initialize()` first. Both orders appear in official examples.
- `persistenceKey` default: the type declaration comment says `"theatrejs:0.4"`, while the 0.7.2 build uses `"theatre-0.4"`
- Calling it multiple times has no effect; the studio is initialized only once
- The studio UI can be toggled with `Alt/Option + \` after initialization
- Source: https://unpkg.com/@theatre/studio@0.7.2/dist/index.d.ts (fetched 2026-12-24), https://unpkg.com/@theatre/studio@0.7.2/dist/index.js, https://www.theatrejs.com/docs/latest/manual/authoring-extensions and https://www.theatrejs.com/docs/latest/getting-started/with-react-three-fiber

## Related

- [studio.extend](./studio-extend.md)
- [Studio UI](./studio-ui.md)
