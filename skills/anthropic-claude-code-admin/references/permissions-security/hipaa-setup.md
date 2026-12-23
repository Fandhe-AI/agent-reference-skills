<!-- source: https://code.claude.com/docs/en/hipaa-setup.md / last verified: 2026-12-23 -->

# Set up Claude Code for a HIPAA-ready organization

Prepare computers and organization settings to run Claude Code under the unified HIPAA configuration, an organization setting on Claude Enterprise plans for organizations that handle PHI and have a Business Associate Agreement (BAA) with Anthropic. It includes chat, Claude Code (local mode), Cowork (local mode), unified Claude, Claude Code cloud sessions, cloud scheduled tasks and Remote Control, and restricts features in them.

## Signature / Usage

Sample managed settings (a recommended starting point; the settings apply whether or not the HIPAA configuration is in effect):

```json
{
  "forceLoginMethod": "claudeai",
  "forceLoginOrgUUID": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
  "allowedProviders": ["anthropic"],
  "cleanupPeriodDays": 30
}
```

Check the installed version (requires Claude Code v2.1.285 or later; Claude Desktop v2.19675.0 or later):

```bash
claude --version
```

## Options / Props

Which configuration an organization has:

| Configuration | Cloud sessions, cloud scheduled tasks, Remote Control |
|---------------|-------------------------------------------------------|
| Unified HIPAA configuration | Available after an Owner turns them on; the BAA covers them only then |
| Earlier configuration (Claude Code and Cowork, local mode) | Not available |
| HIPAA enabled for chat only | No HIPAA configuration is applied to Claude Code or Cowork |

When to do each part:

| When | What to do |
|------|------------|
| Before the configuration is applied | Back up local work, prepare computers, read what applying changes |
| After it is applied | Confirm on a computer, check which cloud features stayed on |
| At least 1 hour after | Turn on cloud sessions and Remote Control, if wanted |
| Ongoing | Manage local session data; have new members back up local work before granting Claude Code access |

Managed settings keys:

| Key | Set it to | What Claude Code enforces |
|-----|-----------|---------------------------|
| `forceLoginMethod` | `"claudeai"` | Directs developers to claude.ai sign-in instead of Claude Console |
| `forceLoginOrgUUID` | Your organization ID (an Owner can copy it from claude.ai admin settings) | Exits at startup when the claude.ai sign-in belongs to another organization |
| `allowedProviders` | `["anthropic"]` | Refuses to start on a cloud provider or a gateway |
| `cleanupPeriodDays` | Days your records policy lets a computer keep session data | Every computer deletes old session data after the same number of days |

Connections eligible for the HIPAA configuration:

| How Claude Code connects | Eligible |
|--------------------------|----------|
| Claude Enterprise account, connecting directly to the Claude API | Yes |
| Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, Claude Platform on AWS, or a Claude apps gateway | No |
| An LLM gateway or any other custom `ANTHROPIC_BASE_URL` | No |
| `ANTHROPIC_AUTH_TOKEN` or `apiKeyHelper`, on a computer with no Claude Enterprise sign-in | No |
| A Claude Console API key or federation credentials | No (belongs to a Claude Console organization with its own agreement and settings) |

Network hosts to allow (HTTPS, port 443, whole host):

| Host | Needed for |
|------|-----------|
| `api.anthropic.com` | Claude API requests, telemetry, and the organization policy that tells Claude Code the HIPAA configuration is on |
| `claude.ai`, `claude.com`, `platform.claude.com` | Sign-in and token refresh |
| `sso.claude.com` | Sign-in with single sign-on |
| `downloads.claude.ai` | The native installer and its updates |
| `mcp-proxy.anthropic.com` | Connectors from claude.ai |

What developers notice with the configuration applied:

| What a developer notices | Why |
|--------------------------|-----|
| The WebFetch tool is unavailable | WebFetch is off. Web search still works |
| `--cloud`, `/teleport`, and Remote Control are refused | Cloud sessions and Remote Control are off; an Owner can turn them on under the unified configuration |
| `/feedback` and `/bug` are unavailable | Feedback submission is off |
| Claude can't publish an artifact | Artifact publishing is off |
| An MCP server or hook that reads `ANTHROPIC_API_KEY` stops authenticating | Claude Code removes Anthropic credentials (`ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`) from the environment of shell commands, hooks, and MCP servers it starts |
| Restrictions remain after `/login` to a different organization | The HIPAA status lasts until Claude Code restarts |

Cloud sessions under the unified configuration (even after an Owner turns them on):

| What a developer notices | Why |
|--------------------------|-----|
| A push to a github.com repository is refused | The repository is public, or no Claude GitHub App installation linked under **Git providers** covers it |
| A cloud session can't reach a domain | An Owner sets reachable domains by exact name; wildcard entries and internal names such as `.internal` or `.local` are skipped |
| `claude --cloud` refuses to upload a local repository | Uploading is off; start from GitHub |
| `/web-setup` is unavailable | Quick setup is off; connect GitHub in the browser |
| WebFetch is unavailable | Off in cloud sessions too |
| `/big-bets`, Code Review, ultrareview, self-hosted environments are unavailable | No setting turns them on |
| A cloud session can't be shared | Off until an Owner turns on **Share cloud sessions** |

## Notes

