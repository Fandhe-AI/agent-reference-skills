<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/workload-authorization-grants / last verified: 2026-12-10 -->

# Workload authorization grants (self-hosted)

Workload authorization grants (WAG) are part of agent identity in self-hosted Claude Managed Agents: your server signs a short-lived JWT identifying the agent (not a user) and trades it at the authorization server protecting an MCP server for an access token, in place of a token you supply. Grants are in beta.

## Signature / Usage

Operator: allow the hosts and list the authorization server in the settings file, then restart:

```yaml
mcp:
  allowed_hostnames:
    # Keep your other entries here
    - mcp.example.com:443
    # The issuer URL and the token endpoint share this host
    - login.example.com:443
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

Developer: add a `wag` credential to a vault (only this request needs the `self-hosted-2026-12-01` beta). With single sign-on, replace the `x-api-key` header with `Authorization: Bearer <token>`:

```bash
curl -sS --fail-with-body "$ANTHROPIC_BASE_URL/v1/vaults/vlt_011CZkZDLs7fYzm3hXhGLUvx/credentials" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01,self-hosted-2026-12-01" \
  -H "content-type: application/json" \
  -d '{
    "display_name": "Tickets",
    "auth": {
      "type": "wag",
      "mcp_server_url": "https://mcp.example.com/tickets",
      "scope": "tickets:read"
    }
  }'
```

CLI (pass `auth` in `--auth`, because some `ant` releases drop `scope` from standard input with no error; `--beta` replaces the default beta, so name both):

```bash
ant beta:vaults:credentials create \
  --vault-id vlt_011CZkZDLs7fYzm3hXhGLUvx \
  --display-name Tickets \
  --beta managed-agents-2026-04-01,self-hosted-2026-12-01 \
  --auth '{type: wag, mcp_server_url: "https://mcp.example.com/tickets", scope: "tickets:read"}'
