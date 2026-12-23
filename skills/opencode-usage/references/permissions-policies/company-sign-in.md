---
source: https://opencode.ai/docs/enterprise/#company-sign-in
---

# Company Sign-in and AI Gateways

`identities`: sign in once with your company's identity provider, and send its token to providers, remote MCP servers and AI gateways (LiteLLM, Kong AI Gateway).

## Signature / Usage

### Company sign-in

Let people sign in once with your company's identity provider instead of pasting API keys. Providers and remote MCP
servers that name the identity send its token with every request, and your gateway checks it. Any OpenID Connect
provider works; [Okta](https://opencode.ai/docs/enterprise/#okta) below is a tested setup.

```jsonc title="/etc/opencode/opencode.json"
{
  "$schema": "https://opencode.ai/config.json",
  "identities": {
    "acme": {
      "type": "oidc",
      "name": "Acme SSO",
      "issuer": "https://acme.okta.com/oauth2/<auth-server-id>",
      "client_id": "<client-id>",
      "scope": "openid profile email offline_access",
      "callback_port": 51121,
    },
  },
  "providers": {
    "litellm": { "identity": "acme", "settings": { "baseURL": "https://ai.company.example" } },
  },
  "mcp": {
    "servers": {
      "jira": { "type": "remote", "url": "https://mcp.company.example/jira", "identity": "acme" },
    },
  },
}
```

Deliver it like any other configuration: in the system configuration file or with MDM (see [Deploy](https://opencode.ai/docs/enterprise/#deploy)), or in
the `config` of your manifest (see [Serve config from your domain](https://opencode.ai/docs/enterprise/#serve-config-from-your-domain)).

Azure and Vertex don't need an identity; see [Azure](https://opencode.ai/docs/providers/#azure) and [Vertex](https://opencode.ai/docs/providers/#vertex). You can still
name one on them.

#### Signing in

- In `/connect`, each provider that uses the identity offers only **Sign in with Acme SSO**. A remote MCP server that
  uses it offers the same sign-in in `/mcps`.
- One sign-in covers every provider and MCP server that uses the identity. Each shows as connected as
  `alice@acme.com · Acme SSO`.
- OpenCode renews the token before it expires. With `offline_access`, people sign in again only when the identity
  provider asks them to.
- Removing the sign-in from any of them signs out of all of them. Until someone signs in again, requests fail with
  `Sign in to Acme SSO in /connect.`
- When OpenCode runs over SSH, in a container, or on a remote server, the page after signing in doesn't load. Copy its
  URL and paste it into the sign-in prompt. See [browser on another machine](https://opencode.ai/docs/mcp-servers/#browser-on-another-machine).

#### Identities

Each entry under `identities` is a named way to get a token. An `oidc` identity signs in with OpenID Connect,
using the authorization code flow with PKCE.

| Field           | Purpose                                                                                           |
| --------------- | ------------------------------------------------------------------------------------------------- |
| `name`          | Required. Shown in the sign-in, such as **Sign in with Acme SSO**, and in messages.               |
| `issuer`        | Required. The issuer URL. OpenCode reads its endpoints from `/.well-known/openid-configuration`.  |
| `client_id`     | Required. The client registered with the identity provider. Register a public client.             |
| `client_secret` | Only for identity providers that require one.                                                     |
| `scope`         | Defaults to `openid`. Add `offline_access` so OpenCode can renew tokens.                          |
| `token`         | `access` (default) sends the access token, `id` the ID token, for gateways that check ID tokens.  |
| `callback_port` | The port of the `http://127.0.0.1:<port>/callback` redirect, when the provider needs a fixed one. |
| `redirect_uri`  | The registered redirect URI, when it isn't `http://127.0.0.1:<port>/callback`.                    |

A `command` identity runs a program that prints a token, for when a tool you already deploy signs people in. It needs
no sign-in in `/connect`.

```jsonc
{
  "identities": {
    "acme": { "type": "command", "name": "Acme SSO", "command": ["acme-auth", "token", "--audience", "ai-gateway"] },
  },
}
```

The program prints the bare token, or JSON with `token` and an optional `expires_at` (ISO 8601 or Unix seconds). It
runs on the machine that runs OpenCode, without a shell. OpenCode keeps the token until `expires_at`, or for 5 minutes
without one.

#### Using an identity

- `providers.<id>.identity`: the provider sends the identity's token as `Authorization: Bearer <token>`, instead of
  any key saved or configured for it.
- `mcp.servers.<name>.identity`: a remote MCP server gets the token the same way, instead of its own OAuth.
- `{identity:<id>}` in a provider's or model's `headers`: for a gateway that reads the token from another header. Name
  the identity in `identity` too, so `/connect` offers its sign-in. The token is then sent only in that header.

```jsonc
{
  "experimental": { "portkey": true },
  "providers": {
    "portkey": { "identity": "acme", "headers": { "x-portkey-api-key": "{identity:acme}" } },
  },
}
```

#### Okta

This setup is tested with LiteLLM and Kong below. In the Okta admin console:

1. Create an OIDC app integration of type **Native Application**, with the **Authorization Code** and
   **Refresh Token** grants and PKCE required. Add `http://127.0.0.1:51121/callback` as a sign-in redirect URI, and
   use the same port as `callback_port`.
2. Create a custom authorization server with your gateway's audience, such as `api://ai-gateway`. Use its issuer,
   `https://<okta-domain>/oauth2/<auth-server-id>`, as `issuer`.
3. Add an access policy for the app, with a rule that allows the Authorization Code and Refresh Token grants.
4. Add `email` and `groups` claims to the access token, so the gateway knows who signed in and which teams they're in.
5. Assign the app to the groups that may sign in. Okta refuses anyone else with "User is not assigned to the client
   application".

Use the app's client ID as `client_id` and `openid profile email offline_access` as `scope`.

### AI gateways

Send OpenCode through your company's AI gateway, and let each developer reach it with their own sign-in. OpenCode
supports [LiteLLM](https://opencode.ai/docs/providers/#litellm) and [Kong AI Gateway](https://opencode.ai/docs/providers/#kong-ai-gateway) directly, with limits and
capabilities for their models; LiteLLM also lists the models each person may use. Other OpenAI-compatible gateways
work as [custom providers](https://opencode.ai/docs/providers/#gateways) that name an identity, and can
[read their models from the gateway](https://opencode.ai/docs/providers/#gateway-model-discovery).

#### LiteLLM

With [company sign-in](https://opencode.ai/docs/enterprise/#company-sign-in), LiteLLM checks each person's token, and their groups decide which models they
can use. Deliver this configuration to every machine:

```jsonc title="/etc/opencode/opencode.json"
{
  "$schema": "https://opencode.ai/config.json",
  "identities": {
    "acme": {
      "type": "oidc",
      "name": "Acme SSO",
      "issuer": "https://acme.okta.com/oauth2/<auth-server-id>",
      "client_id": "<client-id>",
      "scope": "openid profile email offline_access",
      "callback_port": 51121,
    },
  },
  "providers": {
    "litellm": { "identity": "acme", "settings": { "baseURL": "https://ai.company.example" } },
  },
  "policies": [
    { "action": "provider.use", "resource": "*", "effect": "deny" },
    { "action": "provider.use", "resource": "litellm", "effect": "allow" },
  ],
}
```

On the proxy, turn on JWT auth. It needs a LiteLLM Enterprise license; this was tested with LiteLLM 1.113.1.

```yaml title="config.yaml"
general_settings:
  enable_jwt_auth: true
  litellm_jwtauth:
    public_key_url: https://<okta-domain>/oauth2/<auth-server-id>/v1/keys
    audience: api://ai-gateway
    user_id_jwt_field: email
    user_email_jwt_field: email
    team_ids_jwt_field: groups
    user_id_upsert: true
    enforce_team_based_model_access: true
```

Set `JWT_ISSUER` on the proxy to the same issuer. Then create one LiteLLM team for each group, with the group's name as
the team ID and the models that group may use:

```bash
curl https://ai.company.example/team/new \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{"team_id": "platform", "models": ["claude-sonnet-5-5", "gpt-6-astra"]}'
```

- After signing in, OpenCode lists the models of the person's team. For someone in several teams, LiteLLM lists one
  team's models, but requests can use the models of any of their teams. A request for a model none of their teams has
  fails with LiteLLM's `team_model_access_denied`.
- LiteLLM creates the user on first use and counts spend for the user and the team.
- Give every group that signs in a team. When none of a person's groups matches a team, LiteLLM lists every model but
  refuses requests to all of them.

#### Kong AI Gateway

This setup is tested with Kong Konnect's AI Gateway 2.x and a self-managed data plane. With
[company sign-in](https://opencode.ai/docs/enterprise/#company-sign-in), Kong checks each person's token, and their groups can decide which models they may
use. Deliver this configuration to every machine, with the models your gateway serves:

```jsonc title="/etc/opencode/opencode.json"
{
  "$schema": "https://opencode.ai/config.json",
  "identities": {
    "acme": {
      "type": "oidc",
      "name": "Acme SSO",
      "issuer": "https://acme.okta.com/oauth2/<auth-server-id>",
      "client_id": "<client-id>",
      "scope": "openid profile email offline_access",
      "callback_port": 51121,
    },
  },
  "providers": {
    "kong": {
      "identity": "acme",
      "settings": { "baseURL": "https://ai-gateway.company.example/v1" },
      "models": { "gpt-5.4": {}, "claude-sonnet-4-6": {} },
    },
  },
  "policies": [
    { "action": "provider.use", "resource": "*", "effect": "deny" },
    { "action": "provider.use", "resource": "kong", "effect": "allow" },
  ],
}
```

In Konnect:

1. Create an AI gateway with `deployment_type: hybrid` and run a data plane (`kong/kong-ai-gateway`) on your own
   infrastructure, with a data plane certificate registered on the gateway. The API needs a `title` for the
   certificate.
2. Add an AI Model Provider of type `openai` (or your upstream's type) that holds the upstream's credential.
   Clients never send it.
3. Add an AI Auth Strategy of type `openid-connect` that checks your identity provider's tokens:

   ```json
   {
     "type": "openid-connect",
     "name": "okta-oidc",
     "display_name": "Okta",
     "config": {
       "issuer": "https://<okta-domain>/oauth2/<auth-server-id>",
       "auth_methods": ["bearer"],
       "audience_required": ["api://ai-gateway"],
       "consumer_claims": [["email"]],
       "consumer_by": ["custom_id"],
       "authenticated_groups_claim": ["groups"],
       "cache_tokens_salt": "<random string>"
     }
   }
   ```

4. Create an AI Consumer for each person, of type `oauth`, with their email as `custom_id`. A valid token that maps to
   no consumer is refused.
5. Add one AI Model per model, all on the route `/v1` and chosen by the request's `model`. Attach the auth strategy,
   and optionally allow only some groups:

   ```json
   {
     "type": "model",
     "name": "claude-sonnet-4-6",
     "display_name": "claude-sonnet-4-6",
     "capabilities": ["generate"],
     "formats": [{ "type": "openai" }],
     "config": { "route": { "paths": ["/v1"], "model": { "body_param": "model", "values": ["claude-sonnet-4-6"] } } },
     "targets": [{ "name": "claude-sonnet-4-6", "provider": "<provider-name>", "config": { "type": "openai" } }],
     "access": { "auth_strategies": ["okta-oidc"], "acls": { "allow": ["platform"] } }
   }
   ```

- A request without a valid token fails with `401`. A model the person's groups may not use fails with
  `Kong AI Gateway denied access to this model: You cannot consume this service.`
- Kong sends the provider's credential upstream, not the person's token, and records each request with its AI Consumer,
  model, tokens and cost.
- AI Gateway 2.x has no endpoint that lists models, so list them under `models` as above. Or add an AI Agent of type
  `http` that serves `GET /v1/models` with an OpenAI model list, behind the same auth strategy; OpenCode then lists
  those models after sign-in. That list isn't filtered by access, so people may see models they can't use, and the
  auth strategy forwards the person's token to the agent's upstream by default.
- For scripts and CI, a route can use an AI Auth Strategy of type `key-auth` instead. In `/connect`, people enter
  the key, and OpenCode sends it in the `apikey` header that key-auth reads; Kong doesn't accept it as a bearer token.

## Notes

- Source: https://opencode.ai/docs/enterprise/#company-sign-in and https://opencode.ai/docs/enterprise/#ai-gateways (tag v2.6.7, commit e78283a, retrieved 2026-12-23). Company sign-in with `identities` and the LiteLLM and Kong setups require OpenCode 2.6.0.
- Keep `client_secret`, `LITELLM_MASTER_KEY` and other secrets out of the repository; values in angle brackets are placeholders.

## Related

- [Enterprise](./enterprise.md)
- [Policies](./policies.md)
- [Azure](../agents-models/provider-azure.md)
- [Bedrock and Vertex](../agents-models/provider-bedrock-vertex.md)
- [Kong, Bifrost, Portkey, gateway model discovery](../agents-models/provider-ai-gateways.md)
- [MCP OAuth](../tools-mcp/mcp-oauth.md)
