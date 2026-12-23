---
source: https://github.com/TanStack/form/tree/@tanstack/react-form@1.33.6/examples/react/large-form
---

# Large form composition

A form split across files with `createFormHook`, `withForm`, `withFieldGroup`, and a lazily loaded field component.

## Signature / Usage

`src/features/people/shared-form.tsx`:

```tsx
import { formOptions } from '@tanstack/react-form'

export const peopleFormOpts = formOptions({
  defaultValues: {
    fullName: '',
    email: '',
    phone: '',
    address: {
      line1: '',
      line2: '',
      city: '',
      state: '',
      zip: '',
    },
    emergencyContact: {
      fullName: '',
      phone: '',
    },
  },
  validators: {
    onChangeAsync: async ({ value }) => {
      const errors = {
        fields: {},
      } as {
        fields: Record<string, string>
      }
      if (!value.fullName) {
        errors.fields.fullName = 'Full name is required'
      }
      if (!value.phone) {
        errors.fields.phone = 'Phone is required'
      }
      if (!value.emergencyContact.fullName) {
        errors.fields['emergencyContact.fullName'] =
          'Emergency contact full name is required'
      }
      if (!value.emergencyContact.phone) {
        errors.fields['emergencyContact.phone'] =
          'Emergency contact phone is required'
      }

      return errors
    },
  },
})
```

`src/hooks/form-context.tsx`:

```tsx
import { createFormHookContexts } from '@tanstack/react-form'

export const { fieldContext, useFieldContext, formContext, useFormContext } =
  createFormHookContexts()
```

`src/hooks/form.tsx`:

```tsx
import { createFormHook } from '@tanstack/react-form'
import { lazy } from 'react'
import { fieldContext, formContext, useFormContext } from './form-context.tsx'

const TextField = lazy(() => import('../components/text-fields.tsx'))

function SubscribeButton({ label }: { label: string }) {
  const form = useFormContext()
  return (
    <form.Subscribe selector={(state) => state.isSubmitting}>
      {(isSubmitting) => <button disabled={isSubmitting}>{label}</button>}
    </form.Subscribe>
  )
}

export const { useAppForm, withForm, withFieldGroup } = createFormHook({
  fieldComponents: {
    TextField,
  },
  formComponents: {
    SubscribeButton,
  },
  fieldContext,
  formContext,
})
```

`src/components/text-fields.tsx`:

```tsx
import { useSelector } from '@tanstack/react-form'
import { useFieldContext } from '../hooks/form-context.tsx'

export default function TextField({ label }: { label: string }) {
  const field = useFieldContext<string>()

  const errors = useSelector(field.store, (state) => state.meta.errors)

  return (
    <div>
      <label>
        <div>{label}</div>
        <input
          value={field.state.value}
          onChange={(e) => field.handleChange(e.target.value)}
          onBlur={field.handleBlur}
        />
      </label>
      {errors.map((error: string) => (
        <div key={error} style={{ color: 'red' }}>
          {error}
        </div>
      ))}
    </div>
  )
}
```

`src/features/people/address-fields.tsx`:

```tsx
import { withForm } from '../../hooks/form.tsx'
import { peopleFormOpts } from './shared-form.tsx'

export const AddressFields = withForm({
  ...peopleFormOpts,
  render: ({ form }) => {
    return (
      <div>
        <h2>Address</h2>
        <form.AppField
          name="address.line1"
          children={(field) => <field.TextField label="Address Line 1" />}
        />
        <form.AppField
          name="address.line2"
          children={(field) => <field.TextField label="Address Line 2" />}
        />
        <form.AppField
          name="address.city"
          children={(field) => <field.TextField label="City" />}
        />
        <form.AppField
          name="address.state"
          children={(field) => <field.TextField label="State" />}
        />
        <form.AppField
          name="address.zip"
          children={(field) => <field.TextField label="ZIP Code" />}
        />
      </div>
    )
  },
})
```

`src/features/people/emergency-contact.tsx`:

```tsx
import { withFieldGroup } from '../../hooks/form'

export const FieldGroupEmergencyContact = withFieldGroup({
  defaultValues: {
    phone: '',
    fullName: '',
  },
  render: function Render({ group }) {
    return (
      <>
        <group.AppField
          name="fullName"
          children={(field) => <field.TextField label="Full Name" />}
        />
        <group.AppField
          name="phone"
          children={(field) => <field.TextField label="Phone" />}
        />
      </>
    )
  },
})
```

`src/features/people/page.tsx`:

```tsx
import { useAppForm } from '../../hooks/form.tsx'
import { AddressFields } from './address-fields.tsx'
import { FieldGroupEmergencyContact } from './emergency-contact.tsx'
import { peopleFormOpts } from './shared-form.tsx'

export const PeoplePage = () => {
  const form = useAppForm({
    ...peopleFormOpts,
    onSubmit: ({ value }) => {
      alert(JSON.stringify(value, null, 2))
    },
  })

  return (
    <form
      onSubmit={(e) => {
        e.preventDefault()
        form.handleSubmit()
      }}
    >
      <h1>Personal Information</h1>
      <form.AppField
        name="fullName"
        children={(field) => <field.TextField label="Full Name" />}
      />
      <form.AppField
        name="email"
        children={(field) => <field.TextField label="Email" />}
      />
      <form.AppField
        name="phone"
        children={(field) => <field.TextField label="Phone" />}
      />
      <AddressFields form={form} />
      <h2>Emergency Contact</h2>
      <FieldGroupEmergencyContact form={form} fields="emergencyContact" />

      <form.AppForm>
        <form.SubscribeButton label="Submit" />
      </form.AppForm>
    </form>
  )
}
```

`src/App.tsx`:

```tsx
import { Suspense } from 'react'
import { PeoplePage } from './features/people/page.tsx'

export default function App() {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <PeoplePage />
    </Suspense>
  )
}
```

## Notes

- Source: https://github.com/TanStack/form/tree/@tanstack/react-form@1.33.6/examples/react/large-form (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- `TextField` is loaded with `lazy`, so `App.tsx` wraps the page in `Suspense`.
- `index.tsx`, which only mounts `App`, is omitted. The submitted value is shown with `alert`.

## Related

- [Form Composition](../references/guides/form-composition.md)
