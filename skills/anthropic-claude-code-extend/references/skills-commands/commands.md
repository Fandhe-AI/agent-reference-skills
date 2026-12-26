<!-- source: https://code.claude.com/docs/en/commands / last verified: 2026-12-10 -->

# Commands

Commands control Claude Code from inside a session: switch models, manage permissions, clear context, run a workflow. Type `/` to see available commands, or `/` followed by letters to filter. A command is only recognized at the start of a message; text after it becomes arguments. As of v2.1.199, chaining multiple skill invocations (`/skill-a /skill-b do XYZ`) loads every named skill and passes the trailing text to each, up to six skills.

## Signature / Usage

```text
/code-review high 1234
/model opus
/effort xhigh
```

## Options / Props

Selected commands (not exhaustive — see the official page for the full alphabetical table):

| Name | Description |
| --- | --- |
| `/access` | Open a read-only list of the verification programs your account is in, such as the Cyber Verification Program. Requires a Claude subscription and v2.1.334+ |
| `/advisor [model\|off]` | **Deprecated**: the advisor turns off starting in January 2027 (see [advisor.md](../tools/advisor.md)). Enable/disable the advisor tool; accepts `fable`, `opus`, `sonnet`, a full model ID (`fable` requires Fable access). No argument opens a picker; without an interactive terminal (`-p`, Remote Control) pass the model or `off`, and no argument prints the current advisor (v2.1.260+) |
| `/agents` | Reminder to ask Claude to create/manage subagents (v2.1.198+); interactive UI on older versions |
| `/artifact-capabilities` | **Skill.** Load the reference for the runtime capabilities a published artifact can use (calling connectors, offering a file download), including which your account has. Some sessions with artifacts |
| `/artifact-diagramming` | **Skill.** Load diagramming guidance for artifacts (when a diagram helps, inline SVG legible in light and dark themes). Some sessions with artifacts; v2.1.221+ |
| `/autocompact [auto\|<tokens>]` | Set the auto-compact window (e.g. `500k`, or `auto`); saved to user settings. No argument opens a dialog. v2.1.221+ |
| `/autofix-pr [prompt]` | Spawn a cloud session that watches the current branch's PR and pushes fixes when CI fails or reviewers comment; a prompt changes its instructions. Requires `gh` and cloud session access |
| `/batch <instruction>` | **Skill.** Decomposes a large change into 5–30 units, one background subagent per git worktree, each opening a PR |
| `/background [prompt]` | Detach the current session to run as a background agent and free the terminal; monitor with `claude agents`. Alias `/bg` |
| `/big-bets [area or idea]` | Start a cloud session to find the work that could make or save you the most money. Rolling out gradually; v2.1.354+ |
| `/branch [name]` | Branch the current conversation at this point and switch into the branch; the original stays resumable with `/resume` |
| `/claude-api [migrate\|upgrade\|api-version\|managed-agents-onboard\|managed-agents-secure\|prompt-audit\|cost-optimize\|latency-optimize\|build-eval\|hillclimb\|preserved-thinking-migration]` | **Skill.** Loads Claude API and Managed Agents reference material for your project's language; activates automatically when code imports `anthropic` or `@anthropic-ai/sdk`. `api-version` (v2.1.307+) moves API code to a newer API version; `latency-optimize` (v2.1.319+) finds where people wait and proposes faster settings; `managed-agents-secure [<agent-id>]` (v2.1.304+, needs the `ant` CLI) compares a Managed Agent's settings with the secure-deployment guide |
| `/buddy` | From December 15 through January 3 UTC, hatch or pick a virtual pet beside the message box. Pro, Max or Ultra plan; in the terminal v2.1.347+ and fullscreen mode |
| `/changelog` | Browse and search the release notes for each version; v2.1.345+. Alias `/release-notes` |
| `/claude-approvals [what to change or explain]` | **Skill.** Edit, explain, or tune a Claude Approvals policy file or classifier. v2.1.331+ and feature-flag fetching |
| `/clear [name]` | Start a new conversation with empty context; keeps project memory |
| `/code-review [low\|medium\|high\|xhigh\|max\|ultra] [--fix] [--comment] [--include-nits] [--include-pre-existing] [--max-findings n\|all\|default] [pr#\|branch\|path]` | **Skill.** Reviews the current diff/PR/branch/path for correctness bugs; `--comment` posts findings on the GitHub PR or GitLab merge request (GitLab requires v2.1.257+); `ultra` runs a cloud multi-agent review (see `ultrareview.md`), and with `ultra` on a `github.com` PR `--post` preselects posting the findings to the PR (v2.1.227+). Below `max` effort on Fable models and Claude Opus 5.5 or later, nits and pre-existing bugs are hidden by default; `--include-nits` / `--include-pre-existing` (v2.1.339+) show them (see Notes). `--stack` (v2.1.352+, changelog only) reviews a branch and those it is stacked on in one run, grouped by branch; with `--comment` each finding goes to its own branch's PR. Alias `/review` (before v2.1.223 `/review` was a separate single-pass command) |
| `/compact [instructions]` | Summarize the conversation so far to free context |
| `/config [key=value ...]` | Open Settings UI, or set a key directly, e.g. `/config model=sonnet` |
| `/context [all]` | Visualize context window usage as a colored grid |
| `/dataviz [request]` | **Skill.** Design guidance for charts, graphs, and dashboards, with a palette validation script |
| `/debug [description]` | **Skill.** Enable debug logging and troubleshoot via the session debug log |
| `/doctor [prompt-audit [path]]` | **Skill.** Setup checkup: installation health, unused skills/MCP/plugins, slow hooks, `CLAUDE.md` trimming, permissions, and (v2.1.305+) `/usage` recommendations; `prompt-audit` (v2.1.283+) audits instruction files instead. Alias `/checkup` |
| `/effort [level\|auto\|status\|ultracode [on\|off]]` | Set model effort: `low` to `xhigh`, `max` (session-only), or `auto`; `status` prints it; `ultracode [on\|off]` toggles ultracode (the `on`/`off` arguments need v2.1.284+; before that `/effort ultracode` set the session to `xhigh`). Works in `-p` |
| `/eval-builder [question]` | **Skill.** Test `/code-review` on your repository's past bugs and tune `REVIEW.md`, or test a Claude Approvals custom classifier. Claude subscription sign-in and feature-flag fetching; v2.1.346+ |
| `/fewer-permission-prompts` | **Skill.** Scan transcripts for common read-only Bash and MCP calls, then add a prioritized allowlist to project `.claude/settings.json` |
| `/fork [prompt]` | Copy the conversation into a new background session |
| `/goal [condition\|clear]` | Set a completion condition; Claude keeps working across turns until met |
| `/hooks` | Read-only browser for configured hook events |
| `/import [codex\|gemini\|cursor] [--dry-run] [--yes]` | Bring configuration (instruction files, MCP servers, commands, subagents, skills) from OpenAI Codex, Google Gemini CLI or Cursor into Claude Code. v2.1.213+ (Cursor v2.1.265+); unavailable on third-party providers, via a Claude apps gateway, or with feature-flag fetching off |
| `/insights` | HTML report analyzing recent sessions on this machine; not in cloud sessions |
| `/install-slack-app` | Install the Claude Slack app (opens a browser for OAuth) |
| `/list-agents` | List the subagents, agent-team teammates and other Claude Code sessions Claude can message, with the name to use for each; alias `/peers`; v2.1.224+; only where cross-session messaging is enabled |
| `/loop [interval] [prompt]` | **Skill.** Run a prompt repeatedly while the session stays open; self-paces if interval omitted. Alias `/proactive` |
| `/mcp [reconnect (<server>\|all)\|enable\|disable [<server>\|all]]` | Manage MCP server connections and OAuth; `reconnect all` retries every failed / needs-auth server (interactive terminal needs v2.1.284+) |
| `/model [model]` | Switch AI model and save as default |
| `/motion [brief]` | **Skill.** Make an animation as a Claude Motion artifact. Desktop app local sessions and Anthropic-hosted cloud sessions; v2.1.323+, Team or Enterprise with the Motion template |
| `/notifications` | List this session's notifications, such as an expiring login or an MCP server that needs sign-in. Rolling out gradually; v2.1.348+ |
| `/output-style [style]` | List output styles or switch to one, e.g. `/output-style concise`; v2.1.269+ |
| `/passes` | Share a free week of Claude Code with friends; only if your account is eligible |
| `/permissions` | Interactive permission-rule editor; `--export`/`--import` for JSON |
| `/plugin` | Manage extensions and plugins |
| `/plugin-authoring` | Load the reference Claude works from to write a mod (a skill from a built-in plugin); v2.1.287+ |
| `/powerup` | Discover features through interactive lessons with animated demos |
| `/privacy-settings` | View and update privacy settings, or get a link to them on claude.ai. Pro, Max, and Ultra only |
| `/project [id\|address\|clear] [--save]` | Set the claude.ai Project for this session's usage reports. Enterprise plans, depending on your organization's data and compliance setup; feature-flag fetching; v2.1.345+ |
| `/radio` | Open Claude FM lo-fi radio in the browser; prints the stream URL if none is available |
| `/reload-skills` | Re-scan skill and command directories so skills added or changed on disk become available without restarting |
| `/rewind [N\|name]` | Roll back code and conversation to an earlier checkpoint |
| `/run` | **Skill.** Launch and drive your project's app to see a change working, not only passing tests |
| `/run-skill-generator` | **Skill.** Teach `/run` and `/verify` how to build and launch your project by writing a per-project skill (`.claude/skills/run-<name>/`) |
| `/schedule [description]` | Create, update, list or run cloud scheduled tasks (formerly routines); alias `/routines` |
| `/security-review` | Analyze the changes on the current branch (diff against origin's default branch) for security vulnerabilities; needs an `origin` remote. Claude asks before running it (2.1.323) |
| `/ship [level] [pr] [+bot]` | **Skill.** Commit and push where it can, open a pull request if none, review the change, then watch it and push fixes; `/ship stop` ends the watch |
| `/ship:review` | Alias for `/code-review` |
| `/simplify [target]` | **Skill.** Review changed code for cleanup opportunities and apply the fixes (four parallel review agents); does not look for correctness bugs (use `/code-review`); pass a path or PR reference to target |
| `/skill-doctor` | Show what each skill costs in context and how often it's used; v2.1.252+, needs feature-flag fetching |
| `/skills` | List available skills; type to filter, `t` sorts by token count, `Space` / `Enter` cycle a skill's visibility to Claude and the `/` menu, `Esc` saves and closes |
| `/stats` | Alias for `/usage`; opens on the Stats tab |
| `/steward [pr] [+bot]` | **Skill.** Watch your open pull request and push fixes, skipping the `/ship` review; `/steward stop` ends it. Alias `/ship:steward` |
| `/stickers` | Check Claude Code sticker availability |
| `/subtask <instruction>` | Hand a side task to a forked subagent whose result returns into this conversation (v2.1.212+) |
| `/tags [tag=value ...\|clear]` | Choose up to five of your admin's tags for this session's usage reports. Enterprise plans; claude.ai sign-in and feature-flag fetching; not in cloud sessions; v2.1.345+ |
| `/tasks` | View and manage background work in the current session, including subagents that have finished (an "Earlier in this session" row lists finished subagents, 2.1.319); alias `/bashes`. Runs immediately even while Claude is responding |
| `/tui [default\|fullscreen]` | Set the terminal UI renderer and relaunch with the conversation intact; no argument prints the active renderer |
| `/update-config [request]` | **Skill.** Describe a settings change and Claude edits the matching `settings.json`; use `/config` for theme and model |
| `/usage` | Token/API usage for the session; alias `/cost` |
| `/usage-credits` | Configure usage credits (opens billing settings; Team/Enterprise members without billing access send a request to their admin); previously `/extra-usage` |
| `/verify` | **Skill.** Build and run the app to confirm a change works; manual-only since v2.1.215 |
| `/whiteboard [brief]` | **Skill.** Make a whiteboard as a Claude Whiteboards artifact; v2.1.323+, artifacts available and the Whiteboards template on |
| `/workflow-authoring` | **Skill.** Load the reference for writing dynamic workflow scripts; available when workflows are enabled; v2.1.248+ |
| `/workflows` | Open the workflow progress view to watch, pause, resume or save running and completed workflows |

Two annotations appear in the full table:

- **Skill**: a bundled skill — a prompt handed to Claude, invocable the same way as a user-authored skill, and it can be overridden by a same-named skill in `.claude/skills/`.
- **Workflow**: a bundled dynamic workflow that fans work out across many subagents in the background.

## Notes

- Not every command appears for every user; availability depends on platform, plan, and environment.
- Most bundled skills are available in every session; a few depend on a feature (e.g. `/workflow-authoring` requires dynamic workflows). The `disableBundledSkills` setting turns bundled skills off; see `skills.md`.
- Observation as of 2026-10-16: `/web-search` and `/worktree` no longer appear in the commands table of the current official page (previously documented as `/web-search <query>` **Skill** and `/worktree [create|list|remove]`). They may have been removed or renamed; this skill does not confirm either. Worktrees are covered by the `EnterWorktree` / `ExitWorktree` tools and the worktrees docs.
- Observation as of 2026-11-14: `/web-search` and `/worktree` are still absent from the official commands table. Observation as of 2026-12-10: still absent.
- 2.1.339 (changelog): `/plugin install <name>@<marketplace>` typed in full installs at user scope right away. 2.1.335 (changelog): Tab completion for `/model`, `/effort`, `/mcp`, `/advisor`, `/tui` and `/color` arguments; `/mcp enable` / `/mcp disable` with no server name open the MCP screen (`all` changes every server). 2.1.337 (changelog): `/loop` and other session-only scheduled tasks no longer run twice after forking an open session.
- A command sent while Claude is responding is queued until the turn ends, except `/status`, `/tasks`, `/usage` (and, in fullscreen, dialog commands such as `/theme` and `/help` since v2.1.234), which run immediately. Hidden commands such as `/heapdump` run only when typed in full.
- Bundled-skill subcommand versions: `/claude-api upgrade` v2.1.236+, `prompt-audit` v2.1.221+, `cost-optimize` v2.1.247+, `build-eval` / `hillclimb` v2.1.259+, `preserved-thinking-migration` v2.1.282+, `managed-agents-onboard <url|quickstart-name>` v2.1.290+. With a skill named `verify` or `simplify` in a user, project or added-directory location, commit instructions tell Claude to run it before each commit (v2.1.286+).
- 2.1.323: `/security-review` is now confirmed with you before Claude runs it, and skills' inline git commands stop in bare-repository worktrees and similar folders until you allow them (outside auto mode and bypass). 2.1.325: `/security-review` and skills' inline git commands no longer fail with an error in worktrees of bare repositories, `--separate-git-dir` checkouts and Android `repo` checkouts.
- Source: https://code.claude.com/docs/en/commands.md (retrieved 2026-12-10)
- Source: https://code.claude.com/docs/en/changelog.md (2.1.307, 2.1.319, 2.1.323, 2.1.325, 2.1.335, 2.1.337, 2.1.339, retrieved 2026-12-10)
- `/code-review` hiding nits and pre-existing bugs: the changelog lists it for the terminal and cloud in 2.1.348 and for `claude -p` and VS Code in 2.1.352; code-review-local.md says it applies from v2.1.347 with `claude -p` and the Agent SDK, and from v2.1.348 in the VS Code extension, desktop app and cloud sessions. `--stack` is in the changelog (2.1.352) but not in commands.md or code-review-local.md.
- `/design consent`, `/design revoke` and `/design-login` were removed in v2.1.349 because standalone Claude Design at claude.ai/design has closed; `/design-sync` no longer needs them.
- Source: https://code.claude.com/docs/en/commands.md (retrieved 2026-12-23; only the items above that changed were re-checked, so last verified is unchanged)
- Source: https://code.claude.com/docs/en/code-review-local.md and https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (2.1.348, 2.1.352, retrieved 2026-12-23; only the items above that changed were re-checked, so last verified is unchanged)
- Source: https://code.claude.com/docs/en/commands.md (retrieved 2026-12-26; only the added rows were checked, so last verified is unchanged)
- To add custom commands, write a skill (see `skills.md`).
- This is a Claude Code CLI feature. For the Agent SDK equivalent, see anthropic-agent-sdk. For the Claude API (Messages API) Agent Skills / tool use, see anthropic-api-tools-mcp.

## Related

- [skills.md](./skills.md) — how bundled and custom skills are authored
- [output-styles.md](./output-styles.md) — `/config` output style selection
