---
source: https://tanstack.com/form/latest/docs/framework/react/guides/validation
---

# Validation

Control when validation runs (change, blur, submit, mount), at which level (field or form), and whether it is synchronous or asynchronous.

## Signature / Usage

### Field validators

A validator receives `{ value, fieldApi }` and returns an error or `undefined`.

```tsx
<form.Field
  name="age"
  validators={{
    onChange: ({ value }) =>
      value < 13 ? 'You must be 13 to make an account' : undefined,
  }}
>
  {(field) => (
    <>
      <label htmlFor={field.name}>Age:</label>
      <input
        id={field.name}
        name={field.name}
        value={field.state.value}
        type="number"
        onChange={(e) => field.handleChange(e.target.valueAsNumber)}
      />
      {!field.state.meta.isValid && (
        <em role="alert">{field.state.meta.errors.join(', ')}</em>
      )}
    </>
  )}
</form.Field>
```

Different checks can run at different times on the same field (`field.handleBlur` must be wired for `onBlur`):

```tsx
<form.Field
  name="age"
  validators={{
    onChange: ({ value }) =>
      value < 13 ? 'You must be 13 to make an account' : undefined,
    onBlur: ({ value }) => (value < 0 ? 'Invalid value' : undefined),
  }}
>
  {(field) => (
    <>
      <label htmlFor={field.name}>Age:</label>
      <input
        id={field.name}
        name={field.name}
        value={field.state.value}
        type="number"
        // Listen to the onBlur event on the field
        onBlur={field.handleBlur}
        // We always need to implement onChange, so that TanStack Form receives the changes
        onChange={(e) => field.handleChange(e.target.valueAsNumber)}
      />
      {!field.state.meta.isValid && (
        <em role="alert">{field.state.meta.errors.join(', ')}</em>
      )}
    </>
  )}
</form.Field>
```

### Displaying errors

`errors` collects the current errors; `errorMap` keys them by validator. Both use the validator's return type.

Adapted (not in the official docs): the condition compares with `false`, so the message is hidden when there is no error.

```tsx
<form.Field
  name="age"
  validators={{
    onChange: ({ value }) => (value < 13 ? { isOldEnough: false } : undefined),
  }}
>
  {(field) => (
    <>
      {/* ... */}
      {/* errorMap.onChange is type `{isOldEnough: false} | undefined` */}
      {/* meta.errors is type `Array<{isOldEnough: false} | undefined>` */}
      {field.state.meta.errorMap['onChange']?.isOldEnough === false ? (
        <em>The user is not old enough</em>
      ) : null}
    </>
  )}
</form.Field>
```

### Form-level validators

```tsx
export default function App() {
  const form = useForm({
    defaultValues: {
      age: 0,
    },
    onSubmit: async ({ value }) => {
      console.log(value)
    },
    validators: {
      // Add validators to the form the same way you would add them to a field
      onChange({ value }) {
        if (value.age < 13) {
          return 'Must be 13 or older to sign'
        }
        return undefined
      },
    },
  })

  // Subscribe to the form's `errorMap` so that updates to it will cause re-renders
  // Alternatively, you can use `form.Subscribe`
  const formErrorMap = useSelector(form.store, (state) => state.errorMap)

  return (
    <div>
      {/* ... */}
      {formErrorMap.onChange ? (
        <div>
          <em>There was an error on the form: {formErrorMap.onChange}</em>
        </div>
      ) : null}
      {/* ... */}
    </div>
  )
}
```

With a Standard Schema validator, `errorMap.onChange` is instead a record of issue arrays keyed by field name.

### Setting field errors from form validators

```tsx
export default function App() {
  const form = useForm({
    defaultValues: {
      age: 0,
      socials: [],
      details: {
        email: '',
      },
    },
    validators: {
      onSubmitAsync: async ({ value }) => {
        // Validate the value on the server
        const hasErrors = await verifyDataOnServer(value)
        if (hasErrors) {
          return {
            form: 'Invalid data', // The `form` key is optional
            fields: {
              age: 'Must be 13 or older to sign',
              // Set errors on nested fields with the field's name
              'socials[0].url': 'The provided URL does not exist',
              'details.email': 'An email is required',
            },
          }
        }

        return null
      },
    },
  })

  return (
    <div>
      <form
        onSubmit={(e) => {
          e.preventDefault()
          e.stopPropagation()
          void form.handleSubmit()
        }}
      >
        <form.Field name="age">
          {(field) => (
            <>
              <label htmlFor={field.name}>Age:</label>
              <input
                id={field.name}
                name={field.name}
                value={field.state.value}
                type="number"
                onChange={(e) => field.handleChange(e.target.valueAsNumber)}
              />
              {!field.state.meta.isValid && (
                <em role="alert">{field.state.meta.errors.join(', ')}</em>
              )}
            </>
          )}
        </form.Field>
        <form.Subscribe
          selector={(state) => [state.errorMap]}
          children={([errorMap]) =>
            errorMap.onSubmit ? (
              <div>
                <em>There was an error on the form: {errorMap.onSubmit}</em>
              </div>
            ) : null
          }
        />
        {/*...*/}
      </form>
    </div>
  )
}
```

### Asynchronous validation and debouncing

