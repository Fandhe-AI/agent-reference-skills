<!-- source: https://code.claude.com/docs/en/desktop-wsl.md / last verified: 2026-12-23 -->

# Claude Code Desktop in WSL

Run Code sessions inside a WSL 2 distribution on Windows. The session's Claude Code process, tools, and git all execute inside the distribution using native Linux paths.

## Signature / Usage

Adapted (not in the official docs): outline of the official UI steps, not a command or config file.

```text
1. Start a new session in the Code tab
2. Pick a WSL 2 distribution (centered prompt box: Runs on menu > Other machines, or folder menu > Environments > Other machines;
   otherwise: the environment selector under WSL)
3. Choose a folder (Linux paths, e.g. /home/you/project)
4. Trust the folder (per distribution + folder)
```

## Options / Props

| Requirement | Value |
|------|-------------|
| OS | Windows 10 or 11 with WSL 2 (WSL 1 not supported) |
| Distribution | At least one installed (e.g. Ubuntu) |
| Tools | `git` installed inside the distribution |

## Notes

- Use a WSL session when the repository lives inside the distribution's filesystem; working on those files from Windows goes through a network filesystem, which is slow and breaks file watching
- The environment selector is under the prompt box (above it in the earlier layout), or in the menus under a centered prompt box; the session starts in the distribution's home directory. The first session in a distribution takes a little longer while Claude sets up inside it. A `\\wsl.localhost\...` folder opened from the normal folder picker reopens inside that distribution
- Trust is granted per distribution and folder; a folder trusted in one distribution or on Windows itself is not automatically trusted elsewhere
- "Open in editor" opens VS Code connected via Remote - WSL
- Parallel sessions, side chats, visual diff review, branch/PR status, and worktrees all work, backed by the git and toolchain inside the distribution
- Limits in WSL sessions: plugins are not available; if the file pane is view-only, ask Claude to edit the file (Claude Desktop v19.28495.1+ can edit most text files in WSL sessions, but not with a third-party provider; see `desktop.md`); if the **+** menu shows **Add image** in place of **Add files or photos**, only images can be attached (@mention other files from the session's folder)
- The integrated terminal and connectors may be missing: with a Claude account, update Desktop; with a third-party provider, **Connectors** works from Claude Desktop v7.37095.0 (update with **Help > Check for Updates…** or the Microsoft Store)
- On organization-managed devices, WSL sessions may be unavailable; if session start fails with a message that the device is managed, it is controlled by your administrator (see `admin-setup.md#decide-how-settings-reach-devices` in the official docs)
- Source: https://code.claude.com/docs/en/desktop-wsl.md (fetched 2026-12-23)
- The first block under Signature / Usage is an editorial outline of the official UI steps, not an official example.

## Related

- [Desktop application](./desktop.md)
- [Get started with the desktop app](./desktop-quickstart.md)
