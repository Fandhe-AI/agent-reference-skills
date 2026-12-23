---
source: https://opencode.ai/docs/providers/#copilot
---

# Provider: Copilot, Ollama, Runtimes, Gateways

GitHub Copilot device OAuth, Ollama discovery, LM Studio and vLLM runtimes, and OpenRouter or custom gateways.

## Signature / Usage

### Copilot

GitHub Copilot supports device OAuth rather than manual API-key entry. Connect **GitHub Copilot**, choose GitHub.com or GitHub Enterprise, finish the device flow, then open `/models`.

```text
/connect
# Select GitHub Copilot, then Login with GitHub Copilot.
/models
```

For GitHub Enterprise, enter the deployment URL or domain when prompted. OpenCode uses a Copilot API endpoint returned by GitHub when available; otherwise it derives the endpoint from the enterprise domain.

```text
company.ghe.com
```

The connected account needs Copilot Chat access. If GitHub reports no entitlement, sign up for Copilot Free or ask the organization to assign a Copilot seat, then connect again. OpenCode fetches the account's current model list after login and whenever the active Copilot account changes.

### Ollama

Start Ollama and pull a model. OpenCode probes `http://127.0.0.1:11434`, discovers completion models, and adds them to `/models` without an account connection.

```bash
ollama serve
ollama pull qwen3:8b
```

Point OpenCode at a remote or proxied Ollama server with `settings.baseURL`. Include `/v1`; OpenCode derives the native `/api/tags` and `/api/show` discovery paths from it. `apiKey` is optional and is sent as a bearer token to discovery and model requests.

```jsonc
// opencode.jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "ollama": {
      "settings": {
        "baseURL": "https://ollama.example.com/v1",
        "apiKey": "{env:OLLAMA_API_KEY}",
      },
    },
  },
}
```

Discovery refreshes periodically and keeps the last successful inventory during a temporary outage. Embedding-only models do not appear because OpenCode only adds models whose Ollama metadata includes the `completion` capability.

### Runtimes

LM Studio and vLLM also have built-in local discovery. Their default endpoints are `http://127.0.0.1:1234/v1` and `http://127.0.0.1:8000/v1`.

```jsonc
// opencode.jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "lmstudio": {
      "settings": { "baseURL": "http://gpu-host:1234/v1" },
    },
    "vllm": {
      "settings": { "baseURL": "http://gpu-host:8000/v1" },
    },
  },
}
```

LM Studio discovers language models from `/api/v1/models`. vLLM checks `/health` before reading `/v1/models`; its discovery cannot infer tool support, so discovered vLLM models start with tools disabled. For another OpenAI-compatible runtime, use the [custom provider](./providers.md) recipe and list its models explicitly.

### Gateways

OpenRouter uses its native runtime and catalog. Provide `OPENROUTER_API_KEY` to the OpenCode server or connect an OpenRouter account, then refer to models with the full OpenRouter model ID after the provider prefix.

```jsonc
// opencode.jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "model": "openrouter/anthropic/claude-sonnet-5.5",
}
```

Keep the native OpenRouter package when overriding its endpoint or routing through an OpenRouter-compatible gateway. This preserves OpenRouter request and reasoning behavior.

```jsonc
// opencode.jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "openrouter": {
      "settings": {
        "baseURL": "https://openrouter-gateway.example.com/api/v1",
      },
      "headers": {
        "X-Gateway-Tenant": "engineering",
      },
    },
  },
}
```

For a gateway that exposes an OpenAI-compatible API but has its own model inventory, define a custom provider instead. The configuration key becomes the provider prefix and each `models` key becomes a selectable model ID.

```jsonc
// opencode.jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "model": "company/coder",
  "providers": {
    "company": {
      "env": ["COMPANY_GATEWAY_KEY"],
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "https://gateway.example.com/v1",
      },
      "models": {
        "coder": { "modelID": "upstream/coder-v2" },
      },
    },
  },
}
```

### LiteLLM

