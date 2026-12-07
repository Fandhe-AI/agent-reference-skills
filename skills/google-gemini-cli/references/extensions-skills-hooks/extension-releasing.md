---
source: https://geminicli.com/docs/extensions/releasing
---

# Release extensions

Release Gemini CLI extensions through a Git repository or GitHub Releases, and list them in the extension gallery.

## Signature / Usage

```bash
gemini extensions install <your-repo-uri> --ref=stable
```

Check whether GitHub has indexed your manifest:

```bash
gh api 'search/code?q=repo:<owner>/<repo>+filename:gemini-extension.json' --jq .total_count
```

Example GitHub Actions workflow:

Adapted (not in the official docs): the actions are pinned to the commit SHAs that the `actions/checkout@v3`, `actions/setup-node@v3` and `softprops/action-gh-release@v1` tags pointed to (resolved 2026-12-07), `permissions: contents: write` is added so the job can create the release, and the `files` list matches the archives the `npm run package` steps build (`linux` and `win32` are `x64`).

```yaml
name: Release Extension

on:
  push:
    tags:
      - 'v*'

jobs:
  release:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: actions/checkout@a37ce9120846195fa4ece8f58b268e6043cb2f26 # v3

      - name: Set up Node.js
        uses: actions/setup-node@3235b876344d2a9aa001b8d1453c930bba69e610 # v3
        with:
          node-version: '20'

      - name: Install dependencies
        run: npm ci

      - name: Build extension
        run: npm run build

      - name: Create release assets
        run: |
          npm run package -- --platform=darwin --arch=arm64
          npm run package -- --platform=linux --arch=x64
          npm run package -- --platform=win32 --arch=x64

      - name: Create GitHub Release
        uses: softprops/action-gh-release@de2c0eb89ae2a093876385947365aca7b0e5f844 # v1
        with:
          files: |
            release/darwin.arm64.my-tool.tar.gz
            release/linux.x64.my-tool.tar.gz
            release/win32.x64.my-tool.zip
```

## Options / Props

| Placeholder | Values |
| --- | --- |
| `{name}` | Your extension name. |
| `{platform}` | `darwin` (macOS), `linux`, or `win32` (Windows). |
| `{arch}` | `x64` or `arm64`. |
| `{extension}` | `.tar.gz` or `.zip`. |

Asset naming order: (1) `{platform}.{arch}.{name}.{extension}`, (2) `{platform}.{name}.{extension}`, (3) a single generic asset as fallback. Examples: `darwin.arm64.my-tool.tar.gz`, `darwin.my-tool.tar.gz`, `linux.x64.my-tool.tar.gz`, `win32.my-tool.zip`.

## Notes

- Adapted from the official docs: the official example references the actions by mutable tags (`@v3`, `@v1`), has no `permissions` for creating the release, and packages `linux --arch=x64` / `win32 --arch=x64` while listing `linux.arm64` / `win32.arm64` files; the example above pins the SHAs, adds `contents: write`, and lists the `x64` archives.
- Git repository releases are the simplest and most flexible for managing development branches. GitHub Releases are more efficient for initial installs (single archive rather than a full `git clone`); use them to include platform-specific binary files.
- Gallery listing (https://geminicli.com/extensions/browse/): use a public GitHub repository; add the `gemini-cli-extension` topic to the repository's About section; place `gemini-extension.json` in the absolute root of the repository or release archive. The crawler runs daily; the extension appears if it passes validation. No issue or email is needed.
- If the extension doesn't appear after 24 to 48 hours, GitHub Code Search may not have indexed the manifest yet. If the count is `0` (or without the GitHub CLI), sign in to GitHub and open `https://github.com/search?q=repo%3A<owner>%2F<repo>+gemini-extension.json&type=code`; if it says the repository is being indexed, wait 15 to 30 minutes and re-run the search until `gemini-extension.json` appears.
- Git releases: whenever you push commits to the referenced branch, the CLI prompts users to update. `HEAD` is always treated as the latest version. Use branches or tags for channels (`stable`, `preview`, `dev`); recommended: default branch as stable and a `dev` branch for development.
- GitHub Releases: Gemini CLI checks for updates by looking for the Latest release. Users can install a specific version with `--ref` and a release tag; `--pre-release` installs the latest even if not marked Latest.
- Custom pre-built archives must be fully self-contained; `gemini-extension.json` must be at the archive root; the rest of the layout should match a standard extension structure. If platform-independent, provide a single generic asset.
- Gemini CLI extensions are a Gemini CLI mechanism, a different product from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), and OpenCode plugins (opencode-usage).
- Source: https://geminicli.com/docs/extensions/releasing (v0.72.1, retrieved 2026-12-07)

## Related

- [extension-migrate-and-updates.md](./extension-migrate-and-updates.md)
- [extension-best-practices.md](./extension-best-practices.md)
