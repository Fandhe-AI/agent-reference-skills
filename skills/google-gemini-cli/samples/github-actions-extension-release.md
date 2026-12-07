---
source: https://geminicli.com/docs/extensions/releasing
---

# GitHub Actions: Release an Extension

Build per-platform archives for a Gemini CLI extension and attach them to a GitHub Release on a version tag.

## Signature / Usage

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

## Notes

- Adapted from the official docs: the official example references the actions by mutable tags (`@v3`, `@v1`), has no `permissions` for creating the release, and packages `linux --arch=x64` / `win32 --arch=x64` while listing `linux.arm64` / `win32.arm64` files; the example above pins the SHAs, adds `contents: write`, and lists the `x64` archives.
- Asset naming: `{platform}.{arch}.{name}.{extension}`, then `{platform}.{name}.{extension}`, then a single generic asset. `gemini-extension.json` must be at the archive root.
- This releases an extension for Gemini CLI, not a Claude Code plugin or Codex plugin.
- Source: https://geminicli.com/docs/extensions/releasing (v0.72.1)

## Related

- [Extension releasing](../references/extensions-skills-hooks/extension-releasing.md)
- [Writing extensions](../references/extensions-skills-hooks/writing-extensions.md)
