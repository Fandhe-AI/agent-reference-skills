---
source: https://github.com/TanStack/form/tree/@tanstack/react-form@1.33.6/examples/react/tanstack-start
---

# TanStack Start

Server validation with a server function, merged back into the client form.

## Signature / Usage

`src/utils/form-isomorphic.ts`:

```ts
import { formOptions } from '@tanstack/react-form-start'

export const formOpts = formOptions({
  defaultValues: {
    firstName: '',
    age: 0,
  },
})
```

`src/utils/form.tsx`:

```tsx
import { createServerFn } from '@tanstack/react-start'
import {
  ServerValidateError,
  createServerValidate,
  getFormData,
} from '@tanstack/react-form-start'
import { setResponseStatus } from '@tanstack/react-start/server'
import { formOpts } from './form-isomorphic'

const serverValidate = createServerValidate({
  ...formOpts,
  onServerValidate: ({ value }) => {
    if (value.age < 12) {
      return 'Server validation: You must be at least 12 to sign up'
    }
  },
})

export const handleForm = createServerFn({ method: 'POST' })
  .validator((data: unknown) => {
    if (!(data instanceof FormData)) {
      throw new Error('Invalid form data')
    }
    return data
  })
  .handler(async (ctx) => {
    try {
      const validatedData = await serverValidate(ctx.data)
      console.log('validatedData', validatedData)
    } catch (e) {
      if (e instanceof ServerValidateError) {
        // Log form errors or do any other logic here
        return e.response
      }

      setResponseStatus(500)
      return 'There was an internal error'
    }

    return 'Form has validated successfully'
  })

export const getFormDataFromServer = createServerFn({ method: 'GET' }).handler(
  async () => {
    return getFormData()
  },
)
```

`src/routes/index.tsx`:

```tsx
import { createFileRoute } from '@tanstack/react-router'
import { mergeForm, useForm, useTransform } from '@tanstack/react-form-start'
import { useStore } from '@tanstack/react-store'
import { getFormDataFromServer, handleForm } from 'src/utils/form'
import { formOpts } from 'src/utils/form-isomorphic'

export const Route = createFileRoute('/')({
  component: Home,
  loader: async () => ({
    state: await getFormDataFromServer(),
  }),
})

function Home() {
  const { state } = Route.useLoaderData()

  const form = useForm({
    ...formOpts,
    transform: useTransform((baseForm) => mergeForm(baseForm, state), [state]),
  })

  const formErrors = useStore(form.store, (formState) => formState.errors)

  return (
    <form action={handleForm.url} method="post" encType={'multipart/form-data'}>
      {formErrors.map((error) => (
        <p key={error as never as string}>{error}</p>
      ))}

      <form.Field
        name="age"
        validators={{
          onChange: ({ value }) =>
            value < 8 ? 'Client validation: You must be at least 8' : undefined,
        }}
      >
        {(field) => {
          return (
            <div>
              <input
                name="age"
                type="number"
                value={field.state.value}
                onChange={(e) => field.handleChange(e.target.valueAsNumber)}
              />
              {field.state.meta.errors.map((error) => (
                <p key={error as string}>{error}</p>
              ))}
            </div>
          )
        }}
      </form.Field>
      <form.Subscribe
        selector={(formState) => [formState.canSubmit, formState.isSubmitting]}
      >
        {([canSubmit, isSubmitting]) => (
          <button type="submit" disabled={!canSubmit}>
            {isSubmitting ? '...' : 'Submit'}
          </button>
        )}
      </form.Subscribe>
    </form>
  )
}
```

## Notes

- Source: https://github.com/TanStack/form/tree/@tanstack/react-form@1.33.6/examples/react/tanstack-start (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Client validators do not replace `onServerValidate`: keep the server-side check.
- The example reads the store with `useStore` from `@tanstack/react-store`, a deprecated alias; `useSelector` is recommended and is what the SSR guide uses.
- The server handler logs the validated data; do not log form data in production.
- Router setup files and `__root.tsx` are omitted.

## Related

- [SSR and meta-frameworks](../references/guides/ssr.md)
- [mergeForm](../references/api-core/functions-mergeForm.md)
