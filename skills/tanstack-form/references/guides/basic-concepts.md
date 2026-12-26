---
source: https://tanstack.com/form/latest/docs/framework/react/guides/basic-concepts
---

# Basic Concepts

Core terms of `@tanstack/react-form`: form options, form instance, field, field state, validation, reactivity, listeners, and array fields.

## Signature / Usage

### Form options and form instance

`formOptions` creates options that several forms can share.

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

```tsx
const form = useForm({
  ...formOpts,
  onSubmit: async ({ value }) => {
    // Do something with form data
    console.log(value)
  },
})
```

`useForm` also works without `formOptions`; pass `defaultValues` and `onSubmit` to it directly.

### Field

`form.Field` takes a `name` that matches a key of the default values and a `children` render prop that receives the `field` object.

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

If your linter rejects `children` as a prop, allow functions in the rule (ESLint):

```json
  "rules": {
    "react/no-children-prop": [
      true,
      {
        "allowFunctions": true
      }
    ],
  }
```

### Field state

```ts
const {
  value,
  meta: { errors, isValidating },
} = field.state
```

```ts
const { isDefaultValue, isTouched } = field.state.meta

// The following line will re-create the non-persistent `dirty` functionality.
const nonPersistentIsDirty = !isDefaultValue
```

### Validation

Validators go in the `validators` prop.

```tsx
<form.Field
  name="firstName"
  validators={{
    onChange: ({ value }) =>
      !value
        ? 'A first name is required'
        : value.length < 3
          ? 'First name must be at least 3 characters'
          : undefined,
    onChangeAsync: async ({ value }) => {
      await new Promise((resolve) => setTimeout(resolve, 1000))
      return value.includes('error') && 'No "error" allowed in first name'
    },
  }}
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

A [Standard Schema](https://github.com/standard-schema/standard-schema) can be passed as a form or field validator.

```tsx
import { z } from 'zod'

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

### Reactivity

```tsx
import { useSelector } from '@tanstack/react-form'

const firstName = useSelector(form.store, (state) => state.values.firstName)
//...
<form.Subscribe
  selector={(state) => [state.canSubmit, state.isSubmitting]}
  children={([canSubmit, isSubmitting]) => (
    <button type="submit" disabled={!canSubmit}>
      {isSubmitting ? '...' : 'Submit'}
    </button>
  )}
/>
```

Always pass a selector to `useSelector`:

```tsx
import { useSelector } from '@tanstack/react-form'

// Correct use
const firstName = useSelector(form.store, (state) => state.values.firstName)
const errors = useSelector(form.store, (state) => state.errorMap)
// Incorrect use
const store = useSelector(form.store)
```

### Listeners

```tsx
<form.Field
  name="country"
  listeners={{
    onChange: ({ value }) => {
      console.log(`Country changed to: ${value}, resetting province`)
      form.setFieldValue('province', '')
    },
  }}
/>
```

### Array fields

```tsx
<form.Field
  name="hobbies"
  mode="array"
  children={(hobbiesField) => (
    <div>
      Hobbies
      <div>
        {!hobbiesField.state.value.length
          ? 'No hobbies found.'
          : hobbiesField.state.value.map((_, i) => (
              <div key={i}>
                <form.Field
                  name={`hobbies[${i}].name`}
                  children={(field) => {
                    return (
                      <div>
                        <label htmlFor={field.name}>Name:</label>
                        <input
                          id={field.name}
                          name={field.name}
                          value={field.state.value}
                          onBlur={field.handleBlur}
                          onChange={(e) => field.handleChange(e.target.value)}
                        />
                        <button
                          type="button"
                          onClick={() => hobbiesField.removeValue(i)}
                        >
                          X
                        </button>
                        <FieldInfo field={field} />
                      </div>
                    )
                  }}
                />
                <form.Field
                  name={`hobbies[${i}].description`}
                  children={(field) => {
                    return (
                      <div>
                        <label htmlFor={field.name}>Description:</label>
                        <input
                          id={field.name}
                          name={field.name}
                          value={field.state.value}
                          onBlur={field.handleBlur}
                          onChange={(e) => field.handleChange(e.target.value)}
                        />
                        <FieldInfo field={field} />
                      </div>
                    )
                  }}
                />
              </div>
            ))}
      </div>
      <button
        type="button"
        onClick={() =>
          hobbiesField.pushValue({
            name: '',
            description: '',
            yearsOfExperience: 0,
          })
        }
      >
        Add hobby
      </button>
    </div>
  )}
/>
```

### Reset buttons

A `type="reset"` button must call `event.preventDefault()`, otherwise the native reset can restore form elements (especially `<select>`) to their initial HTML values.

```tsx
<button
  type="reset"
  onClick={(event) => {
    event.preventDefault()
    form.reset()
  }}
>
  Reset
</button>
```

Alternatively, use `<button type="button">` and call `form.reset()`.

## Options / Props

| Field meta | Description |
| --- | --- |
| `isTouched` | `true` once the user changes or blurs the field |
| `isDirty` | `true` once the value is changed, even if it is reverted to the default; opposite of `isPristine` |
| `isPristine` | `true` until the user changes the value; opposite of `isDirty` |
| `isBlurred` | `true` once the field loses focus |
| `isDefaultValue` | `true` when the current value is the default value |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/basic-concepts.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Source (the Yup promise note): https://github.com/TanStack/form/blob/2b46221c71ecb8585596d75353ce1d7f63461d8d/docs/framework/react/guides/validation.md (commit 2b46221, added after the 1.33.6 tag; retrieved 2026-12-26)
- The official text says there are "four states" in the metadata and then lists the five above.
- The dirty state is persistent (as in Angular forms and Vue FormKit): a field stays dirty after being reverted. React Hook Form, Formik, and Final Form use a non-persistent model; `!isDefaultValue` recreates it.
- Array fields are created with `mode="array"` and offer `pushValue`, `removeValue`, `swapValues`, `moveValue`, `insertValue`, `replaceValue`, and `clearValues`.
- The `hobbies` items are typed as `string` in the form options example, while the array example pushes objects. The official code is kept as is.
- Supported Standard Schema libraries: Zod 3.24.0+, Valibot 1.0.0+, ArkType 2.1.20+, Yup 1.7.0+.
- A Yup schema returns a promise even with synchronous rules, so pass it to an async validator such as `onChangeAsync` (see [Validation](./validation.md)).
- Using the `useField` hook for reactivity is discouraged; it is meant to be used carefully inside `form.Field`. Use `useSelector(form.store, ...)` instead.
- `useForm`, `Field`, and `useField` are TanStack Form APIs; `react-hook-form` is a different library.

## Related

- [Validation](./validation.md)
- [Reactivity](./reactivity.md)
- [Listeners](./listeners.md)
- [Arrays](./arrays.md)
