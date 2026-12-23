# useForm — getFieldState

Returns individual field state (Since 7.25.0). Useful for retrieving nested field state in a type-safe way.

## Signature / Usage

```javascript
import { useForm } from "react-hook-form"

export default function App() {
  const { register, getFieldState, formState } = useForm({
    mode: "onChange",

    defaultValues: {
      firstName: "",
    },
  })

  // you can invoke before render or within the render function

  const fieldState = getFieldState("firstName", formState)

  return (
    <form>
      <input {...register("firstName", { required: true })} />{" "}
      <p>{fieldState.isDirty && "dirty"}</p>{" "}
      <p>{fieldState.isTouched && "touched"}</p>
      <button
        type="button"
        onClick={() => console.log(getFieldState("firstName", formState))}
      >
        field state
      </button>
    </form>
  )
}
```

## Options / Props

`getFieldState: UseFormGetFieldState`

| Name | Type | Description |
|------|------|-------------|
| `name` | `string` | Field path whose current state you want to read. |
| `formState` | `object` | Optional. Only required if `formState` has not been read from or subscribed to via `useForm`, `useFormContext` or `useFormState`. |

Return:

| Name | Type | Description |
|------|------|-------------|
| `isDirty` | `boolean` | Field is modified. Condition: subscribe to `dirtyFields`. |
| `isTouched` | `boolean` | Whether the field is marked as touched. Condition: subscribe to `touchedFields`. |
| `invalid` | `boolean` | Field is not valid. Condition: subscribe to `errors`. |
| `isValidating` | `boolean` | Since 7.51.0. Field is currently being validated. Condition: subscribe to `validatingFields`. |
| `error` | `undefined \| FieldError` | Field error object. Condition: subscribe to `errors`. |

## Notes

- Pass the field path whose state you want to read. If no state has been recorded for that path, the boolean properties are `false` and `error` is `undefined`. State can still exist for an unregistered field, for example after calling `setError` with that path.

  ```javascript
  register("test") // registers the input
  getFieldState("test") // ✅ returns state for the registered field
  getFieldState("non-existent-name") // returns the default state if no state was recorded
  setError("non-existent-name", { type: "server", message: "Not found" })
  getFieldState("non-existent-name").error // the manually set error
  ```

- To keep the result current during render, subscribe to the matching form-state properties (`dirtyFields`, `touchedFields`, `errors`, or `validatingFields`) through `useForm`, `useFormContext`, or `useFormState`. For example, read `dirtyFields` for a field's `isDirty`, not the form's aggregate `isDirty`. Once the property is subscribed, `getFieldState` does not need its second argument.

  ```javascript
  const {
    register,
    getFieldState,
    formState: { dirtyFields },
  } = useForm()
  register("test")
  const { isDirty } = getFieldState("test")
  ```

- You can also pass a scoped `useFormState` result as the second argument. Reading field state through that result sets up the relevant subscriptions.

  ```javascript
  const { control, register, getFieldState } = useForm()
  const formState = useFormState({ control, name: "test", exact: true })
  register("test")
  const { isDirty, isTouched } = getFieldState("test", formState)
  ```

- The official troubleshooting text below still speaks of a registered field name, while the official rules above say state can also exist for an unregistered path (for example after `setError`).
- Source: https://react-hook-form.com/docs/useform/getfieldstate (documentation master 7126dbe, fetched 2026-12-23)

### Tips

- In a reusable field component, subscribe to only that field with `useFormState({ name })`, and pass the result to `getFieldState`. The component then re-renders only when that field's state changes:

```javascript
function FieldError({ name }) {
  const { getFieldState } = useFormContext()
  const formState = useFormState({ name })
  const { error, isTouched } = getFieldState(name, formState)

  return isTouched && error ? <p role="alert">{error.message}</p> : null
}
```

- `getFieldState` is typed against your form values, so a misspelled nested path is a type error. Reading `errors.some.deep.path` by hand is not checked in the same way.

### Troubleshooting

#### `isDirty`, `isTouched`, and `invalid` are always `false`

- Why: The field name may not be registered, or the component has not subscribed to the matching form-state properties. `getFieldState` reads state; it does not create every subscription by itself.
- Fix: Check that the name exactly matches a registered field. Then read the required state from `formState`, or pass a scoped `useFormState` result:

```javascript
const formState = useFormState({ control, name: "email" })
const emailState = getFieldState("email", formState)
```

#### A field state is stale inside an event handler

- Why: The component never subscribed to the state being read. Reading `getFieldState` only inside a click handler does not cause the component to re-render when that state changes.
- Fix: For reactive UI, call `useFormState({ name })` during render and pass its result to `getFieldState`. For a one-time read, call `getFieldState` in the handler after the operation that updates the field.

## Related

- [useForm — formState](./useform-formstate.md)
- [useFormState](./useformstate.md)
