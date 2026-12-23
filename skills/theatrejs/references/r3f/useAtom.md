# useAtom

Hook from `@theatre/react` that creates a Dataverse `Atom` — a reactive state container similar to `useState`, but the component does **not** re-render on atom value changes (use `useVal` to subscribe).

## Signature / Usage

Adapted (not in the official docs): the JSDoc example of `useAtom` passes an updater function to `setByPointer`, which would store the function itself; `reduceByPointer` is used instead.

```tsx
import {useAtom, useVal} from '@theatre/react'
import {useEffect} from 'react'

function MyComponent() {
  const atom = useAtom({count: 0, ready: false})

  const onClick = () =>
    atom.reduceByPointer(
      (p) => p.count,
      (count) => count + 1,
    )

  useEffect(() => {
    setTimeout(() => {
      atom.setByPointer((p) => p.ready, true)
    }, 1000)
  }, [])

  const ready = useVal(atom.pointer.ready)
  if (!ready) return <div>Loading...</div>
  return <button onClick={onClick}>Click me</button>
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `initialState` | `T` | Initial state of the atom |

Returns an `Atom<T>` with:

| Member | Description |
|--------|-------------|
| `pointer` | Type-safe pointer root for accessing sub-paths |
| `setByPointer(pointerOrFn, value)` | Sets a specific path; the first argument is a pointer or a function returning one |
| `reduceByPointer(pointerOrFn, reducer)` | Updates a specific path from its previous value |
| `get()` | Returns the current full value |

## Notes

- The component that calls `useAtom` does **not** re-render when the atom changes — use `useVal(atom.pointer.someField)` in child components to subscribe
- Useful for sharing reactive state across a component tree without prop drilling
- Imported from `@theatre/react`
- Adapted: the example is the `useAtom` JSDoc example with `reduceByPointer` for the counter, because `setByPointer` takes a value, not an updater function.
- Source: https://unpkg.com/@theatre/react@0.7.2/dist/index.d.ts (fetched 2026-12-24) and https://unpkg.com/@theatre/dataverse@0.7.2/dist/Atom.d.ts

## Related

- [useVal.md](./useVal.md)
- [usePrism.md](./usePrism.md)
