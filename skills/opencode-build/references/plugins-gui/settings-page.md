---
source: https://opencode.ai/docs/build/plugins/gui/#contributions
---

# Settings pages

Add a page to Settings, a section to a host page, or one row to Settings > Plugins.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/wsl-lite/init.js

```js
ctx.AddSettingsPage({
    id: "wsl",
    title: "WSL",
    page: "servers",
    entries: [
        {
            id: "wsl-auto-start",
            title: "Start WSL servers with the app",
            keywords: "wsl linux distro server start",
        },
    ],
    render: (view) => {
        let count = 0;
        for (const server of Servers.List()) {
            if (server.label === "WSL") count += 1;
        }
        return ui.settingsList({ title: `WSL (${count} distros)` }, [
            ui.settingsRow(
                {
                    id: "wsl-auto-start",
                    title: "Start WSL servers with the app",
                    description: App.Platform === "windows" ? undefined : "Only on Windows",
                },
                ui.switch({
                    checked: autoStart.Get(),
                    disabled: App.Platform !== "windows",
                    onChange: view.Handler((event) => {
                        autoStart.Set(event.checked === true);
                    }),
                })
            ),
        ]);
    },
});
```

A single setting row:

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/session-stats/init.js

```js
ctx.AddSetting({
    id: "show-spend",
    title: "Show session spend",
    description: "Display the session's cost in USD in the Session stats panel",
    keywords: "cost spend usd billing stats",
    render: (view) =>
        ui.switch({
            key: "session-stats-show-spend",
            label: "Show session spend",
            checked: showSpend.Get(),
            onChange: view.Handler((event) => {
                showSpend.Set(event.checked === true);
            }),
        }),
});
```

## Options / Props

### SettingsPageSpec

A settings page, or a section on a host page. Desktop's plugin API calls it `SettingsPage`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | The page's id, also for `Layout.OpenSettings`. |
| `title` | `string` | Its navigation label. |
| `description` | `string \| undefined` | The line under the page's title. A section on a host page has none. |
| `icon` | `IconName \| undefined` | Its navigation icon. |
| `page` | `HostSettingsPage \| undefined` | Adds a section to this host page instead of a page of its own. |
| `about` | `boolean \| undefined` | Lists the page in the About group, such as release notes. |
| `entries` | `SettingEntry[] \| undefined` | Search entries. |
| `render` | `(view: View, props: SettingsPageProps) => UiNode \| null \| undefined` | Draws the page or section. |
| `renderActions` | `((view: View) => UiNode \| null \| undefined) \| undefined` | Draws controls at the end of the page's header, such as a link out. |

### SettingEntry

A settings search entry, indexed without drawing the page.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | The `ui.settingsRow` id search reveals. |
| `title` | `string` | The title in search results. |
| `description` | `string \| undefined` | Its second line. |
| `keywords` | `string \| undefined` | More words search matches. |

### SettingsPageProps

What a settings page's render receives.

| Field | Type | Description |
| --- | --- | --- |
| `target` | `string \| undefined` | The entry id settings search is revealing. |

### HostSettingsPage

A host settings page a settings page can add a section to.

| Value | Meaning |
| --- | --- |
| `"general"` | Settings › General. |
| `"servers"` | Settings › Servers. |

### SettingSpec

A row in Settings › Plugins, under this plugin.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its search id. |
| `title` | `string` | The row's title. |
| `description` | `string \| undefined` | A line under the title. |
| `keywords` | `string \| undefined` | More words settings search matches. |
| `render` | `(view: View) => UiNode \| null \| undefined` | Draws the row's control. |

## Notes

- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#contributions (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Stored state](./stored-state.md)
- [Contributions](./registries.md)
