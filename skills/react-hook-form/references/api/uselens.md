# useLens

`useLens` comes from the separate `@hookform/lenses` package. It creates a lens connected to a React Hook Form `control`, with operations to focus, reshape, and compose form paths.

## Signature / Usage

```bash
npm install @hookform/lenses
```

```tsx
import { useForm, useController } from "react-hook-form"
import { Lens, useLens } from "@hookform/lenses"
import { useFieldArray } from "@hookform/lenses/rhf"

function FormComponent() {
  const { handleSubmit, control } = useForm<{
    firstName: string
    lastName: string
    children: { name: string; surname: string }[]
  }>({})

  const lens = useLens({ control })

  return (
    <form onSubmit={handleSubmit(console.log)}>
      <PersonForm
        lens={lens.reflect(({ firstName, lastName }) => ({
          name: firstName,
          surname: lastName,
        }))}
      />
      <ChildForm lens={lens.focus("children")} />
      <input type="submit" />
    </form>
  )
}

function ChildForm({
  lens,
}: {
  lens: Lens<{ name: string; surname: string }[]>
}) {
  const { fields, append } = useFieldArray(lens.interop())

  return (
    <>
      <button type="button" onClick={() => append({ name: "", surname: "" })}>
        Add child
      </button>
      {lens.map(fields, (value, l) => (
        <PersonForm key={value.id} lens={l} />
      ))}
    </>
  )
}

function PersonForm({
  lens,
}: {
  lens: Lens<{ name: string; surname: string }>
}) {
  return (
    <div>
      <StringInput lens={lens.focus("name")} />
      <StringInput lens={lens.focus("surname")} />
    </div>
  )
}

function StringInput({ lens }: { lens: Lens<string> }) {
  const { field } = useController(lens.interop())

  return <input {...field} />
}
```

## Options / Props

`useLens({ control }, deps?)`

| Name | Type | Description |
|------|------|-------------|
| `control` | `Control<TFieldValues>` | Required. The control object from `useForm`. |
| `deps` | `DependencyList` | Optional second argument. Clears the lens cache and re-creates all lenses when dependencies change. |

Lens methods (`Lens<T>`):

| Method | Description | Returns |
|--------|-------------|---------|
| `focus` | Focuses on a specific field path (`lens.focus("profile.email")`, `lens.focus("users.0.name")`). Type-safe with autocomplete. | `Lens<PathValue>` |
| `reflect` | Transform and reshape the lens structure with complete type inference. First argument is a proxy of lenses (instantiated on property access), second is the original lens. Supports object, array (pass an array with a single item as the template), merging, and spread. | `Lens<NewStructure>` |
| `map` | Iterate over array fields with `useFieldArray` integration; requires `fields` from `useFieldArray`. Callback receives `(value, lens, index, array, originLens)`. | `R[]` |
| `interop` | Connect to React Hook Form's control system: `lens.interop()` returns `{ control, name }`; `lens.interop((control, name) => <Controller control={control} name={name} render={({ field }) => <input {...field} />} />)` uses a callback. Spreading `lens.interop()` onto `Controller` (`<Controller {...lens.focus("name").interop()} render={({ field }) => <input {...field} />} />`) also works. The return value can be passed to `useController`. | `{ control, name }` |
| `narrow` | Type-safe narrowing of union types: `narrow<string>()` or discriminant `narrow("type", "dog")`. Type-level only. | `Lens<SubType>` |
| `assert` | Compile-time assertion for type narrowing: `assert<string>()` or `assert("type", "success")`. Refines the variable's type in the current control-flow branch; it does not return a new lens or validate the value at runtime. | `void` |
| `defined` | Exclude `null` and `undefined` from the lens type (equivalent to `narrow<NonNullable<T>>()`). Changes only the TypeScript type and does not check or remove a nullish runtime value, so use it only after a runtime check or another guarantee. | `Lens<NonNullable>` |
| `cast` | Force a type change. Unsafe: bypasses TypeScript's type system. | `Lens<NewType>` |

## Notes

- Each lens is cached and reused: `lens.focus("firstName") === lens.focus("firstName")`.
- When passing functions to `reflect`, memoize them (`useCallback`) to keep the cache; React Compiler can hoist them automatically since they have no side effects. In merging-lens cases the function passed to `reflect` is not pure.
- `narrow`, `assert`, `defined`, and `cast` are escape hatches for current TypeScript limitations in lens type variance (tracked in `react-hook-form/lenses` issue #38).
- Use the enhanced `useFieldArray` from `@hookform/lenses/rhf` for array handling with lenses.
- Lenses can be created without the hook: `LensCore.create(control, new LensesStorage(control))` (from `@hookform/lenses`). Custom methods are added by extending the `LensBase<T>` interface (module augmentation in a `.d.ts`) and subclassing `LensCore`.
- Motivation: type-safe `name` props are nearly impossible for reusable components, `useFormContext()` couples components to a form schema, and string-concatenated field paths are error-prone.
- Inline functions passed to `reflect` have a new identity on every render. Because that function is part of the cache key, the reflected lens is also recreated and a memoized component still re-renders; memoize the function or define it outside the component:

  ```tsx
  const selectContact = useCallback(
    ({ profile }) => ({
      name: profile.focus("contact.firstName"),
      phone: profile.focus("contact.phone"),
    }),
    []
  )

  const contactLens = lens.reflect(selectContact)
  ```

- The standard `useFieldArray` expects `{ control, name }`, while the lenses package provides an enhanced hook designed to accept `lens.interop()` and work with `lens.map`. Import it from `@hookform/lenses/rhf`; render its `fields` with `itemsLens.map` and keep the generated field identifier as the React key:

  ```tsx
  import { useController } from "react-hook-form"
  import type { Lens } from "@hookform/lenses"
  import { useFieldArray } from "@hookform/lenses/rhf"

  type Item = { name: string }

  function Items({ lens }: { lens: Lens<{ items: Item[] }> }) {
    const itemsLens = lens.focus("items")
    const { fields } = useFieldArray(itemsLens.interop())

    return itemsLens.map(fields, (field, itemLens) => (
      <ItemInput key={field.id} lens={itemLens} />
    ))
  }

  function ItemInput({ lens }: { lens: Lens<Item> }) {
    const { field } = useController(lens.focus("name").interop())
    return <input {...field} />
  }
  ```

- `cast` changes only the TypeScript type. It does not parse, validate, or transform the underlying form value; validate or convert the data at runtime when its shape is uncertain. Use `narrow` or `assert` only when an external check already guarantees the type; use a schema resolver to validate form data.
- To read a lens value outside of `control.getValues`, pass the lens name to `getValues` from `useForm`: `validateEmail(getValues(validEmailLens.interop().name))`.
- A custom method added to the lens can call a hook: for example a `useValue()` method that returns `useWatch({ control: this.control, name: this.path as Path<T> })` subscribes to the current value at the lens path (only call it during render).
- Documentation `13edd13` marks `useLens` as deprecated; its suggested replacement is an API labelled "Since 7.95.0", which is not released as of 7.94.0 and is omitted here.
- Source: https://react-hook-form.com/docs/uselens (documentation master 13edd13, fetched 2026-12-26)

## Related

- [useForm — control](./useform-control.md)
- [useFieldArray](./usefieldarray.md)
- [useController](./usecontroller.md)
