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
| Icons | `icons/*.svg` files, `<id>:<name>` names | [icons.md](./icons.md) |
| Contracts and registries | `Contracts` service, `Live`, the `browser` contract | [contracts-and-tokens.md](./contracts-and-tokens.md) |
| Stored state | `Store`, `App` data files, `Secrets` | [stored-state.md](./stored-state.md) |
