---
source: https://tanstack.com/form/latest/docs/framework/react/guides/linked-fields
---

# Linked Fields

Re-run one field's validation when another field changes, for example password confirmation.

## Signature / Usage

```tsx
function App() {
  const form = useForm({
    defaultValues: {
      password: '',
      confirm_password: '',
    },
    // ...
  })

  return (
    <div>
      <form.Field name="password">
        {(field) => (
          <label>
            <div>Password</div>
            <input
              value={field.state.value}
              onChange={(e) => field.handleChange(e.target.value)}
            />
          </label>
        )}
      </form.Field>
      <form.Field
        name="confirm_password"
        validators={{
          onChangeListenTo: ['password'],
          onChange: ({ value, fieldApi }) => {
            if (value !== fieldApi.form.getFieldValue('password')) {
              return 'Passwords do not match'
            }
            return undefined
          },
        }}
      >
        {(field) => (
          <div>
            <label>
              <div>Confirm Password</div>
              <input
                value={field.state.value}
                onChange={(e) => field.handleChange(e.target.value)}
              />
            </label>
            {field.state.meta.errors.map((err) => (
              <div key={err}>{err}</div>
            ))}
          </div>
        )}
      </form.Field>
    </div>
  )
}
```

## Options / Props

| Validator option | Description |
| --- | --- |
| `onChangeListenTo` | Field names whose changes re-run this field's `onChange` validation |
| `onBlurListenTo` | Field names whose blur re-runs this field's validation |

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/linked-fields.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Without `onChangeListenTo`, editing `password` after `confirm_password` does not re-run the confirmation check, so the result can be stale.

## Related

- [Validation](./validation.md)
- [Listeners](./listeners.md)
