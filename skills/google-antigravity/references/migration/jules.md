---
source: https://antigravity.google/docs/migration/jules
---

# Migrate from Jules

Available on: Antigravity App, Antigravity CLI, Web

## Signature / Usage

Move your repositories, setup scripts, repository memories, environment variables, and scheduled tasks from Jules to Google Antigravity. Jules is read-only after November 11, 2026, and winds down on December 31, 2026.

Your code, committed `AGENTS.md` files, pushed branches, and pull requests already live in GitHub. Export your Jules-only state before December 31, 2026, and then set up your projects in Antigravity.

No automated Jules importer

Antigravity’s `/migrate-agent-settings` skill covers Claude Code, Codex, Cursor, and Gemini CLI, not Jules. Use the official Jules export script to save your data locally, then follow the steps on this page or use the [optional agent-assisted prompt](#optional-let-antigravity-prepare-your-repository-files) to move each piece into Antigravity.

## Options / Props

### Choose your Antigravity surface

Jules ran every task in a Google-hosted cloud VM. Antigravity gives you cloud execution through **Remote Agents** plus local, CLI, IDE, and API surfaces so you can pick the runtime that fits each project:

| Surface | Where it runs | Closest Jules match |
| --- | --- | --- |
| **[Remote Agents](https://antigravity.google/docs/remote-agents)** (`antigravity.google.com`, App **Remote**, `agy --remote-agent`) | Isolated Google-managed cloud environment (keeps running with your laptop closed) | Closest replacement for the Jules web app, mobile handoffs, and cloud scheduled tasks |
| **[Antigravity App](https://antigravity.google/docs/getting-started)** and **[Remote Control](https://antigravity.google/docs/remote-control)** | Your local computer (or an SSH Linux host through [Connect over SSH](https://antigravity.google/docs/ssh)) | Best for local toolchains, Git worktrees, and uncommitted local checkouts. Remote Control lets you check in from a phone while your computer stays on |
| **[Antigravity CLI](https://antigravity.google/docs/overview?tab=cli)** (`agy`) | Local terminal, headless CI (`agy -p`), or cloud (`agy --remote-agent`) | Replaces `@google/jules` for interactive and scripted terminal work |
| **[IDE extensions](https://antigravity.google/docs/ide/extensions)** | Inside VS Code, Visual Studio, Eclipse, JetBrains IDEs, Android Studio, Zed, or Xcode | Brings the agent directly into your editor |
| **[Gemini API Antigravity agent](https://ai.google.dev/gemini-api/docs/antigravity-agent)** _(Preview)_ and **[Python SDK](https://antigravity.google/docs/sdk/overview)** | Hosted Linux sandbox through the Interactions API, or local harness in Python | Closest programmatic options if you used `jules.googleapis.com/v1alpha` or `@google/jules-sdk` |

Plan availability for Remote Agents

**Remote Agents** is available on all personal Google Account plans (Free, Google AI Plus, Google AI Pro, and Google AI Ultra), and on eligible **[Gemini Team plans](https://antigravity.google/docs/teams)** and **[Google Workspace pay-as-you-go](https://antigravity.google/docs/workspace#pay-as-you-go-eligibility)** accounts when an administrator enables **Hosted remote agents** (off by default). **Gemini Enterprise** accounts aren’t eligible; use local Antigravity App, CLI, IDE extensions, or [Connect over SSH](https://antigravity.google/docs/ssh) instead. See [Remote Agents availability](https://antigravity.google/docs/remote-agents#availability) for full eligibility and minimum client versions. Paid Google AI Pro and Ultra subscriptions already include Antigravity, and Google One family groups share Antigravity usage limits and AI credits. Cloud [scheduled Automations](https://antigravity.google/docs/remote-agents#automations-and-swarm) aren’t included on Free or Google AI Plus (use local automations in the Antigravity App instead). On Gemini Team and Google Workspace pay-as-you-go accounts, Remote Agents runs plain project setup scripts (not `.agents/environment.json` or `/home/antigravity/env-setup.sh`), and GitHub repository connections, OAuth Marketplace plugins (such as Gmail, Google Docs, Sheets, Slides, Drive, and Calendar), third-party Marketplace plugins, and CLI `/credentials` aren’t available (use a personal Google Account for GitHub-backed Remote Agents projects, or clone repositories locally in the Antigravity App, CLI, or IDE extensions). See [Plans](https://antigravity.google/docs/plans) for full details.

### Export your Jules data before December 31, 2026

Follow the official export instructions in the [Jules Turndown changelog](https://jules.google/docs/changelog/2026-10-29/) to download your settings, environment variables, scheduled tasks, connected repositories, memories, setup scripts, test commands, and session patches into a local `jules-export` folder.

For a smooth export, follow these checks before and after you run the script:

1. **Keep the GitHub App connected until the export finishes**: Don’t uninstall the `google-labs-jules` GitHub App until your `jules-export` folder is saved and verified.
2. **Run from a private directory outside any Git repository**: The script writes `./jules-export` into your current working directory. Running outside a Git checkout prevents accidentally committing exported files or secrets.
3. **Use Python 3.9 or later with a fresh login**: Run `jules login` right before starting the export so your session token stays active throughout the download.
4. **Verify the export summary**: After the script completes, check the JSON summary printed to terminal output (or reported by your agent) and confirm `"error_count": 0`. Inspect the `"errors"` list if the count is non-zero.
5. **Protect `env-variables.json`**: The export writes environment variables in plaintext. Restrict file permissions on your machine and delete `env-variables.json` after you move your secrets into Antigravity.

If you’re migrating after December 31, 2026, skip this step. Your GitHub repositories, branches, pull requests, and any `AGENTS.md` files committed to Git remain intact, and you can start directly with [Set up your project in Remote Agents](#set-up-your-project-in-remote-agents).

### Map your exported Jules files to Antigravity

Each file in `jules-export/` maps to a specific place in Antigravity:

| Exported file (`jules-export/`) | Antigravity destination | Notes |
| --- | --- | --- |
| `sources.json` | **Project Settings** > **Resources** > **GitHub** (or local clones) | Reconnect repositories with GitHub OAuth. All private repositories in one Remote Agents project must share the same GitHub user or organization owner. |
| `repos/<repo>/setup.sh` | `.agents/environment.json` (`install` field) or **Project Settings** > **Environment** > **Setup script** | Replace any `/home/jules` paths with `/home/antigravity`. You can also run `/env-setup` in a remote chat to generate the config automatically. |
| `repos/<repo>/test-command.txt` | Root `AGENTS.md`, `.agents/rules/`, or `.agents/skills/` | Remote Agents has no separate test-command field. Document the test command in `AGENTS.md` so the agent runs it consistently. |
| `repos/<repo>/memories.md` and `memories.json` | Root `AGENTS.md`, `GEMINI.md`, `.agents/rules/*.md`, or `.agents/skills/` | Review and prune outdated notes first. Each rule file has a 24 KB limit, and committing `AGENTS.md` makes those notes visible to everyone with repository access. |
| `env-variables.json` | **Project Settings** > **Environment** (**Network secrets** or **Environment variables**), or `/credentials` in `agy --remote-agent` | Put API keys and tokens in **Network secrets** (proxy-injected on allowed hosts only) and non-secret configuration in **Environment variables**. |
| `scheduled-tasks.json` | Cloud `/automation` on [antigravity.google.com](https://antigravity.google.com) (see [plan requirements](https://antigravity.google/docs/remote-agents#automations-and-swarm)), or local `/automation` in Antigravity App | Cloud automations run while your computer is offline and start **Paused** so you can test manually first. |
| `user-settings.json` | **Settings** (permission preset, model) | Remote Agents defaults to **Turbo** (`always-proceed (turbo)` in CLI `/config`). Switch to **Request Review** in the App or Web (or `proceed-in-sandbox` in CLI `/config`) if you want confirmation before sensitive commands. |
| `sessions/<id>/patch-1.diff` and `summary.md` | Local Git checkout (`git apply`) or reference upload | Past Jules sessions are read-only archives and don’t import as resumable chats. Apply any unpushed `patch-*.diff` files locally if you still need those edits. |

#### Optional: Let Antigravity prepare your repository files

If your repository is open locally in the Antigravity App or Antigravity CLI alongside your `jules-export` folder, move `env-variables.json` out of `jules-export` first so plaintext secrets stay off the agent’s context window. Inspect your variable names locally (for example, with a local editor or `jq`), then enter secrets directly in **Project Settings** > **Environment** (or run `/credentials` in an `agy --remote-agent` CLI session).

After `env-variables.json` is moved out of the folder, ask the agent to inventory the remaining export files. The agent drafts `.agents/environment.json`, `AGENTS.md` updates, and `/automation` prompts without writing any files until you approve:

```prompt
Inspect my Jules export at YOUR_JULES_EXPORT_PATH for this repository. Do not open or read env-variables.json.

1. Summarize what you found in the export, including any sessions with unpushed patch-*.diff files.
2. Draft a .agents/environment.json file from setup.sh, replacing any /home/jules paths and keeping secrets out.
3. Propose updates to merge durable rules from memories.md and test-command.txt into AGENTS.md without overwriting existing instructions or exceeding 24 KB.
4. Convert entries in scheduled-tasks.json into ready-to-use /automation prompts.

Wait for my approval before writing any files.
```

Replace the following:

- `YOUR_JULES_EXPORT_PATH`: the local path to your `jules-export` directory.

### Set up your project in Remote Agents

1. **Create a remote project and connect GitHub**

   Open [antigravity.google.com](https://antigravity.google.com) (or switch the runtime selector in the **Antigravity App** from **This Computer** to **Remote**). Click the new-project button next to **Projects**, click **\+ Add Resource**, authorize GitHub with OAuth, and attach your repository.

   From the Antigravity CLI, run `agy --remote-agent`, then run `/projects` and select **\+ New project…** to attach GitHub repositories and an optional setup script.

2. **Configure environment setup**

   Each new remote conversation starts in a fresh cloud environment. Move your `setup.sh` install commands into your repository’s `.agents/environment.json` file so collaborators share the same setup:

   ```json
   {
     "install": "npm ci",
     "terminals": [
       {
         "name": "dev",
         "command": "npm run dev"
       }
     ]
   }
   ```

   For personal setup commands that don’t belong in Git, paste them under **Project Settings** > **Environment** > **Setup script** (which runs at `/home/antigravity/env-setup.sh` after `.agents/environment.json`). You can also run `/env-setup` inside a remote chat to let the agent generate and verify the setup for you.

3. **Add secrets and environment variables**

   Open **Project Settings** > **Environment** (or run `/credentials` in an `agy --remote-agent` session):

   - Click **\+ Add secret** to store API tokens and credentials as **Network secrets**, scoped to the specific outbound hostnames that need them. Network secrets are injected by the proxy and never appear inside the cloud environment.
   - Click **\+ Add variable** to add non-secret configuration (such as `NODE_ENV` or feature flags) as **Environment variables**. The form supports pasting `.env` blocks.
4. **Move durable instructions and test commands into `AGENTS.md`**

   Merge the useful entries from `memories.md` and `test-command.txt` into your repository’s root `AGENTS.md` (or `GEMINI.md`). Remote Agents loads `AGENTS.md`, `GEMINI.md`, and `.agents/skills/` from attached repositories automatically. Keep each rule file under 24 KB, and use [Agent skills](https://antigravity.google/docs/skills) for longer, reusable workflows.

5. **Recreate scheduled tasks as Automations**

   Open [antigravity.google.com](https://antigravity.google.com) and run [`/automation`](https://antigravity.google/docs/commands/automation) (or select **Create with Prompt** in the **Automations** tab) to recreate each entry from `scheduled-tasks.json` on an [eligible plan](https://antigravity.google/docs/remote-agents#automations-and-swarm). On Free or Google AI Plus, run `/automation` in the desktop **Antigravity App** for local schedules instead. New automations start **Paused** so you can trigger a manual test run before turning the schedule on.

6. **Verify with a small trial task**

   Start a remote conversation on a low-risk task (such as running your test suite or fixing a small lint issue). Confirm your setup script finishes cleanly, check the **Review** pane in the **Overview** panel to inspect diffs, and commit or push a test branch.

### Antigravity workflows for Jules users

After your repository is connected, map your day-to-day Jules habits to Antigravity’s built-in features and slash commands:

| Jules workflow | Antigravity equivalent | Notes |
| --- | --- | --- |
| Async cloud coding tasks | [Remote Agents](https://antigravity.google/docs/remote-agents) | Runs in a Google-managed cloud environment from the web, App, or `agy --remote-agent`. Continues while your laptop is closed |
| Scheduled tasks | Cloud [`/automation`](https://antigravity.google/docs/commands/automation) | Runs recurring prompts on an IANA-timezone cron schedule (`CRON_TZ`) on Antigravity Web, or locally in Antigravity App |
| Parallel runs (`jules remote new --parallel`) | [`/swarm`](https://antigravity.google/docs/swarm) or parallel Remote Agents chats | Use `/swarm` to split one task across coordinated agents plus a verifier, or run separate remote conversations |
| Plan review and auto-approve | [`/plan`](https://antigravity.google/docs/plan) (or CLI `agy --mode=plan` and Shift + Tab) and **Permission preset** | Normal prompts start working right away, and `/plan` pauses for approval before edits. Use **Permission preset** (**Turbo** vs. **Request Review** in the App and Web, or `always-proceed (turbo)` vs. `proceed-in-sandbox` in CLI `/config`) to control command confirmations |
| Repository memories (Knowledge) | `AGENTS.md`, `GEMINI.md`, [Rules](https://antigravity.google/docs/rules), and [`/learn`](https://antigravity.google/docs/commands/learn) | Antigravity stores durable conventions in files you review and version control instead of automatic hidden memories |
| Initial setup and **Run and Snapshot** | `.agents/environment.json`, `/env-setup`, and **Setup script** | Runs automatically at the start of every remote conversation. The `terminals` array starts background dev servers |
| CLI (`@google/jules`) | [Antigravity CLI](https://antigravity.google/docs/overview?tab=cli) (`agy`) | Use `agy --remote-agent` for cloud conversations and `agy -p` ([Headless mode](https://antigravity.google/docs/cli/headless)) for local CI or scripts |
| REST API (`jules.googleapis.com/v1alpha`) | [Gemini API Antigravity agent](https://ai.google.dev/gemini-api/docs/antigravity-agent) _(Preview)_ or [Python SDK](https://antigravity.google/docs/sdk/overview) | Uses the `v1beta` Interactions API with a hosted Linux sandbox (`environment="remote"`) and token billing with `GEMINI_API_KEY` |

#### Does Antigravity run tasks in the cloud when my laptop is closed?

Yes. [Remote Agents](https://antigravity.google/docs/remote-agents) runs in an isolated, Google-managed cloud environment. Start a task from [antigravity.google.com](https://antigravity.google.com) on desktop or mobile, from the **Antigravity App** (**Remote** runtime), or from `agy --remote-agent`. You can close your laptop and inspect diffs or continue the conversation later from any device.

To work on a local checkout on your own machine while away from your desk, use [Remote Control](https://antigravity.google/docs/remote-control) instead (your host machine stays powered on and online).

#### How do Jules scheduled tasks map to Antigravity?

Use [`/automation`](https://antigravity.google/docs/commands/automation) on [antigravity.google.com](https://antigravity.google.com) for cloud schedules that run in Remote Agents while your computer is offline (not included on Free or Google AI Plus; see [plan requirements](https://antigravity.google/docs/remote-agents#automations-and-swarm)). Each cloud automation starts a fresh conversation on its cron schedule and begins **Paused** until you enable it.

When you run `/automation` in the desktop **Antigravity App**, it creates a local automation saved under `~/.gemini/config/sidecars/` that runs while your computer is awake. For one-off timers or recurring checks inside a single active conversation, use [`/schedule`](https://antigravity.google/docs/commands/schedule).

#### What replaces GitHub issue labels, PR-comment replies, CI Fixer, and Render hooks?

Antigravity doesn’t include native `jules` GitHub issue-label triggers, PR-comment reply webhooks, CI Fixer, Suggested tasks, or a Render deploy-fix integration. To automate event-driven workflows, choose one of these patterns:

- **Scheduled polling**: Create a cloud [`/automation`](https://antigravity.google/docs/commands/automation) that checks open issues or failing pull requests on a schedule.
- **CI or GitHub Actions**: Run [Antigravity CLI in headless mode](https://antigravity.google/docs/cli/headless) (`agy -p`) inside your own CI runner with a `GEMINI_API_KEY` or Google Cloud credentials. See [Permissions and unattended runs](https://antigravity.google/docs/learn/permissions-and-unattended-runs) before running unattended jobs.
- **Hosted API triggers**: Call the preview [Gemini API Antigravity agent](https://ai.google.dev/gemini-api/docs/antigravity-agent) from a webhook handler or cron trigger.

#### How do I keep using a CLI, REST API, or SDK for automation?

Pick the tool that matches where your automation runs:

- **Interactive cloud CLI**: Run `agy --remote-agent` to manage projects, credentials, plugins, and remote conversations from your terminal. The `--remote-agent` flag is interactive and doesn’t support `--print` or `GEMINI_API_KEY`.
- **Scripted local or CI CLI**: Run `agy -p` ([Headless mode](https://antigravity.google/docs/cli/headless)) with `text`, `json`, or `stream-json` output. Because `agy -p` soft-denies unapproved actions and still returns exit code `0`, configure explicit [permissions](https://antigravity.google/docs/permissions) (`permissions.allow` rules or `toolPermission: "proceed-in-sandbox"` paired with `--sandbox`), or pass `--dangerously-skip-permissions` in a trusted ephemeral CI runner.
- **Hosted cloud API**: Use the preview [Gemini API Antigravity agent](https://ai.google.dev/gemini-api/docs/antigravity-agent) on the Interactions API (check the linked guide for the latest preview agent ID) with Python, JavaScript (`@google/genai`), Java, or Go.
- **Local Python harness**: Use the [Antigravity Python SDK](https://antigravity.google/docs/sdk/overview) (`google-antigravity`) to embed the agent in Python scripts or CI jobs.

#### How do Jules memories and `AGENTS.md` work in Antigravity?

Antigravity natively reads `AGENTS.md` and `GEMINI.md` from your repository root in both local sessions and Remote Agents. Unlike Jules Knowledge, Antigravity doesn’t silently save memories across conversations. When you want the agent to remember a correction or convention from a local session, run [`/learn`](https://antigravity.google/docs/commands/learn) to generate a proposal and approve the exact edit to `AGENTS.md`, `.agents/rules/`, or `.agents/skills/`.

#### What about MCP servers I used in Jules?

Jules Model Context Protocol (MCP) connections aren’t included in `jules-export`, so reconnect them in Antigravity:

- **Remote Agents**: Open **Plugins** > **Marketplace** (or run `/plugin` in `agy --remote-agent`) to add supported cloud plugins such as Linear, Context7, and Supabase. See [Marketplace](https://antigravity.google/docs/marketplace) for the full catalog.
- **Local App, CLI, and IDE extensions**: Configure any `stdio` or Streamable HTTP MCP server in `~/.gemini/config/mcp_config.json` or `<workspace>/.agents/mcp_config.json`. See [MCP](https://antigravity.google/docs/mcp) for schema details.

### Clean up Jules after you migrate

After your export is verified and your projects are running in Antigravity, remove legacy Jules access and credentials:

1. **Uninstall the GitHub App**: Remove `google-labs-jules` from your personal and organization [GitHub App installations](https://github.com/apps/google-labs-jules/installations/select_target).
2. **Delete plaintext exports**: Remove `jules-export/env-variables.json` after your secrets are stored in Antigravity, and rotate any credentials you don’t want kept in local backups.
3. **Revoke API keys and CI secrets**: Remove `JULES_API_KEY` from your CI secrets and revoke any third-party keys created for Jules (such as Render or MCP provider keys).
4. **Remove local Jules packages and stale MCP entries**: Uninstall `@google/jules`, `@google/jules-sdk`, or `@google/jules-mcp` if you no longer need them. Before running `/migrate-agent-settings` from another tool, remove `@google/jules-mcp` or `gemini-cli-extensions/jules` from your config so you don’t carry over retired entries.

## Notes

- Skill note (not from the source page): for CI, try explicit `permissions.allow` rules or `proceed-in-sandbox` with `--sandbox` first; `--dangerously-skip-permissions` removes every approval prompt and belongs only in a disposable, trusted runner, and only when the user asks for it.
- Images, videos and navigation link lists of the source page are not included.
- Source: https://antigravity.google/docs/migration/jules (`.md` twin, retrieved 2026-12-26)

## Related

- [README](./README.md)
