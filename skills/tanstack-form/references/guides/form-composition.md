---
source: https://tanstack.com/form/latest/docs/framework/react/guides/form-composition
---

# Form Composition

Reduce boilerplate with custom form hooks (`createFormHook`), pre-bound components, `withForm`, and `withFieldGroup`.

## Signature / Usage

### Custom form hooks

`AppFormContext.tsx`:

```tsx
import { createFormHookContexts } from '@tanstack/react-form'

// export useFieldContext for use in your custom components
export const { fieldContext, formContext, useFieldContext } =
  createFormHookContexts()
```

`AppForm.tsx`:

Adapted (not in the official docs): `fieldContext` and `formContext` are imported from `./AppFormContext` instead of importing `createFormHookContexts`.

```tsx
import { createFormHook } from '@tanstack/react-form'
import { fieldContext, formContext } from './AppFormContext'

const { useAppForm } = createFormHook({
  fieldContext,
  formContext,
  // We'll learn more about these options later
  fieldComponents: {},
  formComponents: {},
})

function App() {
  const form = useAppForm({
    // Supports all useForm options
    defaultValues: {
      firstName: 'John',
      lastName: 'Doe',
    },
  })

  return <form.Field /> // ...
}
```

### Pre-bound field components

```tsx
import { useSelector } from '@tanstack/react-form'
import { useFieldContext } from './form-context.tsx'

export function TextField({ label }: { label: string }) {
  // The `Field` infers that it should have a `value` type of `string`
  const field = useFieldContext<string>()
  const errors = useSelector(field.store, (state) => state.meta.errors)
  return (
    <label>
      <span>{label}</span>
      <input
        value={field.state.value}
        onChange={(e) => field.handleChange(e.target.value)}
        onBlur={field.handleBlur}
      />
      {errors.length > 0 && <em role="alert">{errors.join(', ')}</em>}
    </label>
  )
}
```

Register the component in `fieldComponents` and render it with `<form.AppField name="firstName" children={(field) => <field.TextField label="First Name" />} />`, which provides the field context. A full setup, including form components, is shown under "Putting it all together" below.

### Extending a shared form hook

A form hook shipped by a shared package can be extended with `extendForm({ fieldComponents, formComponents })`, which returns a new `useAppForm` without changing the upstream one.

### Context as a last resort

When `form` cannot be passed as a prop, `createFormHook` also returns `useTypedAppFormContext`.

```ts
const { useAppForm, useTypedAppFormContext } = createFormHook({
  fieldContext,
  formContext,
  fieldComponents: {},
  formComponents: {},
})
```

### Reusing field groups with `withFieldGroup`

```tsx
const { useAppForm, withForm, withFieldGroup } = createFormHook({
  fieldComponents: {
    TextField,
    ErrorInfo,
  },
  formComponents: {
    SubscribeButton,
  },
  fieldContext,
  formContext,
})

type PasswordFields = {
  password: string
  confirm_password: string
}

// These default values are not used at runtime, but the keys are needed for mapping purposes.
// This allows you to spread `formOptions` without needing to redeclare it.
const defaultValues: PasswordFields = {
  password: '',
  confirm_password: '',
}

const FieldGroupPasswordFields = withFieldGroup({
  defaultValues,
  // You may also restrict the group to only use forms that implement this submit meta.
  // If none is provided, any form with the right defaultValues may use it.
  // onSubmitMeta: { action: '' }

  // Optional, but adds props to the `render` function in addition to `form`
  props: {
    // These props are set as default values for the `render` function
    title: 'Password',
  },
  // Internally, you will have access to a `group` instead of a `form`
  render: function Render({ group, title }) {
    // access reactive values using the group store
    const password = useSelector(group.store, (state) => state.values.password)
    // or the form itself
    const isSubmitting = useSelector(
      group.form.store,
      (state) => state.isSubmitting,
    )

    return (
      <div>
        <h2>{title}</h2>
        {/* Groups also have access to Field, Subscribe, Field, AppField and AppForm */}
        <group.AppField name="password">
          {(field) => <field.TextField label="Password" />}
        </group.AppField>
        <group.AppField
          name="confirm_password"
          validators={{
            onChangeListenTo: ['password'],
            onChange: ({ value, fieldApi }) => {
              // The form could be any values, so it is typed as 'unknown'
              const values: unknown = fieldApi.form.state.values
              // use the group methods instead
              if (value !== group.getFieldValue('password')) {
                return 'Passwords do not match'
              }
              return undefined
            },
          }}
        >
          {(field) => (
            <div>
              <field.TextField label="Confirm Password" />
              <field.ErrorInfo />
            </div>
          )}
        </group.AppField>
      </div>
    )
  },
})
```

