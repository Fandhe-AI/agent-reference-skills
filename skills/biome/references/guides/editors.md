# Set up your editor

Source: https://biomejs.dev/configuration/editors/

Biome comes with a language server, so editor extensions give you the same diagnostics, formatting, and assist actions as the CLI while you type or save your code. The Biome team maintains the extensions for VS Code, Zed, and IntelliJ. Helix connects to Biome's language server directly, and extensions for other editors are maintained by the community.

## Signature / Usage

### VS Code

Install the Biome extension from the Visual Studio Marketplace (Extensions view, search **Biome**, **Install**). VSCodium, Cursor, and other derivatives install it from the Open VSX registry.

To make Biome the default formatter, open a supported file, open the Command Palette, select **Format Document With...**, **Configure Default Formatter**, then **Biome**. Then run **Format Document** (whole file) or **Format Selection**.

Format on save:

```json
{
  "editor.formatOnSave": true
}
```

Fix and sort imports on save:

```json
{
  "editor.codeActionsOnSave": {
    "source.fixAll.biome": "explicit",
    "source.organizeImports.biome": "explicit"
  }
}
```

`source.fixAll.biome` applies safe fixes and `source.organizeImports.biome` sorts imports; either can be enabled on its own. To apply unsafe fixes on save, make the code fix of the rule safe (`linter/introduction.md`). To apply a fix manually, select the diagnostic and click **Quick Fix**. Every extension setting is in `reference/vscode.md`.

### Zed

Install from the Command Palette: **zed: extensions**, search **Biome**, **Install**. Set Biome as the formatter per language (not globally):

```json5
{
  "languages": {
    "Astro": { "formatter": { "language_server": { "name": "biome" } } },
    "CSS": { "formatter": { "language_server": { "name": "biome" } } },
    "GraphQL": { "formatter": { "language_server": { "name": "biome" } } },
    "HTML": { "formatter": { "language_server": { "name": "biome" } } },
    "JSON": { "formatter": { "language_server": { "name": "biome" } } },
    "JSONC": { "formatter": { "language_server": { "name": "biome" } } },
    "JSX": { "formatter": { "language_server": { "name": "biome" } } },
    "JavaScript": { "formatter": { "language_server": { "name": "biome" } } },
    "Svelte": { "formatter": { "language_server": { "name": "biome" } } },
    "TSX": { "formatter": { "language_server": { "name": "biome" } } },
    "TypeScript": { "formatter": { "language_server": { "name": "biome" } } },
    "Vue.js": { "formatter": { "language_server": { "name": "biome" } } },
  }
}
```

Run **editor: format** from the Command Palette. A global Biome formatter setting can break languages Biome does not support (`reference/zed.md`, "Avoid global settings").

Zed formats on save only for some languages by default (such as Astro and GraphQL). To format every file on save:

```json5
{
  "format_on_save": "on"
}
```

Fix and sort imports on save: add Biome's code actions to `code_actions_on_format`. They run every time Zed formats a file, so they run on save only when `format_on_save` is on:

```json5
{
  "languages": {
    "JavaScript": {
      "formatter": { "language_server": { "name": "biome" } },
      "code_actions_on_format": {
        "source.fixAll.biome": true,
        "source.organizeImports.biome": true
      }
    },
    "TypeScript": {
      "formatter": { "language_server": { "name": "biome" } },
      "code_actions_on_format": {
        "source.fixAll.biome": true,
        "source.organizeImports.biome": true
      }
    },
    "TSX": {
      "formatter": { "language_server": { "name": "biome" } },
      "code_actions_on_format": {
        "source.fixAll.biome": true,
        "source.organizeImports.biome": true
      }
    }
  }
}
```

Unsafe fixes on save need the rule's code fix to be made safe (`linter/introduction.md`). Every extension setting is in `reference/zed.md`.

### IntelliJ (and other JetBrains IDEs, e.g. WebStorm)

Install the Biome plugin from the JetBrains Marketplace (**Settings**, **Plugins**, **Marketplace**, search **Biome**, **Install**, restart the IDE). To install from disk: download the `.zip` from the **Versions** tab of the plugin page, then **Plugins**, settings button, **Install Plugin from Disk...**. The plugin's options are on the **Biome** page of the IDE settings.

- Format: select **Enable LSP-based code formatting**; the **Reformat Code** action (Ctrl+Alt+L, or Option+Shift+Cmd+L on macOS) then uses Biome
- Format on save: select **Run format on save**
- Fix and sort imports on save: select **Run safe fixes on save** and/or **Sort import on save**. They also appear under **Tools** > **Actions on Save** as **Run Biome format**, **Run Biome apply safe fixes**, **Run Biome sort import**
- Apply a fix manually: place the cursor on the diagnostic and press Alt+Enter (Option+Return on macOS)

### Helix

Helix has no extension. It connects through the `biome lsp-proxy` command (language server over standard input and output). In `languages.toml`, define Biome as a language server and add it to each language, disabling formatting in the other language servers of that language so only Biome formats:

```toml
[language-server.biome]
command = "biome"
args = ["lsp-proxy"]

[[language]]
name = "javascript"
language-servers = [ { name = "typescript-language-server", except-features = [ "format" ] }, "biome" ]

[[language]]
name = "typescript"
language-servers = [ { name = "typescript-language-server", except-features = [ "format" ] }, "biome" ]
```

Run `:format` to format a file. To use Biome with another language such as JSON or CSS, add a `[[language]]` block for it. To format on save, set `auto-format = true` for each language:

```toml
[[language]]
name = "typescript"
language-servers = [ { name = "typescript-language-server", except-features = [ "format" ] }, "biome" ]
auto-format = true
```

Helix has no setting to run code actions on save. To apply a fix or sort imports, press Space then `a` and select the Biome action.

To make Helix apply project-specific settings, add Biome's configuration files to `roots`:

```toml
[language-server.biome]
command = "biome"
args = ["lsp-proxy"]

[[language]]
name = "typescript"
roots = ["biome.json", "biome.jsonc", "package.json"]
language-servers = [ { name = "typescript-language-server", except-features = [ "format" ] }, "biome" ]
auto-format = true
```

An inline configuration can also be passed under `[language-server.biome.config.biome.inlineConfig]` (`reference/language-server.md`):

```toml
[language-server.biome.config.biome.inlineConfig]
linter.rules.suspicious.noConsole = "off"
```

### Other editors (community-maintained)

| Editor | Install |
|--------|---------|
| Vim | ALE supports Biome |
| Neovim | nvim-lspconfig (Biome config), ALE, or coc-biome for coc.nvim |
| Sublime Text | LSP-biome |
| Emacs | lsp-mode + lsp-biome |
| Nova | Biome extension from Panic extensions |

## Notes

- If you are migrating from ESLint and Prettier, disable or uninstall their extensions. Two formatters running on save will fight over the same file.
- Since 2.6 the official editors page also covers installation, format on save, and fix/sort imports on save for VS Code, Zed, IntelliJ, and Helix (previously in the VS Code and Zed reference pages); the extension reference pages keep the full settings lists.
- Source: https://biomejs.dev/configuration/editors/ (website commit 7e55b3de, 2.6.10, fetched 2026-12-10)

## Related

- [vscode](../reference/vscode.md)
- [zed](../reference/zed.md)
- [language-server](../reference/language-server.md)
- [language-support](../internals/language-support.md)
