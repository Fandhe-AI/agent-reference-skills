---
source: https://tanstack.com/form/latest/docs/framework/react/guides/reactivity
---

# Reactivity

Interacting with a form does not re-render your component. Subscribe with `useSelector` or `form.Subscribe` to read reactive values.

## Signature / Usage

### useSelector

Use it when component logic needs a value. It takes the form store and a selector.

```tsx
import { useSelector } from '@tanstack/react-form'

const firstName = useSelector(form.store, (state) => state.values.firstName)
const errors = useSelector(form.store, (state) => state.errorMap)
```

### form.Subscribe

Use it when part of the UI should react to a value; only the `form.Subscribe` subtree re-renders.

Snippet taken from https://tanstack.com/form/latest/docs/framework/react/guides/basic-concepts

```tsx
import { useSelector } from '@tanstack/react-form'

const firstName = useSelector(form.store, (state) => state.values.firstName)
//...
<form.Subscribe
  selector={(state) => [state.canSubmit, state.isSubmitting]}
  children={([canSubmit, isSubmitting]) => (
    <button type="submit" disabled={!canSubmit}>
      {isSubmitting ? '...' : 'Submit'}
    </button>
  )}
/>
```

### Field components outside the render function

Field components that read the field with `useFieldContext` live outside that render function, so they must subscribe themselves: read field state such as `meta` with `useSelector` and the field's store.

```tsx
import { useSelector } from '@tanstack/react-form'

const errors = useSelector(field.store, (state) => state.meta.errors)
```

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/reactivity.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/basic-concepts.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- `useSelector` re-renders the whole component whenever the selected value changes. Do not omit the selector, or every state change re-renders it.
- Choose `form.Subscribe` for direct UI updates and `useSelector` when the value is needed in component logic.
- `form.Field` subscribes to its own field: its render function runs again when the value or meta changes. Array fields (`mode="array"`) do not re-render when a value inside an item changes; render those values with their own `form.Field`.
- `useStore` is still exported but deprecated (an alias from `@tanstack/react-store`). Use `useSelector` with the same arguments, passing `{ compare }` as the third argument instead of a bare compare function.
- The official `form.Subscribe` example on this page is omitted: its `form.Field` has no `name`, reads `field.state.lastName`, and passes the event to `handleChange`. The snippet from Basic Concepts is used instead.
- To run side effects on changes, use [listeners](./listeners.md).

## Related

- [Basic Concepts](./basic-concepts.md)
- [Form Composition](./form-composition.md)
