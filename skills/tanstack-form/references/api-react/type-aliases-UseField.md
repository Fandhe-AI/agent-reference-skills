---
source: https://tanstack.com/form/latest/docs/framework/react/reference/type-aliases/UseField
---

# UseField

A type representing a hook for using a field in a form with the given form data type. The function takes an object with a `name` property and field options, and returns a `FieldApi` instance.

## Signature / Usage

```ts
type UseField<TParentData, TFormOnMount, TFormOnChange, TFormOnChangeAsync, TFormOnBlur, TFormOnBlurAsync, TFormOnSubmit, TFormOnSubmitAsync, TFormOnDynamic, TFormOnDynamicAsync, TFormOnServer, TPatentSubmitMeta> = <TName, TData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync>(opts) => FieldApi<TParentData, TName, TData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TFormOnMount, TFormOnChange, TFormOnChangeAsync, TFormOnBlur, TFormOnBlurAsync, TFormOnSubmit, TFormOnSubmitAsync, TFormOnDynamic, TFormOnDynamicAsync, TFormOnServer, TPatentSubmitMeta>;
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `opts` | `UseFieldOptionsBound<...>` | `name` and field options; `TName extends DeepKeys<TParentData>` |
| returns | `FieldApi<...>` | The `FieldApi` instance of the field |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/reference/type-aliases/UseField.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- This is a type; the hook itself is `useField`.
- `UseFieldOptionsBound` is not covered by this skill.
- The validator type parameters (field level, form level `TFormOn...`, and `TPatentSubmitMeta`, spelled that way in the official signature) are inferred and not listed one by one.

## Related

- [useField](./functions-useField.md)
- [FieldApi](../api-core/classes-FieldApi.md)
