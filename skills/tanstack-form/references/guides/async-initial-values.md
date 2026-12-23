---
source: https://tanstack.com/form/latest/docs/framework/react/guides/async-initial-values
---

# Async Initial Values

Use data fetched from an API as the initial values of a form, with TanStack Query handling loading, errors, and caching.

## Signature / Usage

```tsx
import { useForm } from '@tanstack/react-form'
import { useQuery } from '@tanstack/react-query'

export default function App() {
  const {data, isLoading} = useQuery({
    queryKey: ['data'],
    queryFn: async () => {
      await new Promise((resolve) => setTimeout(resolve, 1000))
      return {firstName: 'FirstName', lastName: "LastName"}
    }
  })

  const form = useForm({
    defaultValues: {
      firstName: data?.firstName ?? '',
      lastName: data?.lastName ?? '',
    },
    onSubmit: async ({ value }) => {
      // Do something with form data
      console.log(value)
    },
  })

  if (isLoading) return <p>Loading...</p>

  return (
    // ...
  )
}
```

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/async-initial-values.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- The form is rendered only after `isLoading` is false, so it shows the fetched values as initial values.
- TanStack Query is a separate library; see the `tanstack-query` skill.
- The example logs the submitted values with `console.log`; avoid logging form values in production.

## Related

- [Basic Concepts](./basic-concepts.md)
- [Submission Handling](./submission-handling.md)
