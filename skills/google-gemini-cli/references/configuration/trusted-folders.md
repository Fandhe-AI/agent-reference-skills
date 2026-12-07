---
source: https://geminicli.com/docs/cli/trusted-folders
---

# Trusted folders

Trusted Folders is a security setting that controls which projects can use the full capabilities of Gemini CLI. The CLI asks you to approve a folder before loading any project-specific configuration from it.

## Signature / Usage

The feature is disabled by default. Enable it in your user `settings.json`:

```json
{
  "security": {
    "folderTrust": {
      "enabled": true
    }
  }
}
```

## Options / Props

### Trust dialog choices

| Choice | Description |
| --- | --- |
| Trust folder | Grants full trust to the current folder (for example, `my-project`). |
| Trust parent folder | Grants trust to the parent directory (for example, `safe-projects`), which automatically trusts all of its subdirectories. |
| Don't trust | Marks the folder as untrusted. The CLI operates in a restricted "safe mode." |

### Headless bypass

| Method | Description |
| --- | --- |
| `--skip-trust` | Command-line flag. |
| `GEMINI_CLI_TRUST_WORKSPACE=true` | Environment variable. |

### Environment variables

| Variable | Description |
| --- | --- |
| `GEMINI_CLI_TRUSTED_FOLDERS_PATH` | Absolute file path overriding the default trust file location `~/.gemini/trustedFolders.json`. |
| `GEMINI_CLI_TRUST_WORKSPACE` | Set to `true` to trust the current workspace for the session. |

## Notes

- The choice is saved in `~/.gemini/trustedFolders.json`, so you are asked once per folder.
- Trust prompt in the macOS Seatbelt sandbox: Gemini CLI cannot read or write `~/.gemini/trustedFolders.json` from inside the sandbox, so it resolves folder trust before starting the sandbox. If the folder already has a trust decision, it is applied without asking again; otherwise the CLI asks in the terminal before the sandbox starts, offering the same choices and discovery results, and saves the choice to `~/.gemini/trustedFolders.json`.
- Discovery phase: before you choose, the trust dialog lists Commands (custom `.toml` command definitions), MCP Servers, Hooks, Skills (local agent skills), and Setting overrides found in the project. It also highlights Security Warnings (for example, auto-approving certain tools or disabling the security sandbox) and Discovery Errors (for example, a malformed `settings.json`).
- Untrusted workspace ("safe mode") disables:
  1. Workspace settings: `.gemini/settings.json` from the project is not loaded.
  2. Environment variables: no `.env` files from the project are loaded.
  3. Extension management: you cannot install, update, or uninstall extensions.
  4. Tool auto-acceptance: you are always prompted before any tool is run.
  5. Automatic memory loading from directories specified in local settings.
  6. MCP servers do not connect.
  7. Custom commands are not loaded from `.toml` files, including project-specific and global user commands.
- Headless and automated environments (for example, CI/CD): if the folder is untrusted and Folder Trust is enabled, the CLI throws a `FatalUntrustedWorkspaceError` and exits. The bypass methods above trust the current workspace for the duration of the session without prompting. For CI/CD guidance, see the Gemini CLI trust guidance for GitHub Actions: https://github.com/google-github-actions/run-gemini-cli/blob/main/docs/trust-guidance.md
- Managing trust: run `/permissions` within the CLI to change the trust level for the current folder; inspect `~/.gemini/trustedFolders.json` to see all trusted and untrusted rules.
- Trust check order: (1) IDE trust signal, if using IDE integration, takes highest priority; (2) if the IDE is not connected, the central `~/.gemini/trustedFolders.json` file is checked.
- Gemini CLI's folder trust is separate from Claude Code, OpenAI Codex and OpenCode permission and trust models (anthropic-claude-code-admin, openai-codex, opencode-usage skills).
- Source inconsistency: this page says the Trusted Folders feature is "**disabled by default**" and must be enabled with `security.folderTrust.enabled`, while the settings reference tables (https://geminicli.com/docs/cli/settings) and the configuration reference (https://geminicli.com/docs/reference/configuration) give `security.folderTrust.enabled` a default of `true`. Both are reproduced as written in the source.
- Source: https://geminicli.com/docs/cli/trusted-folders (v0.72.1)

## Related

- [Settings reference tables](./settings-reference.md)
- [Custom commands](./custom-commands.md)
- [Enterprise configuration](./enterprise-configuration.md)
