# @theatre/dataverse

The reactive dataflow library Theatre.js is built on. Inspired by functional reactive programming, optimised for interactivity and animation.

## Signature / Usage

Adapted (not in the official docs): composed from the 0.7.2 type declarations; `onChange` is imported from `@theatre/core` because `@theatre/dataverse` does not export it.

```ts
import { Atom, prism, val } from '@theatre/dataverse'
import { onChange } from '@theatre/core'

// Create a reactive atom
const atom = new Atom({ intensity: 0.5 })

// Derive a computed value
const doubled = prism(() => val(atom.pointer.intensity) * 2)

// Subscribe to changes
onChange(atom.pointer.intensity, (v) => {
  console.log('intensity changed to', v)
})

// Update state
atom.setByPointer(atom.pointer.intensity, 0.8)
```

## Options / Props

### `Atom`

Mutable state container. Access properties via `atom.pointer.<prop>`.

| Member | Description |
| --- | --- |
| `new Atom(initialState)` | Creates an atom with initial state |
| `atom.pointer` | Root pointer for type-safe property access |
| `atom.setByPointer(pointer, value)` | Writes a value at the given pointer |
| `atom.get()` | Returns current full state snapshot |
| `atom.set(newState)` | Replaces the whole state |
| `atom.reduce(fn)` | Updates the whole state from the previous one |
| `atom.getByPointer(pointer)` | Returns the value at the pointer |
| `atom.reduceByPointer(pointer, fn)` | Updates the value at the pointer from the previous one |
| `atom.prism` | Prism of the whole state |

### `prism(fn)`

Creates a derived, reactive computation. Re-evaluates when its dependencies change.

| Member | Description |
| --- | --- |
| `prism(fn)` | Creates a `Prism<T>` from a function |
| `derived.getValue()` | Reads the current value (method of a prism instance) |
| `prism.source(subscribe, getValue)` | Reacts to external (non-reactive) sources |
| `prism.memo(key, fn, deps)` | Memoizes a computation inside a prism |
| `prism.effect(key, cb, deps?)` | Runs a side-effect; `cb` must return a cleanup function |
| `prism.ref(key, initialValue)` | Persistent ref scoped to the prism |

### `val(input)` and `onChange`

`val` from `@theatre/dataverse` accepts a pointer or a prism; `null` and `undefined` are returned as is. Its JSDoc also mentions plain values, but the declared parameter type (`Prism<any> | PointerType<any> | null | undefined`) rejects them, although the 0.7.2 build returns such a value unchanged at runtime. By contrast, [val](./val.md) from `@theatre/core` accepts pointers only. `onChange` is exported by `@theatre/core` (see [onChange](./on-change.md)), not by `@theatre/dataverse`.

### `Ticker`

Schedules batched computations outside React's render cycle. Used by Theatre.js internally to synchronise animation updates.

## Notes

- `@theatre/dataverse` is a lower-level primitive; most Theatre.js users interact with it only through `val()` and `onChange()` exported by `@theatre/core`
- Full API documentation is maintained on the [GitHub repository](https://github.com/theatre-js/theatre/tree/main/packages/dataverse)
- Pointers are type-safe property paths; they are stable (referentially equal) across renders
- Adapted: the usage example is composed from the type declarations; `onChange` comes from `@theatre/core`.
- Source: https://unpkg.com/@theatre/dataverse@0.7.2/dist/index.d.ts (fetched 2026-12-24), https://unpkg.com/@theatre/dataverse@0.7.2/dist/val.d.ts, https://unpkg.com/@theatre/dataverse@0.7.2/dist/Atom.d.ts and https://unpkg.com/@theatre/dataverse@0.7.2/dist/prism/prism.d.ts

## Related

- [val](./val.md)
- [onChange](./on-change.md)
- [Object](./object.md)
