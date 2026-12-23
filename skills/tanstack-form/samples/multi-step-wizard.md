---
source: https://github.com/TanStack/form/tree/@tanstack/react-form@1.33.6/examples/react/multi-step-wizard
---

# Multi-step wizard

Two steps built with `form.FormGroup` and `createFormHook`: each step validates its own schema, and the last step submits the whole form.

## Signature / Usage

`src/features/wizard/shared-form.tsx`:

```tsx
import { formOptions } from '@tanstack/react-form'
import z from 'zod'

export const step1Schema = z.object({
  name: z.string().min(2, 'Name must be at least 2 characters'),
})

export const step2Schema = z.object({
  name: z.string().min(3, 'Name must be at least 3 characters'),
})

export const wizardFormOpts = formOptions({
  defaultValues: {
    step1: {
      name: '',
    },
    step2: {
      name: '',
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
import { TextField } from '../components/text-fields.tsx'
import { fieldContext, formContext, useFormContext } from './form-context.tsx'

function SubscribeButton({ label }: { label: string }) {
  const form = useFormContext()
  return (
    <form.Subscribe selector={(state) => state.isSubmitting}>
      {(isSubmitting) => (
        <button type="submit" disabled={isSubmitting}>
          {label}
        </button>
      )}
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

export function TextField({ label }: { label: string }) {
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
      {errors.map((error: { message: string }) => (
        <div key={error.message} style={{ color: 'red' }}>
          {error.message}
        </div>
      ))}
    </div>
  )
}
```

`src/features/wizard/page.tsx`:

```tsx
import { revalidateLogic } from '@tanstack/react-form'
import { z } from 'zod'
import { useState } from 'react'
import { useAppForm } from '../../hooks/form.tsx'
import { step1Schema, step2Schema, wizardFormOpts } from './shared-form.tsx'
import { Step2Form } from './step2-subform.tsx'
import { Step1Form } from './step1-subform.tsx'

export const WizardPage = () => {
  const [step, setStep] = useState(0)
  const form = useAppForm({
    ...wizardFormOpts,
    validationLogic: revalidateLogic(),
    validators: {
      // onDynamic is only used when `form.handleSubmit` is called itself.
      // When `form.FormGroup`'s `handleSubmit` is called, it will only validate the current step's schema.
      // This means that this schema will not be called when the user submits the form group, but instead when they submit the entire form.
      onDynamic: z.object({
        step1: step1Schema,
        step2: step2Schema,
      }),
    },
    onSubmit: ({ value }) => {
      alert(`Form submitted: ${JSON.stringify(value)}`)
    },
  })

  return (
    <>
      {step === 0 && <Step1Form form={form} step={step} setStep={setStep} />}
      {step === 1 && <Step2Form form={form} step={step} setStep={setStep} />}
    </>
  )
}
```

`src/features/wizard/step1-subform.tsx`:

```tsx
import { withForm } from '../../hooks/form'
import { step1Schema, wizardFormOpts } from './shared-form'

export const Step1Form = withForm({
  ...wizardFormOpts,
  props: {
    step: 0,
    setStep: (_step: number) => {},
  },
  render: function Render({ form, step, setStep }) {
    return (
      <form.FormGroup
        name="step1"
        validators={{
          onDynamic: step1Schema,
        }}
        onGroupSubmit={({ value: _value }) => {
          setStep(step + 1)
        }}
        onGroupSubmitInvalid={() => {
          // Just like a form, you can also handle invalid submits at the group level, which is useful for multi-step wizards to prevent going to the next step if the current step is invalid
        }}
      >
        {(formGroup) => (
          <form
            onSubmit={(e) => {
              e.preventDefault()
              e.stopPropagation()
              formGroup.handleSubmit()
            }}
          >
            <form.AppField name="step1.name">
              {(field) => <field.TextField label="Step 1 Name" />}
            </form.AppField>

            <form.AppForm>
              <form.SubscribeButton label="Submit" />
            </form.AppForm>
            {/* formGroup contains errorMaps and errors, just like forms and fields */}
            <pre>{JSON.stringify(formGroup.state.meta.errorMap, null, 2)}</pre>
          </form>
        )}
      </form.FormGroup>
    )
  },
})
```

`src/features/wizard/step2-subform.tsx`:

Adapted (not in the official docs): `type="button"` added to the Back button.

```tsx
import { withForm } from '../../hooks/form'
import { step2Schema, wizardFormOpts } from './shared-form'

export const Step2Form = withForm({
  ...wizardFormOpts,
  props: {
    step: 1,
    setStep: (_step: number) => {},
  },
  render: function Render({ form, step, setStep }) {
    return (
      <form.FormGroup
        name="step2"
        validators={{
          onDynamic: step2Schema,
        }}
        onGroupSubmit={({ value: _value }) => {
          form.handleSubmit()
        }}
      >
        {(formGroup) => (
          <form
            onSubmit={(e) => {
              e.preventDefault()
              e.stopPropagation()
              formGroup.handleSubmit()
            }}
          >
            <form.AppField name="step2.name">
              {(field) => <field.TextField label="Step 2 Name" />}
            </form.AppField>

            <button type="button" onClick={() => setStep(step - 1)}>Back</button>
            <form.AppForm>
              <form.SubscribeButton label="Submit" />
            </form.AppForm>
          </form>
        )}
      </form.FormGroup>
    )
  },
})
```

## Notes

- Source: https://github.com/TanStack/form/tree/@tanstack/react-form@1.33.6/examples/react/multi-step-wizard (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- A `<button>` inside a `<form>` defaults to `type="submit"`, so without `type="button"` the Back button of the official example would also submit the step.
- Requires `zod`. `App.tsx` and `index.tsx`, which only render `WizardPage`, are omitted.

## Related

- [Form Groups](../references/guides/form-groups.md)
- [Form Composition](../references/guides/form-composition.md)
