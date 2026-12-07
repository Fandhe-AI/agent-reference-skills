---
source: https://geminicli.com/docs/resources/uninstall
---

# Uninstalling the CLI

Uninstall methods depending on how the CLI was run or installed: npx, global npm, Homebrew, MacPorts.

## Signature / Usage

npx cache (macOS / Linux):

```bash
# The path is typically ~/.npm/_npx
rm -rf "$(npm config get cache)/_npx"
```

npx cache (Windows PowerShell):

```powershell
# The path is typically $env:LocalAppData\npm-cache\_npx
Remove-Item -Path (Join-Path $env:LocalAppData "npm-cache\_npx") -Recurse -Force
```

Global npm install:

```bash
npm uninstall -g @google/gemini-cli
```

Homebrew:

```bash
brew uninstall gemini-cli
```

MacPorts:

```bash
sudo port uninstall gemini-cli
```

## Notes

- npx runs packages from a temporary cache without a permanent installation. To "uninstall", clear the `_npx` directory inside your npm cache folder (find it with `npm config get cache`); this removes gemini-cli and any other packages previously executed with npx.
- `npm uninstall -g` completely removes the package from your system.
- Gemini CLI (`gemini`) is separate from Claude Code, OpenAI Codex, and OpenCode installs (anthropic-claude-code-* / openai-codex / opencode-usage skills).
- Source: https://geminicli.com/docs/resources/uninstall (v0.72.1, retrieved 2026-12-07)

## Related

- [FAQ](./faq.md)
- [Troubleshooting guide](./troubleshooting.md)