For a team, put the proxy's URL in the [system config](https://opencode.ai/docs/config/#locations) on every machine. Add
[policies](https://opencode.ai/docs/policies/#providers) if LiteLLM should be the only provider:

```jsonc title="/Library/Application Support/opencode/opencode.json"
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "litellm": { "settings": { "baseURL": "https://ai.company.example" } },
  },
  "policies": [
    { "action": "provider.use", "resource": "*", "effect": "deny" },
    { "action": "provider.use", "resource": "litellm", "effect": "allow" },
  ],
}
```

Each developer then runs `/connect`, selects LiteLLM, and picks **Sign in with LiteLLM**. The browser opens the proxy's
sign-in page: your identity provider when LiteLLM has SSO set up, otherwise LiteLLM's username and password. After
signing in, they pick a team and approve. OpenCode lists the models that user and team can use, and renews the
sign-in by itself, so nobody pastes a key or signs in daily. Removing the connection signs it out on the proxy too.

To use several proxies in the same session, enable `experimental.litellm_gateways`, give each proxy a provider ID, and set its `canonical` to `litellm`.

```jsonc title="opencode.jsonc"
{
  "experimental": { "litellm_gateways": true },
  "providers": {
    "staging": { "canonical": "litellm", "settings": { "baseURL": "https://staging.example.com" } },
    "production": { "canonical": "litellm", "settings": { "baseURL": "https://production.example.com" } },
  },
}
```

Connect to each provider separately in `/connect`. A model named `coder` on both proxies appears as `staging/coder` and `production/coder`. Signing out of either provider leaves the other connected.

To have people sign in with your company's identity provider instead, through LiteLLM's JWT auth, see
[AI gateways](https://opencode.ai/docs/enterprise/#litellm).

Browser sign-in needs LiteLLM v1.99.0 or later. See LiteLLM's
[CLI sign-in](https://docs.litellm.ai/docs/proxy/cli_sso#browser-sign-in-with-pkce) docs for the proxy side, including
how long a sign-in's key lasts. LiteLLM's [SSO](https://docs.litellm.ai/docs/proxy/admin_ui_sso) is free for up to
5 users and needs a LiteLLM Enterprise license beyond that.

Without the system config, `/connect` asks for the proxy URL first. For a single machine, CI or an older proxy, pick
**LiteLLM API key** instead and enter a LiteLLM key; a virtual key lists only the models it can call. You can also
provide `LITELLM_API_KEY` (or `LITELLM_PROXY_API_KEY`) and `LITELLM_BASE_URL` (or `LITELLM_PROXY_URL`) to the
OpenCode server, or set them in config. The URL works with or without `/v1`. Discovery authenticates like chat
requests do: with the sign-in or a saved key, the provider's `env` variables or `settings.apiKey`, plus any `headers`
set on the provider.

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "litellm": {
      "settings": {
        "baseURL": "https://litellm.example.com",
        "apiKey": "{env:LITELLM_API_KEY}",
      },
    },
  },
}
```

OpenCode reads the proxy's `/v1/model/info` and adds its chat models with their context and output limits, tool calling,
image and PDF input, reasoning efforts, and prices. Embedding, image, audio and other non-chat models are left out. What
LiteLLM doesn't report comes from the same model on models.dev, looked up by the model's exposed or upstream ID, without
copying models.dev's prices. Tools and images stay off only when neither describes the model. Claude models get Anthropic
prompt-cache breakpoints. When a model name has several deployments, OpenCode uses the smallest limits among them. A key
that may not read model info falls back to `/v1/models`, which gives limits but no capabilities, so models you list under
`models` keep their own. Without a cache price, cached tokens are priced as input. The list refreshes every 10 minutes and
when the key or config changes, and the last list stays during an outage.

Reasoning efforts come from the model's metadata. When the model's deployments declare `reasoning_effort_levels`,
OpenCode offers exactly those, in order, and they win over models.dev, so a proxy advertising `off`, `low`, `high`,
`xhigh` gets those four rather than a generic `low`, `medium` and `high`.

- When the deployments of one model name disagree, only the levels all of them declare are offered. If only some
  deployments declare levels, the model offers no effort variants at all, neither models.dev's nor the generic low,
  medium and high.
- An empty list offers no effort variants either. Without declared levels, models.dev's efforts apply when it knows
  the model, and otherwise the generic low, medium and high remain.
- The model takes `default_reasoning_effort` as its default effort only when every deployment names the same effort
  among the offered variants, models.dev's and the generic ladder included. The per-deployment `reasoning_effort` in
  `litellm_params` is not part of this endpoint's answer.
- A selected variant, or `settings.reasoningEffort` under the model in config, overrides that default.
- The separate `reasoning_modes` metadata is a different dimension and never becomes an effort choice.

Override a discovered model under `models`; your values win and the rest comes from LiteLLM and models.dev. LiteLLM reports no type
for some image models, so disable one that shows up as a chat model:

```jsonc title="opencode.jsonc"
{
  "providers": {
    "litellm": {
      "models": {
        "qwen-coder": { "capabilities": { "tools": true }, "limit": { "context": 32768 } },
        "dall-e": { "disabled": true },
      },
    },
  },
}
```

## Notes

- LiteLLM support no longer needs `experimental.litellm`; the v2.5.1 docs described it as experimental.
- Source: https://opencode.ai/docs/providers/#copilot (tag v2.6.7, commit e78283a, retrieved 2026-12-23)

## Related

- [Local models](./local-models.md)
- [AI gateways and model discovery](./provider-ai-gateways.md)
- [Providers](./providers.md)
- [Provider errors](./provider-errors.md)
