---
source: https://tanstack.com/form/latest/docs/framework/react/guides/react-native
---

# React Native

TanStack Form is headless and supports React Native without extra configuration.

## Signature / Usage

Adapted (not in the official docs): the validator destructures `value` from its argument.

```tsx
<form.Field
  name="age"
  validators={{
    onChange: ({ value }) =>
      value < 13 ? 'You must be 13 to make an account' : undefined,
  }}
>
  {(field) => (
    <>
      <Text>Age:</Text>
      <TextInput value={field.state.value} onChangeText={field.handleChange} />
      {!field.state.meta.isValid && (
        <Text>{field.state.meta.errors.join(', ')}</Text>
      )}
    </>
  )}
</form.Field>
```

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/react-native.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Adapted: the official code is `onChange: (val) => val < 13 ? ...`, which compares the whole argument object with 13; a validator receives `{ value, fieldApi }`.
- Use `onChangeText={field.handleChange}` in place of the DOM `onChange` event.
- A validator receives an object such as `{ value, fieldApi }`, not the raw value.
- For focusing the first invalid input, see [Focus Management](./focus-management.md).

## Related

- [Focus Management](./focus-management.md)
- [Validation](./validation.md)