Use the group in any form that implements the default values. Pass the location of the fields as a string path in `fields`, including nested objects and array items:

```tsx
// You are allowed to extend the group fields as long as the
// existing properties remain unchanged
type Account = PasswordFields & {
  provider: string
  username: string
}

// You may nest the group fields wherever you want
type FormValues = {
  name: string
  age: number
  account_data: PasswordFields
  linked_accounts: Account[]
}

const defaultValues: FormValues = {
  name: '',
  age: 0,
  account_data: {
    password: '',
    confirm_password: '',
  },
  linked_accounts: [
    {
      provider: 'TanStack',
      username: '',
      password: '',
      confirm_password: '',
    },
  ],
}

function App() {
  const form = useAppForm({
    defaultValues,
    // If the group didn't specify an `onSubmitMeta` property,
    // the form may implement any meta it wants.
    // Otherwise, the meta must be defined and match.
    onSubmitMeta: { action: '' },
  })

  return (
    <form.AppForm>
      <FieldGroupPasswordFields
        form={form}
        // You must specify where the fields can be found
        fields="account_data"
        title="Passwords"
      />
      <form.Field name="linked_accounts" mode="array">
        {(field) =>
          field.state.value.map((account, i) => (
            <FieldGroupPasswordFields
              key={account.provider}
              form={form}
              // The fields may be in nested fields
              fields={`linked_accounts[${i}]`}
              title={account.provider}
            />
          ))
        }
      </form.Field>
    </form.AppForm>
  )
}
```

Field names can be mapped to other locations when the group is used:

```tsx
// To have an easier form, you can keep the fields on the top level
type FormValues = {
  name: string
  age: number
  password: string
  confirm_password: string
}

const defaultValues: FormValues = {
  name: '',
  age: 0,
  password: '',
  confirm_password: '',
}

function App() {
  const form = useAppForm({
    defaultValues,
  })

  return (
    <form.AppForm>
      <FieldGroupPasswordFields
        form={form}
        // You can map the fields to their equivalent deep key
        fields={{
          password: 'password',
          confirm_password: 'confirm_password',
          // or map them to differently named keys entirely
          // 'password': 'name'
        }}
        title="Passwords"
      />
    </form.AppForm>
  )
}
```

### Lazy loading components

`src/components/text-field.tsx` exports the component as default. Load it with `lazy`:

Adapted (not in the official docs): the import path is `text-field.tsx`, the file name used by the guide for this component.

```tsx
// src/hooks/form.ts
import { lazy } from 'react'
import { createFormHook } from '@tanstack/react-form'

const TextField = lazy(() => import('../components/text-field.tsx'))

const { useAppForm, withForm } = createFormHook({
  fieldContext,
  formContext,
  fieldComponents: {
    TextField,
  },
  formComponents: {},
})
```

```tsx
// src/App.tsx
import { Suspense } from 'react'
import { PeoplePage } from './features/people/form.tsx'

export default function App() {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <PeoplePage />
    </Suspense>
  )
}
```

### Putting it all together

