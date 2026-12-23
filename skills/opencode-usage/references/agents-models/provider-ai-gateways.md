---
source: https://opencode.ai/docs/providers/#kong-ai-gateway
---

# Provider: Kong, Bifrost, Portkey, Gateway Model Discovery

AI gateways with built-in support, and `discovery` for custom providers that read their models from a gateway. For OpenRouter, LiteLLM and other custom gateways see [Copilot, Ollama, runtimes, gateways](./provider-copilot-local-gateways.md).

## Signature / Usage

### Kong AI Gateway

Point OpenCode at a Kong route that runs the [AI Proxy](https://developer.konghq.com/plugins/ai-proxy/) or AI Proxy
Advanced plugin in its default OpenAI format. Use the route's URL as Kong serves it, without `/chat/completions`. Run
`/connect`, select Kong AI Gateway, and enter the route URL and your key; the URL is skipped when config or
`KONG_BASE_URL` sets it. You can also provide `KONG_API_KEY` to the OpenCode server. The key goes in the `apikey` header
that Kong's [key-auth](https://developer.konghq.com/plugins/key-auth/) plugin reads by default; for a route whose
`key_names` name another header, set that header in `headers` instead of saving a key. A `kong` provider that sets its
own `package`, as one written before Kong support had to, keeps sending its key as `Authorization: Bearer`.

Kong has no endpoint that lists models. When a route answers `GET <route>/models` with an OpenAI model list, as Kong's
guides set up for clients that need one, OpenCode adds those models and refreshes them every 10 minutes. Otherwise list
the model IDs under `models`. A route that pins one model in AI Proxy takes only that ID. Models that
models.dev knows, such as `gpt-5.2` or `openai/gpt-5.2`, get its limits, tool and image support and reasoning efforts;
configured values win.

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "kong": {
      "settings": { "baseURL": "https://kong.example.com/openai" },
      "models": {
        "gpt-5.2": {},
        "coder": { "modelID": "house-coder", "limit": { "context": 128000, "output": 16000 } },
      },
    },
  },
}
```

Coding agents send large requests. Raise the AI Proxy plugin's `max_request_body_size` on the route, which defaults to
8 KB in Kong 3.9; a request over it fails with "request body doesn't contain valid prompts".

Discovery authenticates like chat requests. For a route behind Kong's OpenID Connect plugin, set the provider's
`identity` to one of your [identities](https://opencode.ai/docs/enterprise/#company-sign-in): `/connect` then offers only its sign-in, and discovery and chat
send its token. A token in `headers` works too, for example `"Authorization": "Bearer {env:KONG_TOKEN}"`. For Kong
Konnect's AI Gateway with company sign-in, see [AI gateways](https://opencode.ai/docs/enterprise/#kong-ai-gateway).

### Gateway model discovery

Instead of listing each model, a custom provider can read them from its gateway with `discovery`. `format` says what
the gateway answers. Without `path`, the list is read next to the base URL, here
`https://gateway.example.com/v1/models`:

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "company": {
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": { "baseURL": "https://gateway.example.com/v1" },
      "identity": "acme",
      "discovery": { "format": "openai" },
    },
  },
}
```

| `format` | Reads | Default `path` |
| --- | --- | --- |
| `openai` | Model IDs from an OpenAI-style list, following `has_more` and `last_id`. | The base URL's path and `/models` |
| `openrouter` | Also context and output limits, input modalities, tool and reasoning support, and prices, as OpenRouter and Bifrost list them. | The base URL's path and `/models` |
| `litellm` | LiteLLM's model info, or its plain list when the key can't read model info. | The base URL's path without `/v1`, and `/v1/model/info` |

`path` is the URL path on the base URL's host, not appended to the base URL. It can't point at another host. With
`"baseURL": "https://gw.example.com/openai/v1"`:

| `discovery` | Model list |
| --- | --- |
| `{ "format": "openai" }` | `https://gw.example.com/openai/v1/models` |
| `{ "format": "litellm" }` | `https://gw.example.com/openai/v1/model/info` |
| `{ "format": "openai", "path": "/models" }` | `https://gw.example.com/models` |
| `{ "format": "openai", "path": "/openai/v1/models" }` | `https://gw.example.com/openai/v1/models`, the same as the default |

