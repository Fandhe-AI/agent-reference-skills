<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/accept-workload-authorization-grants / last verified: 2026-12-10 -->

# Accept workload authorization grants (self-hosted)

Set up your OAuth authorization server and MCP server for the workload authorization grants that a self-hosted Claude Managed Agents deployment trades for access tokens.

## Signature / Usage

The grant is a JWT sent under the JWT bearer grant type (RFC 7523) with `resource` and `scope` parameters; its `typ` follows the Workload Authorization Grant draft specification. The deployment's users create agents and choose the MCP server, scope, and tenant (`aud_tenant`), so make every check on each request:

- The signature is `RS256` or `ES256` under the key set that you trust for `iss`.
- The grant's `typ` header is `oauth-wag+jwt`, `aud` holds your issuer URL, `exp` hasn't passed, and `jti` is new.
- The `iss` and `agent_id` claims together name an agent that the deployment's operator listed for you. Don't go by `sub`, which can change, or by a claim that agents share.
- The agent can use the MCP server in `resource`.
- The agent can have what the `scope` parameter requests, or your default if it's absent.

The official page has no code example. Snippet taken from https://platform.claude.com/docs/en/managed-agents/self-hosted/workload-authorization-grants (the operator-side settings that list your authorization server):

```yaml
agent_identity:
  # Keep your own issuer and signing key settings here
  wag:
    authorization_servers:
      - issuer: https://login.example.com
        # client_id: cma-deployment-1  # If it requires a client
        urls:
          # With Keycloak, list only one MCP server's full URL
          - https://mcp.example.com/tickets
```

## Options / Props

Trust the deployment (authorization server administrator):

| Step | Action |
|------|--------|
| 1 | From the operator, get the deployment's issuer URL and the key set at its `jwks_uri` |
| 2 | Trust both for grants. Keep a fetched key set for 5 minutes at most. Replace a pasted one at once with each whole new set, in any registered client too |
| 3 | Issue short-lived bearer tokens and no refresh tokens, each with an audience that only the MCP server in `resource` accepts |
| 4 | If you also issue the deployment's single sign-on tokens, get the `audiences` of its `auth.issuers` entry and keep them out of agents' tokens (an MCP server could otherwise call the deployment's API) |
| 5 | Serve RFC 8414 or OpenID Connect metadata with no redirect: exact `issuer`, the grant type in `grant_types_supported`, and an `https` `token_endpoint` with no query. A token endpoint on a private address must share your issuer URL's host |
| 6 | If you require a client, register one with `private_key_jwt` under the key set and an ID other than the deployment's issuer URL. Its assertion's `aud` is your issuer URL and its `exp` is 150 seconds after `iat`. Allow only this grant type; accept each `jti` once |
| 7 | Give the operator your exact issuer URL, token endpoint, scope names, and any client ID. Say whether a service on those ports or the MCP server's, such as an admin API, trusts the deployment's network |

Set up the MCP server (its owner):

| Step | Action |
|------|--------|
| 1 | Serve RFC 9728 metadata at the well-known address, and at any `resource_metadata` address in your `401`, with no redirect. Set `resource` to the URL agents call and add the authorization server's exact issuer URL to `authorization_servers` |
| 2 | Before acting on a request, verify or introspect its token: issuer, expiry, scope, audience |
| 3 | Answer `401` to a missing or invalid token and `403` to a missing scope. After a tool has started, report any failure as a tool error, or the deployment can resend and the tool runs twice |
| 4 | Keep tokens out of tool results and descriptions |

## Check the result

The operator's tests (see `./workload-authorization-grants.md`) try only your `agent_id` and `scope` checks, expecting `invalid_grant` and `invalid_scope`. Confirm the untested checks in your configuration: a self-signed grant or client assertion must fail on its signature; send the MCP server a working token with two letters near its end swapped, then a valid token for another audience, and each must get `401`.

## Notes

- If you cannot make a check, or you or the MCP server serves several tenants, do not accept grants; first have the operator ask their Anthropic account team.
- The one exception is Keycloak, which lacks the `typ`, `agent_id`, and `resource` checks; `./accept-workload-authorization-grants-keycloak.md` makes up for them and replaces steps 1 to 6 of "Trust the deployment".
- Differs from the hosted flow in `../environments/accept-workload-authorization-grants.md`, where Anthropic signs grants with `ES256` and customer issuers start with `https://identity.anthropic.com/issuers/`.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/accept-workload-authorization-grants.md (fetched 2026-12-10)

## Related

- [Workload authorization grants (self-hosted)](./workload-authorization-grants.md)
- [Keycloak setup](./accept-workload-authorization-grants-keycloak.md)
- [Agent identity](./agent-identity.md)
- [Hosted: accept workload authorization grants](../environments/accept-workload-authorization-grants.md)
