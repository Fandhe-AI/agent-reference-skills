---
source: https://opencode.ai/docs/build/plugins/gui/#contributions
---

# TitlebarItem

Add a button to the title bar.

## Signature / Usage

Snippet taken from https://opencode.ai/docs/build/plugins/gui/#contributions

```ts
ctx.AddTitlebarItem({
  id: "open-btn",
  alwaysInTitlebar: true,
  show: () => ({ icon: "acme:logo", label: "Acme" }),
  run: () => Layout.OpenPanel("main"),
})
```

## Options / Props

### TitlebarItemSpec

A pill at the titlebar's end. Desktop's plugin API calls it `TitlebarItem`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `show` | `() => TitlebarItemView \| null \| undefined` | What it shows, or `null \| undefined` to hide it. Called again after `Contribution.Refresh` and after any signal the plugin fires. |
| `run` | `(() => void) \| undefined` | Runs when the user clicks it. |
| `alwaysInTitlebar` | `boolean \| undefined` | When true, keep this item in the top titlebar even in Side-Tabs layout instead of moving it to the sidebar footer. Since 1.22. |

### TitlebarItemView

What a titlebar item shows.

| Field | Type | Description |
| --- | --- | --- |
| `label` | `string` | The visible label. |
| `title` | `string \| undefined` | The accessible name, when it differs from the label. |
| `icon` | `IconName \| undefined` | Its icon. Defaults to a download arrow. |
| `busy` | `boolean \| undefined` | Shows a spinner and disables it. |
| `pressed` | `boolean \| undefined` | Shows it pressed. |

## Notes

- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#contributions (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Contributions](./registries.md)
- [Icons](./icons.md)
