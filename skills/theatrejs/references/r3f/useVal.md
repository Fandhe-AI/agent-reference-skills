# useVal

Hook from `@theatre/react` that subscribes a React component to a Theatre.js pointer or Dataverse prism, returning its current value and re-rendering when the value changes.

## Signature / Usage

```tsx
import { useVal } from '@theatre/react'

// Subscribe to a Theatre.js sheet object prop
const brightness = useVal(lightObj.props.intensity)

// Subscribe to an atom pointer path
const isReady = useVal(atom.pointer.ready)

// Subscribe to a prism
const derived = useVal(somePrism)
```

```ts
export declare const useVal: typeof val;
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `input` | `Prism<any> \| PointerType<any> \| null \| undefined` | A pointer (including Theatre.js object prop pointers) or a prism; `null` / `undefined` are returned as is (same parameter type as `val` from `@theatre/dataverse`) |

Returns `T` — the current value at the pointer/prism.

## Notes

- Can only be called inside a React component's render function (React hook rules apply)
- Component re-renders whenever the pointed-to value changes
- Works with Theatre.js `ISheetObject` prop pointers (`obj.props.someProp`) and Dataverse atoms/prisms
- Imported from `@theatre/react`, not `@theatre/r3f`
- Source: https://unpkg.com/@theatre/react@0.7.2/dist/index.d.ts (fetched 2026-12-24) and https://unpkg.com/@theatre/dataverse@0.7.2/dist/val.d.ts

## Related

- [usePrism.md](./usePrism.md)
- [useCurrentSheet.md](./useCurrentSheet.md)
