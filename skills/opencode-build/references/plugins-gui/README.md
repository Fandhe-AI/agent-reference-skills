# plugins-gui

| Name | Description | Path |
| --- | --- | --- |
| GUI | GUI plugin overview, window half and app half | [overview.md](./overview.md) |
| Package | `./gui-experimental` export pointing at `plugin.toml` | [package.md](./package.md) |
| Manifest and folder | `plugin.toml` keys, folder layout, contract version | [define-plugin.md](./define-plugin.md) |
| Capabilities | Privileged host capabilities declared in `plugin.toml`, approval | [capabilities.md](./capabilities.md) |
| Run and reload | Load, approve, reload and inspect a GUI plugin | [loading-and-reload.md](./loading-and-reload.md) |
| Editor types and bundling | `tsconfig.json` base, esbuild flags, file limits | [build-bundle.md](./build-bundle.md) |
| Porting from Electron | Map of the legacy `@opencode/plugin/gui` exports | [porting.md](./porting.md) |
| Host services | `WindowContext`, `AppContext`, `ctx.GetService`, modules and globals | [host-apis.md](./host-apis.md) |
| Contributions | The 20 `ctx.Add*` methods, MCP tools, mention providers | [registries.md](./registries.md) |
| Command | `AddCommand`, keybinds, slash commands, `Commands.Run` | [command.md](./command.md) |
| Panel | `AddPanel`, instance tabs, narrow windows, closed tabs | [panel.md](./panel.md) |
| Settings pages | `AddSettingsPage` and `AddSetting` | [settings-page.md](./settings-page.md) |
| Slot | `AddSlot`, the 19 `SlotName` targets | [slot.md](./slot.md) |
| Menu items | `AddMenuItem`, `AddMenubarItem` | [menu-item.md](./menu-item.md) |
| TitlebarItem | `AddTitlebarItem` | [titlebar-item.md](./titlebar-item.md) |
| ComposerPill and Composer | `AddComposerPill`, `Composer` service: text, model, agent, attachments | [composer-pill.md](./composer-pill.md) |
| CodeBlock | `AddCodeBlock` and `AddCodeBlockAction` | [code-block.md](./code-block.md) |
| LinkHandler | `AddLinkHandler`, `Links` service | [link-handler.md](./link-handler.md) |
| File viewers and workspace | `AddFileViewer`, `Workspace` service | [file-viewer.md](./file-viewer.md) |
| Server sources | `AddServerSource`, `Servers` service | [server.md](./server.md) |
| Theme | `AddTheme`, `Theme` service, semantic color tokens | [theme.md](./theme.md) |
| Icons | `icons/*.svg` files, `<id>:<name>` names | [icons.md](./icons.md) |
| Build UI | `ui.*` nodes, `view.Memo`, layout, borders, `ui.canvas` | [build-ui.md](./build-ui.md) |
| Widgets and native views | Tabs, sliders, tables, charts, terminal / code / diff nodes | [ui-components.md](./ui-components.md) |
| Shaders and filters | `Shaders` service, WGSL, `ColorMatrix` filters | [shaders.md](./shaders.md) |
| Dialogs, popovers and menus | `AddDialog`, `AddPopover`, `Dialog`, `Popover`, `Menu` | [dialogs.md](./dialogs.md) |
| Toasts and notifications | `Toast` and `Notifications` services | [toasts.md](./toasts.md) |
| Layout, tabs and windows | `Layout`, `Tabs`, `Windows` services: panels, settings, drafts, tab strip, `AddWindow` | [layout.md](./layout.md) |
| Server requests and events | `Server` service, RPC calls, signals, `task` | [servers-events.md](./servers-events.md) |
| Contracts and registries | `Contracts` service, `Live`, the `browser` contract | [contracts-and-tokens.md](./contracts-and-tokens.md) |
| Stored state | `Store`, `App` data files, `Secrets` | [stored-state.md](./stored-state.md) |
| Sessions | `Sessions`, `Models`, `Timeline`, `Comments` services | [sessions-screen.md](./sessions-screen.md) |
| Review changes | `Diff` service, `ui.diffView` | [review-changes.md](./review-changes.md) |
| App, system and processes | `App`, `System`, `Process`, `Http`, `WebSocket` services | [system-environment.md](./system-environment.md) |
| Browser and embeds | `Browser` and `Embeds` services, `ui.browserSurface`, `ui.embed` | [embeds.md](./embeds.md) |
| Translate | `locales/<lang>.json`, `I18n` service | [i18n.md](./i18n.md) |
