---
source: https://tanstack.com/form/latest/docs/reference/type-aliases/DeepKeys
---

# DeepKeys

The keys of an object or array, deeply nested.

## Signature / Usage

```ts
type DeepKeys<T> = unknown extends T ? string : DeepKeysAndValues<T>["key"];
```

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/reference/type-aliases/DeepKeys.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- `T` is the object or array type. Field names such as `name` are typed as `DeepKeys<TFormData>`.

## Related

- [DeepValue](./type-aliases-DeepValue.md)
- [FieldApi](./classes-FieldApi.md)
