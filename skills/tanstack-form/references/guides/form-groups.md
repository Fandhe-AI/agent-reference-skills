---
source: https://tanstack.com/form/latest/docs/framework/react/guides/form-groups
---

# Form Groups

`form.FormGroup` builds sub-forms, such as the steps of a multi-stage form, without creating separate forms.

## Signature / Usage

```tsx
const form = useForm({
    defaultValues: {
        step1: {
            name: ""
        },
        step2: {
            age: 0
        }
    }
})

return (
    <form.FormGroup
        name="step1"
        children={group => (
            // `group` here has all of the form-like methods you'd expect like `deleteField` or `insertFieldValue`
            // ...
        )}
    />
)
```

Pair it with external state to render one step at a time:

```tsx
const [step, setStep] = useState(0)
const form = useForm({
    defaultValues: {
        step1: {
            name: ""
        },
        step2: {
            age: 0
        }
    }
})

return (
    <>
        {step === 0 ? <form.FormGroup
            name="step1"
            onGroupSubmit={() => {
                // We can move the step forward when validation passes
                setStep(step + 1)
            }}
            onGroupSubmitInvalid={() => {
                // Or handle invalid submissions, just like a top-level form
            }}
            onSubmitMeta={{} as SomeType}
            children={group => (
                // Use `group.handleSubmit()` to submit the sub-form, but not the parent form
                // ...
            )}
        /> : null }
        {step === 1 ? <form.FormGroup
            name="step2"
            children={group => (
                // Then, use `form.handleSubmit()` to submit the entire form
                // ...
            )}
        /> : null }
    </>
)
```

### Group validation

```tsx
<form.FormGroup
  name="step1"
  validators={{ onChange: () => 'Error' }}
  children={(group) => {
    group.state.meta.errorMap // {onChange: "Error" | undefined}
    group.state.meta.errors // ("Error")[]
  }}
/>
```

A group validator can set errors on sub-fields:

```tsx
<form.FormGroup
  name="step1"
  validators={{
    onChange: ({ value, groupApi }) => ({
      group: value.name === 'error' ? 'Group error' : undefined,
      fields: {
        // Must use the name of the field relative to the FormGroup as the error key,
        // to stay consistent with how standard schema works with form groups
        name: value.name === 'error' ? 'Field error' : undefined,
      },
    }),
  }}
/>
```

A group also accepts a Standard Schema:

```tsx
<form.FormGroup
  name="step1"
  validators={{
    onChange: z.object({
      name: z.string().min(2),
    }),
  }}
/>
```

Compose the step schemas into the form schema:

```
const step1Schema = z.object({
    name: z.string().min(2)
})

const schema = z.object({
    step1: step1Schema,
    step2: step2Schema
})
```

### Dynamic group validation

Pass the step's schema to the group itself:

```tsx
<form.FormGroup validators={{ onDynamic: step1Schema }} />
```

## Options / Props

| Name | Description |
| --- | --- |
| `onGroupSubmit` | Called when the group passes validation on `group.handleSubmit()` |
| `onGroupSubmitInvalid` | Called on an invalid group submission |
| `onSubmitMeta` | Submission metadata for the group |
| `group.state.value` | The group's value |
| `group.state.meta.isFieldsValid` | Field-level validators have no errors |
| `group.state.meta.isGroupValid` | Group-level validators have no errors |
| `group.state.meta.isValid` | Both of the above |
| `group.state.meta.isSubmitting` | The group is being submitted |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/form-groups.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- `group.handleSubmit()` submits the sub-form only; use `form.handleSubmit()` to submit the whole form.
- Error keys returned by a group validator are field names **relative to the group**, matching how Standard Schema works with form groups. Reusing `step1Schema` in the parent schema still flags errors if the group is bypassed.
- Do not rely on the `onDynamic` validator given to `useForm` for a group: it does not run when a sub-form is submitted. A group uses `group.submissionAttempts` to decide which mode applies before and after submission.

## Related

- [Form Composition](./form-composition.md)
- [Dynamic Validation](./dynamic-validation.md)
