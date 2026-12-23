# useForm — trigger

Manually triggers form or input validation. Also useful for dependent validation (input validation depends on another input's value). Returns `Promise<boolean>`: `true` when the targeted field(s) pass validation, `false` otherwise.

## Signature / Usage

```tsx
import { useState } from "react"
import { useForm } from "react-hook-form"

type FormInputs = {
  firstName: string
  lastName: string
}

export default function App() {
  const {
    register,
    trigger,
    formState: { errors },
  } = useForm<FormInputs>({
    defaultValues: { firstName: "", lastName: "" },
  })
  const [status, setStatus] = useState("")

  const check = async (names?: keyof FormInputs | (keyof FormInputs)[]) => {
    const isValid = await trigger(names, { shouldFocus: true })
    setStatus(isValid ? "All checked fields are valid" : "Fix the errors above")
  }

  return (
    <form>
      <input
        {...register("firstName", { required: "First name is required" })}
        placeholder="First name"
      />
      {errors.firstName && <p role="alert">{errors.firstName.message}</p>}

      <input
        {...register("lastName", { required: "Last name is required" })}
        placeholder="Last name"
      />
      {errors.lastName && <p role="alert">{errors.lastName.message}</p>}

      <button type="button" onClick={() => check("lastName")}>
        Trigger
      </button>
      <button type="button" onClick={() => check(["firstName", "lastName"])}>
        Trigger Multiple
      </button>
      <button type="button" onClick={() => check()}>
        Trigger All
      </button>
      <p>{status}</p>
    </form>
  )
}
```

## Options / Props

`trigger: UseFormTrigger`

| Name | Type | Description | Example |
|------|------|-------------|---------|
| `name` | `undefined` | Triggers validation on all fields. | `trigger()` |
| `name` | `string` | Triggers validation on a specific field by name. | `trigger("yourDetails.firstName")` |
| `name` | `string[]` | Triggers validation on multiple fields by name. | `trigger(["yourDetails.lastName"])` |
| `shouldFocus` | `boolean` | Since 7.7.0. When validation fails, focus the field if its registered ref exposes a `focus()` method. For custom inputs, attach the ref to a focusable element or component (for example, through [`Controller`](./controller.md)). | `trigger('name', { shouldFocus: true })` |
| `shouldTouch` | `boolean` | Since 7.87.0. Marks the targeted field(s) as touched, regardless of the validation result. | `trigger('name', { shouldTouch: true })` |

## Notes

- Render-optimization isolation only applies when targeting a single field by passing a `string` name. Passing an array of names, or calling `trigger()` with no arguments, re-renders the entire form state.
- Source: https://react-hook-form.com/docs/useform/trigger (documentation master 7126dbe, fetched 2026-12-23)

### Tips

- In a multi-step form, validate only the current step's fields before going to the next step:

  ```javascript
  const onNext = async () => {
    const isStepValid = await trigger(["firstName", "lastName"], {
      shouldFocus: true,
    })
    if (isStepValid) setStep((step) => step + 1)
  }
  ```

- For fields that depend on each other, such as `password` and `confirmPassword`, use the `deps` option of `register` (see [register](./useform-register.md)). You do not need to call `trigger` in an `onChange`.
- Use `trigger("name", { shouldTouch: true })` to show an error for a field that the user skipped, without changing its value.

### Troubleshooting

#### `if (!trigger("email"))` never runs

- Why: `trigger` returns a `Promise<boolean>`, not a boolean. A promise is always truthy, so `!trigger(...)` is always `false`.
- Fix: Await the result:

```javascript
const isValid = await trigger("email")
if (!isValid) return
```

#### `trigger` returns `true` for a field that should fail

- Why: `trigger` only validates fields that are registered. A field whose input is not rendered (for example, a step of a wizard that is not on screen) or a misspelled name has no rules to check, so it passes.
- Fix: Check that the field's input is rendered and the name matches its `register` call. To validate fields that are not on screen, use a `resolver` (see [useForm](./useform.md)), which checks all values against the schema.

#### An error from `trigger` stays after the user fixes the field

- Why: `trigger` validates once. It does not count as a submission, so `reValidateMode` does not apply yet. With the default `mode: "onSubmit"`, the error stays until the next `trigger` or `handleSubmit` call.
- Fix: Use `mode: "onTouched"` and mark the fields as touched when you trigger them. They are then validated again on every change. `shouldTouch` requires version 7.87.0. In earlier versions, use `mode: "onChange"`, which also shows errors while the user types in a field for the first time.

```javascript
const { trigger } = useForm({ mode: "onTouched" })

await trigger(["firstName", "email"], { shouldTouch: true })
```

### Changes since v7.90

From the v7.92.0 release notes:

- "Fix `trigger` losing nested field array root errors (#13975)"
- "Fix `trigger` not marking nested fields as touched when `shouldTouch` targets a parent (#13978)"

From the v7.93.0 release notes:

- "Fix `trigger` not awaiting form-level validation before validating named fields (#14055)"

From the v7.94.0 release notes:

- "Fix `trigger` not displaying resolver errors immediately after `reset` (#14133)"

## Related

- [useForm — register](./useform-register.md)
- [useForm — setValue](./useform-setvalue.md)
