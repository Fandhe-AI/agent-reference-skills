<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/accept-workload-authorization-grants-keycloak / last verified: 2026-12-10 -->

# Set up Keycloak for workload authorization grants

Use a Keycloak realm as the authorization server for grants signed by a self-hosted Claude Managed Agents deployment. Keycloak does not check `typ`, `agent_id`, or `resource`; these steps make up for those checks, so skip none. Keep each Keycloak default that the steps do not change.

## Signature / Usage

The official page has no code example. Snippet taken from https://platform.claude.com/docs/en/managed-agents/self-hosted/workload-authorization-grants (the deployment-side settings that point at the Keycloak realm; with Keycloak, list only one MCP server's full URL):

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

Before you begin: Keycloak at an `https` URL with no redirect; clocks on Keycloak and the deployment's servers within 30 seconds; the deployment's issuer URL and key set file; the MCP server's exact URL and scope names.

### Set up the realm

Once per MCP server. Another MCP server or deployment needs its own realm (in a shared realm, one MCP server can get a token that another accepts).

| Step | Action |
|------|--------|
| Create the realm | In place of the `resource` check, create a realm for only one deployment's agents and one MCP server with one tenant |
| Add the identity provider | Add the deployment as a **JWT Authorization Grant** identity provider with its issuer URL. Turn off **Use JWKS URL** and paste the key set into **Validating public key** |
| Add the deployment's client | Client ID is not the deployment's issuer URL; **Client authentication** on; **JWT Authorization Grant** as its only flow; allow the provider you added. Tabs: **Credentials** select **Signed JWT**; **Keys** import the key set as a **JSON Web Key Set**; **Client scopes** remove all but `basic` (second page has `roles` and `web-origins`) and turn off **Full scope allowed** in the dedicated scope; **Advanced** add a **Custom audience mapping** from the provider to the realm's issuer URL, such as `https://keycloak.example.com/realms/tickets` |
| Require the platform claim | In place of the `typ` check, require the claim `platform`, which only grants carry: add a client profile whose `jwt-claim-enforcer` executor limits it to `managed_agents`, applied by a client policy whose `identity-provider-alias` condition lists the provider |
| Introspection client (if needed) | If the MCP server introspects tokens, add a second client with **Client authentication** on and **Standard Token Exchange** off |
| Brief the operator | Follow step 7 of "Trust the deployment" in `./accept-workload-authorization-grants.md`; have the operator list only this MCP server's full URL for the realm, with no other server under its path |
| MCP server owner | Follow "Set up the MCP server" in the same page. An agent that lacks a role still gets a token; only the audience and scope checks stop it |

### Add a scope

For each of the MCP server's scopes, and again for each new scope:

| Step | Action |
|------|--------|
| Add a role | A realm role that holds no other role; keep it out of the default roles and every group |
| Add a client scope | Named as the scope. **Settings**: turn on **Include in token scope**. **Mappers**: add an **Audience** mapper with the MCP server's URL in **Included Custom Audience** (with an introspection client, add a second **Audience** mapper with that client in **Included Client Audience**). **Scope**: assign the role (a scope with no role goes to every agent) |
| Add to the client | Add the client scope to the deployment's client as optional |
| Give a new scope to its agents | Skip on first setup. For a scope added later, assign the role to any users its agents already have, then run the role removal test |

### Add an agent

In place of the `agent_id` check, each agent and subagent has its own user. Do this for each existing one, with its ID and scopes from the operator, and for each new one after the operator has set up their server (until then, the deployment can refuse to save an agent that names the MCP server).

| Step | Action |
|------|--------|
| Add a user | With no group |
| Assign its roles | On **Role mapping**, assign only the roles of that agent's scopes; the `default-roles-` role Keycloak adds can stay |
| Link the user | On **Identity provider links**, link the provider with the agent ID as **Username** and the grant's `sub` as **User ID**. The `sub` is the deployment's issuer URL with `wimse` in place of `https`, then `/issuers/default/agent/` and the agent ID; if the operator gives a tenant ID for the agent, use it in place of `default` |

## Check the result

Run the tests in `./accept-workload-authorization-grants.md`, and the operator's too. In the operator's scope test, the added scope is `roles`, and it must get `invalid_scope`. The URL change in the table covers the test with another audience.

Whoever can start a test agent's sessions has every scope, so delete its user after any testing. To add it, follow "Add an agent" with the role of every scope.

For each row: make the change, have that agent call a tool, undo the change; after each undo the same call must work. Each call needs a new session and a vault credential with every scope.

| Change | The session's deployment log must have |
|--------|----------------------------------------|
| For each role, remove only it from the user, and call a tool that needs it | `did not accept` |
| Change the MCP server's URL in every scope's mapper | `did not accept` |
| Change the **Custom audience mapping** value | An `answer` of `invalid_grant` |
| Replace the executor's claim name with one that grants lack, such as `platform_test` | An `answer` of `invalid_request` |

If a call that must work gets `invalid_client` or `invalid_grant`, the clocks can be the cause. If a test fails, fix that check and repeat every test, also after any upgrade while no agent works, because every change but the role removal can stop any agent.

## Notes

- Handle other changes as follows: after a change to roles, repeat the role removal test. For a new key set, at once replace the set in the provider and the deployment's client, then click **Save** on that client's **Settings** tab, or a removed key can keep working. A new `sub` or `platform` makes grants fail until you update the links or profile, so have the operator tell you before an upgrade. To stop an agent, disable each user the operator names; an issued token can work for 5 more minutes unless the MCP server introspects it each time.
- Applies to grants signed by a self-hosted deployment; see `../environments/accept-workload-authorization-grants.md` for the hosted flow.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/accept-workload-authorization-grants-keycloak.md (fetched 2026-12-10)

## Related

- [Accept workload authorization grants (self-hosted)](./accept-workload-authorization-grants.md)
- [Workload authorization grants (self-hosted)](./workload-authorization-grants.md)
- [Agent identity](./agent-identity.md)
