---
source: https://antigravity.google/docs/projects
---

# Projects

Projects organize multi-folder workspace configurations, isolated agent settings, and conversation histories across Antigravity surfaces.

## Signature / Usage

Starting the CLI without any project flags runs all conversations in the `default-cli-project`:

```bash
agy
```

Open a session attached to a specific existing project:

```bash
agy --project=<project_id>
```

Create a new project and initialize the CLI session inside it:

```bash
agy --new-project
```

Copy and continue the current conversation in a different project:

```text
/fork <project_id>
```

## Options / Props

| Feature | Original Model (Workspace) | New Model (Project) |
| --- | --- | --- |
| **Organization Scope** | Tightly coupled to a single local repository. | Projects are a configuration of all of the context and folders that your agents should work with. |
| **Directory Boundaries** | Agent is strictly confined to one folder structure. | A single project can span **multiple folders** at once. |
| **Settings Isolation** | Settings inherited globally from the machine. | Projects have their own settings. Agents in a project use the project's settings. |
| **Permissions** | Broad, global permissions. | Global permissions are inherited. Projects can have their own permissions in addition to global permissions. |
| **Customizations** | Skills/MCPs managed globally or per-workspace. | Reusable skills, MCPs, and hooks are managed globally. |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web. (On mobile, multi-folder project definitions and per-project permission overrides are configured on the desktop App.)
- In Remote Agents, projects attach external **Resources** (GitHub repositories, Google Drive files, and uploaded files) instead of local folders, and support repeatable environment setup with `/env-setup`.

### Antigravity App

- A project is a configuration of folders defining the environment and the scope of your agent. A project can work with one folder or multiple folders (for example, a frontend and a backend repository). All projects have their own isolated agent settings.
- Folders: **Local folders** (a folder that doesn't have Git configured) and **Local Git checkout** (a folder that is a Git repository checkout). To create projects whose folders and Git worktrees live on a remote Linux machine, click **+** next to **Projects** and choose **SSH Host…**.
- Worktree selection when starting a new conversation: **Local mode** (the agent works directly in your active local folders or Git checkouts; best for quick, interactive edits) and **New worktree mode** (creates a new Git worktree for the conversation; best for complex tasks, keeping your active working folder untouched and preventing parallel subagents from conflicting). In the **Knowledge Work** interface layout (`v2.30.0+`), new conversations run directly in your project's folders without showing the worktree selector.
- Scoped settings and permissions: a new project starts with the **Inherit Global** permission preset, with read and write access to all of the project's folders. Under the **Request Review** preset (`v2.39.0+`; previously **Default**), terminal commands run without prompting inside the terminal sandbox when available and require approval to run outside it (under **Auto**, commands outside the sandbox are evaluated automatically so only risky or irreversible actions pause for your approval). With the previous permission settings, the agent asks for permission to run terminal commands. Projects inherit global permissions, and you can augment them at the project level.
- Workspace trust: local projects with repository-level executable customizations run in Restricted Mode until you explicitly trust every folder in the project.
- Workflows: single folder (create a project with a folder and configure its settings); multiple folders (add all related folders into one project); parallel agents on the same folder (**Local Mode**); isolating concurrent agents (**New Worktree Mode**, separate isolated Git worktrees per session); mixed checkouts and local folders (**New Worktree Mode** spawns a new Git worktree for all active Git checkouts while operating inside the existing non-Git local folders simultaneously).

### Antigravity Mobile

- **Remote**: connect GitHub via in-app OAuth (personal Google Accounts) and pick a repository and branch (**From GitHub repo…**), launch a standalone cloud run without a project (**No project**, or **Empty project** on Android), or continue an existing remote project. Google Drive pickers and persistent project file uploads are configured on desktop or web.
- **Remote Control hosts**: select a paired desktop, Googlebook, or CLI workstation to browse its local repositories, select **Clone from GitHub…** or **Open Folder…** (including **New Folder**), switch branches, or create an isolated Git worktree. Multi-folder local project definitions and per-project permission overrides are configured on the desktop App and apply when you connect over Remote Control.

### Antigravity CLI

- If you resume a conversation (on startup using `--conversation=<conv_id>` or during a session using `/resume`), the CLI automatically uses the conversation's associated project.
- `/fork <project_id>` forks your current conversation and associates the newly created conversation with `<project_id>`.
- Source: https://antigravity.google/docs/projects (retrieved 2026-12-26)

## Related

- [fork.md](./fork.md)
- [ssh.md](./ssh.md)
- [remote-agents.md](./remote-agents.md)
- [agent-settings.md](./agent-settings.md)
- Antigravity docs (plain text, other scopes): Fork conversations CLI tab (https://antigravity.google/docs/fork?tab=cli), Terminal sandbox (https://antigravity.google/docs/sandbox)
