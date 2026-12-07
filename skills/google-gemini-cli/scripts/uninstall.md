---
source: https://geminicli.com/docs/resources/uninstall/
---

# Uninstall

Commands for removing Gemini CLI according to how it was installed.

## Signature / Usage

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
- Omitted: the source's npx "uninstall" deletes the whole npx cache (`rm -rf "$(npm config get cache)/_npx"`, or `Remove-Item ... "npm-cache\_npx" -Recurse -Force` on Windows), which removes every package ever run with npx, not only Gemini CLI, so the commands are not shown. A CLI run with npx has no permanent install; nothing needs to be removed to stop using it.
- Source: https://geminicli.com/docs/resources/uninstall/ (v0.72.1)

## Related

- [install.md](./install.md)
