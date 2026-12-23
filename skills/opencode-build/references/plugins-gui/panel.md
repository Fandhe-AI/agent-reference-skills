---
source: https://opencode.ai/docs/build/plugins/gui/#contributions
---

# Panel

Add a tab to the side region of a session.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/workbench/init.js

```js
ctx.AddPanel({
    id: "shell",
    title: "Scratch terminal",
    icon: "console",
    list: (_sessionId, open) => open.map((id, i) => ({ instance: id, title: `Terminal ${i + 1}` })),
    render: (_view, props) => {
        const pty = terminalFor(props.sessionId, props.instance || "");
        return ui.terminalSurface({
            key: `pty-${pty.Id}`,
            session: pty,
            w: "full",
            h: "full",
            focused: props.active,
        });
    },
    label: (_view, props) => {
        const pty = terminals[props.instance || ""];
        return ui.row({ gap: 6, align: "center" }, [
            ui.icon("console", { size: 14, color: props.active ? "icon-strong" : "icon-weak" }),
            ui.text(pty ? pty.Title() : "Terminal", { size: 12, truncate: true }),
        ]);
    },
    onClose: (props) => {
        const pty = terminals[props.instance || ""];
        if (pty) {
            pty.Close();
            delete terminals[pty.Id];
        }
    },
});
```

## Options / Props

### PanelSpec

A panel: tabs in a session's side region. Desktop's plugin API calls it `Panel`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `title` | `string` | Its tab and launcher title. |
| `description` | `string \| undefined` | The launcher card's second line. |
| `icon` | `IconName \| undefined` | Its icon. |
| `order` | `number \| undefined` | Launcher order, ascending. |
| `wide` | `boolean \| undefined` | Asks for the wider session minimum while open. |
| `width` | `number \| undefined` | A width of its own for the side region, in points. |
| `transient` | `boolean \| undefined` | Its tabs are not restored. |
| `launcher` | `boolean \| undefined` | Offered in the + menu and the New tab view. Defaults to true. |
| `first` | `boolean \| undefined` | Its tab sits at the front of the strip. |
| `fallback` | `boolean \| undefined` | Its tab is selected when the selected tab closes. |
| `mobile` | `PanelMobileView \| undefined` | Its view in a narrow window: a switcher tab or a More drawer row. Without one, a narrow window doesn't offer it. |
| `enabled` | `boolean \| ((sessionId: string) => boolean) \| undefined` | False withdraws the panel: no tab, launcher or narrow view. Defaults to true. A function offers it per session, as Desktop's panel accessor does (`session.project` for Session details): the host calls it with the routed session as it lists panels, and again only once something it read changes. Keep it cheap and synchronous. |
| `pane` | `PanelPane \| undefined` | The pane a new tab opens in beside none of the plugin's others. Defaults to `side`. |
| `closed` | `ClosedTab \| undefined` | What Recently closed lists for its closed tab. |
| `isWide` | `(() => boolean) \| undefined` | Asks for the wider session minimum while it returns true. Read on every layout: keep it cheap and synchronous. |
| `tabTitle` | `((sessionId: string) => string) \| undefined` | Its tab's title in a session, instead of `title`, such as a count that changes. Keep it cheap and synchronous. |
| `list` | `((sessionId: string, open: string[]) => PanelTab[]) \| undefined` | Makes it an instance panel: lists the session's tabs from the stored instance ids in `open`. A tab's key is `<plugin>:<instance>`; a panel without `list` has one tab, `<plugin>:<id>`. |
| `render` | `(view: View, props: PanelProps) => UiNode \| null \| undefined` | Draws a tab's content. |
| `label` | `((view: View, props: PanelTabLabelProps) => UiNode \| null \| undefined) \| undefined` | Draws the tab's label in the strip, instead of its icon and title. |
| `onClose` | `((props: PanelProps) => void) \| undefined` | Runs after the tab leaves the strip. |
| `onFocus` | `((props: PanelProps) => void) \| undefined` | Runs as the tab becomes selected. |
| `closedTab` | `((props: PanelProps) => ClosedTab \| null \| undefined) \| undefined` | What Recently closed keeps of a tab as it closes, instead of `closed`; `null \| undefined` keeps nothing. Keep it cheap and synchronous. |
| `restore` | `((props: PanelProps, data?: string) => void) \| undefined` | Brings a tab back from Recently closed with its `ClosedTab.data`. Without it, the tab's key opens again. |

### PanelProps

What a panel's render receives.