```tsx
<form.Field
  name="age"
  validators={{
    onBlur: ({ value }) => (value < 13 ? 'You must be at least 13' : undefined),
    onBlurAsync: async ({ value }) => {
      const currentAge = await fetchCurrentAgeOnProfile()
      return value < currentAge ? 'You can only increase the age' : undefined
    },
  }}
>
  {(field) => (
    <>
      <label htmlFor={field.name}>Age:</label>
      <input
        id={field.name}
        name={field.name}
        value={field.state.value}
        type="number"
        onBlur={field.handleBlur}
        onChange={(e) => field.handleChange(e.target.valueAsNumber)}
      />
      {!field.state.meta.isValid && (
        <em role="alert">{field.state.meta.errors.join(', ')}</em>
      )}
    </>
  )}
</form.Field>
```

```tsx
<form.Field
  name="age"
  asyncDebounceMs={500}
  validators={{
    onChangeAsyncDebounceMs: 1500,
    onChangeAsync: async ({ value }) => {
      // ...
    },
    onBlurAsync: async ({ value }) => {
      // ...
    },
  }}
  children={(field) => {
    return <>{/* ... */}</>
  }}
/>
```

### Schema libraries

```tsx
const userSchema = z.object({
  age: z.number().gte(13, 'You must be 13 to make an account'),
})

function App() {
  const form = useForm({
    defaultValues: {
      age: 0,
    },
    validators: {
      onChange: userSchema,
    },
  })
  return (
    <div>
      <form.Field
        name="age"
        children={(field) => {
          return <>{/* ... */}</>
        }}
      />
    </div>
  )
}
```

> [!IMPORTANT]
> If your Standard Schema validator returns a promise, pass the schema to an async validator such as `onChangeAsync` or `onBlurAsync`.
>
> **Using Yup?** Its Standard Schema validator returns a promise even when all validation rules are synchronous. Passing it to `onChange` throws `async function passed to sync validator`.

Sync and async schemas can be combined on a field:

```tsx
<form.Field
  name="age"
  validators={{
    onChange: z.number().gte(13, 'You must be 13 to make an account'),
    onChangeAsyncDebounceMs: 500,
    onChangeAsync: z.number().refine(
      async (value) => {
        const currentAge = await fetchCurrentAgeOnProfile()
        return value >= currentAge
      },
      {
        message: 'You can only increase the age',
      },
    ),
  }}
  children={(field) => {
    return <>{/* ... */}</>
  }}
/>
```

A schema can also be applied inside a callback validator with `fieldApi.parseValueWithSchema(schema)`, which returns the errors, if any.

### Preventing invalid submission

```tsx
const form = useForm(/* ... */)

return (
  /* ... */

  // Dynamic submit button
  <form.Subscribe
    selector={(state) => [state.canSubmit, state.isSubmitting]}
    children={([canSubmit, isSubmitting]) => (
      <button type="submit" disabled={!canSubmit}>
        {isSubmitting ? '...' : 'Submit'}
      </button>
    )}
  />
)
```

## Options / Props

| Option | Description |
| --- | --- |
| `validators.onChange` / `onBlur` / `onSubmit` | Synchronous validators, on a field or on the form |
| `validators.onChangeAsync` / `onBlurAsync` / `onSubmitAsync` | Asynchronous validators |
| `asyncAlways` | Run the async validator even when the sync one fails |
| `asyncDebounceMs` | Debounce every async validator |
| `onChangeAsyncDebounceMs` | Debounce override for `onChangeAsync` |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/validation.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/packages/form-core/src/FieldApi.ts (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Adapted: the official example tests `!errorMap['onChange']?.isOldEnough`, which is also true when there is no error, so the message would always show; it now tests `=== false`.
- Synchronous validators run first; the async one runs only if the sync one succeeds, unless `asyncAlways` is `true`.
- The official text says `onChangeAsync` runs "every 1500ms" and `onBlurAsync` every 500ms. These are debounce delays (the timer is cleared and restarted), not intervals.
- An error set on a field by a form validator can be overwritten by that field's own validator.
- Standard Schema libraries (Zod, Valibot, ArkType, Effect/Schema) are supported natively; use recent versions. Validation does not give you transformed values; see [Submission Handling](./submission-handling.md).
- Source (the Standard Schema promise note): https://github.com/TanStack/form/blob/2b46221c71ecb8585596d75353ce1d7f63461d8d/docs/framework/react/guides/validation.md (commit 2b46221, added after the 1.33.6 tag; the error is thrown by `packages/form-core/src/standardSchemaValidator.ts` in 1.33.6; retrieved 2026-12-26)
- Validators for `onChange` and `onBlur` also run on submit, and an invalid form is not submitted.
- `canSubmit` is `false` when a field is invalid and the form has been touched. To block submission before any interaction, use `!canSubmit || isPristine`. Disabled buttons are not accessible; prefer `aria-disabled`.
- Client-side validators do not replace server-side validation; see `onServerValidate` in [SSR](./ssr.md).
- These validator APIs belong to TanStack Form, not to `react-hook-form`.

## Related

- [Dynamic Validation](./dynamic-validation.md)
- [Custom Errors](./custom-errors.md)
- [Linked Fields](./linked-fields.md)
