---
source: https://tanstack.com/form/latest/docs/typescript
---

# TypeScript

TanStack Form is written in TypeScript and infers form types from your runtime values.

## Signature / Usage

Types are inferred from runtime defaults. Instead of passing a generic:

Snippet taken from https://tanstack.com/form/latest/docs/philosophy

```ts
useForm<MyForm>()
```

type the default values:

Snippet taken from https://tanstack.com/form/latest/docs/philosophy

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

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/typescript.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/philosophy.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- `strict: true` is required in `tsconfig.json` to get the most out of the types.
- TypeScript v5.4 or greater is required.
- Type changes are treated as **non-breaking** and are usually released as **patch** versions.
- It is highly recommended to lock `@tanstack/react-form` to a specific patch release and to expect types to be fixed or changed between releases.
- The public API that is not type-related follows semver strictly.

## Related

- [Philosophy](./philosophy.md)
- [Debugging](../guides/debugging.md)