- Back up local work before deploying managed settings and before giving a member Claude Code access: after the configuration applies, computers can permanently delete work idle for 30 days (or the set cleanup period), starting within minutes of the app next opening. Moving from the earlier to the unified configuration does not delete local work.
- Check which configuration is applied in **Organization settings > Data and privacy**, under the **HIPAA configuration** row. Only the Primary Owner can apply it, and it cannot be undone.
- Applying can turn off cloud sessions, cloud scheduled tasks and Remote Control, but ones already on can stay on: check all three toggles. It also turns off the built-in GitHub integration and network egress (unless egress terms were accepted). Sessions started before (or just after) keep their earlier network access, and cloud sessions can still use GitHub accounts connected earlier.
- **Applying the unified configuration ends Zero Data Retention for Claude Code, and this cannot be undone.** Cloud features stay unavailable until ZDR is turned off, usually about an hour.
- Turning on cloud features (wait at least 1 hour): an Owner turns on **Cloud sessions** (then **Remote Control**, which needs it) under **Organization settings > Claude Code**, reviews GitHub and network egress (data leaving through them is not covered by the BAA), adds custom role permissions, and sets **Scheduled tasks** under **Capabilities > Automation** (while on, scheduled tasks run even with cloud sessions off). Remove `disableRemoteControl: true` from managed and server-managed settings to allow Remote Control.
- Managed settings deployed to computers don't reach cloud sessions; an Owner sets the same keys in server-managed settings.
- "(local mode)" means a local session (terminal, the Code tab of Claude Desktop, or Cowork in Claude Desktop), not a cloud session. The VS Code and JetBrains extensions are not part of local mode; the BAA does not cover them.
- Check how a computer connects with `/status`: `Login method` reads `Claude Enterprise account` and `Organization` shows the organization; `API provider` / `Anthropic base URL` lines appear only for cloud providers, gateways, or a custom base URL.
- Versions older than the minimum are rejected by Anthropic's servers for HIPAA organizations (Claude Code shows an `API Error`; Claude Desktop shows an **Update required** dialog). Anthropic raises the minimum over time.
- Claude Code fetches the organization policy from `api.anthropic.com` at startup and about every hour while in use; a running session picks up the configuration within about an hour.
- Check `forceLoginOrgUUID` before deploying: a mismatch makes Claude Code exit at startup for every developer signing in with a claude.ai account. With `forceLoginMethod` or `forceLoginOrgUUID` set, sessions authenticating with `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, or `apiKeyHelper` are also refused.
- The HIPAA configuration does not limit `cleanupPeriodDays`; when set in managed settings, the developer's value is ignored.
- Not blocked by these keys: Claude Console sign-ins and federation credentials; server-managed settings (have an Owner add the same keys there); versions older than v2.1.285 ignore `allowedProviders` (add `requiredMinimumVersion: "2.1.285"` to make v2.1.163 through v2.1.284 refuse to start; versions before v2.1.163 ignore it too, so update them).
- Confirm on one managed computer: restart `claude`; startup notice `Per your organization's policy, some features are limited · /status for details`; footer tag `HIPAA configured` (reads `HIPAA` before v2.1.286); `/status` lists `HIPAA` on the `Organization configuration` line. If missing, check wrong account/connection, a blocked policy fetch (`Organization policy` line in `/status` or `claude doctor`), or that the Primary Owner has not applied the configuration yet.
- Applying the configuration can turn the Code tab off for the organization; if developers use the Code tab, ask an Owner to make sure the **Desktop** toggle under Organization settings > Claude Code is on.
- Restrict Claude Desktop sign-in too: set `forceLoginOrgUUID` in the Claude Desktop policy, or a Desktop user with an API key or Console account can keep running Code tab sessions.
- Programs Claude Code starts (shell commands, hooks, local MCP servers, mods) keep the developer's access. Limit them with permission rules, required Bash sandboxing with a locked host list, `allowManagedHooksOnly`, managed MCP and marketplace lists; hooks, MCP servers and mods run outside the sandbox.
- Cloud provider and GitHub credentials are not removed from the environment; data sent there is not covered by the BAA. Limit commands and hosts with permission rules and the sandbox.
- Local data: the retention sweep runs only when someone starts Claude Code. The Code tab stores transcripts in `~/.claude/projects/` and Claude Desktop data in `~/Library/Application Support/Claude` (macOS) or `%APPDATA%\Claude` (Windows, also `%LOCALAPPDATA%\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\Claude` for the installer downloaded from Anthropic). With the configuration applied, Claude Desktop deletes local Code tab sessions inactive longer than `cleanupPeriodDays` (including starred ones, only while running); the worktree is removed only if there are no uncommitted changes, the session is not starred or pinned, and no other session uses it.
- Delete session data right away (removes transcripts, auto memory, `tasks/`, `debug/`, `file-history/`, `history.jsonl`, and project entries in `~/.claude.json`; leaves paths such as `paste-cache/`; without `--yes` it prints the plan and asks first). On v2.1.288 or later, after quitting Claude Desktop and every Claude Code session:

  ```bash
  claude daemon stop --any
  claude purge --all --yes
  ```

  On v2.1.126 through v2.1.287 use `claude project purge --all --yes`.
- Removing a seat or account, or `/logout`, deletes nothing on the computer; wipe the computer with a device management tool to offboard a developer.
- A fuller `managed-settings.json` (sandboxing, network allowlist, credential protections, data retention) is `settings-hipaa.json` / `README-hipaa.md` in the `examples/settings` directory of the `anthropics/claude-code` repository.

- Cloud sessions are stored on Anthropic's servers, and Remote Control transcripts are stored there as well as on the computer.
- Source: https://code.claude.com/docs/en/hipaa-setup.md (fetched 2026-12-23)

## Related

- [zero-data-retention](./zero-data-retention.md)
- [data-usage](./data-usage.md)
- [legal-and-compliance](./legal-and-compliance.md)
- [permissions](./permissions.md)
- [sandboxing](./sandboxing.md)
