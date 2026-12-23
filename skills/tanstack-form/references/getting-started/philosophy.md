---
source: https://tanstack.com/form/latest/docs/philosophy
---

# Philosophy

The principles behind TanStack Form's API: unified APIs, flexibility, controlled inputs, inferred types, and wrapping the library in your own design system.

## Signature / Usage

Types are inferred from runtime defaults. Instead of passing a generic:

```ts
useForm<MyForm>()
```

type the default values:

```ts
interface Person {
  name: string
  age: number
}

const defaultPerson: Person = { name: 'Bill Luo', age: 24 }

useForm({
  defaultValues: defaultPerson,
})
```

Wrap the library in your own components and hooks:

```ts
// Exported from your own library with pre-bound components for your forms.
export const { useAppForm, withForm } = createFormHook(/* options */)
```

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/philosophy.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- **Unified APIs**: offering each trade-off as a separate API fragments the library. Fewer APIs can mean a steeper learning curve, but you do not have to choose between them.
- **Flexibility**: validation can run on change, blur, submit, or mount; on single fields, the whole form, or a subset; with custom logic or libraries such as Zod or Valibot; with any object as an error; and asynchronously with debouncing and cancellation handled for you.
- **Controlled inputs**: TanStack Form is firmly controlled, which gives predictable state, easier testing, non-DOM support (React Native, Three.js renderers), easier conditional logic, and easy state logging.
- **No generics**: you should never need to pass a generic or use an internal type; apart from casts of runtime values, TypeScript usage looks like JavaScript usage.
- Without your own wrappers you add much more boilerplate and your forms become less consistent.

## Related

- [TypeScript](./typescript.md)
- [Form Composition](../guides/form-composition.md)
