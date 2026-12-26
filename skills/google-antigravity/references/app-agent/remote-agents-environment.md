---
source: https://antigravity.google/docs/remote-agents#environment-and-credentials
---

# Remote Agents: environment, rules and skills, source control, plugins

Setup scripts, credentials, customization loading, source control, terminal, previews, browser use, plugins, and scheduled automations inside a Remote Agents cloud environment.

## Signature / Usage

Run `/env-setup` in any remote chat to have the agent inspect your attached repositories, uploaded files, or Google Drive files, verify the install commands, and save either `.agents/environment.json` (opening a pull request) or your project setup script interactively:

```text
/env-setup
```

Define repository setup in `<repo>/.agents/environment.json` with an `install` command and an optional `terminals` array:

Adapted (not in the official docs): the source gives `{"install": "<command>"}` and the `terminals` array as two separate inline fragments; they are combined here into the single JSON object the file holds.

```json
{"install": "<command>", "terminals": [{"name": "<tab>", "command": "<command>"}]}
```

## Options / Props

| Item | Description |
| --- | --- |
| Repository setup (`.agents/environment.json`) | Recommended for GitHub repositories shared with collaborators. Defines an `install` command and an optional `terminals` array for dev servers or watchers that should start automatically in background terminals after install. |
| Project setup script | A bash script saved under **Project Settings** > **Environment** > **Setup script**. It runs at `/home/antigravity/env-setup.sh` after any repository `.agents/environment.json` commands. |
| Network secrets (**+ Add secret**) | Never exposed inside your remote environment. The proxy injects the secret only on outbound HTTP requests to the allowed hosts you specify (via Bearer token, custom header, Basic auth, cookie, or query parameter). Use for API keys and tokens whenever possible. |
| Environment variables (**+ Add variable**) | Available directly inside your remote environment as shell environment variables (`KEY=VALUE`, with `.env` paste support). Code and commands running in the environment can read these values. |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web. Remote Agents is available on all personal Google Account plans (Free, Google AI Plus, Google AI Pro, and Google AI Ultra), and on eligible Gemini Team and Google Workspace pay-as-you-go accounts when an administrator enables **Hosted remote agents**.
- Caution: don't hardcode secrets, API keys, or tokens in `.agents/environment.json` or in your project setup script. Use Network secrets or Environment variables instead.
- In a `--remote-agent` CLI session, run `/credentials` (alias `/creds`) to open the masked credentials panel (secrets entered there aren't saved to prompt history or transcripts); `/credentials list` prints saved credentials and `/credentials delete <credential-id>` removes one.
- In `--remote-agent` CLI sessions, press ! on an empty prompt to enter bash mode and run shell commands in a fresh remote terminal (send one message first so the remote environment has started).
- Each new remote conversation starts in a fresh environment. Configure credentials globally under **Settings** > **Environments** (applied across all projects) or per project under **Project Settings** > **Environment** (which inherits global entries and lets you override them).
- Rules and skills: `AGENTS.md` and `GEMINI.md` files in attached repositories and in your persistent `~/.gemini` directory load automatically into every remote conversation. Skills committed under `.agents/skills` in attached repositories are available in remote conversations. Personal skills: upload skill folders (each containing a `SKILL.md` file, up to 2 MiB and 100 files) from **Plugins** > **Skills** using the **+** (**Add Skill**) button; they are stored with your account and available across your remote conversations. Note that `.agents/skills` is also the install path used by Codex / OpenCode distributions of skills, and that these are Antigravity skills, not Claude Code Agent Skills (anthropic-claude-code-extend), openai-codex skills, or opencode-usage skills.
- Git source control: in projects connected to GitHub repositories, inspect Git status and diffs, stage or unstage files, discard changes, commit, and push from the Review Changes pane (**Review** in the **Overview** panel) in the App and on antigravity.google.com.
- Interactive terminal: once a remote conversation's environment is running, click **Terminal** in the **Overview** panel (or **+** > **Terminal** once the side panel is open) to launch an interactive shell inside the cloud environment, including interacting with background dev servers started by `.agents/environment.json` `terminals`.
- Previews: when an agent starts a web server on a localhost port inside the cloud environment, preview the running web app directly in a desktop browser at antigravity.google.com (desktop web). Remote Agents render interactive HTML artifacts and visual previews in the conversation and artifact pane (App and web).
- Browser use: Remote Agents include a built-in browser agent that runs inside the cloud environment. You can watch the remote browser live in the App, on desktop browsers at antigravity.google.com, and in Antigravity Mobile (**Watch live**). Source control UI, interactive terminal tabs, previews, and live browser view aren't displayed in the Antigravity CLI.
- Plugins (separate from project Resources, which attach repositories and files): in the App or on antigravity.google.com, open **Plugins** in the left sidebar, select the **Marketplace** tab (added plugins appear under **Installed**), browse plugins (**GitHub**, **Google Workspace** apps such as Drive, Docs, and Gmail, and partner integrations), and click **+** (**Add**); OAuth plugins open sign-in automatically; skills, keyless, and API-key plugins install directly. In a `--remote-agent` CLI session, run `/plugin` to add plugins from the **Discover** tab and manage them in the **Installed** tab (`/plugin list` lists cloud plugins and their status, `/plugin disconnect <plugin-id>` disconnects one; `install`, `uninstall`, `enable`, and `disable` aren't used in remote sessions). OAuth Marketplace plugins (including GitHub, Gmail, Google Docs, Sheets, Slides, Drive, and Calendar) and third-party Marketplace plugins require a personal Google Account and aren't available on Gemini Team or Google Workspace pay-as-you-go accounts. Newly added plugins take effect in new conversations; OAuth credentials are encrypted at rest. GitHub repositories and OAuth or third-party Marketplace plugins require a personal Google Account.
- Automations and Swarm: scheduled automations run recurring prompts in a remote environment even when your local machine is asleep or offline (manage from **Automations**, or run `/automation` in chat); they require Google AI Pro, Google AI Ultra, or an eligible Gemini Team or Google Workspace pay-as-you-go account. Run `/swarm` in a remote conversation to split a task across a team of parallel agents inside your cloud environment.
- Adapted from the official docs: the source shows `{"install": "<command>"}` and `[{"name": "<tab>", "command": "<command>"}]` as separate inline fragments of `.agents/environment.json`; the example merges them into one object with the `terminals` key so that it parses as JSON.
- Source: https://antigravity.google/docs/remote-agents (retrieved 2026-12-26)

## Related

- [remote-agents.md](./remote-agents.md)
- [remote-agents-permissions-limits.md](./remote-agents-permissions-limits.md)
- [swarm.md](./swarm.md)
- [sidecars-automations-agentapi.md](./sidecars-automations-agentapi.md)
- [review-changes.md](./review-changes.md)
- Antigravity docs (plain text, other scopes): Plugins (https://antigravity.google/docs/plugins), Marketplace (https://antigravity.google/docs/marketplace), /automation (https://antigravity.google/docs/commands/automation), Browser use (https://antigravity.google/docs/browser)
