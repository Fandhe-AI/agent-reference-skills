---
source: https://dev.meta.ai/docs/muse-code/changelog
---

# Changelog Overview

Version index of the Muse Code release notes (1.5.5 down to 0.1.0), mapping each release to the page that excerpts it.

## Signature / Usage

The official changelog lists releases newest first. Release sections use headings such as Highlights, New, Improvements, Fixes and Performance; the older 1.0.x and 0.1.x entries are single paragraphs. Only the 1.5.5 (December 23, 2026), 1.5.0 (December 16, 2026) and 1.4.28 (December 8, 2026) sections carry a date; the others carry none. Snippet taken from https://dev.meta.ai/docs/muse-code/changelog (inline code spans from the entries, listed verbatim).

Adapted (not in the official docs): `exec --list-models` is prefixed with `muse` so the line runs Muse Code rather than the shell's built-in `exec`.

```bash
muse exec --list-models
muse usage
muse mcp login <server>
```

### Versions

| Version | Main changes | Page |
| --- | --- | --- |
| 1.5.5 | `muse attach <session>` on the session protocol; `/onboarding` and `/theme high-contrast`; Auto-review asks before deploys, merges and messages sent as you; background workflows no longer end the turn; PDF reading | [v1-5-0-to-1-5-5.md](./v1-5-0-to-1-5-5.md) |
| 1.5.0 | Muse Image 2 image creation and editing; Muse Video 2 in `generated_videos/`; `gamedev` skill; quiet background commands wake the agent within 5 minutes | [v1-5-0-to-1-5-5.md](./v1-5-0-to-1-5-5.md) |
| 1.4.28 | Ctrl+Enter sends at once; built-in skills are individual plugins and the `muse-core` switch no longer works; `/settings` Theme row; session logs in a custom folder | [v1-4-26-to-1-4-28.md](./v1-4-26-to-1-4-28.md) |
| 1.4.25 | `session/fork` takes `modelId` and `config`; skills toggled by `bundled:<id>` / `plugin:<plugin>:<skill>` name; built-in plugins `python-env` and `guidance-match-requested-length` | [v1-4-21-to-1-4-25.md](./v1-4-21-to-1-4-25.md) |
| 1.4.24 | `exec --list-models`; skill and verify reminders off by default; writes to `~/.npmrc`, `~/.pypirc`, `~/.docker/config.json`, `~/.kube/config` ask for approval | [v1-4-21-to-1-4-25.md](./v1-4-21-to-1-4-25.md) |
| 1.4.23 | Context compaction summary reuses the prompt cache; TypeScript SDK `refuseDeclaredBreakingSchema` | [v1-4-21-to-1-4-25.md](./v1-4-21-to-1-4-25.md) |
| 1.4.22 | `approval_judge.child_session_log` | [v1-4-21-to-1-4-25.md](./v1-4-21-to-1-4-25.md) |
| 1.4.21 | `MUSE_SHELL_DROP_META_API_KEY`; `run.system_prompt_append`; SDK `session.events({ subagents: true })` | [v1-4-21-to-1-4-25.md](./v1-4-21-to-1-4-25.md) |
| 1.4.20 | Fix for `/fork` startup context | [v1-4-16-to-1-4-20.md](./v1-4-16-to-1-4-20.md) |
| 1.4.19 | SDK `onNotification` / `onProtocolError` / `closed`; `clear` field on `session/start` | [v1-4-16-to-1-4-20.md](./v1-4-16-to-1-4-20.md) |
| 1.4.18 | `plugins.goal-reminder.child_session_log`, `plugins.verify-reminder.child_session_log` | [v1-4-16-to-1-4-20.md](./v1-4-16-to-1-4-20.md) |
| 1.4.17 | `subagent/workStop`; `subagentResult` item; SDK `MuseClient.request` | [v1-4-16-to-1-4-20.md](./v1-4-16-to-1-4-20.md) |
| 1.4.16 | `muse acp` on by default; `prompt.surfaces` setting; `spawnFn` option | [v1-4-16-to-1-4-20.md](./v1-4-16-to-1-4-20.md) |
| 1.4.15 | `muse sessions`, `muse attach`, `muse serve --per-session`, `muse mcp add` / `remove` / `list` / `get`, `/cron` | [v1-4-13-to-1-4-15.md](./v1-4-13-to-1-4-15.md) |
| 1.4.14 | `driveHolder`, `session/start` `spawnedBy` / `previousSessionId`, Unix-socket permission profiles | [v1-4-13-to-1-4-15.md](./v1-4-13-to-1-4-15.md) |
| 1.4.13 | `muse usage`; filesystem `deny` rules in permission profiles; `visual-coding` skill | [v1-4-13-to-1-4-15.md](./v1-4-13-to-1-4-15.md) |
| 1.4.12 | `network.local_ports`; `muse serve --preset`; `browser-game` skill | [v1-4-9-to-1-4-12.md](./v1-4-9-to-1-4-12.md) |
| 1.4.11 | `session/leave`; `web3d` skill; `/game-3d-visuals`; `muse exec --json` `run.usage` | [v1-4-9-to-1-4-12.md](./v1-4-9-to-1-4-12.md) |
| 1.4.10 | `/blender` | [v1-4-9-to-1-4-12.md](./v1-4-9-to-1-4-12.md) |
| 1.4.9 | `--disable-request-user-input`; MCP `_meta.callId`; `approval/reviewing` | [v1-4-9-to-1-4-12.md](./v1-4-9-to-1-4-12.md) |
| 1.4.8 | `--preset empty`; `permissionProfile` on `session/resume`; `agentMessage` items | [v1-4-5-to-1-4-8.md](./v1-4-5-to-1-4-8.md) |
| 1.4.7 | `metadata.display-name` in `SKILL.md`; image generation; `/goal cancel` | [v1-4-5-to-1-4-8.md](./v1-4-5-to-1-4-8.md) |
| 1.4.6 | `PostToolBatch` and `StopFailure` hooks; `--sandbox-network unrestricted`; `run.toolset` trailing `*` | [v1-4-5-to-1-4-8.md](./v1-4-5-to-1-4-8.md) |
| 1.4.5 | Automatic session naming; `/model <model-id>`; `skill/import` | [v1-4-5-to-1-4-8.md](./v1-4-5-to-1-4-8.md) |
| 1.4.4 | `-c key=value`; `session_retention_days`; `${VAR}` in MCP `url` / headers; `--effort` | [v1-4-2-to-1-4-4.md](./v1-4-2-to-1-4-4.md) |
| 1.4.3 | `ca_bundle`; plugin management on by default; `/delete` and `session/delete` removed | [v1-4-2-to-1-4-4.md](./v1-4-2-to-1-4-4.md) |
| 1.4.2 | `muse voice transcribe`; `muse model-profile show`; `workspaceRoots` | [v1-4-2-to-1-4-4.md](./v1-4-2-to-1-4-4.md) |
| 1.4.1 | `model/list` `reasoningEffortVariants` / `defaultReasoningEffort` | [v1-4-0-to-1-4-1.md](./v1-4-0-to-1-4-1.md) |
| 1.4.0 | `/resume-claude`, `/resume-codex`, `/hud`, `muse exec --output-schema`, `onFailure` hooks, `/vim` | [v1-4-0-to-1-4-1.md](./v1-4-0-to-1-4-1.md) |
| 1.2.1 | `/rewind`, `/mcp`, `migrate` skill, `MUSE_TRANSPORT_TRACE=1`, Auto-review as default profile | [v0-1-to-1-2.md](./v0-1-to-1-2.md) |
| 1.1.1 | `muse mcp login` / `logout`, `work_status` / `work_stop`, `PostToolUseFailure` hook, `/threejs` | [v0-1-to-1-2.md](./v0-1-to-1-2.md) |
| 1.0.x | Patch roll-up (`tui.terminal_background`, `muse serve` exit code 3, and others) | [v0-1-to-1-2.md](./v0-1-to-1-2.md) |
| 0.2.1 | Double-Esc rewind, automatic approval pre-screening, `muse config` | [v0-1-to-1-2.md](./v0-1-to-1-2.md) |
| 0.1.x | Patch roll-up | [v0-1-to-1-2.md](./v0-1-to-1-2.md) |
| 0.1.0 | Launch version | [v0-1-to-1-2.md](./v0-1-to-1-2.md) |

## Notes

- Muse Code (`muse`, Meta) is a separate product from Claude Code (anthropic-claude-code* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- The version list is taken from the section headings of the source page. There are no sections for 1.5.1 to 1.5.4, 1.4.26, 1.4.27, 1.3.x, 1.2.0, 1.1.0, 1.0.0 (only the 1.0.x roll-up), 0.2.0 or other versions not in the table.
- The "Main changes" column is a short pick of headline entries, not a complete list. Install and upgrade steps are on the overview page of the Muse Code docs.
- Adapted from the official docs: the 1.4.24 entry spells the command `exec --list-models`; the snippet adds the `muse` prefix so the shell does not run its built-in `exec`.
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [Changelog 1.5.0 to 1.5.5](./v1-5-0-to-1-5-5.md)
- [Changelog 1.4.28](./v1-4-26-to-1-4-28.md)
- [Changelog 1.4.21 to 1.4.25](./v1-4-21-to-1-4-25.md)
- [Changelog 0.1.0 to 1.2.1](./v0-1-to-1-2.md)
- [Muse Code Overview](../getting-started/overview.md)
