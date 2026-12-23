---
source: https://tanstack.com/form/latest/docs/reference/functions/formOptions
---

# formOptions

Declares form options once so that they can be shared between `useForm` calls and keep their types.

## Signature / Usage

```ts
function formOptions<TOptions, TFormData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TOnServer, TSubmitMeta>(defaultOpts): TOptions;
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `defaultOpts` | `Partial<FormOptions<...>> & TOptions` | Form options to share |
| returns | `TOptions` | The options, with the inferred type of the argument |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/reference/functions/formOptions.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- The type parameters (`TOptions`, `TFormData`, the validator parameters `TOnMount` to `TOnServer`, and `TSubmitMeta`) mirror those of `FormOptions` and are inferred; they are not listed here.

## Related

- [FormOptions](./interfaces-FormOptions.md)
- [Basic Concepts](../guides/basic-concepts.md)
