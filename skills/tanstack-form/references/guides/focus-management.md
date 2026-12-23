---
source: https://tanstack.com/form/latest/docs/framework/react/guides/focus-management
---

# Focus Management

Focus the first invalid input after a failed submission. The library has no built-in feature for this because it does not know your markup.

## Signature / Usage

### React DOM

```tsx
import { useForm } from '@tanstack/react-form'
import { z } from 'zod'

export default function App() {
  const form = useForm({
    defaultValues: { age: 0 },
    validators: {
      onChange: z.object({
        age: z.number().min(12),
      }),
    },
    onSubmit() {
      alert('Submitted!')
    },
    onSubmitInvalid() {
      const InvalidInput = document.querySelector(
        '[aria-invalid="true"]',
      ) as HTMLInputElement

      InvalidInput?.focus()
    },
  })

  return (
    <form
      onSubmit={(e) => {
        e.preventDefault()
        e.stopPropagation()
        void form.handleSubmit()
      }}
    >
      <form.Field
        name="age"
        children={(field) => (
          <label>
            Age
            <input
              name={field.name}
              value={field.state.value}
              aria-invalid={
                !field.state.meta.isValid && field.state.meta.isTouched
              }
              onChange={(e) => field.handleChange(e.target.valueAsNumber)}
              type="number"
            />
          </label>
        )}
      />
      <div>
        <button type="submit">Submit</button>
      </div>
    </form>
  )
}
```

### React Native

Without `querySelector`, keep refs to the inputs yourself.

Adapted (not in the official docs): the number held in the form is converted to and from the string that `TextInput` uses.

```tsx
import { useRef } from 'react'
import { Text, View, TextInput, Button, Alert } from 'react-native'
import { useForm } from '@tanstack/react-form'
import { z } from 'zod'

export default function App() {
  // This can be extracted to a hook that returns the `fields` ref, a `focusFirstField` function, and a `addField` function
  const fields = useRef([] as Array<{ input: TextInput; name: string }>)

  const form = useForm({
    defaultValues: { age: 0 },
    validators: {
      onChange: z.object({
        age: z.number().min(12),
      }),
    },
    onSubmit() {
      Alert.alert('Submitted!')
    },
    onSubmitInvalid({ formApi }) {
      const errorMap = formApi.state.errorMap.onChange
      const inputs = fields.current

      let firstInput
      for (const input of inputs) {
        if (!input || !input.input) continue
        if (!!errorMap[input.name]) {
          firstInput = input.input
          break
        }
      }
      firstInput?.focus()
    },
  })

  return (
    <View style={{ padding: 16 }}>
      <form.Field
        name="age"
        children={(field) => (
          <View style={{ marginVertical: 16 }}>
            <Text>Age</Text>
            <TextInput
              keyboardType="numeric"
              ref={(input) => {
                // fields.current needs to be manually incremented so that we know what fields are rendered or not and in what order
                fields.current[0] = { input, name: field.name }
              }}
              style={{
                borderWidth: 1,
                borderColor: '#999999',
                borderRadius: 4,
                marginTop: 8,
                padding: 8,
              }}
              onChangeText={(val) =>
                field.handleChange(val.trim() === '' ? NaN : Number(val))
              }
              value={
                Number.isNaN(field.state.value) ? '' : String(field.state.value)
              }
            />
          </View>
        )}
      />
      <Button title="Submit" onPress={form.handleSubmit} />
    </View>
  )
}
```

## Options / Props

| Option | Description |
| --- | --- |
| `onSubmitInvalid` | Called when submission fails validation; receives `formApi` among its arguments |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/focus-management.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Adapted: the official React Native code passes the number `field.state.value` to `TextInput`'s string `value` and calls `Number(val)`, which turns a blank input into `0`. Here a blank or non-numeric input is stored as `NaN` (rejected by `z.number()`) and shown as an empty string. Because the state is a number, partial input such as `-` is not kept; see [React Native](./react-native.md).
- The DOM version relies on `aria-invalid` being set on the input.
- In the React Native version the index in `fields.current` must be maintained manually so that it reflects which fields are rendered and in what order.

## Related

- [Validation](./validation.md)
- [React Native](./react-native.md)
