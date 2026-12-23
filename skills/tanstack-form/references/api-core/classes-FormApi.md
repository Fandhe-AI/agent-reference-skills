---
source: https://tanstack.com/form/latest/docs/reference/classes/FormApi
---

# FormApi

A class representing the Form API. It handles the logic and interactions with the form state. Normally you do not create it directly: use `useForm`. A manual instance is created with `new FormApi(opts)`, where `opts` is `FormOptions`.

## Signature / Usage

Constructor:

```ts
new FormApi<TFormData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TOnServer, TSubmitMeta>(opts?): FormApi<TFormData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TOnServer, TSubmitMeta>;
```

## Options / Props

### Properties

| Name | Type | Description |
| --- | --- | --- |
| `options` | `FormOptions<...>` | The options of the form. |
| `baseStore` | `Store<BaseFormState<...>>` | — |
| `store` | `ReadonlyStore<FormState<...>>` | — |
| `fieldInfo` | `Partial<Record<DeepKeys<TFormData>, FieldInfo<TFormData>>>` | Field information for each field. |
| `fieldMetaDerived` | `Store<Partial<Record<DeepKeys<TFormData>, AnyFieldLikeMeta>>>` | — |
| `formGroupApis` | `Set<AnyFormGroupApi>` | Currently mounted `FormGroupApi` instances; `FieldApi.validate` uses it to cascade field changes into group validators. |
| `formGroupMetaDerived` | `ReadonlyStore<Record<string, AnyFormGroupMeta>>` | Derived `meta` of every mounted form group, keyed by group name. |
| `formId` | `string (getter)` | — |
| `state` | `FormState<...> (getter)` | — |

### Methods

#### Lifecycle and submission

| Name | Signature | Description |
| --- | --- | --- |
| `mount` | `mount(): () => void` | — |
| `update` | `update(options?: FormOptions<...>): void` | Updates the form options and form state. |
| `reset` | `reset(values?: TFormData, opts?: { keepDefaultValues?: boolean }): void` | Resets the form state to the default values, or to `values`, which then also become the default values. |
| `handleSubmit` | `handleSubmit(submitMeta?: TSubmitMeta): Promise<void>` | Performs validation and calls `onSubmit` or `onSubmitInvalid`. |
| `_handleSubmit` | `_handleSubmit(submitMeta?: TSubmitMeta): Promise<void>` | Same description as `handleSubmit`; internal name. |

#### Field values and metadata

| Name | Signature | Description |
| --- | --- | --- |
| `getFieldValue` | `getFieldValue(field): DeepValue<TFormData, TField>` | Gets the value of the field. |
| `setFieldValue` | `setFieldValue(field, updater: Updater<DeepValue<TFormData, TField>>, opts?: UpdateMetaOptions): void` | Sets the value of the field and optionally updates the touched state. |
| `getFieldMeta` | `getFieldMeta(field): AnyFieldLikeMeta \| undefined` | Gets the metadata of the field. |
| `setFieldMeta` | `setFieldMeta(field, updater: Updater<AnyFieldLikeMetaBase>): void` | Updates the metadata of the field. |
| `getFieldInfo` | `getFieldInfo(field): FieldInfo<TFormData>` | Gets the field info of the field. |
| `getFormGroupMeta` | `getFormGroupMeta(name: string): AnyFormGroupMeta \| undefined` | Gets the derived `meta` of the form group at `name`; `undefined` if no group with that name is mounted. |
| `resetField` | `resetField(field): void` | Resets the field value and meta to the default state. |
| `resetFieldMeta` | `resetFieldMeta(fieldMeta): Partial<Record<TField, AnyFieldLikeMeta>>` | Resets every field's meta. |
| `deleteField` | `deleteField(field): void` | — |

#### Array fields

| Name | Signature | Description |
| --- | --- | --- |
| `pushFieldValue` | `pushFieldValue(field, value: DeepValue<TFormData, TField> extends any[] ? any[] & DeepValue<TFormData, TField>[number] : never, options?): void` | Pushes a value into an array field. |
| `insertFieldValue` | `insertFieldValue(field, index, value, options?): Promise<void>` | — |
| `replaceFieldValue` | `replaceFieldValue(field, index, value, options?): Promise<void>` | Replaces a value in an array field at the index. |
| `removeFieldValue` | `removeFieldValue(field, index, options?): Promise<void>` | Removes a value from an array field at the index. |
| `swapFieldValues` | `swapFieldValues(field, index1, index2, options?): void` | Swaps the values at the indices. |
| `moveFieldValues` | `moveFieldValues(field, index1, index2, options?): void` | Moves the value at the first index to the second index. |
| `clearFieldValues` | `clearFieldValues(field, options?): void` | Clears all values of an array field. |

#### Validation and errors

| Name | Signature | Description |
| --- | --- | --- |
| `validateField` | `validateField(field, cause: ValidationCause): any[] \| Promise<any[]>` | Validates the field with the handlers for the validation type. |
| `validateAllFields` | `validateAllFields(cause: ValidationCause): Promise<unknown[]>` | Validates all fields with FIELD level validators. Ignores FORM level validators; the reference says to use `form.validate` for a complete validation. |
| `validateArrayFieldsStartingFrom` | `validateArrayFieldsStartingFrom(field, index, cause): Promise<unknown[]>` | Validates the children of an array from `index` to the end. |
| `getAllErrors` | `getAllErrors(): { form: { errors, errorMap }, fields: Record<DeepKeys<TFormData>, { errors, errorMap }> }` | Returns form and field level errors. |
| `setErrorMap` | `setErrorMap(errorMap: FormValidationErrorMap<...>): void` | Updates the form's `errorMap`. |
| `parseValuesWithSchema` | `parseValuesWithSchema(schema: StandardSchemaV1<TFormData, unknown>): { form, fields } \| undefined` | Parses the values with the schema and returns issues. Does not set internal errors. |
| `parseValuesWithSchemaAsync` | `parseValuesWithSchemaAsync(schema): Promise<{ form, fields } \| undefined>` | Async variant of `parseValuesWithSchema`. |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/reference/classes/FormApi.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/packages/form-core/src/FormApi.ts (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- `reset(values)` also replaces the default values; pass `{ keepDefaultValues: true }` to keep them.
- `validate`, which the `validateAllFields` description refers to, is marked `@private` in the pinned source and is not listed in the reference.
- Do not call `_handleSubmit` directly; use `handleSubmit`.
- The validator type parameters (`TOnMount`, `TOnChange`, `TOnChangeAsync`, `TOnBlur`, `TOnBlurAsync`, `TOnSubmit`, `TOnSubmitAsync`, `TOnDynamic`, `TOnDynamicAsync`, `TOnServer`) and `TSubmitMeta` follow `TFormData`; they are inferred and not listed one by one.
- Method-level type parameters (`TField`) are omitted from the signatures, long type argument lists are abbreviated to `<...>`, and `FormState`, `FieldInfo`, and `UpdateMetaOptions` are not covered by this skill.

## Related

- [FormOptions](./interfaces-FormOptions.md)
- [FieldApi](./classes-FieldApi.md)
- [useForm](../api-react/functions-useForm.md)
- [Submission Handling](../guides/submission-handling.md)
