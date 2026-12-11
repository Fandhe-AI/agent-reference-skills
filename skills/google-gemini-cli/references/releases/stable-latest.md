---
source: https://geminicli.com/docs/changelogs/latest
---

# Latest stable release: v0.71.0

The "latest" changelog page in the v0.73.0 docs: stable release v0.71.0 (released November 24, 2026), install command, and highlights.

## Signature / Usage

Install the latest stable version:

```bash
npm install -g @google/gemini-cli
```

## Notes

- For most users, the latest stable release is the recommended release.
- Highlights (verbatim):
  - **Asynchronous PowerShell Parsing**: Executed PowerShell command parsing asynchronously off the main UI loop, eliminating spinner freezes and keeping terminal rendering responsive during shell command inspection.
  - **Shell Parse Caching**: Introduced lifecycle-scoped AST parse caching across policy evaluation, confirmation building, and execution to eliminate redundant external shell process spawns.
  - **Worker Image Deployment**: Configured development worker container images to push to private Google Cloud Artifact Registry repositories to enhance build infrastructure security and reliability.
- The "What's Changed" list in the source is a per-PR list (5 entries, from "Changelog for v0.70.0-preview.0" to "chore(gcp): push development worker to private artifact registry") and is not reproduced here; the full changelog compare link is https://github.com/google-gemini/gemini-cli/compare/v0.70.0...v0.71.0
- Version facts: this skill is pinned to tag v0.73.0 (npm `latest` and GitHub Latest release, 2026-12-08). The `latest.md` file inside that tag's docs still says "Latest stable release: v0.71.0" (released November 24, 2026), and `changelogs/index.md` has announcements through v0.71.0 and none for v0.72.x or v0.73.0, so the docs changelog lags the npm release; this skill does not state what changed in v0.72.x / v0.73.0 beyond the docs diff recorded in SKILL.md.
- Gemini CLI's `latest` channel is unrelated to Claude Code, OpenAI Codex, or OpenCode release channels (anthropic-claude-code-* / openai-codex / opencode-usage skills).
- Source: https://geminicli.com/docs/changelogs/latest (v0.73.0, retrieved 2026-12-10)

## Related

- [Preview release v0.70.0-preview.0](./preview-release.md)
- [Release overview](./overview.md)
