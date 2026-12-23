---
source: https://tanstack.com/form/latest/docs/reference/interfaces/FormOptions
---

# FormOptions

An object representing the options for a form.

## Signature / Usage

Shared form options:

Snippet taken from https://tanstack.com/form/latest/docs/framework/react/guides/basic-concepts

```tsx
interface User {
  firstName: string
  lastName: string
  hobbies: Array<string>
}
const defaultUser: User = { firstName: '', lastName: '', hobbies: [] }

const formOpts = formOptions({
  defaultValues: defaultUser,
})
```

## Options / Props

### Properties

| Name | Type | Description |
| --- | --- | --- |
| `defaultValues` (optional) | `TFormData` | Initial values of the form. Inherited from `BaseFormOptions`. |
| `defaultState` (optional) | `Partial<FormState<...>>` | The default state of the form. |
| `formId` (optional) | `string` | The form name, used for devtools and identification. |
| `validators` (optional) | `FormValidators<...>` | Validators of the form. |
| `validationLogic` (optional) | `ValidationLogicFn` | — |
| `asyncAlways` (optional) | `boolean` | If true, always run async validation, even when sync validation has produced an error. |
| `asyncDebounceMs` (optional) | `number` | Delay in milliseconds before firing off an async action. |
| `canSubmitWhenInvalid` (optional) | `boolean` | If true, `canSubmit` remains true regardless of validation errors. |
| `listeners` (optional) | `FormListeners<...>` | Form-level listeners. |
| `onSubmit` (optional) | `(props: { value, formApi, meta }) => any` | Called when a valid form is submitted; may return a promise. |
| `onSubmitInvalid` (optional) | `(props: { value, formApi, meta }) => void` | Called when the user tries to submit an invalid form. |
| `onSubmitMeta` (optional) | `TSubmitMeta` | Data passed from the `handleSubmit` call to the `onSubmit` props. Inherited from `BaseFormOptions`. |
| `transform` (optional) | `(data: unknown) => unknown` | — |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/reference/interfaces/FormOptions.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/basic-concepts.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- The official reference shows no full signature for this interface, only one fragment per property; the example above comes from the guide.
- The validator type parameters (`TOnMount`, `TOnChange`, `TOnChangeAsync`, `TOnBlur`, `TOnBlurAsync`, `TOnSubmit`, `TOnSubmitAsync`, `TOnDynamic`, `TOnDynamicAsync`, `TOnServer`) follow `TFormData`; they are inferred and not listed one by one.
- Long type argument lists in the tables are abbreviated to `<...>`.
- `FormState` and `FormListeners` are not covered by this skill.

## Related

- [formOptions](./functions-formOptions.md)
- [useForm](../api-react/functions-useForm.md)
- [FormValidators](./interfaces-FormValidators.md)
