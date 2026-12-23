---
source: https://reactnative.dev/docs/0.89/global-structuredClone
---

# structuredClone

The global `structuredClone()` function, as defined in Web specifications. It creates a deep copy of a value, including circular references.

## Signature / Usage

```ts
structuredClone(value: unknown, options?: {transfer?: Array<unknown>}): unknown;
```

```tsx
const original = {date: new Date(), tags: new Set(['a', 'b'])};
original.self = original;

const copy = structuredClone(original);
copy.date instanceof Date; // true
copy.self === copy; // true
```

## Options / Props

Supported values:

| Value | Behavior |
| --- | --- |
| Primitives, including `bigint` (but not `symbol`) | Copied. |
| `Boolean`, `Number` and `String` wrapper objects, and `Date` | Copied. |
| Plain objects and arrays | Only own enumerable string-keyed properties are copied, and getters are copied as plain values. Symbol keys, prototypes and class methods are dropped. |
| `Map`, `Set` and `RegExp` | Copied. |
| `ArrayBuffer`, typed arrays and `DataView` | Copied. |
| `Error` and its built-in subclasses | Copied. |
| A function, a `symbol`, or an object such as a `Promise` or a `WeakMap` | Throws a `DataCloneError` `DOMException`. |

## Notes

- The `transfer` option is accepted but ignored: transferable objects such as `ArrayBuffer` are copied, not moved, and the original is not detached.
- Source inconsistency: the docs signature takes a second `options` argument, but react-native 0.89.1 `src/types/globals.d.ts` declares `structuredClone<T>(value: T): T`.
- Source: https://reactnative.dev/docs/0.89/global-structuredClone (react-native-website commit e1b10c3, retrieved 2026-12-23)

## Related

- [Runtime globals](./runtime-globals.md)