```tsx
// /src/hooks/form.ts, to be used across the entire app
const { fieldContext, useFieldContext, formContext, useFormContext } =
  createFormHookContexts()

function TextField({ label }: { label: string }) {
  const field = useFieldContext<string>()
  return (
    <label>
      <span>{label}</span>
      <input
        value={field.state.value}
        onChange={(e) => field.handleChange(e.target.value)}
      />
    </label>
  )
}

function SubscribeButton({ label }: { label: string }) {
  const form = useFormContext()
  return (
    <form.Subscribe selector={(state) => state.isSubmitting}>
      {(isSubmitting) => <button disabled={isSubmitting}>{label}</button>}
    </form.Subscribe>
  )
}

const { useAppForm, withForm } = createFormHook({
  fieldComponents: {
    TextField,
  },
  formComponents: {
    SubscribeButton,
  },
  fieldContext,
  formContext,
})

// /src/features/people/shared-form.ts, to be used across `people` features
const formOpts = formOptions({
  defaultValues: {
    firstName: 'John',
    lastName: 'Doe',
  },
})

// /src/features/people/nested-form.ts, to be used in the `people` page
const ChildForm = withForm({
  ...formOpts,
  // Optional, but adds props to the `render` function outside of `form`
  props: {
    title: 'Child Form',
  },
  render: ({ form, title }) => {
    return (
      <div>
        <p>{title}</p>
        <form.AppField
          name="firstName"
          children={(field) => <field.TextField label="First Name" />}
        />
        <form.AppForm>
          <form.SubscribeButton label="Submit" />
        </form.AppForm>
      </div>
    )
  },
})

// /src/features/people/page.ts
const Parent = () => {
  const form = useAppForm({
    ...formOpts,
  })

  return <ChildForm form={form} title={'Testing'} />
}
```

## Options / Props

| API | Description |
| --- | --- |
| `createFormHookContexts()` | Returns `fieldContext`, `formContext`, `useFieldContext`, `useFormContext` |
| `createFormHook(...)` | Takes the contexts, `fieldComponents`, and `formComponents`; returns `useAppForm`, `withForm`, and more |
| `form.AppField` | Like `form.Field`, and provides the field context |
| `form.AppForm` | Provides the form context to form components |
| `withForm` | Higher-order component for a part of a form; takes `defaultValues` (type-checking only), `props`, `render` |
| `withFieldGroup` | Reusable group of fields, placed with the `fields` prop |
| `createFieldMap(defaultValues)` | Builds an identity field mapping |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/form-composition.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Adapted: the official `AppForm.tsx` imports `createFormHookContexts` from `./AppFormContext` but passes undefined `fieldContext` and `formContext`; the two contexts exported by that file are imported instead.
- Adapted: the official lazy-loading example imports `../components/text-fields.tsx`, but the file it defines is `text-field.tsx`.
- The official `TextField` example imports `useFieldContext` from `./form-context.tsx`, although this page defines the contexts in `AppFormContext.tsx`; the code is kept as is, so point the import at the file that exports your contexts.
- `useFieldContext` must be the one exported by the same contexts that were given to `createFormHook`.
- Context values are static class instances with reactive properties, so providing them does not cause extra re-renders. Read meta such as `errors` with `useSelector` in field components.
- Extending with a component name that the parent already has is a TypeScript error. Limit chained extensions to 3-5 to keep TypeScript performance acceptable.
- The guide's FAQ recommends `render: function Render(...)` to avoid ESLint hook errors, while the "Putting it all together" example uses an arrow function. The official code is kept as is.
- Context-based access gives no warning when types do not match; use it only when `withForm` is not possible.
- With `withFieldGroup`, validators cannot be specified on the group definition, so field components must accept unknown error types. Mapping fields to other keys works only for objects.
- The examples omit some imports (for example `useSelector` and `formOptions`).

## Related

- [Basic Concepts](./basic-concepts.md)
- [Linked Fields](./linked-fields.md)
- [Reactivity](./reactivity.md)
