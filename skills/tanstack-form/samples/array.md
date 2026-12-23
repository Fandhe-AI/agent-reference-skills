---
source: https://github.com/TanStack/form/tree/@tanstack/react-form@1.33.6/examples/react/array
---

# Array field

A `mode="array"` field with `pushValue` and nested sub-fields.

## Signature / Usage

`src/index.tsx`:

```tsx
import * as React from 'react'
import { createRoot } from 'react-dom/client'

import { TanStackDevtools } from '@tanstack/react-devtools'
import { formDevtoolsPlugin } from '@tanstack/react-form-devtools'
import { useForm } from '@tanstack/react-form'

interface Person {
  name: string
  age: number
}

const defaultPeople: { people: Array<Person> } = { people: [] }

function App() {
  const form = useForm({
    defaultValues: defaultPeople,
    onSubmit({ value }) {
      alert(JSON.stringify(value))
    },
  })

  return (
    <div>
      <form
        onSubmit={(e) => {
          e.preventDefault()
          e.stopPropagation()
          form.handleSubmit()
        }}
      >
        <form.Field name="people" mode="array">
          {(field) => {
            return (
              <div>
                {field.state.value.map((_, i) => {
                  return (
                    <form.Field key={i} name={`people[${i}].name`}>
                      {(subField) => {
                        return (
                          <div>
                            <label>
                              <div>Name for person {i}</div>
                              <input
                                value={subField.state.value}
                                onChange={(e) =>
                                  subField.handleChange(e.target.value)
                                }
                              />
                            </label>
                          </div>
                        )
                      }}
                    </form.Field>
                  )
                })}
                <button
                  onClick={() => field.pushValue({ name: '', age: 0 })}
                  type="button"
                >
                  Add person
                </button>
              </div>
            )
          }}
        </form.Field>
        <form.Subscribe
          selector={(state) => [state.canSubmit, state.isSubmitting]}
          children={([canSubmit, isSubmitting]) => (
            <button type="submit" disabled={!canSubmit}>
              {isSubmitting ? '...' : 'Submit'}
            </button>
          )}
        />
      </form>
    </div>
  )
}
```

## Notes

- Source: https://github.com/TanStack/form/tree/@tanstack/react-form@1.33.6/examples/react/array (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- The `createRoot` call that mounts `App` with the TanStack Devtools plugin is omitted; its imports remain in the code.
- The submitted value is shown with `alert`; replace it with real submission logic.

## Related

- [Arrays](../references/guides/arrays.md)
- [FieldApi](../references/api-core/classes-FieldApi.md)
