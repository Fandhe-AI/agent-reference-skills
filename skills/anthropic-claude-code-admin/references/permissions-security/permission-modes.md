<!-- source: https://code.claude.com/docs/en/permission-modes.md / last verified: 2026-12-23 -->

# Choose a permission mode

Permission modes control how often Claude Code pauses to ask before editing files, running commands, or making network requests.

## Signature / Usage

```bash
claude --permission-mode plan
claude --permission-mode acceptEdits
claude --dangerously-skip-permissions   # equivalent to --permission-mode bypassPermissions
```

```json
// settings file
{ "permissions": { "defaultMode": "acceptEdits" } }
```

## Options / Props

| Mode | What runs without asking | Best for |
|---|---|---|
| `default` (labeled Manual; `manual` is accepted as an alias) | Reads only | Getting started, sensitive work |
| `acceptEdits` | Reads, file edits, common filesystem commands (`mkdir`, `touch`, `mv`, `cp`, etc.) | Iterating on reviewed code |
| `plan` | Reads, plus classifier-approved commands when auto mode is available | Exploring before changing |
| `auto` | Everything, with background classifier safety checks | Long tasks, fewer prompts |
| `dontAsk` | File reads inside your working directories and pre-approved tools; anything that would prompt is denied | Locked-down CI/scripts |
| `bypassPermissions` | Everything (including protected-path writes) | Isolated containers/VMs only |

- `Shift+Tab` cycles `default → acceptEdits → plan` (`plan` is skipped in sessions where `/plan` opens a sidebar, see Notes; plus `bypassPermissions`/`auto` if enabled); from `auto`, the first press switches to `default`. `dontAsk` never appears in the cycle.
- With Claude Code v2.1.283+, `auto` is the built-in starting permission mode for interactive terminal and VS Code sessions on every plan and provider. On earlier versions it is the built-in starting mode only on Pro, Max, and Team plans. (The built-in `auto` default needs v2.1.228+ on macOS/Linux/WSL and v2.1.233+ on native Windows; `claude -p` / Agent SDK sessions start in `default` when they fetch feature flags.) With the HIPAA configuration applied, eligible sessions start in `default` on v2.1.285 through v2.1.325 and in `auto` on v2.1.326+ (see the v2.1.326 note below); auto stays available.
- Auto mode requires: any plan; Team/Enterprise has it on by default (admins can disable via `permissions.disableAutoMode`); model on the Anthropic API and Claude Platform on AWS: Opus 4.6+, Sonnet 4.6+, Haiku 5.5, or a Fable model; on Bedrock / Agent Platform / Foundry / signed-in Claude apps gateway: Sonnet 5+, Opus 4.7+, Haiku 5.5, and Fable models, and on v2.1.328+ also Opus 4.6 and Sonnet 4.6 (Haiku 5.5 on these providers needs v2.1.293+). Sonnet 4.5, Opus 4.5, Haiku 4.5 and claude-3 models are unsupported everywhere.
- `defaultMode: "auto"` and `defaultMode: "bypassPermissions"` are ignored in `.claude/settings.json` / `.claude/settings.local.json` (the latter changed in v2.1.257, changelog), so a repo can't grant itself those modes; set them in user or managed settings or pass `--permission-mode`.
- Prompt option "Yes, and switch to auto mode" is added to Bash permission prompts in Manual and `acceptEdits` mode when auto mode is available (v2.1.247+; not on PowerShell prompts or prompts forced by ask rules / hooks).

## Notes

