---
source: https://tanstack.com/form/latest/docs/framework/react/reference/type-aliases/FieldComponent
---

# FieldComponent

A type alias representing a field component for a specific form data type.

## Signature / Usage

```ts
type FieldComponent<TParentData, TFormOnMount, TFormOnChange, TFormOnChangeAsync, TFormOnBlur, TFormOnBlurAsync, TFormOnSubmit, TFormOnSubmitAsync, TFormOnDynamic, TFormOnDynamicAsync, TFormOnServer, TPatentSubmitMeta, ExtendedApi> = <TName, TData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync>({
  children,
  ...fieldOptions
}) => ReturnType<FunctionComponent>;
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| props | `FieldComponentBoundProps<...>` | `children` and the field options (`...fieldOptions`) |
| returns | `ReturnType<FunctionComponent>` | — |
| `ExtendedApi` | type parameter, default `{}` | — |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/reference/type-aliases/FieldComponent.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- `FieldComponentBoundProps` is not covered by this skill.
- The validator type parameters (field level, form level `TFormOn...`, and `TPatentSubmitMeta`, spelled that way in the official signature) are inferred and not listed one by one.

## Related

- [Field](./variables-Field.md)
- [useForm](./functions-useForm.md)
