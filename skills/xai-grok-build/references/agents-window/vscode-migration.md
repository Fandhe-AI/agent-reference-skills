---
source: https://docs.grok.com/build/agents-window/configuration/migrations/vscode
---

# VS Code migration

Grok Build is based upon the VS Code codebase, so existing VS Code settings can be migrated, either with one-click import or by exporting and importing a profile.

## Signature / Usage

Move the activity bar back to vertical orientation with the `workbench.activityBar.orientation` setting:

```text
workbench.activityBar.orientation
```

```text
vertical
```

## Options / Props

### Migration paths

| Path | Steps |
| --- | --- |
| One-click import | Open Grok Build Settings, go to General > Account, under "VS Code Import" click Import. Transfers extensions, themes, settings, and keybindings. |
| Export a profile (VS Code) | Open the Command Palette, search "Preferences: Open Profiles (UI)", find the profile in the left sidebar, click the 3-dot menu and select "Export Profile", export to a local machine or a GitHub Gist. |
| Import a profile (Grok Build) | Open the Command Palette, search "Preferences: Open Profiles (UI)", click the dropdown next to 'New Profile' and click 'Import Profile', paste the Gist URL or choose 'Select File', click 'Import', then choose the new profile in the sidebar and click the tick icon to activate it. |

## Notes

- Settings menus: **Settings** is opened via the Command Palette by typing "Grok Build Settings"; **VS Code Settings** by typing "Preferences: Open Settings (UI)". In the source, the keyboard shortcut glyphs in these steps are missing (blank), so shortcuts are not reproduced here.
- Version updates: Grok Build regularly rebases onto the latest VS Code version; to ensure stability it often uses slightly older VS Code versions.
- Activity bar orientation: the activity bar is horizontal to optimize space for the AI chat interface. For vertical: open the Command Palette, search "Preferences: Open Settings (UI)", search `workbench.activityBar.orientation`, set the value to `vertical`, and restart Grok Build.
- Distinct from Claude Code, OpenAI Codex, and OpenCode IDE integrations; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/configuration/migrations/vscode (retrieved 2026-12-07)

## Related

- [Quickstart](./quickstart.md)
- [Agents Window](./agents-window.md)
