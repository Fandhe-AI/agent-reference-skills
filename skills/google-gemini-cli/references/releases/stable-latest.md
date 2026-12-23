---
source: https://geminicli.com/docs/changelogs/latest
---

# Latest stable release: v0.71.0

The "latest" changelog page in the v0.74.1 docs: stable release v0.71.0 (released November 24, 2026), install command, and highlights.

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
- Version facts: this skill is pinned to tag v0.74.1 (npm `latest` and GitHub Latest release, 2026-12-23). The `latest.md` file inside that tag's docs still says "Latest stable release: v0.71.0" (released November 24, 2026), and `changelogs/index.md` has announcements through v0.71.0 and none for v0.72.x - v0.74.x, so the docs changelog lags the npm release.
- v0.74.0 (GitHub release, 2026-12-15): time limit for web search and no retries on abort; bundled CLI on a multi-stage Node 22 sandbox runtime; global `npm` / `npx` removed from the default sandbox image with a documented opt-in; dependency and sandbox runtime pin updates; lifecycle tags on superseded sandbox images. Source: https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.0
- v0.74.1 (GitHub release, 2026-12-17): patch release (cherry-pick of one commit onto v0.74.0). Source: https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.1
- Gemini CLI's `latest` channel is unrelated to Claude Code, OpenAI Codex, or OpenCode release channels (anthropic-claude-code-* / openai-codex / opencode-usage skills).
- Source: https://geminicli.com/docs/changelogs/latest (v0.74.1, retrieved 2026-12-23)

## Related

- [Preview release v0.70.0-preview.0](./preview-release.md)
- [Release overview](./overview.md)
