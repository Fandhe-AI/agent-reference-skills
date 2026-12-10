<!-- source: https://platform.claude.com/docs/en/manage-claude/authentication / last verified: 2026-12-10 -->

# Authentication

Choose how your code authenticates to call Claude: CLI sign-in, Workload Identity Federation (WIF), App Attest, or a Developer API key. These methods are for Claude Console (`platform.claude.com`) accounts and organizations.

## Signature / Usage

```http
POST /v1/messages
x-api-key: YOUR_API_KEY
anthropic-version: 2023-06-01
content-type: application/json
```

```bash
ant auth login
```

For cURL, add this header to each request (renews the token first if expired):

```text
-H "Authorization: Bearer $(ant auth print-credentials --access-token)"
```

```bash
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-opus-5",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Hello, Claude"}]
  }'
```

## Options / Props

| Method | Credential | Best for |
|--------|------------|----------|
| CLI sign-in | Short-lived access token stored by `ant auth login`, scoped to one workspace, as you | Your own computer, as you work (no key to create or rotate) |
| Developer API key | Static `sk-ant-api...` secret in the `x-api-key` header; reaches one workspace or several | Servers with no identity provider, tools that ask for a key |
| Workload Identity Federation | Short-lived bearer token exchanged from your IdP's identity token | Production workloads on AWS/Google Cloud/Azure, CI/CD, Kubernetes |
| App Attest | Short-lived access token issued to a genuine, attested iOS/macOS app install | iOS/macOS apps that call the Claude API directly with no back end |

## Notes

- Admin API keys manage an organization and cannot call Claude; see admin-api-keys. Developer API key types (personal, service account) are on the Developer API keys page
- CLI sign-in, WIF, and App Attest give a short-lived token for one workspace; WIF acts as a service account
- If `ANTHROPIC_API_KEY` is set, the SDK and CLI use it and skip CLI sign-in and WIF; a credential passed in code comes before the variable. Check with `ant auth status`; full order on the WIF reference page (credential precedence)
- Browser apps: call the API from your own back end. A direct browser request is CORS and needs `anthropic-dangerous-direct-browser-access: true` (TypeScript SDK: `dangerouslyAllowBrowser`); ZDR or a customer-managed encryption key on the workspace blocks browser requests with 401 `authentication_error` (`CORS requests are not allowed for this Organization`). A request forwarded by a back end keeps the browser's `Origin` header and is treated as a browser request
- API keys and WIF grant the same access to Claude API endpoints; App Attest tokens are scoped to a workspace, expire after one hour, and authorize only Messages API calls.
- Key expiration: choose a preset (3h/1d/7d/30d), a custom duration, or **Never** when creating a key at Settings → API keys. Organization max-expiration policy can limit or disable **Never**. Expiration is set at creation time and cannot be changed afterward.
- Anthropic emails the key creator before expiration (7 days before for keys with lifetime ≥14 days, 1 day before for lifetime ≥7 days); shorter-lived keys expire without a warning email.
- An expired key returns `401 authentication_error` on use; expired keys cannot be reactivated, only replaced.
- The Admin API reports each key's `expires_at` on List/Retrieve API Keys endpoints (`null` when no expiration is set).
- Store keys in a secrets manager and revoke any leaked key regardless of expiration.
- Source: https://platform.claude.com/docs/en/manage-claude/authentication (retrieved 2026-12-10). The key-expiration notes above are from an earlier retrieval and are not re-verified against the current Developer API keys page

## Related

- [../admin-api/admin-api-keys.md](../admin-api/admin-api-keys.md)
- [workload-identity-federation.md](./workload-identity-federation.md)
- [wif-reference.md](./wif-reference.md)
