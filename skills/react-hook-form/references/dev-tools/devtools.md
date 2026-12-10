# DevTools

Inspect field values, errors, and form state in real time. The DevTool ships with React Hook Form from v7.93.0, so there is nothing extra to install.

## Signature / Usage

The DevTool is part of the `react-hook-form` package (v7.93.0 or later). It is available through a separate entry point, `react-hook-form/devtools`, which keeps it out of your core bundle when unused. If you installed `@hookform/devtools` before, you can remove it.

```bash
npm install react-hook-form
```

Import `DevTool` from `react-hook-form/devtools` into your App/Form render and pass the `control` object from `useForm`. Inside a `<FormProvider>`, you can leave out the `control` prop.

```tsx
import { useForm } from "react-hook-form";
import { DevTool } from "react-hook-form/devtools";

export default function App() {
  const { register, control, handleSubmit } = useForm({
    mode: "onChange",
  });

  return (
    <>
      <form onSubmit={handleSubmit((data) => console.log(data))}>
        <label htmlFor="firstName">First name</label>
        <input id="firstName" {...register("firstName", { required: true })} />

        <input type="submit" />
      </form>

      <DevTool control={control} /> {/* set up the DevTool */}
    </>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `control` | `Control` | The `control` object from `useForm`. Optional inside a `<FormProvider>`, where the DevTool reads it from context. |
| `placement` | `"top-left" \| "top-right" \| "bottom-left" \| "bottom-right"` | The corner where the toggle button starts. The default is `"top-right"`. |
| `id` | `string` | Saves the panel state under its own key. Use it when a page has more than one DevTool. |
| `styles` | `{ button?: CSSProperties; panel?: CSSProperties }` | Inline styles for the toggle button and the panel. |

## Notes

- Functionality: see every registered field with its value, error, and touched or dirty status.
- See form state such as `isValid`, `isDirty`, `isSubmitting`, and `submitCount`.
- Filter fields by name, and expand or collapse all fields.
- Click **Scroll into view** to find a field's input on a long form.
- Drag the toggle button to move it. The DevTool remembers its position and whether the panel is open.
- Values, errors, and form state update as you type; you do not need to press refresh.
- Open source: the DevTool lives in the React Hook Form repo (https://github.com/react-hook-form/react-hook-form), so you can report issues and send fixes there.
- Source inconsistency: the official page lists `control` as a plain `Control`; the published `react-hook-form@7.93.0` types (`dist/devtools/devTool.d.ts`) declare `DevToolProps<T extends FieldValues = FieldValues>` with all four props optional (`id?`, `control?: Control<T>`, `placement?`, `styles?`) and export the `DevToolProps` and `Placement` types from `react-hook-form/devtools`.
- Migration (`@hookform/devtools` -> built-in): before v7.93.0 the DevTool was the separate package `@hookform/devtools` (`npm install -D @hookform/devtools`, `import { DevTool } from "@hookform/devtools"`), which had an **Update** / Refresh button and a **Native** button. The official page now documents only the built-in `react-hook-form/devtools` entry point; the old package's behavior is not described there, so treat its details as not verified against current docs.
- Release note (v7.93.0, 2026-12-05): "Introducing a new lightweight, built-in DevTool for inspecting and debugging your forms, without installing an additional package. (#13909)"
- Source: https://react-hook-form.com/dev-tools (documentation master 522f555, fetched 2026-12-10); props cross-checked against `react-hook-form@7.93.0` (`dist/devtools/devTool.d.ts`)

## Related

- [useForm](../api/useform.md)
- [useForm — register](../api/useform-register.md)
- [FormProvider performance](../advanced/formprovider-performance.md)
