---
source: https://tanstack.com/form/latest/docs/reference/classes/FieldApi
---

# FieldApi

A class representing the API for managing a form field. Normally you do not create it directly: use `form.Field` or `useField`. A manual instance is created with `new FieldApi(opts)`, where `opts` is `FieldApiOptions`.

## Signature / Usage

Constructor:

```ts
new FieldApi<TParentData, TName, TData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TFormOnMount, TFormOnChange, TFormOnChangeAsync, TFormOnBlur, TFormOnBlurAsync, TFormOnSubmit, TFormOnSubmitAsync, TFormOnDynamic, TFormOnDynamicAsync, TFormOnServer, TParentSubmitMeta>(opts): FieldApi<TParentData, TName, TData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TFormOnMount, TFormOnChange, TFormOnChangeAsync, TFormOnBlur, TFormOnBlurAsync, TFormOnSubmit, TFormOnSubmitAsync, TFormOnDynamic, TFormOnDynamicAsync, TFormOnServer, TParentSubmitMeta>;
```

## Options / Props

### Properties

| Name | Type | Description |
| --- | --- | --- |
| `form` | `FormApi<...>` | Reference to the form API instance. |
| `name` | `TName` | The field name. |
| `options` | `FieldApiOptions<...>` | The field options. |
| `store` | `ReadonlyStore<FieldLikeState<...>>` | The field state store. |
| `timeoutIds` | `{ validations, listeners, formListeners }` | — |
| `state` | `FieldLikeState<...> (getter)` | The current field state. |

### Methods

| Name | Signature | Description |
| --- | --- | --- |
| `mount` | `mount(): () => void` | Mounts the field instance to the form; returns the unmount function. |
| `update` | `update(opts: FieldApiOptions<...>): void` | Updates the field instance with new options. |
| `getValue` | `getValue(): TData` | Deprecated: use `field.state.value` instead. |
| `setValue` | `setValue(updater: Updater<TData>, options?: UpdateMetaOptions): void` | Sets the field value and runs the `change` validator. |
| `handleChange` | `handleChange(updater: Updater<TData>): void` | Handles the change event. |
| `handleBlur` | `handleBlur(): void` | Handles the blur event. |
| `getMeta` | `getMeta(): FieldLikeMeta<...>` | — |
| `setMeta` | `setMeta(updater: Updater<FieldLikeMetaBase<...>>): void` | Sets the field metadata. |
| `getInfo` | `getInfo(): FieldInfo<TParentData>` | Gets the field information object. |
| `pushValue` | `pushValue(value, options?): void` | Pushes a new value to the array field. |
| `insertValue` | `insertValue(index, value, options?): void` | Inserts a value at the index, shifting subsequent values to the right. |
| `replaceValue` | `replaceValue(index, value, options?): void` | Replaces the value at the index. |
| `removeValue` | `removeValue(index, options?): void` | Removes the value at the index. |
| `swapValues` | `swapValues(aIndex, bIndex, options?): void` | Swaps the values at the indices. |
| `moveValue` | `moveValue(aIndex, bIndex, options?): void` | Moves the value at the first index to the second index. |
| `clearValues` | `clearValues(options?): void` | Clears all values from the array. |
| `validate` | `validate(cause: ValidationCause, opts?: { skipFormValidation?, skipGroupValidation? }): unknown[] \| Promise<unknown[]>` | Validates the field value. |
| `setErrorMap` | `setErrorMap(errorMap: ValidationErrorMap<...>): void` | Updates the field's `errorMap`. |
| `parseValueWithSchema` | `parseValueWithSchema(schema: StandardSchemaV1<TData, unknown>): StandardSchemaV1Issue[] \| undefined` | Parses the value with the schema and returns issues. Does not set internal errors. |
| `parseValueWithSchemaAsync` | `parseValueWithSchemaAsync(schema): Promise<StandardSchemaV1Issue[] \| undefined>` | Async variant of `parseValueWithSchema`. |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/reference/classes/FieldApi.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- `getValue()` is deprecated; read `field.state.value`.
- The type parameters (field validator types, parent form validator types, `TParentSubmitMeta`) are inferred and not listed. Long type argument lists in the tables are abbreviated to `<...>`, and `UpdateMetaOptions`, `FieldLikeState`, `FieldLikeMeta`, and `FieldInfo` are not covered by this skill.

## Related

- [FieldApiOptions](./interfaces-FieldApiOptions.md)
- [FormApi](./classes-FormApi.md)
- [useField](../api-react/functions-useField.md)
- [Arrays](../guides/arrays.md)
