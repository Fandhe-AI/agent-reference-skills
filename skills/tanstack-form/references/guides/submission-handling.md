---
source: https://tanstack.com/form/latest/docs/framework/react/guides/submission-handling
---

# Submission Handling

Pass extra data to `onSubmit` with `onSubmitMeta`, and transform values with a Standard Schema at submit time.

## Signature / Usage

### Submission metadata

```tsx
import { useForm } from '@tanstack/react-form'

type FormMeta = {
  submitAction: 'continue' | 'backToMenu' | null
}

// Metadata is not required to call form.handleSubmit().
// Specify what values to use as default if no meta is passed
const defaultMeta: FormMeta = {
  submitAction: null,
}

function App() {
  const form = useForm({
    defaultValues: {
      data: '',
    },
    // Define what meta values to expect on submission
    onSubmitMeta: defaultMeta,
    onSubmit: async ({ value, meta }) => {
      // Do something with the values passed via handleSubmit
      console.log(`Selected action - ${meta.submitAction}`, value)
    },
  })

  return (
    <form
      onSubmit={(e) => {
        e.preventDefault()
        e.stopPropagation()
      }}
    >
      {/* ... */}
      <button
        type="submit"
        // Overwrites the default specified in onSubmitMeta
        onClick={() => form.handleSubmit({ submitAction: 'continue' })}
      >
        Submit and continue
      </button>
      <button
        type="submit"
        onClick={() => form.handleSubmit({ submitAction: 'backToMenu' })}
      >
        Submit and back to menu
      </button>
    </form>
  )
}
```

### Transforming values

```tsx
const schema = z.object({
  age: z.string().transform((age) => Number(age)),
})

// Tanstack Form uses the input type of Standard Schemas
const defaultValues: z.input<typeof schema> = {
  age: '13',
}

const form = useForm({
  defaultValues,
  validators: {
    onChange: schema,
  },
  onSubmit: ({ value }) => {
    const inputAge: string = value.age
    // Pass it through the schema to get the transformed value
    const result = schema.parse(value)
    const outputAge: number = result.age
  },
})
```

## Options / Props

| Option | Description |
| --- | --- |
| `onSubmitMeta` | Default metadata, and its type, passed to `onSubmit` as `meta` |
| `onSubmit` | Receives `{ value, meta }` |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/submission-handling.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- `form.handleSubmit()` without arguments uses the default from `onSubmitMeta`.
- `onSubmit` always receives the schema's **input** data. Parse it with the schema inside `onSubmit` to get the output.

## Related

- [Validation](./validation.md)
- [Form Groups](./form-groups.md)
