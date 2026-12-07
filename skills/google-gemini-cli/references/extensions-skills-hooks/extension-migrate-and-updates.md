---
source: https://geminicli.com/docs/extensions/releasing#migrate-an-extension-repository
---

# Migrate an extension repository and how updates work

Use `migratedTo` to move users to a new repository, and understand how Gemini CLI detects extension updates.

## Signature / Usage

```json
{
  "name": "my-extension",
  "version": "1.1.0",
  "migratedTo": "https://github.com/new-owner/new-extension-repo"
}
```

## Notes

- Migration steps: (1) create the new repository; (2) in the original repository, update `gemini-extension.json` to include `migratedTo` pointing to the new repository URL and increment the version; (3) publish this new version in the old repository.
- When users check for updates, Gemini CLI detects `migratedTo`, verifies the new repository, and updates their local installation to track the new source. All settings migrate automatically.
- Important: the `migratedTo` flow requires at least one release on the new repository for the CLI to recognize it as a valid update source.
- Sync manifest and tags: for GitHub releases, ensure the `version` in `gemini-extension.json` matches your GitHub release tag. The CLI uses tags for update detection but displays the manifest version in the UI.
- Update mechanisms: GitHub releases: the CLI queries the GitHub API for the latest release tag and ignores the manifest `version` for detection. Git clones: the CLI runs `git ls-remote` to compare the latest remote commit hash with local `HEAD`. Local extensions: the CLI compares the `version` field in the source directory's manifest with the installed version.
- To verify an extension's installation type, inspect the `type` field in `~/.gemini/extensions/<name>/.gemini-extension-install.json`.
- Gemini CLI extensions are a Gemini CLI mechanism, a different product from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), and OpenCode plugins (opencode-usage).
- Source: https://geminicli.com/docs/extensions/releasing (v0.72.1, retrieved 2026-12-07)

## Related

- [extension-releasing.md](./extension-releasing.md)
- [extension-manifest.md](./extension-manifest.md)
