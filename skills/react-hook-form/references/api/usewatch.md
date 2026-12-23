# useWatch

Behaves similarly to the `watch` API. The component that calls `useWatch` re-renders when the watched value changes, or when the computed result changes if you use `compute`. Placing it in a child component keeps those updates from re-rendering the component that owns the form.

## Signature / Usage

```tsx
import { useForm, useWatch, Control } from "react-hook-form"

interface FormInputs {
  firstName: string
  lastName: string
}

function FirstNameWatched({ control }: { control: Control<FormInputs> }) {
  const firstName = useWatch({
    control,
    name: "firstName", // without name will watch the entire form, or ['firstName', 'lastName'] to watch both
    defaultValue: "default", // default value before the render
  })

  return <p>Watch: {firstName}</p> // only re-render at the custom hook level, when firstName changes
}

function App() {
  const { register, control, handleSubmit } = useForm<FormInputs>()

  return (
    <form onSubmit={handleSubmit((data) => console.log(data))}>
      <input {...register("firstName")} />
      <input {...register("lastName")} />
      <input type="submit" />

      <FirstNameWatched control={control} />
    </form>
  )
}
```

## Options / Props

`useWatch: (UseWatchProps) => object`

| Name | Type | Description |
|------|------|-------------|
| `name` | `string \| string[] \| undefined` | Name of the field. Reactive: changing it updates the subscription. |
| `control` | `Object` | `control` object from `useForm`. Optional with `FormProvider`. |
| `compute` | `function` | Since 7.61.0. Subscribe to selective and computed form values, e.g. `useWatch({ name: 'test', compute: (data: string) => data.length ? data : '' })`, or `useWatch({ compute: (data: FormValue) => data.test?.length ? data.test : '' })` for the entire form. |
| `defaultValue` | `unknown` | For a single named field, the fallback when the field value is `undefined`, even after the form has mounted. |
| `disabled` | `boolean = false` | Since 7.13.0. Option to disable the subscription. |
| `exact` | `boolean = false` | Since 7.20.0. Exact name matching. When `false`, fires when the subscribed name is a prefix of the changed field name or vice versa. Since 7.81.0, when `true`, fires when the subscribed field or an ancestor path is updated, but not when a nested child path changes. |

Return:

| Example | Return |
|---------|--------|
| `useWatch({ name: 'inputName' })` | `unknown` |
| `useWatch({ name: ['inputName1'] })` | `unknown[]` |
| `useWatch()` | `{[key:string]: unknown}` |

## Notes

- For a single named field, the first render reads the form's current value, or the corresponding value from `useForm`'s `defaultValues` before the form mounts. If the value is `undefined`, `useWatch` uses its `defaultValue` even after mount. Values like `0`, `false`, `""`, and `null` are returned as-is.
- When `name` is an array, the values are returned in that order. Set `defaultValue` using the shape of the form values, not an array of positional fallbacks. For example, use `defaultValue: { settings: { zone: 'UTC' } }` to provide a fallback for `settings.zone`.
- The only difference between `useWatch` and `watch` is at the root (`useForm`) level or the custom hook level.
- Subscription timing matters: `useWatch` does not replay notifications for changes made before it subscribes. This is separate from its initial value: if you call `setValue` in a mounted form and then mount a component that uses `useWatch` for that field, the hook can still read the updated value on its first render. To subscribe to future changes and read the latest values during render, combine `useWatch` with `getValues`:

  ```javascript
  const useFormValues = () => {
    const { getValues } = useFormContext()

    return {
      ...useWatch(), // subscribe to form value updates
      ...getValues(), // always merge with latest form values
    }
  }
  ```

- The result is optimized for the render phase instead of `useEffect` dependencies; use an external custom hook for value comparison to detect updates.
- Not sure whether to use `useWatch`, `watch`, `subscribe` or `getValues`? See [which API to use for reading values](https://react-hook-form.com/faqs#watchvsgetValuesvsstate).
- Use `compute` to derive a small value from the form. The component re-renders only when the computed result changes (compared deeply), not on every key press:

  ```javascript
  const isAdult = useWatch({
    control,
    name: "age",
    compute: (age) => Number(age) >= 18,
  })
  ```

- For totals in a field array, watch the array in a small child component, so typing in one row does not re-render the whole list:

  ```javascript
  function Total({ control }) {
    const total = useWatch({
      control,
      name: "items",
      compute: (items = []) =>
        items.reduce((sum, item) => sum + Number(item.price || 0), 0),
    })
    return <p>Total: {total}</p>
  }
  ```

- Pass `name` to watch only what you need. `useWatch()` with no `name` watches the whole form.
- Source: https://react-hook-form.com/docs/usewatch (documentation master 7126dbe, fetched 2026-12-23)

### Troubleshooting

#### `useWatch` returns `undefined` on the first render

- Why: `useWatch` runs before the input registers, so on the first render it returns the field's default value. With no default value, that is `undefined`.
- Fix: Set the field in `defaultValues` on `useForm`, or pass `defaultValue` to `useWatch`.

#### `Cannot read properties of null (reading '_getWatch')`

- Why: `useWatch` could not find a form: no `control` was passed and the component is not inside a [`FormProvider`](./formprovider.md).
- Fix: Pass `control` from `useForm`, or wrap the tree in `<FormProvider {...methods}>`.

### Changes since v7.90

- v7.91.0: "Fix `useWatch` not updating default values when the watched name changes (#13859)"
- v7.92.0: "Fix `useWatch` missing `reset()` updates on mount in React Native (#13974)"
- v7.92.0: "Fix `useWatch` compute cache not synchronizing when `compute` is removed (#13987)"
- v7.93.0: "Fix `useWatch` unnecessarily recomputing values during cleanup (#14045)"
- v7.94.0: "Fix `useWatch` invoking function-valued fields (#14137)"
- v7.94.0: "Fix `useWatch` not restoring field values after re-registration with `shouldUnregister` (#14144)"

## Related

- [Watch](./watch-component.md)
- [useForm — watch](./useform-watch.md)
- [useForm — control](./useform-control.md)