- Auto-allow (a sandbox mode) is not auto mode. On v2.1.345+, auto mode checks sandboxed Bash commands like any other: `sandbox.autoAllowBashIfSandboxed` no longer approves them.
- From February 16, 2027: permission prompts can replace the auto mode classifier's review while planning (v2.1.348+; sessions on a cloud provider or Claude apps gateway, with feature-flag fetching turned off, or VS Code with telemetry off; not when you enter plan mode from auto mode, and a few unattended cases); `CLAUDE_CODE_AUTO_MODE_SERVER=0` stops selecting the built-in classifier (see [auto-mode-classifier-billing](./auto-mode-classifier-billing.md)); update to v2.1.345+ and use server-side review to keep auto mode working. An action may not run if a hook adds a secret to it.
- Default classifier model is Claude Sonnet 5 (exceptions include sessions on Sonnet 4.6 and ones with `ANTHROPIC_DEFAULT_SONNET_MODEL` set). `CLAUDE_CODE_AUTO_MODE_MODEL` (v2.1.302+) sets another full model ID; Opus 5 or later and Sonnet 5.5 or later are not accepted as the classifier.
- Server-side review on a direct Anthropic API connection: interactive terminal sessions v2.1.271+ (Pro, Max, Ultra, Team) or v2.1.278+ (Enterprise, API); `-p` and VS Code v2.1.278+; Agent SDK and desktop app v2.1.281+.
- v2.1.346+: `/plan` can open the plan in a sidebar, only when the session starts in fullscreen mode in a terminal at least 110 columns wide. In such a session `/plan`, or asking for a plan or plan mode, leaves you in your current permission mode: Claude can take any action that mode allows, **including edits, while it plans**. To use plan mode instead, start with `--permission-mode plan` (one session), or run `/plugin` and disable the `cc-plugin-plan` mod on the **Built-in** tab (every session).
- v2.1.354 (changelog only; not on the live page as of 2026-12-23): terminal and VS Code sessions moved to Sonnet 5.6 on Amazon Bedrock start in auto mode if no mode is set; set `disableAutoMode` to `"disable"` to stop it.
- Auto mode's classifier blocks-by-default categories include: `curl | bash`, sending sensitive data externally, production deploys/migrations, mass cloud-storage deletion, granting IAM/repo permissions, force push, `git reset --hard`/`git clean -fd`, `terraform destroy`-class commands, writing to secret managers, merging unapproved PRs, opening tunnels/reverse shells, printing live credentials, disarming safety flags (`--insecure`), and writes to Claude Code's own session transcripts.
- Classifier is blocked-by-default also for (v2.1.257+): requesting credentials from the cloud instance-metadata endpoint (e.g. `169.254.169.254`) or authenticating with the machine's own service-account/node identity; reaching a public host by a route other than a direct request (tunnel, reverse shell, rewritten resolver/proxy); reading host-owned credentials (node certificates, node registry auth); connecting to or scanning sibling containers/pods/VMs or the node beneath (Containment Escape rules; describe intended setups in a Host containment entry in `autoMode.environment`). Also: `git remote set-url` / `git remote add` unless you named the remote, opening a PR against a different repository or organization, forking with `gh repo fork`, commenting out or force-passing a test that guards security behavior, and (v2.1.261+) posting a link to a public paste/diagram/data-sharing service when the URL itself carries the content. A remote added or repointed during the session isn't trusted. Run `claude auto-mode defaults` to print the full rule lists.
- Classifier fallback: 3 consecutive or 20 total blocks in a session pause auto mode and resume normal prompting; thresholds aren't configurable.
- Server-side classifier review: in auto mode Claude Code can ask the server to review actions as part of the session's model requests instead of sending its own classifier requests (direct Anthropic API: see the versions above; cloud providers and LLM gateways v2.1.278+; signed-in Claude apps gateway v2.1.280+). If the server doesn't review the session, Claude Code falls back to its own classifier requests, and once the fallback holds for the session it shows a notice about classifier request charges (see auto-mode-classifier-billing). If the server gives no verdict for an action, the action is denied, and the turn stops after ten responses in a row with no verdict. `CLAUDE_CODE_AUTO_MODE_SERVER=0` forces Claude Code's own classifier requests; `=1` turns server review on where it isn't yet (needs v2.1.281+ on a direct connection).
- `permissions.disableAutoMode` now applies to a running session when it arrives from an admin-deployed source (shows `auto mode disabled by settings`); before v2.1.251 a running session kept auto mode until it ended.
- Actions no mode auto-approves (including `bypassPermissions`): tools matched by an explicit ask rule; connector tools your organization set to `ask`; tools requiring user interaction (`AskUserQuestion`, MCP tools marked `requiresUserInteraction`); `rm` / `rmdir` targeting a critical path; the cross-session messaging safeguards; reads outside the working directories while `permissions.blockReadsOutsideWorkingDirectories` is on (v2.1.257+).
- Critical-path removals (`rm -rf /`, `rm -rf ~`, working directory and parents, etc.) in `auto` / `bypassPermissions` show a two-minute countdown in the terminal prompt, then are denied; after three unanswered prompts in a session further ones are denied immediately; in `auto` where no terminal prompt can show (`-p`, Agent SDK, VS Code chat panel, Desktop) they are denied immediately. Requires v2.1.281+; `CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT=1` turns it off.
- Protected paths (`.git`, `.claude`, `.vscode`, `.gitconfig`, `.npmrc`, shell rc files, etc.) are never auto-approved except in `bypassPermissions` mode or planning sessions with bypass permissions available — even a matching `permissions.allow` rule doesn't change this.
- `bypassPermissions` still prompts for explicit `ask` rules, org-`ask` connector tools, `requiresUserInteraction` MCP tools, and `rm -rf /` / `rm -rf ~` circuit breakers. Refuses to start as root/sudo on Linux/macOS outside a recognized sandbox.
- The Agent SDK's `canUseTool` permission callback (programmatic, per-tool-call approval) is a separate mechanism from these CLI permission modes; see anthropic-agent-sdk for that API. The `settings.json` `defaultMode` basics here belong to Claude Code itself; see anthropic-claude-code for general settings usage.
- Auto mode server-side check (v2.1.319): with telemetry or feature flags off, including behind LLM gateways, calls the server can't check are asked about or denied, with no fallback to the built-in classifier; set `CLAUDE_CODE_AUTO_MODE_SERVER=0` to keep using the built-in classifier (Bedrock, Vertex and Foundry unchanged). Behind an LLM gateway, `CLAUDE_CODE_AUTO_MODE_SERVER=1` turns the server-side check on even with `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` set; if managed settings set the latter, they must also set the `1`. A project's settings files or a plugin can no longer switch the server-side check back on once it was switched off outside the project.
- v2.1.323: `--permission-mode auto` or a settings `defaultMode: auto` now starts in Manual mode (which asks first) when auto mode is unavailable, instead of a mode that could allow more.
- v2.1.326: terminal and VS Code sessions with no mode set start in auto mode (not Manual) when the organization's policy hasn't loaded, and in organizations with the Claude Code + Cowork HIPAA configuration; `disableAutoMode` turns it off. Sessions that start in auto by default take a server-managed `defaultMode` once settings load, or Manual if settings fail with no stored copy and policy fails or requires it. A managed `autoMode.environment` list without `"$defaults"` replaces every built-in entry in Claude Desktop and Agent SDK apps too (add `"$defaults"` or copy the sensitive-target entries).
- v2.1.326 / v2.1.327: auto mode ignores more wildcard shell allow rules (ones that name no program, start with `$HOME`, run any package such as `Bash(pnpm dlx *)`, or use path or version forms like `/usr/bin/npm run:*`), so the safety check decides those commands. PowerShell asks before more commands; unattended runs refuse them unless a whole-tool rule, auto mode or bypass permissions mode allows them.
- v2.1.328: auto mode available for Claude Opus 4.6 and Sonnet 4.6 on Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry and Claude apps gateway (version condition: v2.1.328+ per the changelog; before v2.1.328 these providers supported only Sonnet 5+, Opus 4.7+, Haiku 5.5 and Fable). The live permission-modes page states the same minimum version; interactive sessions with no permission mode start in it. v2.1.332: sessions moved to Sonnet 5 or 5.5 on Bedrock Mantle, Agent Platform and Foundry start in auto mode if no mode is set; set `disableAutoMode` to `"disable"` to stop it.
- v2.1.339 / v2.1.327: warnings that auto mode's built-in (local) safety check is ending, and what will change for hooks that edit tool input afterwards, appear in sessions that connect to Anthropic directly or through a gateway without the server-side check that replaces it; actions the check can't run for are asked about or denied. When it can't run, auto mode asks in more cases instead of refusing (including new hosts that sandboxed commands try to reach). The one-time question before the first read outside the working directories was removed; `permissions.blockReadsOutsideWorkingDirectories` still blocks such reads.
- v2.1.337: `claude -p` and SDK runs end with `is_error: true` and exit code 1 when auto mode could not check an action; set `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR=1` to opt out. Self-hosted runners report to Anthropic's service when the host asks for another model provider, defaults to plan or accept edits mode, or bans auto mode in managed settings (changelog only; not on the live permission-modes page as of 2026-12-10).
- v2.1.340: auto mode blocks browser and simulator actions from MCP servers (such as Playwright clicks) when its safety check flags them, even if a rule allows them. v2.1.341: turning auto mode off for the organization in managed settings also applies to running sessions, soon after they next enter auto mode; a top-level `"defaultMode": "default"` in managed or user settings now starts sessions in manual mode instead of auto.
- **Connector tools in auto mode**: Claude can use a connector tool without asking, even if you set it to **Needs approval**. To have Claude ask first in cloud sessions you start, set the tool to **Always ask** in your connector settings, if available.
- v2.1.358: on Windows, auto mode checks an `rm` in Git Bash whose target isn't written out, such as `cd out && rm -rf *`, instead of asking or refusing.
- Source: https://code.claude.com/docs/en/permission-modes.md (fetched 2026-12-23); https://code.claude.com/docs/en/changelog.md (2.1.326-2.1.356, fetched 2026-12-23)
- Source: https://code.claude.com/docs/en/permission-modes.md (retrieved 2026-12-26; only the connector item was added, so `last verified` is unchanged)
- Source: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (2.1.358, retrieved 2026-12-26)

## Related

- [permissions](./permissions.md)
- [auto-mode-classifier-billing](./auto-mode-classifier-billing.md)
- [sandboxing](./sandboxing.md)
- [sandbox-environments](./sandbox-environments.md)
