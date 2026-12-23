---
source: https://geminicli.com/docs/changelogs/preview
---

# Preview release: v0.70.0-preview.0

The "preview" changelog page in the v0.72.1 docs: preview release v0.70.0-preview.0 (released November 19, 2026), install command, and highlights.

## Signature / Usage

Install the preview release:

```bash
npm install -g @google/gemini-cli@preview
```

## Notes

- The preview release includes the latest, new, and experimental features. This release may not be as stable as the latest weekly release.
- Highlights (verbatim):
  - **Security and Policy Safeguards**: Integrated linear-time regular expression evaluation with `re2js` for policy argument patterns, required user consent for shell commands with unresolved variable expansion, matched top-level command arguments against prefix and regex rules, and skipped system MCP servers with insecure command permissions.
  - **Session Continuity and Terminal Previews**: Preserved Unicode prompts and stripped ANSI escape fragments in session previews, retained selected git worktrees across authentication restarts, ensured workspace directories are restored only after resuming chat succeeds, and preserved interrupted turn placeholders during tool execution.
  - **Model Listing and Timeout Management**: Dynamically scaled HTTP body timeouts when request timeouts exceed the default 300 seconds, reported accurate output token limits in the models list, deduplicated options and initialized authentication capabilities, and scoped foreground retry status to the active main prompt and model policy.
  - **IDE Companion and Environment Detection**: Isolated IDE discovery files in per-user directories with atomic port file writes, detected local git clones from the CLI path rather than the current working directory, and honored default values in `${VAR:-default}` expansions when variables are set but empty.
- The "What's Changed" list in the source is a per-PR list and is not reproduced here; the full changelog compare link is https://github.com/google-gemini/gemini-cli/compare/v0.69.0-preview.0...v0.70.0-preview.0
- The stable page in the v0.74.1 docs now describes v0.71.0, so this preview page (unchanged between the v0.72.1 and v0.74.1 docs) no longer matches the stable page. At the time of the 2026-12-23 check, npm `preview` was 0.75.0-preview.1; the docs do not describe it and this skill does not cover it.
- Gemini CLI's `preview` channel is unrelated to Claude Code, OpenAI Codex, or OpenCode release channels (anthropic-claude-code-* / openai-codex / opencode-usage skills).
- Source: https://geminicli.com/docs/changelogs/preview (v0.72.1, retrieved 2026-12-07)

## Related

- [Stable release v0.71.0](./stable-latest.md)
- [Release overview](./overview.md)
