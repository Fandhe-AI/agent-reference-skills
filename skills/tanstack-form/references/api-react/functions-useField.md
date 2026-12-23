---
source: https://tanstack.com/form/latest/docs/framework/react/reference/functions/useField
---

# useField

A hook for managing a field in a form. It returns the `FieldApi` instance of the specified field.

## Signature / Usage

```ts
function useField<TParentData, TName, TData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TFormOnMount, TFormOnChange, TFormOnChangeAsync, TFormOnBlur, TFormOnBlurAsync, TFormOnSubmit, TFormOnSubmitAsync, TFormOnDynamic, TFormOnDynamicAsync, TFormOnServer, TPatentSubmitMeta>(opts): FieldApi<TParentData, TName, TData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TFormOnMount, TFormOnChange, TFormOnChangeAsync, TFormOnBlur, TFormOnBlurAsync, TFormOnSubmit, TFormOnSubmitAsync, TFormOnDynamic, TFormOnDynamicAsync, TFormOnServer, TPatentSubmitMeta>;
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `opts` | `UseFieldOptions<...>` | An object with field options |
| returns | `FieldApi<...>` | The `FieldApi` instance of the field |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/reference/functions/useField.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- This is the function; `UseField` is the type of a hook bound to a form's data type.
- Neither the React docs nor the examples at this version call `useField` directly, so no call example is given.
- The basic concepts guide discourages using `useField` for reactivity, since it is designed to be used thoughtfully within the `form.Field` component; use `useSelector(form.store, ...)` instead.
- `UseFieldOptions` is not covered by this skill.
- The validator type parameters (field level, form level `TFormOn...`, and `TPatentSubmitMeta`, spelled that way in the official signature) are inferred and not listed one by one.

## Related

- [UseField](./type-aliases-UseField.md)
- [Basic concepts](../guides/basic-concepts.md)
- [Field](./variables-Field.md)
- [FieldApi](../api-core/classes-FieldApi.md)
