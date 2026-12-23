---
source: https://antigravity.google/docs/sandbox
---

# Terminal sandbox: previous permission settings (business and enterprise accounts)

Sandbox configuration for business and enterprise accounts: global and project settings, security presets, and `unsandboxed` escape hatches.

## Signature / Usage

```text
unsandboxed(git push)
unsandboxed(regex:docker compose .*)
```

## Options / Props

| Preset | Terminal Command Auto Execution | Outside-of-folders file access |
| --- | --- | --- |
| **Default** | Require Review | Always Ask |
| **Full machine** | Require Review | Allow |
| **Turbo mode** | Always Proceed | Allow |

## Notes

- Available on: Antigravity App (business and enterprise accounts). The terminal sandbox isolates agent shell commands; sandboxed commands can write to project folders, temporary directories, and common build caches, and read system directories; sensitive files and directories (`~/.ssh`, `.env`, `~/.git-credentials`, and user configuration folders) are blocked by default and network access is limited to domains you've approved. On Windows the sandbox requires Windows 11 24H2 or later with the August 2026 update or later, and folders outside your user profile are readable but not writable inside it.
- Global settings (**Settings** > **Permissions**, under **Global Permissions**): **Enable Sandbox Mode (Preview)** runs agent terminal commands inside the sandbox; **Terminal Command Auto Execution** set to **Proceed in Sandbox** lets sandboxed commands run without approval while commands that need to run outside the sandbox still ask first (the other options are **Require Review** and **Always Proceed**).
- Project settings: select a project under **Settings** > **Projects** to override; each setting gains an **Inherit Global** option, and **Enable Sandbox Mode** becomes a dropdown: **Inherit Global**, **Enabled**, or **Disabled**.
- Security presets (the **Security Preset** dropdown) bundle terminal and file access policies. None of the presets turn the sandbox on; enabling **Enable Sandbox Mode** switches the preset to **Custom**, where you set each option yourself (a common combination is the sandbox with **Proceed in Sandbox**).
- Unsandboxed commands: when a command needs to run outside the sandbox (it matches an `unsandboxed(...)` rule, the agent requested it, or the sandbox is disabled) it runs on your host with full privileges; depending on your execution policy, the agent pauses for approval first.
- Permissions integration: project folders mounted read-write; `read_file` allowed paths mounted read-only; `write_file` allowed paths mounted read-write (use absolute paths or `*` when the sandbox is enabled); everything else inaccessible except Windows folders outside your user profile (readable). When network access is enabled, `read_url` domains are added to the outbound allowlist. To let specific commands run outside the sandbox without disabling it entirely, add an `unsandboxed` allow rule.
- Source: https://antigravity.google/docs/sandbox (retrieved 2026-12-23)

## Related

- [sandbox.md](./sandbox.md)
- [permissions-previous.md](./permissions-previous.md)