Discovery authenticates as chat does: the [identity](https://opencode.ai/docs/enterprise/#company-sign-in)'s token, else the key saved in
`/connect`, the provider's `env` variables or `settings.apiKey`, with the provider's `headers`. What the gateway
doesn't report comes from the same model on models.dev, looked up by its ID with or without a `provider/` prefix.
models.dev's embedding and other non-chat models are left out, and so are its prices, since the gateway may charge
differently. A model nobody describes keeps tool calling on and takes text only. Your `models` entries win over
discovered values.

The list refreshes every 10 minutes and when the config, key or sign-in changes, and stays as it was while the gateway is
down. A key the gateway refuses shows as needing a new one in `/connect`, and its discovered models are hidden until a
new key works. While the identity is signed out, the discovered models are hidden and configured ones stay. The
`litellm`, `kong`, `portkey` and `bifrost` providers discover their models themselves and ignore `discovery`.

### Bifrost

Bifrost support is experimental and may change in any release. It's on in development builds; in releases, turn it on
with `"experimental": { "bifrost": true }` or `OPENCODE_FLAGS=bifrost`.

Run `/connect`, select Bifrost, and enter your [Bifrost](https://docs.getbifrost.ai) gateway's URL, such as
`http://localhost:8080`, with or without `/v1`, and a [virtual key](https://docs.getbifrost.ai/features/governance/virtual-keys).
The URL is skipped when config or `BIFROST_BASE_URL` sets it. You can also provide `BIFROST_API_KEY` to the OpenCode
server, or set them in config, where the URL includes `/v1`. A gateway that doesn't enforce virtual keys works with the
URL alone.

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "experimental": { "bifrost": true },
  "providers": {
    "bifrost": {
      "settings": {
        "baseURL": "https://bifrost.example.com/v1",
        "apiKey": "{env:BIFROST_API_KEY}",
      },
      "headers": { "x-bf-dim-team": "platform" },
    },
  },
}
```

OpenCode lists the models the virtual key may use from `/v1/models` by Bifrost's ID, such as `bifrost/openai/gpt-5.2`,
with the context and output limits and prices Bifrost reports, which its budgets use. Tool, image and reasoning support
come from the same model on models.dev; a model models.dev doesn't know keeps tool calling on, and embedding, image and
audio models are left out. The list refreshes every 10 minutes and when the key or config changes, and the last list
stays during an outage. Override a model under `models`; your values win.

The key goes in Bifrost's `x-bf-vk` header, which also takes keys without the `sk-bf-` prefix. Discovery sends the same
headers as chat requests. A rejected key shows as needing a new key in `/connect`, and Bifrost's refusals, such as a
model outside the key's allow-list, say what to change. Budget and rate limits come back as Bifrost words them.

Bifrost Enterprise also accepts a token from your identity provider in place of a virtual key. Define the identity under
`identities` (see [company sign-in](https://opencode.ai/docs/enterprise/#company-sign-in)) and name it as the provider's `identity`: `/connect` then
offers only its sign-in, discovery and chat send its token as the bearer token, and while it is signed out the discovered
models are hidden. Open-source Bifrost doesn't validate these tokens.

### Portkey

Portkey support is experimental and may change in any release. It's on in development builds; in releases, turn it on
with `"experimental": { "portkey": true }` or `OPENCODE_FLAGS=portkey`.

Run `/connect`, select Portkey, and enter a Portkey API key. OpenCode lists the models in that workspace's
[Model Catalog](https://portkey.ai/docs/product/model-catalog) by their full ID, such as `portkey/@openai-prod/gpt-4o`.
Leave the gateway URL empty for Portkey Cloud, or enter your self-hosted or hybrid gateway's URL, with or without `/v1`.
You can also provide `PORTKEY_API_KEY` and `PORTKEY_BASE_URL` to the OpenCode server, or set them in config:

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "experimental": { "portkey": true },
  "providers": {
    "portkey": {
      "settings": {
        "baseURL": "https://portkey-gateway.example.com/v1",
        "apiKey": "{env:PORTKEY_API_KEY}",
      },
      "headers": { "x-portkey-config": "pc-team-defaults" },
    },
  },
}
```

OpenCode sends the key in `x-portkey-api-key` and as a bearer token. Discovery reads `/v1/models` with the same headers as
chat requests, so a key or JWT set in `headers` works without `/connect`. With a config or `x-portkey-provider` header,
Portkey [lists](https://portkey.ai/docs/api-reference/inference-api/models/models) that provider's own models instead;
add `"x-portkey-fetch-integrated-models": "true"` to keep the catalog's. The key needs the `models.list` or
`completions.write` scope. A rejected key shows as needing a new key in `/connect`.

Portkey Enterprise also accepts a JWT from your identity provider as the key. Define the identity under `identities`
(see [company sign-in](https://opencode.ai/docs/enterprise/#company-sign-in)), name it as the provider's `identity`, and put its token in Portkey's header, as below.
Without the header, the token goes as the bearer token, which Portkey reads too. Discovery and chat send the same token,
`/connect` offers only **Sign in with** that identity, and while it is signed out the discovered models are hidden.

```jsonc title="opencode.jsonc"
{
  "providers": {
    "portkey": { "identity": "acme", "headers": { "x-portkey-api-key": "{identity:acme}" } },
  },
}
```

Portkey's list has no limits, capabilities or prices, so OpenCode takes them from the same model on models.dev, and leaves
out the embedding, image and audio models it knows of. A model models.dev doesn't know keeps tool calling on, takes text
only, and uses the default limits. Claude models get Anthropic prompt-cache breakpoints. The list refreshes every 10
minutes and when the key or config changes, and the last list stays during an outage. Override a model under `models`;
your values win and the rest comes from discovery.

## Notes

- Source: https://opencode.ai/docs/providers/ sections `#kong-ai-gateway`, `#gateway-model-discovery`, `#bifrost` and `#portkey` (tag v2.6.7, commit e78283a, retrieved 2026-12-23). These sections were added after v2.5.1; the [Enterprise](https://opencode.ai/docs/enterprise/#versions) page lists 2.6.0 as the required version.
- Bifrost and Portkey support is experimental and off by default in releases.
- Do not commit gateway keys; use `/connect`, environment variables or `{env:NAME}` substitutions.

## Related

- [Providers](./providers.md)
- [Copilot, Ollama, runtimes, gateways](./provider-copilot-local-gateways.md)
- [Company sign-in and AI gateways](../permissions-policies/company-sign-in.md)
- [Provider errors](./provider-errors.md)
