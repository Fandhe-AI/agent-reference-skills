---
source: https://geminicli.com/docs/resources/uninstall/
---

# Uninstall

Commands for removing Gemini CLI according to how it was installed.

## Signature / Usage

### Clear the npx cache

> **Warning**: This removes every package previously run with npx, not only Gemini CLI.

```bash
# The path is typically ~/.npm/_npx
rm -rf "$(npm config get cache)/_npx"
```

```powershell
# The path is typically $env:LocalAppData\npm-cache\_npx
Remove-Item -Path (Join-Path $env:LocalAppData "npm-cache\_npx") -Recurse -Force
```

### Remove a global npm install

```bash
npm uninstall -g @google/gemini-cli
```

### Remove a Homebrew install

```bash
brew uninstall gemini-cli
```

### Remove a MacPorts install

```bash
sudo port uninstall gemini-cli
```

## Notes

- Pick the method matching how you installed the CLI. The npx method has no permanent install to remove.
- Source: https://geminicli.com/docs/resources/uninstall/ (v0.72.1)

## Related

- [install.md](./install.md)
