---
source: https://tanstack.com/form/latest/docs/reference/type-aliases/DeepValue
---

# DeepValue

Infers the type of a deeply nested property within an object or an array.

## Signature / Usage

```ts
type DeepValue<TValue, TAccessor> = unknown extends TValue ? TValue : TAccessor extends DeepKeys<TValue> ? DeepRecord<TValue>[TAccessor] : never;
```

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/reference/type-aliases/DeepValue.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- `TValue` is the object type and `TAccessor` the deep key into it.

## Related

- [DeepKeys](./type-aliases-DeepKeys.md)
- [FormApi](./classes-FormApi.md)
