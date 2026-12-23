---
source: https://tanstack.com/form/latest/docs/framework/react/guides/debugging
---

# Debugging

Common errors in React projects and how to fix them.

## Signature / Usage

When `field.state.value` is `unknown`, the form type was too large to evaluate. Split the form or narrow the type; a workaround is a cast:

```tsx
const value = field.state.value as string
```

## Options / Props

| Symptom | Cause and fix |
| --- | --- |
| "A component is changing an uncontrolled input to be controlled" | `defaultValues` is probably missing in `useForm` or `form.Field`, so the input renders before the value exists |
| Field value typed as `unknown` | The form type is too large; use smaller forms or a more specific type |
| `Type instantiation is excessively deep and possibly infinite` | A gap in the type definitions; report it with a minimal reproduction |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/debugging.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- The deep instantiation error is a type-check error (`tsc`), not a runtime error. Report it at https://github.com/TanStack/form/issues.

## Related

- [TypeScript](../getting-started/typescript.md)
- [Devtools](./devtools.md)
