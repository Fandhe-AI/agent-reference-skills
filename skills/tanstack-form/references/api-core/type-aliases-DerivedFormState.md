---
source: https://tanstack.com/form/latest/docs/reference/type-aliases/DerivedFormState
---

# DerivedFormState

Form state properties derived from the base state, such as validity and dirtiness.

## Signature / Usage

```ts
type DerivedFormState<TFormData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TOnServer> = object;
```

## Options / Props

### Properties

| Name | Type | Description |
| --- | --- | --- |
| `canSubmit` | `boolean` | Whether the form can be submitted based on its current state. |
| `errors` | `NonNullable<...>[]` | The error array for the form itself. |
| `fieldMeta` | `Partial<Record<DeepKeys<TFormData>, AnyFieldLikeMeta>>` | Field metadata for each field in the form. |
| `isBlurred` | `boolean` | Whether any field has been blurred. |
| `isDefaultValue` | `boolean` | Whether all fields equal their default values. |
| `isDirty` | `boolean` | Whether the user has modified at least one field. Opposite of `isPristine`. |
| `isFieldsValid` | `boolean` | Whether there are no field errors. |
| `isFieldsValidating` | `boolean` | Whether any field is validating. |
| `isFormValid` | `boolean` | Whether the form is valid. |
| `isFormValidating` | `boolean` | Whether the form is validating. |
| `isPristine` | `boolean` | Whether the user has not modified any field. Opposite of `isDirty`. |
| `isTouched` | `boolean` | Whether any field has been touched. |
| `isValid` | `boolean` | Whether the form and all its fields are valid (no errors). |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/reference/type-aliases/DerivedFormState.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- The validator type parameters (`TOnMount`, `TOnChange`, `TOnChangeAsync`, `TOnBlur`, `TOnBlurAsync`, `TOnSubmit`, `TOnSubmitAsync`, `TOnDynamic`, `TOnDynamicAsync`, `TOnServer`) follow `TFormData`; they are inferred and not listed one by one.
- Long type argument lists in the tables are abbreviated to `<...>`.
- `FormState` extends this type and is not covered by this skill.

## Related

- [BaseFormState](./type-aliases-BaseFormState.md)
- [Reactivity](../guides/reactivity.md)
