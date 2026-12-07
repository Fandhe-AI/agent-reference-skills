---
source: https://docs.grok.com/build/agents-window/get-started/quickstart
---

# Quickstart

Install the Grok Build desktop app (Agents Window), sign in, ask it to explain a codebase, make a small edit, and review the diff.

## Signature / Usage

Debian/Ubuntu (recommended):

```bash
# Add the Grok Build GPG key
curl -fsSL https://downloads.cursor.com/keys/anysphere.asc | gpg --dearmor | sudo tee /etc/apt/keyrings/cursor.gpg > /dev/null

# Add the Grok Build repository
echo "deb [arch=amd64,arm64 signed-by=/etc/apt/keyrings/cursor.gpg] https://downloads.cursor.com/aptrepo stable main" | sudo tee /etc/apt/sources.list.d/cursor.list > /dev/null

# Update and install
sudo apt update
sudo apt install cursor
```

RHEL/Fedora:

```bash
# Add the Grok Build repository
sudo tee /etc/yum.repos.d/cursor.repo << 'EOF'
[cursor]
name=Cursor
baseurl=https://downloads.cursor.com/yumrepo
enabled=1
gpgcheck=1
gpgkey=https://downloads.cursor.com/keys/anysphere.asc
EOF

# Install Grok Build
sudo dnf install cursor
```

AppImage (portable), after downloading the `.AppImage` file from [cursor.com/downloads](https://cursor.com/downloads):

```bash
chmod +x Cursor-*.AppImage
./Cursor-*.AppImage
```

First prompts:

```text
Explain this codebase. Point me to the main entry points, key modules, and anything I should read before making changes.
```

```text
Suggest three small, safe improvements in this codebase. Explain the tradeoffs and wait for me to choose one.
```

## Notes

- Platforms: macOS 12 (Monterey) and later (native .dmg installer, Apple Silicon and Intel); Windows 10 and later (native .exe installer); Linux (apt, yum, AppImage).
- The apt and yum packages are preferred over AppImage. They provide desktop icons, automatic updates, and CLI tools.
- Steps: install and sign in, pick a folder, open Agent with `Cmd I` / `Ctrl I`, ask for an explanation, make one small change, review the diff and run the project's own checks (tests, type checker, linting, local build).
- Press `Shift+Tab` in the agent input to toggle Plan Mode for bigger changes: it researches the codebase, asks clarifying questions, creates a detailed plan, and waits for approval before building.
- The source text still contains Cursor names, URLs and paths (`cursor.com/downloads`, `downloads.cursor.com`, package `cursor`).
- Distinct from Claude Code, OpenAI Codex, and OpenCode; this page describes the Grok Build Agents Window only.
- Source: https://docs.grok.com/build/agents-window/get-started/quickstart (retrieved 2026-12-07)

## Related

- [Agent overview](./agent-overview.md)
- [Plan Mode](./plan-mode.md)
- [Rules](./rules.md)
