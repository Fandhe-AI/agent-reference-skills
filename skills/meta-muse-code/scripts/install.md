---
source: https://dev.meta.ai/docs/muse-code
---

# Install

Install the native `muse` binary, confirm it is on the path, and start the first session.

## Signature / Usage

### Install on macOS and Linux

Adapted (not in the official docs): the official one-liner pipes the installer into `bash`; this splits it into download, inspect, run.

```bash
curl -fsSL https://dev.meta.ai/install.sh -o install.sh
less install.sh
bash install.sh
```

### Install on Windows

Adapted (not in the official docs): the official one-liner pipes the installer into `iex`; this splits it into download, inspect, run.

```powershell
irm https://dev.meta.ai/install.ps1 -OutFile install.ps1
Get-Content install.ps1
.\install.ps1
```

### Confirm the install

```bash
muse --version
```

### Start the first session

```bash
cd /path/to/your/project
muse
```

On first entry Muse Code asks whether to trust the workspace and prompts you to authenticate with a browser sign-in or an API key. The default model is `muse-spark-1.2`.

### Install the TypeScript SDK

```bash
npm install @muse-code/sdk
```

## Notes

- The official one-liners are `curl -fsSL https://dev.meta.ai/install.sh | bash` (macOS and Linux) and `irm https://dev.meta.ai/install.ps1 | iex` (Windows). They are replaced above by download, inspect, run.
- On Windows the sandbox may show a UAC prompt the first time it initializes. Normal use does not require administrator.
- Muse Code is Meta's coding agent; it is a different product from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code (retrieved 2026-12-07)

## Related

- [auth.md](./auth.md)
- [sdk-and-protocol.md](./sdk-and-protocol.md)
- [../references/getting-started/install.md](../references/getting-started/install.md)
