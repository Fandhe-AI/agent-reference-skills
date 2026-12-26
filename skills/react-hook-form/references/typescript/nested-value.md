# NestedValue (Deprecated at 7.33.0)

`NestedValue` is deprecated (since 7.33.0) and will be removed in a future major version.

## Signature / Usage

```tsx
import { useForm, NestedValue } from "react-hook-form"

type FormValues = {
  key1: string
  key2: number
  key3: NestedValue<{
    key1: string
    key2: number
  }>
  key4: NestedValue<string[]>
}

const {
  formState: { errors },
} = useForm<FormValues>()

errors?.key1?.message // no type error
errors?.key2?.message // no type error
errors?.key3?.message // no type error
errors?.key4?.message // no type error
```

The official replacement example, with `Controller`:

```tsx
import { Controller, useForm } from "react-hook-form"
import { Autocomplete, TextField, Select, MenuItem } from "@mui/material"

type Option = {
  label: string
  value: string
}

type FormValues = {
  autocomplete: Option[]
  select: number[]
}

const options = [
  { label: "Chocolate", value: "chocolate" },
  { label: "Strawberry", value: "strawberry" },
  { label: "Vanilla", value: "vanilla" },
]

export default function App() {
  const { control, handleSubmit } = useForm<FormValues>({
    defaultValues: {
      autocomplete: [],
      select: [],
    },
  })

  return (
    <form onSubmit={handleSubmit(console.log)}>
      <Controller
        name="autocomplete"
        control={control}
        rules={{ required: "This is required." }}
        render={({ field: { ref, onChange, ...field }, fieldState }) => (
          <Autocomplete
            {...field}
            multiple
            options={options}
            onChange={(_, value) => onChange(value)}
            renderInput={(params) => (
              <TextField
                {...params}
                inputRef={ref}
                error={!!fieldState.error}
                helperText={fieldState.error?.message}
              />
            )}
          />
        )}
      />

      <Controller
        name="select"
        control={control}
        rules={{ required: "This is required." }}
        render={({ field: { ref, ...field }, fieldState }) => (
          <Select {...field} inputRef={ref} multiple error={!!fieldState.error}>
            <MenuItem value={10}>Ten</MenuItem>
            <MenuItem value={20}>Twenty</MenuItem>
          </Select>
        )}
      />

      <input type="submit" />
    </form>
  )
}
```

## Notes

- Deprecated at 7.33.0. For a non-primitive value that needs to stay controlled (such as array values), type the field normally in your form values and wire it up with `Controller` instead of wrapping the type in `NestedValue`.
- Source: https://react-hook-form.com/ts#NestedValue (documentation master 13edd13, fetched 2026-12-26)

## Related

- [ControllerRenderProps / ControllerFieldState / UseControllerReturn / UseControllerProps / ControllerProps](./controller-types.md)
