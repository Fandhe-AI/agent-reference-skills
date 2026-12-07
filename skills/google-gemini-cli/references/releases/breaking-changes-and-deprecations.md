---
source: https://geminicli.com/docs/changelogs/
---

# Breaking changes, removals, deprecations, and default changes

Cross-version collection of removed flags, deprecations, and changed defaults taken verbatim from the release announcements (v0.4.0 - v0.70.0).

## Signature / Usage

`--allowed-tools` is deprecated in favor of the policy engine (v0.30.0). A policy rule that allows a tool without confirmation looks like this; snippet taken from https://geminicli.com/docs/reference/policy-engine (Special syntax for MCP tools):

```toml
# Allows the `search` tool on the `my-jira-server` MCP
[[rule]]
mcpName = "my-jira-server"
toolName = "search"
decision = "allow"
priority = 200
```

## Notes

### Removed

- v0.11.0 (2025-10-20): We've finally removed a number of deprecated flags to cleanup Gemini CLI's invocation profile: `--all-files` / `-a` in favor of `@` from within Gemini CLI; `--telemetry-*` flags in favor of environment variables.

### Deprecated

- v0.4.0 (2025-09-01): We have deprecated a number of command line arguments in favor of `settings.json` alternatives. We will remove these arguments in a future release. See the PR for the full list of deprecations.
- v0.30.0 (2026-02-25): deprecated `--allowed-tools` in favor of the policy engine.

### Behavior or default changes

- v0.4.0: We've removed a model workaround that would encourage Gemini CLI to continue conversations on your behalf. This may be disruptive and can be disabled via `"skipNextSpeakerCheck": false` in your `settings.json`.
- v0.18.0 (2025-11-17): We've temporarily rolled back our updated UI to give it more time to bake. This means for a time you won't have embedded scrolling or mouse support. You can re-enable with `/settings` -> **Use Alternate Screen Buffer** -> `true`.
- v0.24.0 (2026-01-14): default folder trust now set to untrusted for increased safety; a mandatory MessageBus injection, marking Phase 3 of a hard migration to a more robust internal communication system.
- v0.25.0 / v0.26.0: skills enabled by default (v0.25.0 "enabled skills by default"; v0.26.0 "enabled agent skills by default").
- v0.29.0 (2026-02-17): We've removed the preview flag and enabled Gemini 3 by default for all users.
- v0.33.0 (2026-03-11): enabled a 30-day default retention for chat history.
- v0.34.0 (2026-03-17): Plan Mode is now enabled by default.
- v0.40.0 (2026-04-28): Enabled topic update narrations by default; transitioned to a prompt-driven, four-tier memory management system.
- v0.42.0 (2026-05-12): Enabled Gemma 4 models by default via the Gemini API for all users.
- v0.44.0 (2026-05-27): merged specialized Auto modes into a single, unified mode.
- v0.70.0 (2026-11-19): enforced user confirmation for shell commands with unresolved variable expansions; matched `commandPrefix` and `commandRegex` rules strictly against top-level command arguments; skipped system MCP servers with insecure command permissions.
- The source marks none of these entries as "BREAKING"; this page groups them by wording (removed / deprecated / default changed).
- Removed flags, hooks, and settings here are Gemini CLI's own and are distinct from Claude Code, OpenAI Codex, and OpenCode equivalents (anthropic-claude-code-* / openai-codex / opencode-usage skills).
- Source: https://geminicli.com/docs/changelogs/ (v0.72.1, retrieved 2026-12-07)

## Related

- [Release overview](./overview.md)
- [Announcements v0.4.0 - v0.7.0](./announcements-v0-4-to-v0-7.md)
- [Announcements v0.8.0 - v0.12.0](./announcements-v0-8-to-v0-12.md)
- [Announcements v0.23.0 - v0.30.0](./announcements-v0-23-to-v0-30.md)
