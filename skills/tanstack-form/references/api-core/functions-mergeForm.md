---
source: https://tanstack.com/form/latest/docs/reference/functions/mergeForm
---

# mergeForm

Merges a partial form state, for example state returned by a server, into a form instance.

## Signature / Usage

```ts
function mergeForm<TFormData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TOnServer, TSubmitMeta>(baseForm, state): FormApi<TFormData, TOnMount, TOnChange, TOnChangeAsync, TOnBlur, TOnBlurAsync, TOnSubmit, TOnSubmitAsync, TOnDynamic, TOnDynamicAsync, TOnServer, TSubmitMeta>;
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `baseForm` | `FormApi<...>` | — |
| `state` | `Partial<FormApi<...>["state"]>` | — |
| returns | `FormApi<...>` | — |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/reference/functions/mergeForm.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/packages/form-core/src/mergeForm.ts (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- The official reference has no description. In the pinned source, `mergeForm` deep-merges `state` into `baseForm.state` (mutating it in place) and returns the same `baseForm`; arrays are replaced, and the keys `__proto__`, `constructor`, and `prototype` are skipped.
- The type parameters mirror those of `FormApi` and are not listed here.

## Related

- [FormApi](./classes-FormApi.md)
- [SSR and meta-frameworks](../guides/ssr.md)
