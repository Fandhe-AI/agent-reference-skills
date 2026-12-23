---
source: https://tanstack.com/form/latest/docs/reference/type-aliases/BaseFormState
---

# BaseFormState

An object representing the current state of the form.

## Signature / Usage

```ts
type BaseFormState<TFormData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TOnServer> = object;
```

## Options / Props

### Properties

| Name | Type | Description |
| --- | --- | --- |
| `_force_re_eval` (optional) | `boolean` | Private; used to force a re-evaluation of the form state when options change |
| `errorMap` | `ValidationErrorMap<...>` | The error map for the form itself. |
| `fieldMetaBase` | `Partial<Record<DeepKeys<TFormData>, AnyFieldLikeMetaBase>>` | Field metadata for each field, not including derived properties such as `errors` |
| `formGroupStateBase` | `Partial<Record<string, FormGroupState>>` | Submission lifecycle state of each mounted `FormGroupApi`, keyed by the fully-qualified group name |
| `isSubmitSuccessful` | `boolean` | Whether the last submission was successful. |
| `isSubmitted` | `boolean` | Whether the `onSubmit` function has completed successfully. Goes back to `false` at each new submission attempt. |
| `isSubmitting` | `boolean` | Whether the form is being submitted after `handleSubmit` is called. Goes back to `false` when validation returns errors or `onSubmit` completes. |
| `isValidating` | `boolean` | Whether the form or any of its fields are validating. |
| `submissionAttempts` | `number` | Number of submission attempts. |
| `validationMetaMap` | `Record<ValidationErrorMapKeys, ValidationMeta \| undefined>` | Internal mechanism that keeps track of validation logic. |
| `values` | `TFormData` | The current values of the form fields. |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/reference/type-aliases/BaseFormState.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Await asynchronous work inside `onSubmit`, so that `isSubmitting` returns to `false` only after it completes.
- `_force_re_eval` is internal (`@private`); do not use it.
- The validator type parameters (`TOnMount`, `TOnChange`, `TOnChangeAsync`, `TOnBlur`, `TOnBlurAsync`, `TOnSubmit`, `TOnSubmitAsync`, `TOnDynamic`, `TOnDynamicAsync`, `TOnServer`) follow `TFormData`; they are inferred and not listed one by one.
- Long type argument lists in the tables are abbreviated to `<...>`.
- `FormState` extends this type and is not covered by this skill.

## Related

- [DerivedFormState](./type-aliases-DerivedFormState.md)
- [FormApi](./classes-FormApi.md)