| Field | Type | Description |
| --- | --- | --- |
| `sessionId` | `string` | The routed session. |
| `directory` | `string` | Its workspace folder. |
| `instance` | `string \| undefined` | An instance panel's tab. |
| `active` | `boolean` | The tab is selected. |
| `placement` | `"side" \| "mobile"` | Where it renders. |
| `restored` | `boolean \| undefined` | In `onFocus`: the selection came back with a restored strip rather than from the user. |
| `width` | `number` | The pane's width in points: lay out for it as a container query would. |
| `height` | `number` | The pane's height in points. |
| `drawer` | `Record<string, any> \| undefined` | In a narrow window's More drawer, the nested view this panel opened there with `Layout.OpenDrawerView`: its `data`. `null \| undefined` while the drawer shows the panel's own view. |
| `pane` | `ResolvedPanelPane \| undefined` | The actual native pane for a desktop panel render, after tab placement. Omitted on mobile and in lifecycle callbacks when placement is unknown. Distinct from PanelSpec.pane and PanelProps.placement. Since 1.16. |
| `compact` | `boolean \| undefined` | True when the native pane is currently displaying this panel under its transient compact (tape) size override. Since 1.16. |

### PanelTabLabelProps

What a panel's `label` render receives.

| Field | Type | Description |
| --- | --- | --- |
| `sessionId` | `string` | The routed session. |
| `instance` | `string \| undefined` | An instance panel's tab. |
| `active` | `boolean` | The tab is selected. |
| `preview` | `boolean` | The tab is the replaceable preview tab. |

### PanelTab

One tab an instance panel lists.

| Field | Type | Description |
| --- | --- | --- |
| `instance` | `string` | The instance id. |
| `title` | `string` | The accessible name, and the label without a `label` render. |
| `pinned` | `boolean \| undefined` | Listed before every other tab, never closed or dragged. |
| `missing` | `boolean \| undefined` | Struck through, such as a deleted file. |
| `file` | `string \| undefined` | The workspace file the tab shows. |
| `icon` | `IconName \| undefined` | Its icon, instead of the panel's. A tab showing `file` defaults to the file's type icon. |
| `transient` | `boolean \| undefined` | A launcher tab: the next preview replaces it, and closing it keeps nothing in Recently closed. |
| `draggable` | `boolean \| undefined` | Drags between panes. Defaults to true. |
| `fallback` | `boolean \| undefined` | Selected when the selected tab closes. |
| `hidden` | `boolean \| undefined` | Listed but not drawn in the strip: it holds a restored selection until the panel can show it. |

### ClosedTab

What Recently closed lists for a panel's closed tab.

| Field | Type | Description |
| --- | --- | --- |
| `title` | `string \| undefined` | Its title, instead of the tab's. |
| `icon` | `IconName \| undefined` | Its icon. |
| `detail` | `string \| undefined` | Muted text after its title, such as a page's host. |
| `data` | `string \| undefined` | What `restore` gets back, such as a page's address. |

### PanelMobileView

A panel's view in a narrow window (below 768 points), where the side region folds into a Session / More switcher. Its render gets `placement` `"mobile"`. Desktop's plugin API calls it `MobileView`.

| Field | Type | Description |
| --- | --- | --- |
| `title` | `string` | Its label in the switcher or the More drawer. |
| `order` | `number` | Views list in ascending order. |
| `kind` | `PanelMobileKind` | Where it is offered: a switcher tab, a More row that replaces the conversation, or a More row that opens in the drawer. |
| `icon` | `IconName \| undefined` | Its icon in the More drawer. |
| `cached` | `boolean \| undefined` | Once shown, it stays mounted while another view shows. Defaults to false: it mounts each time it is shown. |

### PanelMobileKind

Where a panel's narrow-screen view is offered.

| Value | Meaning |
| --- | --- |
| `"tab"` | A tab of the narrow view switcher, beside Session. It replaces the conversation. |
| `"menu"` | A row of the switcher's More drawer. It replaces the conversation. |
| `"drawer"` | A row of the More drawer that opens inside the drawer, over the conversation. |

### PanelPane

A pane of the session's side region.

| Value | Meaning |
| --- | --- |
| `"side"` | The side pane. The default. |
| `"bottom"` | The bottom pane, under the conversation and the side pane. |
| `"dock"` | Where Settings › Terminal places a new terminal: the side or the bottom pane. |

## Notes

- The `Terminal` service needs the `terminal` capability in `plugin.toml`. The official sample targets contract 1.0 and declares none; see [Capabilities](./capabilities.md).
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#contributions (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Layout, tabs and windows](./layout.md)
- [Build UI](./build-ui.md)
- [Widgets and native views](./ui-components.md)
