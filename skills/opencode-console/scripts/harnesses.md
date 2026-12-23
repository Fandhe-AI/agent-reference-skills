---
source: https://opencode.ai/docs/console/harnesses/
---

# Harness Setup Commands

Commands for pointing external harnesses (Claude Code, Codex, Hermes, OpenClaw, Pi) at Console and adding the Console MCP server.

## Signature / Usage

### Console CLI

Source: https://opencode.ai/docs/console/harnesses/#console-cli (needs Node.js 22 or later; opens the browser to approve the sign-in and pick the workspace)

```bash
npx @opencode/console setup claude-code
npx @opencode/console setup codex
npx @opencode/console setup hermes
npx @opencode/console setup openclaw
npx @opencode/console setup pi
npx @opencode/console setup deepseek-harness
```

Set up Claude Code on a Go workspace, so every alias stays in Go (source: https://opencode.ai/docs/console/harnesses/claude-code/#go):

```bash
npx @opencode/console setup claude-code --go
```

Keep the harness's own sign-in and models (Claude Code, Codex, Hermes, OpenClaw):

```bash
npx @opencode/console setup codex --keep-provider
```

### OpenClaw

Source: https://opencode.ai/docs/console/harnesses/openclaw/

```bash
openclaw models auth login --provider opencode-go --method oauth
```

```bash
openclaw onboard --opencode-go-api-key "$OPENCODE_API_KEY"
```

```bash
openclaw models list --provider opencode-go
```

```bash
openclaw mcp set opencode-console '{"url":"https://opencode.ai/console/mcp","transport":"streamable-http","auth":"oauth"}'
openclaw mcp login opencode-console
```

### Claude Code

Source: https://opencode.ai/docs/console/harnesses/claude-code/

```bash
export ANTHROPIC_BASE_URL="https://opencode.ai/inference/anthropic"
export ANTHROPIC_AUTH_TOKEN="oc_sk_..."
claude --model claude-sonnet-5-5
```

Pick a model for a single run:

```bash
claude --model kimi-k3
```

Add the Console MCP server:

```bash
claude mcp add --transport http --scope user opencode-console https://opencode.ai/console/mcp
```

### Codex

Source: https://opencode.ai/docs/console/harnesses/codex/

```bash
export OPENCODE_API_KEY="oc_sk_..."
codex
```

```bash
codex --model claude-sonnet-5-5
```

```bash
codex --profile go
```

```bash
codex mcp add opencode-console --url https://opencode.ai/console/mcp
```

If the sign-in does not start automatically:

```bash
codex mcp login opencode-console
```

### Hermes

Source: https://opencode.ai/docs/console/harnesses/hermes/

```bash
hermes model
```

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

### Pi

Source: https://opencode.ai/docs/console/harnesses/pi/

```bash
export OPENCODE_API_KEY="oc_sk_..."
pi --model opencode/claude-sonnet-5-5
```

```bash
pi --model opencode-go/kimi-k3
```

```bash
pi --list-models opencode-go
```

```bash
pi mcp add opencode-console --url https://opencode.ai/console/mcp
pi mcp login opencode-console
```

Run `pi update --models` when a new Console model does not appear yet:

```bash
pi update --models
```

## Notes

- `oc_sk_...` is a placeholder for your personal API key; keep real keys out of shell history and version control.
- Free-tier chat models require OpenCode and return HTTP `403` from external harnesses.
- Claude Code: use `ANTHROPIC_AUTH_TOKEN`, not `ANTHROPIC_API_KEY`; run `/logout` first if signed in to a Claude account. The harness itself is covered by anthropic-claude-code.
- Codex: model providers are read only from `~/.codex/config.toml`. The harness itself is covered by openai-codex.
- Hermes: the harness itself is covered by hermes-agent.
- OpenClaw: no dedicated skill; the pay-as-you-go provider is a plugin (`openclaw plugins install @openclaw/opencode-provider`) and browser sign-in needs OpenClaw 2026.11.7 or later.
- The Console CLI is a Node.js 22+ command (`npx @opencode/console`); run it only if you accept it editing the harness's configuration.
- Console MCP endpoint is `https://opencode.ai/console/mcp`; the protocol spec is mcp-spec, and Claude Code / Codex MCP settings are covered by their own skills.
- Config-file snippets (`settings.json`, `config.toml`, `config.yaml`) are in the harness pages and are not repeated here.

## Related

- [Console API requests](./console-api.md)
