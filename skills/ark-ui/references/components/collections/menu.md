# Menu

A list of selectable options that appears when a user interacts with a trigger button, supporting grouping, checkboxes, radio groups, nested menus, and context menus.

## Signature / Usage

```tsx
import { Menu } from "@ark-ui/react"

const App = () => (
  <Menu.Root onSelect={(details) => console.log(details.value)}>
    <Menu.Trigger>Open Menu</Menu.Trigger>
    <Menu.Positioner>
      <Menu.Content>
        <Menu.Item value="edit">Edit</Menu.Item>
        <Menu.Item value="delete">Delete</Menu.Item>
      </Menu.Content>
    </Menu.Positioner>
  </Menu.Root>
)
```

## Anatomy

- `Menu.Root` — container
- `Menu.Trigger` — button that opens the menu
- `Menu.Indicator` — visual indicator (e.g. chevron)
- `Menu.Positioner` — positioning wrapper
- `Menu.Content` — menu container
- `Menu.Arrow` / `Menu.ArrowTip` — optional arrow pointer
- `Menu.Item` — individual menu option
- `Menu.ItemGroup` / `Menu.ItemGroupLabel` — grouped items with labels
- `Menu.Separator` — visual divider
- `Menu.CheckboxItem` — checkbox option
- `Menu.RadioGroup` / `Menu.RadioItem` — radio button options
- `Menu.ContextTrigger` — right-click trigger
- `Menu.TriggerItem` — submenu trigger

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `open` / `defaultOpen` | `boolean` | Control open state |
| `onSelect` | `function` | Callback when item is selected |
| `closeOnSelect` | `boolean` | Auto-close after selection (default: `true`) |
| `loopFocus` | `boolean` | Wrap keyboard navigation |
| `typeahead` | `boolean` | Enable character-based navigation |
| `positioning` | `object` | Dynamic positioning options |
| `initialFocusEl` | `() => MaybeElement \| false` | Element to focus when the menu opens. Return `false` to skip moving focus, or `null` to use the default (5.40.1) |
| `finalFocusEl` | `() => MaybeElement` | Element to focus when the menu closes. Return `null` to use the default: the trigger, or the element focused before a context menu opened (5.40.1) |
| `lazyMount` / `unmountOnExit` | `boolean` | Performance optimizations |
| `hideMode` | `HideMode` (default: `'display-none'`) | How to hide content when mounted but not present. `'display-none'`: HTML `hidden` attribute, effects stay alive. `'activity'`: React 19 `<Activity mode="hidden">`, effects pause, requires React 19+ (5.38.0) |

## Notes

- Follows the WAI-ARIA menu pattern. Keyboard: Space/Enter to select, Arrow Up/Down to navigate, Arrow Left/Right to open/close submenus, Esc to close.
- Data attributes: `[data-state="open"|"closed"]`, `[data-highlighted]`, `[data-disabled]`, `[data-value]`.
- Items can render as links via `asChild`; `Menu.ContextTrigger` enables right-click context menus; `Menu.TriggerItem` nests submenus.
- When used via Chakra UI v3, import from `@chakra-ui/react` instead; Chakra adds `size` / `variant` / `colorPalette` props.
- 5.40.0: pressing Enter on a link item calls `onSelect` and closes the menu. The `onSelect` and `navigate` details include `modifiers`, so Cmd/Ctrl + Enter can be left to the browser:

  ```tsx
  <Menu.Root
    onSelect={(details) => {
      if (details.modifiers.metaKey || details.modifiers.ctrlKey) return
      // ...
    }}
  />
  ```
- 5.40.1: `Menu.ContextTrigger` forwards `value` the same way `Menu.Trigger` does. Pass a `value` to each one to share one menu across several targets: right-clicking another trigger while the menu is open moves it there, and `onTriggerValueChange` reports which trigger is active.
- Focus Management: by default the menu focuses its content when it opens and returns focus to the trigger when it closes (5.40.1 adds the two props to pick other elements):

  ```tsx
  <Menu.Root initialFocusEl={() => searchInputRef.current} finalFocusEl={() => saveButtonRef.current}>
    {/* ... */}
  </Menu.Root>
  ```

- Source: https://ark-ui.com/docs/components/menu (Ark UI @ark-ui/react 5.40.3, fetched 2026-12-23)
- Source: https://github.com/chakra-ui/ark/blob/8ba3f39d38cc5dfcd9b0b7c0f0135911d0e8e215/packages/react/CHANGELOG.md (@ark-ui/react 5.40.3, fetched 2026-12-23)

## Related

- [Select](./select.md)
