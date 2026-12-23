---
source: https://tanstack.com/form/latest/docs/reference/type-aliases/Updater
---

# Updater

A new value, or a function that computes it from the previous one.

## Signature / Usage

```ts
type Updater<TInput, TOutput> = TOutput | UpdaterFn<TInput, TOutput>;
```

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/reference/type-aliases/Updater.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Accepted by setters such as `field.handleChange`, `field.setValue`, and `form.setFieldValue`. `TOutput` defaults to `TInput`.

## Related

- [UpdaterFn](./type-aliases-UpdaterFn.md)
- [FieldApi](./classes-FieldApi.md)
