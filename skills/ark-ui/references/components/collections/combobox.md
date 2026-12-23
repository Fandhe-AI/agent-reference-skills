# Combobox

A single input field that combines the functionality of a select and a text input, enabling search, filter, and select from a list of options.

## Signature / Usage

```tsx
import { Combobox, createListCollection } from "@ark-ui/react"

const collection = createListCollection({
  items: ["React", "Vue", "Svelte"],
})

const App = () => (
  <Combobox.Root collection={collection}>
    <Combobox.Label>Framework</Combobox.Label>
    <Combobox.Control>
      <Combobox.Input />
      <Combobox.Trigger>Open</Combobox.Trigger>
      <Combobox.ClearTrigger>Clear</Combobox.ClearTrigger>
    </Combobox.Control>
    <Combobox.Positioner>
      <Combobox.Content>
        {collection.items.map((item) => (
          <Combobox.Item key={item} item={item}>
            <Combobox.ItemText>{item}</Combobox.ItemText>
            <Combobox.ItemIndicator>✓</Combobox.ItemIndicator>
          </Combobox.Item>
        ))}
      </Combobox.Content>
    </Combobox.Positioner>
  </Combobox.Root>
)
```

## Anatomy

- `Combobox.Root` — container
- `Combobox.Label` — associated label
- `Combobox.Control` — wraps input and trigger buttons
  - `Combobox.Input` — text entry field
  - `Combobox.Trigger` / `Combobox.ClearTrigger` — open dropdown / clear selection
- `Combobox.Positioner` — dropdown positioning wrapper
  - `Combobox.Content` — dropdown menu container
    - `Combobox.ItemGroup` / `Combobox.ItemGroupLabel` — grouped items
    - `Combobox.Item` / `Combobox.ItemText` / `Combobox.ItemIndicator` — individual option

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `collection` | `ListCollection` | Item data source managing options |
| `inputBehavior` | `"none" \| "autohighlight" \| "autocomplete"` | Input matching behavior |
| `multiple` | `boolean` | Enable multi-select mode |
| `value` / `defaultValue` | `string[]` | Controlled/uncontrolled selected values |
| `inputValue` / `defaultInputValue` | `string` | Controlled/uncontrolled search text |
| `open` / `defaultOpen` | `boolean` | Dropdown visibility |
| `selectionBehavior` | `"clear" \| "replace" \| "preserve"` | Behavior of input value on selection |
| `openOnChange` / `openOnClick` / `openOnKeyPress` | `boolean` | Opening triggers |
| `hideMode` | `HideMode` (default: `'display-none'`) | How to hide content when mounted but not present. `'display-none'`: HTML `hidden` attribute, effects stay alive. `'activity'`: React 19 `<Activity mode="hidden">`, effects pause, requires React 19+ (5.38.0) |
| `onValueChange` / `onInputValueChange` / `onHighlightChange` / `onOpenChange` | `function` | State change callbacks |
| `loading` | `boolean` | Whether results are being loaded. Sets `aria-busy` on the list and holds back the "No results" announcement until loading ends (5.40.0) |

## Notes

- Complies with the WAI-ARIA Combobox pattern. Keyboard: ArrowDown/Up to navigate or open, Home/End to jump, Enter to select, Escape to close.
- Data attributes: `[data-scope="combobox"]`, `[data-part]`, `[data-state="open"|"closed"]`, `[data-highlighted]`, `[data-checked]`, `[data-invalid]`, `[data-disabled]`, `[data-readonly]`.
- Uses `createListCollection` (via `useListCollection`) for item management, supporting `itemToString` / `itemToValue` for custom objects, `groupBy`, and `limit` for performance.
- Supports async search, virtualized rendering, and creatable options for new values.
- When used via Chakra UI v3, import from `@chakra-ui/react` instead; Chakra adds `size` / `variant` / `colorPalette` props.
- 5.40.0: the `onSelect` and `navigate` details include `modifiers` (`metaKey`, `ctrlKey`, `shiftKey`, `altKey`); a modifier-click on a link item opens the link as the browser would and still calls `onSelect`, so skip your own navigation while a modifier is held.
- 5.40.0: after typing, the result count is announced to screen readers. Customize via the `resultsCount`, `noResults` and `loading` translations; set one to `""` to turn that announcement off.
- Minimal example from the official Modifier Keys section (trimmed):

  ```tsx
  <Combobox.Root
    onSelect={(details) => {
      const { metaKey, ctrlKey, shiftKey, altKey } = details.modifiers
      if (metaKey || ctrlKey || shiftKey || altKey) return
      router.push(`/docs/${details.itemValue}`)
    }}
  />
  ```
- 5.40.1: on Apple platforms, the highlighted option is announced as well. Customize it with the `highlightedItem` translation, or return `""` to turn it off:

  ```tsx
  <Combobox.Root
    translations={{
      resultsCount: (count) => `${count} matches`,
      noResults: 'Nothing found',
      highlightedItem: ({ label, selected }) => (selected ? `${label}, selected` : label),
    }}
  >
    {/* ... */}
  </Combobox.Root>
  ```

- Source: https://ark-ui.com/docs/components/combobox (Ark UI @ark-ui/react 5.40.3, fetched 2026-12-23)
- Source: https://github.com/chakra-ui/ark/blob/8ba3f39d38cc5dfcd9b0b7c0f0135911d0e8e215/packages/react/CHANGELOG.md (@ark-ui/react 5.40.3, fetched 2026-12-23)

## Related

- [Select](./select.md)
- [Listbox](./listbox.md)
