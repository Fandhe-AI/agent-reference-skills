---
source: https://opencode.ai/docs/console/harnesses/openclaw/
---

# OpenClaw via Console

Use the `opencode` (pay-as-you-go plugin) and `opencode-go` providers of OpenClaw, sign in from the browser or with an API key, set a default model, and add the Console MCP server.

```bash
openclaw plugins install @openclaw/opencode-provider
openclaw models auth login --provider opencode-go --method oauth
openclaw models list --provider opencode-go
openclaw config set agents.defaults.model.primary "opencode-go/kimi-k3"
```

```json5 title="~/.openclaw/openclaw.json"
{
  env: { vars: { OPENCODE_API_KEY: "oc_sk_..." } },
  agents: { defaults: { model: { primary: "opencode-go/kimi-k3" } } },
}
```

Console MCP:

```bash
openclaw mcp set opencode-console '{"url":"https://opencode.ai/console/mcp","transport":"streamable-http","auth":"oauth"}'
openclaw mcp login opencode-console
```

## Notes

- Browser sign-in needs OpenClaw 2026.11.7 or later; each provider (`opencode`, `opencode-go`) signs in separately. Alternatively pass a key with `openclaw onboard --opencode-go-api-key "$OPENCODE_API_KEY"`.
- The Go provider ships with OpenClaw; the pay-as-you-go provider is a plugin. Free-tier chat models return HTTP `403` from OpenClaw.
- `openclaw plugins install` runs third-party plugin code; install it only if `openclaw models list` does not already show the `opencode` provider.
- Distinct from the OpenCode server HTTP API covered by opencode-build.
