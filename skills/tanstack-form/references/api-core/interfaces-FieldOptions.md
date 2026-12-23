---
source: https://tanstack.com/form/latest/docs/reference/interfaces/FieldOptions
---

# FieldOptions

An object type representing the options for a field in a form.

## Signature / Usage

Field options are passed as props of `form.Field`:

Snippet taken from https://tanstack.com/form/latest/docs/framework/react/guides/basic-concepts

```tsx
<form.Field
  name="firstName"
  children={(field) => (
    <>
      <input
        value={field.state.value}
        onBlur={field.handleBlur}
        onChange={(e) => field.handleChange(e.target.value)}
      />
      <FieldInfo field={field} />
    </>
  )}
/>
```

## Options / Props

### Properties

| Name | Type | Description |
| --- | --- | --- |
| `name` | `TName` | The field name, a deep key of the parent data. |
| `defaultValue` (optional) | `NoInfer<TData>` | Default value of the field. |
| `defaultMeta` (optional) | `Partial<FieldLikeMeta<...>>` | Default metadata of the field. |
| `validators` (optional) | `FieldValidators<...>` | Validators of the field. |
| `listeners` (optional) | `FieldListeners<TParentData, TName, TData>` | Listeners attached to the corresponding events. |
| `asyncAlways` (optional) | `boolean` | If `true`, always run async validation, even if synchronous validation emitted errors. |
| `asyncDebounceMs` (optional) | `number` | Default debounce time of async validation when no more specific time is passed. |
| `disableErrorFlat` (optional) | `boolean` | Disables the `flat(1)` operation on `field.errors`, keeping the error structure as is. Not suggested for most use cases. |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/reference/interfaces/FieldOptions.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/basic-concepts.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- The official reference shows no full signature for this interface, only one fragment per property; the example above comes from the guide.
- The type parameters (`TParentData`, `TName`, `TData`, and one per validator) are inferred and not listed one by one.
- Long type argument lists in the tables are abbreviated to `<...>`.
- `FieldListeners` and `FieldLikeMeta` are not covered by this skill.

## Related

- [FieldApiOptions](./interfaces-FieldApiOptions.md)
- [FieldValidators](./interfaces-FieldValidators.md)
- [Listeners](../guides/listeners.md)
