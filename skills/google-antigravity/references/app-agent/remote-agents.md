---
source: https://antigravity.google/docs/remote-agents#getting-started
---

# Remote Agents: getting started and resources

Antigravity Remote Agents run your agent sessions and tools in an isolated, Google-managed cloud environment rather than on your local machine, so long-running tasks keep working when you close your browser, sleep your laptop, or switch devices.

## Signature / Usage

Launch the Antigravity CLI with `--remote-agent` (CLI `1.4.12` or later, or `1.5.28` or later for work accounts; `agy update` installs the latest version):

```bash
agy --remote-agent
```

Open a specific project, create a project named after the current folder, continue the most recent remote conversation, or resume by ID:

```text
agy --remote-agent --project="My project"
agy --remote-agent --new-project
agy --remote-agent -c
agy --remote-agent --conversation=<conversation_id>
```

## Options / Props

| Goal | Section |
| --- | --- |
| **Start a remote session** | Getting started: launch from the web, Antigravity App, Antigravity Mobile, or Antigravity CLI. |
| **Connect repos and files** | Projects and resources: attach GitHub repositories, Google Drive files, and local uploads. |
| **Automate setup and store secrets** | Environment and credentials: setup scripts, `/env-setup`, Network secrets, and Environment variables. |
| **Load rules, skills, and plugins** | Rules and skills, and Plugins: `AGENTS.md`, repo or uploaded skills, and Marketplace integrations. |
| **Review code, run terminal commands, preview, and browse** | Source control, terminal, previews, and browser: commit Git changes, open an interactive terminal, preview web apps, and run browser automation. |
| **Deploy and host live web apps** | Antigravity Apps (https://antigravity.google/docs/apps): publish up to 10 no-cost live full-stack apps on Google Cloud Run with `.cloud.run` domains, Firestore, and Google Sign-In. Requires a personal Google Account on Google AI Pro or Google AI Ultra. |
| **Schedule tasks and run agent swarms** | Automations and Swarm: run recurring scheduled automations and parallel `/swarm` teams in the background. |

Remote Agents vs. Remote Control:

| Feature | Remote Agents | Remote Control |
| --- | --- | --- |
| **Execution environment** | Isolated, Google-managed cloud environment | Your own desktop workstation or server |
| **Host machine requirement** | Runs independently; no local machine needs to stay on | Requires your host machine to remain powered on and online |
| **Workspace and files** | Attached **Resources** (GitHub repositories, Google Drive files, and uploaded files) | Local filesystem folders, local toolchains, and Git worktrees |
| **Best for** | Repository tasks, mobile workflows, and background execution while away | Tasks that require local hardware, local dev servers, or uncommitted local checkouts |

CLI project tasks:

| Task | Command |
| --- | --- |
| **Open a specific project** (by name or ID) | `agy --remote-agent --project="My project"` |
| **Create a project named after your current folder** | `agy --remote-agent --new-project` |
| **Switch projects mid-session** | Run `/projects`, select a project, press Enter, and choose **Switch to project** |
| **Continue your most recent remote conversation** | `agy --remote-agent -c` |
| **Search or resume a remote conversation** | Run `/resume` in session to search and switch, or pass `agy --remote-agent --conversation=<conversation_id>` |
| **Monitor and triage remote conversations** | `agy agentview --remote-agent` opens Agent View on your cloud sessions (`v1.6.0+`) |
| **Reference another remote conversation in a prompt** | Type `@conversation:` in the prompt box to search and attach past remote conversations |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web.
- Availability: all personal Google Account plans (Free, Google AI Plus, Google AI Pro, Google AI Ultra; web, desktop App, CLI and Antigravity Mobile). Work accounts: Gemini Team plans and Google Workspace pay-as-you-go when an admin enables **Hosted remote agents** (off by default; App `2.40.0+`, CLI `1.5.28+`). Not supported: standalone Gemini Team free trials and Gemini Enterprise. Cloud Automations need Google AI Pro, Google AI Ultra, eligible Gemini Team, or Workspace pay-as-you-go.
- Remote Agents are a Google-managed Antigravity cloud environment, separate from Claude Code on the web / cloud features (anthropic-claude-code-surfaces) and OpenAI Codex cloud (openai-codex).

### Start on the web

Open antigravity.google.com and sign in with a personal Google Account (any plan) or an eligible work account with **Hosted remote agents** enabled. Enter a prompt to start a quick remote conversation without a project, or click the new-project button next to **Projects** to create a project with GitHub repositories, Google Drive files, or uploaded files. If you also use Remote Control, use the instance switcher (below **Settings** in the desktop sidebar, or in the top bar on mobile) to switch between **Remote Conversations** and your connected host machines.

### Start in the Antigravity App

- Switch the runtime selector in the message box from **This Computer** to **Remote** (App `2.28.3` or later for personal accounts, or `2.40.0` or later for work accounts).
- To create a remote project: open the project selector in the message box and click **New Project** (or the new-project button next to **Projects**), select **Remote**; optionally click **+ Add Resource** to attach GitHub repositories, Google Drive files, or uploaded files, then **Next** (or **Skip**); enter a name in **Set Project Name** if prompted and click **Create**; select your project and send a prompt.
- Quick GitHub start: open the project selector, select **Remote** > **GitHub Repositories** (connecting GitHub with OAuth if prompted), and pick a repository to select or auto-create a project for it. To copy a GitHub-backed project setup between your computer and Remote Agents, choose **Clone from This Computer** (under **Remote**) or **Clone from Remote** (under **This Computer**).
- In the App and on the web, open the sidebar display menu and select **Archived Only** to view archived conversations.

### Start in the Antigravity CLI

- Sign in with a personal Google Account (any plan) or an eligible work account with **Hosted remote agents** enabled (check your signed-in account and plan at startup or with `/help`). The status line shows `remote` along with the active project name, and you can continue the same conversation later from the CLI, the App, or the web.
- The first time you run `--remote-agent` on a machine, the CLI creates a default project named `CLI Project (<hostname>)` and reuses it on that machine.
- Remote agent CLI sessions run in their own remote environment rather than your local directory, and only open remote conversations (launch `agy` without `--remote-agent` to open local conversations). To give the agent code or files, attach them as project resources.

### Projects and resources

While local projects mount folders from your workstation, projects in Remote Agents attach external context under **Resources**:

- **GitHub** (personal Google Accounts; not available on Gemini Team or Google Workspace pay-as-you-go accounts): authorize GitHub with OAuth and select one or more repositories. Conversations clone and mount your connected repositories into the cloud workspace automatically. All private repositories within the same project must belong to the same GitHub user or organization owner; to work with private repositories from multiple owners, create a separate project for each owner.
- **Google Drive**: attach files or folders (Google Docs, Sheets, Slides, PDFs, or folders). The agent reads attached Drive files on demand.
- **Uploaded files**: up to 8 MiB per file, 50 files and 100 MiB per project, and 2 GiB total across your account, including source code, text and data files, images, PDFs, and `.zip` archives. They persist across conversations in the project and are available to the agent at `/home/antigravity/upload`. Inline files and images attached directly to a prompt are also limited to 8 MiB per file.
- Antigravity App: attach or remove resources when creating a project (app or web), or any time under **Project Settings** > **Resources** by clicking **Add Resource**.
- Antigravity CLI: run `/projects` and select **+ New project…** at the top of the list; enter a project name, press Right Arrow to attach **GitHub** repositories, **Google Drive** links, or **Upload Files**; optionally press Right Arrow again for the **Setup Script** step; press Ctrl + S to create the project. To update resources or the setup script on an existing project, run `/projects`, select the project, press Enter, and choose **Edit**.
- Source: https://antigravity.google/docs/remote-agents (retrieved 2026-12-26)

## Related

- [remote-agents-environment.md](./remote-agents-environment.md)
- [remote-agents-permissions-limits.md](./remote-agents-permissions-limits.md)
- [remote-control.md](./remote-control.md)
- [ssh.md](./ssh.md)
- [projects.md](./projects.md)
- Antigravity docs (plain text, other scopes): Plugins (https://antigravity.google/docs/plugins), Permissions and security (https://antigravity.google/docs/permissions)
