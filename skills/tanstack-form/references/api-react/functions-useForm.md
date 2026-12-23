---
source: https://tanstack.com/form/latest/docs/framework/react/reference/functions/useForm
---

# useForm

A custom React hook that returns an extended instance of the `FormApi` class, encapsulating the APIs needed to manage form state, handle submissions, and interact with form fields.

## Signature / Usage

```ts
function useForm<TFormData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TOnServer, TSubmitMeta>(opts?): ReactFormExtendedApi<TFormData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TOnServer, TSubmitMeta>;
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `opts` (optional) | `FormOptions<...>` | Form options |
| returns | `ReactFormExtendedApi<...>` | Extended `FormApi` instance |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/reference/functions/useForm.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- `ReactFormExtendedApi` is not covered by this skill; its React components such as `form.Field` and `form.Subscribe` are shown in the guides.
- The type parameters (`TFormData`, the validator parameters `TOnMount` to `TOnServer`, `TSubmitMeta`) are inferred and not listed one by one.

## Related

- [FormApi](../api-core/classes-FormApi.md)
- [FormOptions](../api-core/interfaces-FormOptions.md)
- [Basic Concepts](../guides/basic-concepts.md)
