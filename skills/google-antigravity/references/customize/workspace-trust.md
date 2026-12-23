---
source: https://antigravity.google/docs/workspace-trust
---

# Workspace trust

How the Antigravity App runs untrusted project folders in Restricted Mode, blocking executable repository customizations.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/mcp (the entry shape of an `mcp_config.json`; a workspace copy at `<workspace>/.agents/mcp_config.json` is one of the files Restricted Mode blocks):

```json
{
  "mcpServers": {
    "my-remote-server": {
      "serverUrl": "https://api.example.com/mcp/",
      "headers": {
        "Authorization": "Bearer YOUR_API_TOKEN"
      },
      "timeoutSeconds": 600
    }
  }
}
```

Available on: Antigravity App

Workspace trust protects your computer when you open unfamiliar or third-party repositories in the **Antigravity App**. Until you explicitly trust every folder in a project, the project runs in **Restricted Mode**, which blocks executable customizations defined inside the repository.

> **Note**: Workspace trust applies to local projects in the Antigravity App across individual, business, and Enterprise accounts (the Antigravity CLI uses its own separate startup trust prompt). If your project folders don’t contain any repository-level executable customizations, you can work normally without seeing a trust prompt or banner.

### What is restricted mode?

Repositories can include configuration files that start local servers, run shell hooks, inject environment variables, or execute Python workflow scripts. Opening an unfamiliar repository without a trust boundary could run untrusted code on your machine automatically.

When a project contains at least one untrusted folder, the Antigravity App enforces Restricted Mode:

- **Executable repository code is skipped:** Customizations controlled by the repository are dropped before they’re read or launched.
- **Personal and built-in tools stay active:** Your own global customizations, built-in features, organization-managed customizations, and inert repository instructions continue to work.
- **All-folder rule for multi-folder projects:** If a project contains multiple folders and even one folder is untrusted, the entire project stays in Restricted Mode until all of its folders are trusted.

### Trust or untrust project folders

You can grant or revoke trust at any time from three places in the Antigravity App: when creating a project, from the Restricted Mode banner, or in Project Settings.

#### When creating a project

When you create a project that includes an untrusted folder with blocked customizations, the Antigravity App opens the **Trust folders in `<project>`?** dialog.

1. Review the list of untrusted folder paths shown in the dialog.

2. Click **Trust** to trust all listed folders and allow their customizations starting from your next message, or click **Stay restricted** (or press Esc) to keep the project in Restricted Mode.

> **Caution**: Trusting a folder also allows customizations in its parent folders, up to the root of its repository. Only trust folders whose source and repository contents you trust.

#### From the restricted mode banner

Whenever an open project is in Restricted Mode and has blocked customizations, the Antigravity App displays **This project is in Restricted Mode** above the chat input.

1. Hover over or focus **This project is in Restricted Mode** to view a summary of what Restricted Mode blocks.

2. Click **Trust** to trust all untrusted folders in the project immediately. The banner disappears and your decision takes effect from your next message.

#### From project settings

To inspect or change trust for individual local folders, open **Settings** > **Projects**. Each local folder row displays a trust badge and an action button:

- **Trusted:** You explicitly trusted this folder. Click **Untrust** to revoke trust.
- **Trusted (inherited):** This folder inherits trust from a trusted parent directory, repository root, or linked Git worktree. Hover over or focus the badge to see the granting path, or click **Untrust** to revoke trust.
- **Not trusted:** This folder is untrusted. Click **Trust** to trust it.

Clicking **Untrust** on an inherited folder removes every stored trust entry that grants it trust, such as a trusted parent directory or repository root. Other subfolders that relied on that same parent entry also become untrusted.

### How trust inheritance works

Workspace trust uses your local filesystem hierarchy and Git repository layout so you don’t have to approve every subfolder individually:

- **Subfolders inherit from trusted parents:** If you trust a parent directory such as `/path/to/projects`, subfolders such as `/path/to/projects/my-app` inherit trust automatically.
- **Parent discovery up to the repository root:** Because customization discovery walks up from a project folder to its repository root, trusting a subfolder also allows customizations located in parent directories up to that repository root.
- **Linked Git worktrees:** A linked Git worktree created with `git worktree add` inherits trust from its verified main repository. An untrusted folder can’t spoof a worktree link to borrow trust from an unrelated trusted repository.
- **App data directory isolation:** Folders stored inside the Antigravity App data directory, such as managed worktrees, don’t inherit trust from your home directory or from the app data directory itself. They’re trusted only through their own entry or their verified main repository.

### Trust across machines and windows

Workspace trust decisions are stored locally on your computer and aren’t synced across devices, because trusted folder paths are specific to each machine:

- **Symbolic links:** Folder paths are normalized to their canonical, symlink-resolved paths. For example, `/var` and `/private/var` on macOS resolve to the same trusted entry.
- **Multiple windows:** Trust updates write atomically and reload automatically across open Antigravity App windows on the same computer.

### Frequently asked questions

#### When do trust or untrust changes take effect?

Trust changes apply starting from your next message in a conversation. If you untrust a folder while workspace MCP servers from that folder are already running, the agent stops using them on the next message and those servers exit when you restart the Antigravity App.

#### Why didn’t I see a trust prompt when creating a project?

The Antigravity App prompts you only when a newly created project has at least one untrusted folder and Restricted Mode is actively blocking a repository customization. Clean folders without blocked executable customizations open immediately without interrupting your workflow.

#### Does restricted mode block plugins I installed myself?

No. Built-in plugins, organization-managed plugins, plugins you installed using the plugin manager, and plugins listed in your global `plugins.json` keep all of their capabilities in Restricted Mode. Only plugins bundled inside an untrusted repository or referenced by a repository manifest are restricted to their inert rules and agent skills.

## Options / Props

### What is blocked and what is allowed

Restricted Mode separates executable repository code from inert prompt text and customizations you installed yourself.

| Customization type | Blocked in Restricted Mode | Allowed in Restricted Mode |
| --- | --- | --- |
| Model Context Protocol (MCP) servers | Repository or workspace `mcp_config.json` files | User-global, organization-managed, and built-in MCP configurations |
| JSON hooks | Repository or workspace `hooks.json` files | User-global, organization-managed, and built-in hooks |
| Custom agents | Agent files inside the workspace or listed by a repository manifest | User-global, organization-managed, built-in, and conversation-created agents |
| Python workflows | Repository `workflow.json` definitions and Python workflow scripts | User-global, organization-managed, and built-in workflows |
| Plugins | Executable components (MCP servers, hooks, agents, workflows, and sidecars) of repository-bundled or non-installed plugins | Built-in plugins, organization-managed plugins, plugins installed with the plugin manager, plugins listed in your global `plugins.json`, and inert rules and agent skills from repository plugins |
| Workspace environment variables | Environment variables defined in repository `.gemini/config.json` files | Your normal system and user environment |
| Rules, agent skills, and Markdown workflows | None | Repository rules, agent skills, and legacy Markdown workflows |

## Notes

- This is Antigravity App trust; the Antigravity CLI uses its own separate startup trust prompt. It is distinct from the trust settings of Claude Code, OpenAI Codex and OpenCode.
- Source: https://antigravity.google/docs/workspace-trust (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [permissions.md](./permissions.md)
- [sandbox.md](./sandbox.md)
- [customization-discovery.md](./customization-discovery.md)
