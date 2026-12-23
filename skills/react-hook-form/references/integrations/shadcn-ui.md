# React Hook Form with shadcn/ui

Integrations: https://react-hook-form.com/integrations/shadcn-ui

shadcn/ui's [`Field`](https://ui.shadcn.com/docs/components/field) components provide the label, layout, and error message. React Hook Form's [`Controller`](../api/controller.md) connects each control to the form.

If your project uses the older `FormField` components, see [Older projects](#older-projects).

## Signature / Usage

### Installation

Add the shadcn/ui components, then install React Hook Form with the resolver and schema library used by this example:

```bash
npx shadcn@latest add field input select button
npm install react-hook-form @hookform/resolvers zod
```

### Complete example

```tsx
"use client"

import { zodResolver } from "@hookform/resolvers/zod"
import { Controller, useForm } from "react-hook-form"
import { z } from "zod"
import { Button } from "@/components/ui/button"
import {
  Field,
  FieldError,
  FieldGroup,
  FieldLabel,
} from "@/components/ui/field"
import { Input } from "@/components/ui/input"
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select"

const schema = z.object({
  username: z.string().min(2, "Enter at least two characters"),
  role: z.string().min(1, "Choose a role"),
})

export function ProfileForm() {
  const form = useForm({
    resolver: zodResolver(schema),
    defaultValues: { username: "", role: "" },
  })

  return (
    <form
      noValidate
      onSubmit={form.handleSubmit((values) => console.log(values))}
    >
      <FieldGroup>
        <Controller
          control={form.control}
          name="username"
          render={({ field, fieldState }) => (
            <Field data-invalid={fieldState.invalid}>
              <FieldLabel htmlFor="username">Username</FieldLabel>
              <Input
                {...field}
                id="username"
                aria-invalid={fieldState.invalid}
                aria-describedby={
                  fieldState.error ? "username-error" : undefined
                }
              />
              <FieldError id="username-error" errors={[fieldState.error]} />
            </Field>
          )}
        />

        <Controller
          control={form.control}
          name="role"
          render={({ field, fieldState }) => (
            <Field data-invalid={fieldState.invalid}>
              <FieldLabel htmlFor="role">Role</FieldLabel>
              <Select
                name={field.name}
                value={field.value}
                onValueChange={field.onChange}
              >
                <SelectTrigger
                  id="role"
                  ref={field.ref}
                  onBlur={field.onBlur}
                  aria-invalid={fieldState.invalid}
                  aria-describedby={fieldState.error ? "role-error" : undefined}
                >
                  <SelectValue placeholder="Choose a role" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="admin">Admin</SelectItem>
                  <SelectItem value="member">Member</SelectItem>
                </SelectContent>
              </Select>
              <FieldError id="role-error" errors={[fieldState.error]} />
            </Field>
          )}
        />

        <Button type="submit">Save</Button>
      </FieldGroup>
    </form>
  )
}
```

How it fits together:

- **`data-invalid` and `aria-invalid` do different jobs.** `data-invalid` on `Field` applies the error styles. `aria-invalid` on the control tells screen readers that the value is invalid.
- **`FieldError` renders nothing without an error.** You can always render it and pass `[fieldState.error]`.
- **Text inputs take the whole `field` object.** Spread it so `value`, `onChange`, `onBlur`, `name`, and `ref` stay connected.
- **Selects need their props connected by hand.** `Select` reports changes through `onValueChange`, while `ref` and `onBlur` belong on `SelectTrigger`, so that it receives focus when validation fails.

### Native and controlled inputs

- `Input` and `Textarea` are native elements, so you can use [`register`](../api/useform-register.md) instead of `Controller`: `<Input {...form.register("username")} />`.
- Use `Controller` for components with their own change event, such as `Select`, `Checkbox`, `Switch`, and date pickers.
- Define every controlled field in `defaultValues`; avoid `undefined` as a controlled value.

### Older projects

Earlier versions of the shadcn/ui guide used `Form`, `FormField`, `FormItem`, `FormControl`, and `FormMessage` from `@/components/ui/form`. These are wrappers around React Hook Form's [`FormProvider`](../api/formprovider.md) and `Controller`. If your project already has that file, it keeps working, and you can move one field at a time.

That `Form` only provides form context. It is not React Hook Form's own [`Form` component](../api/useform-form.md), which can send values to an endpoint or Server Action.

See the dedicated [Zod guide](./zod.md), [`Controller`](../api/controller.md), and [`FormProvider`](../api/formprovider.md).

## Notes

- Source: https://react-hook-form.com/integrations/shadcn-ui (documentation master 7126dbe, fetched 2026-12-23)
- The shadcn/ui components and CLI belong to the shadcn-ui skill; this page covers only how they connect to React Hook Form.

## Related

- [formprovider](../api/formprovider.md)
- [controller](../api/controller.md)
- [useform-form](../api/useform-form.md)
- [zod](./zod.md)