```

## Options / Props

Before you begin:

| Requirement | Detail |
|-------------|--------|
| Release | The latest release on every server |
| Issuer and signing key | Ones that no other deployment uses (see `./agent-identity.md`) |
| Authorization server | One that fits (see `./accept-workload-authorization-grants.md`), or Keycloak with extra setup (`./accept-workload-authorization-grants-keycloak.md`) |
| MCP server | Streamable HTTP transport, at an `https` URL with no query or `%` |
| API client | Pointed at your server (see `./call-the-api.md`) |

Settings used above:

| Setting | Meaning |
|---------|---------|
| `mcp.allowed_hostnames` | Host and port of the MCP server, the authorization server, and its token endpoint |
| `agent_identity.wag.authorization_servers[].issuer` | The authorization server's issuer URL |
| `agent_identity.wag.authorization_servers[].client_id` | Only if the authorization server requires a client |
| `agent_identity.wag.authorization_servers[].urls` | MCP server URLs this authorization server covers |

## Whom you trust with an agent's access

- The authorization server sets the limits. By default any caller with a role on your server can create agents and vaults, and so choose the scope. An authorization server rule wider than one agent admits other agents. Whoever can start or message an agent's sessions uses its access.
- An MCP server can use or pass on each token it receives, including writing one into a tool result, which joins the session history. List only MCP servers whose operator you trust.
- Whoever holds the signing key can sign as any agent. A leaked key works until every authorization server drops it.

## Set up your server

As the server's operator, once per MCP server.

Warning: anyone who can save an agent or start a session can have your server send MCP requests to any path on allowed hosts and ports. Never allow ports where a service trusts requests from your network. Before step 3, have both owners in step 1 confirm no port needed for grants has such a service; if either cannot, these steps do not cover your case, so stop. The `urls` setting does not limit those requests.

1. Have the owners of the authorization server and the MCP server follow `./accept-workload-authorization-grants.md`.
2. Check the steps fit: list agents through the API. Go on only if a server's `info`-level log has that call's `/v1/agents` `request` line with status `200` and no `workspace` field. If the line is missing or has another status, fix the call or log level and retry. If it has the field, these steps can open other hosts, so stop (see the `config.mcp.allowed_hostnames` rules in the documentation in your release's archive).
3. Allow the hosts and list the authorization server (settings above). Keep each token endpoint out of `agent_identity.direct.audiences`, because an MCP server could offer an agent token there as a grant.
4. Check each host entry: with no port it allows every port, so name each port in use; for a new private host whose DNS records you control, also list its name under `mcp.private_hostnames` with no port; if `CMA_MCP__ALLOWED_HOSTNAMES` is set, even empty, it overrides the file, so change the variable too.
5. Restart your servers. Each must log your `mcp.allowed_hostnames` list, `workload authorization grants are signed`, and `cma-server listening`.

## Give an agent access

As the agent's developer, per agent that calls the MCP server:

1. Declare the MCP server on the agent (not the session) with its toolset, its exact URL, and no `auth` field.
2. Have the authorization server allow the IDs of the agent and each subagent that calls the MCP server, for this MCP server and scope.
3. Create a vault and add a `wag` credential (above). Its scope is a space-separated list; without it the authorization server's rules set the access. With Keycloak, always set it.
4. Check the response: if the scope or tenant you sent is missing or `null`, delete the credential and add it again as in step 3.

## Check the result

Before agents rely on the grant, run in order:

1. Start a session with only this vault, ask for an MCP tool, and confirm the tool call if it waits. The session's events must have an `agent.mcp_tool_result` event with the tool's answer.
2. Repeat with no vault. A `session.error` event must show `no credential is stored` for this MCP server's entry.
3. Repeat with an agent that the authorization server does not know, with the same entry and vault.
4. Repeat with the allowed agent and a test vault whose credential adds only an existing scope the agent cannot have.
5. Find the session IDs of steps 3 and 4 in your servers' logs. Each must show a `cause` of `grant_refused` and an `answer` of `invalid_grant` (step 3) or `invalid_scope` (step 4). Otherwise, step 4 passes only if the administrator confirms they issued its token without that scope.

If a step fails, fix the cause, wait 5 minutes, and repeat every step in new sessions. The validation endpoint for OAuth credentials cannot test a `wag` credential and returns `400`. If the credential replaces another, revoke the earlier secret where it was issued once nothing uses it, and delete its credential (archiving can leave a secret stored).

## Stop an agent's access

Warning: if you delete or archive the `wag` credential or its vault, running sessions call the MCP server with another credential or none. Leave both in place. An issued token can work until it expires, even if revoked; your servers reuse a session's token until it nears expiry, for an hour at most. These steps stop the agent, not its author, who can use other allowed agents:

1. Remove the MCP server's entries and toolsets from the agent and from each subagent that any of its versions lists. New calls under the grant then fail; a running call can still finish.
2. Have the authorization server refuse the agent and those subagents, and revoke their tokens.
3. Restart your servers. Until all have restarted, a held token works again if the entry comes back.
4. Revoke any other vault credential for that MCP server where it was issued.

## Special cases

### If the signing key leaks

1. Right away, follow each leak rule under "Set up the issuer" in `./agent-identity.md`. Receivers include authorization servers.
2. Have each authorization server revoke your agents' tokens. Revoked tokens can work until expiry.

### If you upgrade

Before you upgrade, check the new release's `CHANGELOG.md` for changes to grants, and tell each authorization server's administrator.

### If you roll back an upgrade

Before rolling back, save the API's record of each active `wag` credential, using a caller that can read every vault (such as an `admin`). A 0.17 or earlier release lacks grants and cannot start if `agent_identity.wag` is set. A release that lacks `client_id` under that setting cannot start if `client_id` is set.

Warning: a restore can remove a `wag` credential; sessions then call its MCP server with another credential or none.

- Leave each credential whose record you saved, and its vault, in place, even if an error says to delete the credential.
- For a 0.17 or earlier release, have clients stop sending the `self-hosted-2026-12-01` beta. That release refuses it on environment and skill requests.
- The old release's files can bring back access you removed and an earlier signing key. Repeat those changes in the files before you start the old release.
- Keep each authorization server's issuer URL and token endpoint out of the old release's `agent_identity.direct.audiences`.
- Keep the host of each `wag` credential and authorization server out of the old release's `mcp` lists and `CMA_MCP__ALLOWED_HOSTNAMES`. If a server cannot start because another setting lists those hosts, remove them and any emptied entry there too.
- On a release with grants, set `agent_identity.wag` and replace each missing or changed credential as in "Give an agent access". After a restore, also repeat each deletion you made after the backup, and stop an agent's access again if you had stopped it. Only then put back what the previous rule removed.

## Notes

- Beta. Access to self-hosted Claude Managed Agents is requested through your Anthropic account team. The `self-hosted-2026-12-01` beta is needed only on the credential-creation request.
- Distinct from the hosted (Claude API) grants, where Anthropic signs the grant and you store no secret: see `../environments/workload-authorization-grants.md`. Here your own server signs with your issuer and signing key.
- Step-level detail for failures and private certificate authorities lives in the documentation in your release's archive, not on the public page.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/workload-authorization-grants.md (fetched 2026-12-10)

## Related

- [Agent identity](./agent-identity.md)
- [Accept workload authorization grants](./accept-workload-authorization-grants.md)
- [Keycloak setup](./accept-workload-authorization-grants-keycloak.md)
- [Configuration reference](./configuration-reference.md)
- [Upgrade](./upgrade.md)
- [Hosted workload authorization grants](../environments/workload-authorization-grants.md)
