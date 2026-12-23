---
source: https://tanstack.com/form/latest/docs/framework/react/guides/react-native
---

# React Native

TanStack Form is headless and supports React Native without extra configuration.

## Signature / Usage

Adapted (not in the official docs): the validator destructures `value` from its argument, and the number held in the form is converted to and from the string that `TextInput` uses. `age` is a number field (for example `defaultValues: { age: 0 }`).

```tsx
<form.Field
  name="age"
  validators={{
    onChange: ({ value }) =>
      Number.isNaN(value) || value < 13
        ? 'You must be 13 to make an account'
        : undefined,
  }}
>
  {(field) => (
    <>
      <Text>Age:</Text>
      <TextInput
        keyboardType="numeric"
        value={
          Number.isNaN(field.state.value) ? '' : String(field.state.value)
        }
        onChangeText={(val) =>
          field.handleChange(val.trim() === '' ? NaN : Number(val))
        }
      />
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
- Adapted: the official code passes `field.state.value` and `field.handleChange` straight to `TextInput`, whose `value` and `onChangeText` are strings, while the validator compares a number. Here a blank or non-numeric input is stored as `NaN`, shown as an empty string, and rejected by the validator. Because the state is a number, partial input such as `-` or a trailing decimal point is not kept.
- Use `onChangeText` in place of the DOM `onChange` event. For a string field, `onChangeText={field.handleChange}` can be passed directly.
- For focusing the first invalid input, see [Focus Management](./focus-management.md).

## Related

- [Focus Management](./focus-management.md)
- [Validation](./validation.md)
