# React Hook Form with Zod

Integrations: https://react-hook-form.com/integrations/zod

Use [`zodResolver`](https://github.com/react-hook-form/resolvers#zod) to validate form values against a Zod schema. Zod issues become React Hook Form errors available through [`formState.errors`](../api/useform-formstate.md).

## Signature / Usage

### Installation

```bash
npm install react-hook-form @hookform/resolvers zod
```

### Complete TypeScript example

```tsx
import { zodResolver } from "@hookform/resolvers/zod"
import { useForm, type SubmitHandler } from "react-hook-form"
import { z } from "zod"

const schema = z.object({
  email: z.string().email("Enter a valid email address"),
  age: z.number().min(18, "You must be at least 18"),
})

type FormValues = z.infer<typeof schema>

export function ProfileForm() {
  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<FormValues>({ resolver: zodResolver(schema) })

  const onSubmit: SubmitHandler<FormValues> = (data) => console.log(data)

  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <input {...register("email")} />
      {errors.email && <p role="alert">{errors.email.message}</p>}

      <input type="number" {...register("age", { valueAsNumber: true })} />
      {errors.age && <p role="alert">{errors.age.message}</p>}
      <button type="submit">Save</button>
    </form>
  )
}
```

`valueAsNumber` converts the browser's input string before Zod receives it. Without it, a `z.number()` schema receives a string unless the schema performs its own coercion.

### Input and output types

A schema can accept one type and return another. `z.coerce`, `.default()`, and `.transform()` all do this. For these schemas, `z.infer` gives you only the output type, so don't pass it to `useForm` on its own.

The simplest option is to leave out the generic. `useForm` infers both types from the resolver:

```tsx
const schema = z.object({
  age: z.coerce.number(),
  newsletter: z.boolean().default(false),
})

const form = useForm({ resolver: zodResolver(schema) })
```

If you need to write the types, declare both sides:

```tsx
useForm<z.input<typeof schema>, unknown, z.output<typeof schema>>({
  resolver: zodResolver(schema),
})
```

Use `z.input` for values entered by the form and `z.output` for the parsed data received by `handleSubmit`.

### Common issues

- Keep validation rules in the schema instead of duplicating them in `register`.
- Use `valueAsNumber` or `z.coerce.number()` for numeric HTML inputs. With `z.coerce`, see [input and output types](#input-and-output-types).
- Give controlled components a defined `defaultValue` or `defaultValues` entry.
- For all messages from a field, use `criteriaMode: "all"` and render the collected error types.

### Troubleshooting

#### `Type 'Resolver<…>' is not assignable to type 'Resolver<…>'`

- Why: The schema's input and output types are different, but `useForm<z.infer<typeof schema>>` uses the output type for both. The end of the error message shows which kind of field caused it:

  - `Type 'unknown' is not assignable to type 'number'`: a `z.coerce` field. In Zod 4, its input type is `unknown`.
  - `Type 'undefined' is not assignable to type 'boolean'`: a `.default()` field. Its input is optional.
- Fix: Remove the generic, or pass both types:

```tsx
// ❌ one type for both sides
useForm<z.infer<typeof schema>>({ resolver: zodResolver(schema) })

// ✅ inferred from the resolver
useForm({ resolver: zodResolver(schema) })

// ✅ written out
useForm<z.input<typeof schema>, unknown, z.output<typeof schema>>({
  resolver: zodResolver(schema),
})
```

#### `No overload matches this call` mentioning `_zod.version.minor`

- Why: The installed `@hookform/resolvers` was built for an older Zod 4 release, and its types only accept that version. Validation still works at runtime.
- Fix: Update to `@hookform/resolvers` 5.4.2 or later:

```bash
npm install @hookform/resolvers@latest zod@latest
```

See [all schema resolvers](./resolvers.md), [`useForm`](../api/useform.md), and the [TypeScript guide](https://react-hook-form.com/ts).

## Notes

- Source: https://react-hook-form.com/integrations/zod (documentation master 7126dbe, fetched 2026-12-23)
- Zod's own schema API is covered by the zod skill; this page covers only `zodResolver` and its use with `useForm`.

## Related

- [useform](../api/useform.md)
- [useform-formstate](../api/useform-formstate.md)
- [resolvers](./resolvers.md)
- [yup](./yup.md)
