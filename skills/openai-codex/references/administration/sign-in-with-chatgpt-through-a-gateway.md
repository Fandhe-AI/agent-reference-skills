# Sign in with ChatGPT through a gateway

Keep an existing model gateway while moving Codex to Sign in with ChatGPT, so workspace controls apply and developers get the features available to their workspace (for example first-party plugins). ChatGPT sign-in is supported only for first-party OpenAI inference: the gateway must send model requests to `https://chatgpt.com/backend-api/codex`. It is not supported with third-party providers or OpenAI project API keys.

## Signature / Usage

With native gateway OAuth or a gateway credential export command, Codex sends both the gateway token and the ChatGPT token on each model request. In the existing `[model_providers.enterprise-gateway]` table set `requires_openai_auth = true`, keep `base_url` pointing to the gateway, and remove any `env_key`, `experimental_bearer_token`, and provider `auth` settings. Then use either `openai_delivery` or `delivery` in `[model_providers.enterprise-gateway.gateway_oauth]`.

Keep the gateway token in `Authorization` (Codex CLI 0.178.0 or later):

```toml
# Authorization: Bearer <gateway token>
# X-Inference-Authorization: Bearer <ChatGPT token>
openai_delivery = { kind = "header", name = "X-Inference-Authorization" }
```

Or send the gateway token in a custom header or cookie:

```toml
# Authorization: Bearer <ChatGPT token>
# X-Gateway-Token: Bearer <gateway token>
delivery = { kind = "header", name = "X-Gateway-Token" }

# To send the gateway token in a cookie, replace the line above.
# delivery = { kind = "cookie", name = "auth-openid" }
```

Reuse an existing credential command as the gateway token source (omit OAuth client ID and endpoint settings):

```toml
[model_providers.enterprise-gateway.gateway_oauth]
delivery = { kind = "cookie", name = "gateway_session" }

[model_providers.enterprise-gateway.gateway_oauth.credential_export]
command = "/usr/local/bin/fetch-codex-gateway-token"
args = ["print-token"]
```

The command prints one access token to standard output; Codex runs it on first use, caches the token in memory, and reruns it once if the gateway rejects an inference request with HTTP 401.

With the `openai_delivery` example the gateway receives:

```http
Authorization: Bearer <gateway token>
X-Inference-Authorization: Bearer <ChatGPT token>
ChatGPT-Account-ID: <workspace ID, when available>
```

Optional routing headers:

```toml
[model_providers.enterprise-gateway.http_headers]
x-portkey-config = "<gateway-routing-config-id>"
x-portkey-metadata = '{"tool_id":"codex"}'
```

## Notes

- Gateway side (`openai_delivery`): validate the gateway token, replace `Authorization` with the full value of `X-Inference-Authorization`, then remove `X-Inference-Authorization` before forwarding. With `delivery`, validate and remove the cookie or custom header and leave `Authorization` unchanged. Redact credentials and sensitive request data from logs; never forward gateway credentials upstream.
- Proxy `/models` and `/responses` to `https://chatgpt.com/backend-api/codex`, forwarding the ChatGPT `Authorization` and any `ChatGPT-Account-ID` header unchanged.
- Codex reserves header names starting with `X-OpenAI-`, `X-Codex-`, or `Sec-WebSocket-`. For a static gateway API key use a custom authentication header (see connect-to-a-gateway.md) and keep `Authorization` for the ChatGPT credential.
- A generic OpenAI `/v1/models` response is insufficient: Codex expects a `models` array.
- This page is a supplement: the provider setup and authentication methods are in [connect-to-a-gateway.md](./connect-to-a-gateway.md).
- Updated 2026-12-23: the standalone page was merged into the gateway connection guide; the launch-helper option that sent the key in `X-Gateway-Key` was replaced by `gateway_oauth` with `openai_delivery`, `delivery`, or `credential_export`.
- Source: https://learn.chatgpt.com/docs/enterprise/connect-to-a-gateway#sign-in-with-chatgpt-through-a-gateway (`.md` twin retrieved 2026-12-23).

## Related

- [Use API/provider credentials through a gateway](./connect-to-a-gateway.md)
- [Roll out a gateway](./roll-out-a-gateway.md)
- [Gateway compatibility requirements](./gateway-compatibility.md)
- [Managed configuration](./managed-configuration.md)
