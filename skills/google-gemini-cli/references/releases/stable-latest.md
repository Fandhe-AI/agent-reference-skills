---
source: https://geminicli.com/docs/changelogs/latest
---

# Latest stable release: v0.70.0

The "latest" changelog page in the v0.72.1 docs: stable release v0.70.0 (released November 19, 2026), install command, and highlights.

## Signature / Usage

Install the latest stable version:

```bash
npm install -g @google/gemini-cli
```

## Notes

- For most users, the latest stable release is the recommended release.
- Highlights (verbatim):
  - **Policy Engine Hardening**: Evaluated policy regex patterns using `re2js` for linear-time matching against ReDoS vulnerabilities, matched `commandPrefix` and `commandRegex` rules strictly against top-level command arguments, and enforced user confirmation for shell commands with unresolved variable expansions.
  - **MCP & IDE Security Isolation**: Enforced security permission checks to skip system MCP servers with insecure command permissions, isolated IDE companion discovery using per-user directories and atomic port file writes, and disclosed canonical link targets in consent prompts.
  - **Model Listing & Network Resilience**: Accurately reported output token limits and initialized authentication capabilities when listing models, and dynamically scaled HTTP client body timeouts when request timeouts exceed the default 300 seconds.
  - **Session & Workspace State Preservation**: Preserved Unicode characters and stripped ANSI escape fragments in session previews, maintained selected git worktrees across authentication restarts, and safely restored workspace directories only upon successful chat resumption.
- The "What's Changed" list in the source is a per-PR list (23 entries, from "Changelog for v0.69.0-preview.0" to "chore(deps): adjust workspace dependency pins and update simple-git") and is not reproduced here; the full changelog compare link is https://github.com/google-gemini/gemini-cli/compare/v0.69.0...v0.70.0
- Version facts: this skill is pinned to tag v0.72.1 (stable). The `latest.md` file inside that tag's docs says "Latest stable release: v0.70.0"; the `changelogs/index.md` in the same tag has announcements through v0.70.0 and none for v0.71.0 or v0.72.x.
- Gemini CLI's `latest` channel is unrelated to Claude Code, OpenAI Codex, or OpenCode release channels (anthropic-claude-code-* / openai-codex / opencode-usage skills).
- Source: https://geminicli.com/docs/changelogs/latest (v0.72.1, retrieved 2026-12-07)

## Related

- [Preview release v0.70.0-preview.0](./preview-release.md)
- [Release overview](./overview.md)
