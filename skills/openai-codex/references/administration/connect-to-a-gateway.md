# Use API/provider credentials through a gateway

Configure Codex on a developer machine to reach an LLM gateway using the gateway URL, model alias, and credential or token resolver your organization provides.

## Signature / Usage

Edit `~/.codex/config.toml` (macOS/Linux) or `%USERPROFILE%\.codex\config.toml` (Windows). Keep `model`, `model_provider`, `model_catalog_json`, and `web_search` before the first TOML table.

```toml
model = "gpt-6-sol"
model_provider = "enterprise-gateway"
web_search = "disabled"

[model_providers.enterprise-gateway]
name = "Organization Gateway"
base_url = "https://gateway.example.com/v1"
wire_api = "responses"
env_key = "CODEX_GATEWAY_API_KEY"
```

Remote model catalog (add to the provider table):

```toml
model_catalog_url = "https://gateway.example.com/codex/models.json"
```

Local catalog (top level, absolute path):

```toml
model_catalog_json = "/etc/codex/gateway-models.json"
```

Custom auth header instead of `env_key`:

```toml
env_http_headers = { "X-API-Key" = "CODEX_GATEWAY_API_KEY" }
```

Command-backed credential helper (do not combine with `env_key`):

```toml
[model_providers.enterprise-gateway.auth]
command = "/usr/local/bin/fetch-codex-gateway-token"
args = ["print-token"]
timeout_ms = 30000
refresh_interval_ms = 300000
```

Windows helper (single-quoted literal string preserves backslashes):

```toml
[model_providers.enterprise-gateway.auth]
command = 'C:\Program Files\OpenAI\Codex\fetch-codex-gateway-token.exe'
args = ["print-token"]
timeout_ms = 30000
refresh_interval_ms = 300000
```

Native gateway OAuth (browser sign-in with PKCE, for gateways that accept tokens from your identity provider; works independently of ChatGPT sign-in):

```toml
[model_providers.enterprise-gateway.gateway_oauth]
authorization_url = "https://login.example.com/oauth/authorize"
token_url = "https://login.example.com/oauth/token"
client_id = "YOUR_PUBLIC_CLIENT_ID"
# redirect_port = 43127
# device_authorization_url = "https://login.example.com/oauth/device"
```

When OAuth is your only credential, keep `requires_openai_auth = false` and remove the previous `env_key`, `experimental_bearer_token`, or `auth` settings used for the gateway credential. Codex sends `Authorization: Bearer <gateway access token>` by default (CLI 0.166.0 and later), so remove any `Authorization` entry from `http_headers` / `env_http_headers`. For SSH or a terminal without a browser, set `device_authorization_url`.

Credential export command (a helper that supplies a gateway token alongside ChatGPT sign-in; omit the provider's `auth` table, remove any `env_key` or `experimental_bearer_token`, set `requires_openai_auth = true`, and omit the OAuth client ID and endpoint settings):

```toml
[model_providers.enterprise-gateway.gateway_oauth]
delivery = { kind = "cookie", name = "gateway_session" }

[model_providers.enterprise-gateway.gateway_oauth.credential_export]
command = "/usr/local/bin/fetch-codex-gateway-token"
args = ["print-token"]
```

With ChatGPT sign-in, Codex sends both the gateway token and your ChatGPT token to the gateway with each model request. This is supported only for first-party OpenAI inference: the gateway must send model requests to `https://chatgpt.com/backend-api/codex`, so use it only with a gateway your organization trusts and that redacts credentials from logs. To keep the gateway token in `Authorization` (CLI 0.178.0 or later), first set `requires_openai_auth = true` and remove any `env_key`, `experimental_bearer_token`, and provider `auth` settings. Then put this line inside the `[model_providers.enterprise-gateway.gateway_oauth]` table itself, before any `credential_export` subtable header, replacing an existing `delivery` line:

```toml
# Authorization: Bearer <gateway token>
# X-Inference-Authorization: Bearer <ChatGPT token>
openai_delivery = { kind = "header", name = "X-Inference-Authorization" }
```

Verify with a new task:

```text
Reply with exactly: gateway-ok
```

## Troubleshooting

| Symptom | What to check |
|---------|---------------|
| The expected provider isn't active. | Check the selected profile and configuration precedence; confirm top-level keys aren't inside a provider table. |
| Authentication fails. | Check that the credential variable reaches the client process, or that the helper can retrieve a current token; distinguish gateway from upstream authentication. |
| The model isn't found. | Confirm the supplied model name; ask the administrator to check its route. |
| The model uses unexpected capabilities. | Check that catalog metadata matches the model behind the alias. |
| Streaming stalls or follow-ups fail. | Check proxy buffering, the terminal `response.completed` event, and gateway compatibility. |
| A catalog or helper path fails. | Confirm the file exists at the configured absolute path in the environment running Codex. |

## Notes

- Values to obtain from the gateway team: HTTPS base URL including its API path (for example `https://gateway.example.com/v1`), model name and provider ID, scoped credential and its environment variable (or token resolver), and any catalog URL or file.
- Check for an existing configuration first: in the CLI inspect the selected profile, run `codex doctor`, and use `/status` after startup.
- `enterprise-gateway` is an illustrative provider ID; use the same ID in `model_provider`, `[model_providers.<id>]`, and `[model_providers.<id>.auth]`. The example disables web search for the initial test.
- Remove any effective `model_catalog_json`; it takes precedence over `model_catalog_url`. If a custom header is your only authentication mechanism, use `model_catalog_json`; remote catalog discovery won't run.
- Custom aliases need matching catalog metadata. Use `gpt-6-sol` without a custom catalog only if the administrator confirms your Codex version recognizes it.
- Don't put credentials in TOML or a repository. A variable set in a terminal may not reach an app launched from the desktop; restart the app after changing configuration. Inside WSL, use the Linux configuration unless `CODEX_HOME` points elsewhere.
- Codex doesn't install the helper executable. Use resolved absolute paths for helpers and catalog files.
- A response doesn't prove which route handled it; ask the administrator to confirm gateway records show your user, model alias, and upstream route. Don't ask the model its name.
- MCP servers and plugins are configured separately; a gateway credential doesn't authorize access to them.
- For managed ChatGPT sign-in settings with a gateway see the sign-in page; for direct Bedrock without a gateway see Amazon Bedrock docs.
- Source: https://learn.chatgpt.com/docs/enterprise/connect-to-a-gateway (retrieved 2026-10; gateway OAuth, credential export, and ChatGPT sign-in delivery added from the `.md` twin retrieved 2026-12-23).

## Related

- [Roll out a gateway](./roll-out-a-gateway.md)
- [Gateway compatibility requirements](./gateway-compatibility.md)
- [Sign in with ChatGPT through a gateway](./sign-in-with-chatgpt-through-a-gateway.md)
- [Bedrock through LiteLLM](./bedrock-through-litellm.md)
