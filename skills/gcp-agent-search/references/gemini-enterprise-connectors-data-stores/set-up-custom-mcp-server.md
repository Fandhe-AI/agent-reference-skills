---
source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/set-up-custom-mcp-server
---

# Set Up a Custom MCP Server Data Store

Preview. Connects a custom Model Context Protocol (MCP) server to Gemini Enterprise (formerly Agentspace) as a data store (a data store is interchangeable with connector or data connector; MCP tools are called actions). Covers limitations, prerequisites, Cloud Run authentication, OAuth settings, Agent Gateway egress, enabling actions and best practices.

## Signature / Usage

### Find the engine resource name of your app

Resource name format used in the **Engine resource name** field:

```text
projects/PROJECT_NUMBER/locations/LOCATION/collections/default_collection/engines/APP_ID
```

List the engines (apps) in your project with the Discovery Engine API:

The account that runs the command needs `serviceusage.services.use` on `PROJECT_ID`, because the command sends it in `X-Goog-User-Project` (see `PROJECT_ID` under Request placeholders). Replace `ENDPOINT_HOST` with the API host for the multi-region of your app: `discoveryengine.googleapis.com` for `global`, `us-discoveryengine.googleapis.com` for `us` and `eu-discoveryengine.googleapis.com` for `eu`. Not in the official docs: this page's source writes the host as `ENDPOINT_LOCATION-discoveryengine.googleapis.com` with `ENDPOINT_LOCATION` set to `us`, `eu` or `global`. For `global` that gives `global-discoveryengine.googleapis.com`, which differs from the `rootUrl` `https://discoveryengine.googleapis.com/` of the `discoveryengine` `v1` Discovery document and from the official streamAssist page ("If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)."); this page does not rely on the `global-` form. The `us-` host is written out in the official CMEK examples (for example `"https://us-discoveryengine.googleapis.com/v1/projects/my-ai-app-project-123/locations/us/cmekConfigs/default_cmek_config?set_default=true"`); no official page here writes the `eu-` host out, which is the source's `ENDPOINT_LOCATION-discoveryengine.googleapis.com` with `eu`.

Adapted (not in the official docs): The host is one placeholder, `ENDPOINT_HOST` (the source: `ENDPOINT_LOCATION-discoveryengine.googleapis.com`), set as described before this paragraph. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero; the response is kept in `RESP` with curl's exit status in `RC`, and only a successful response is formatted with `jq`, while on failure the API error body is printed to standard error and the command exits with curl's status (the source pipes `curl -s` straight into `jq`, which drops the error body). `-sS` keeps the progress meter off but still shows curl's own error message (`man curl`: "-S, --show-error ... When used with -s, --silent, it makes curl show an error message if it fails."). `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN RESP RC; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
RC=0; RESP=$(curl -q --fail-with-body -sS -X GET \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "X-Goog-User-Project: PROJECT_ID" \
"https://ENDPOINT_HOST/v1/projects/PROJECT_NUMBER/locations/LOCATION/collections/default_collection/engines") || RC=$?
if [ "$RC" -ne 0 ]; then printf '%s\n' "$RESP" >&2; exit "$RC"; fi
printf '%s\n' "$RESP" | jq -r '.engines[]? | "App Name: \(.displayName)\nEngine Resource Name: \(.name)\n"' )
```

Not in the official docs: `engines.list` returns all engines of the collection in one response; paging is not available (in the `discoveryengine` `v1`, `v1beta` and `v1alpha` Discovery documents, the `pageToken` and `pageSize` parameters are "Optional. Not supported." and `ListEnginesResponse.nextPageToken` is "Not supported.", while `engines` is "All the customer's Engines."), so the command does not loop over pages.

Example output:

```text
App Name: Cymbal Math App
Engine Resource Name: projects/1234567890/locations/global/collections/default_collection/engines/chat-app-cymbal
```

### Skip user confirmation for read-only tools

Configure annotations in your MCP tool definitions before they are imported as actions (see Tool annotations under Options / Props). The source's example, in Python:

```text
@mcp.tool(annotations={
       "destructiveHint": False,
       "readOnlyHint": True
   })
```

### Limitations

- Transport: The older `SSE` transport isn't supported; only the newer `StreamableHTTP` transport.
- TLS certificate: Must be signed by a publicly trusted CA. Exception: private MCP servers with Agent Gateway can use private CAs or self-signed certificates by configuring custom TLS trust anchors (`tlsConfig`) in the agent connectivity template.
- TLS certificate chain: the server must send the complete chain (leaf and all intermediate CA certificates) in the TLS handshake, including through a firewall or proxy that does inbound TLS inspection; Gemini Enterprise doesn't download missing intermediates from the AIA extension, and an incomplete chain typically fails with a `503` error.
- TLS key types and curves: use an RSA certificate or an ECDSA P-256 certificate, and support X25519 or P-256 for key exchange; servers that use or require P-384 or P-521 fail the handshake, typically with a `503` error.
- IPv4: Gemini Enterprise connects to the MCP server over IPv4; the hostname must resolve to an IPv4 address that accepts connections (IPv6-only endpoints aren't supported).
- Actions limit: Limit enabled actions to 100 at a time.
- Agent Gateway binding: A Gemini Enterprise app binds to a single egress Agent Gateway; multiple apps can share the same Agent Gateway. For private traffic through Agent Gateway, the supported gateway regions depend on the app location: see the supported regions table (https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/set-up-vpc-custom-mcp-server#supported-regions).
- App-scoped creation: A standalone Custom MCP server data store can't be linked to an app; create it in the app under **Connected Data Stores**.
- VPC Service Controls: Egress controls are enforced through organization policy constraints such as `allowedEgressFqdns` and `allowedDataSources`, not runtime traffic enforcement. Supported in VPC Service Controls-enabled projects when the required egress domains and data sources are explicitly allowed.

### Prerequisites

- Organization policy: Override the constraint that blocks Custom MCP data store creation. The official override page: "By default, Gemini Enterprise blocks the creation of Model Context Protocol (MCP) data stores using a managed organization policy constraint." The constraint is shown as **Disable custom MCP server connector for Gemini Enterprise**, and the page says "Select the specific project for which you want to change enforcement. Setting the policy at the organization level changes enforcement for all projects in the organization." For the console steps (an Organization Policy Administrator, `roles/orgpolicy.policyAdmin`, selects **Override parent's policy** and sets enforcement to **OFF** for the project), see https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/override-constraint-for-custom-mcp-data-stores. Not in the official docs: change it only if the effective policy for your project still blocks custom MCP (the page says "If the **Disable custom MCP server connector for Gemini Enterprise** managed constraint is enabled, turn it off"), and make the exception on the project, not on a folder or the organization. The official pages give only the display name, not the constraint ID; with the ID shown on the policy details page, `gcloud org-policies describe CONSTRAINT --project=PROJECT_ID --effective` shows the effective policy for the project.
- Allowed egress FQDNs: Allow FQDNs of the MCP server URL, authorization URL and token URL (domain only, for example `api.cymbal.com` and `auth.cymbal.com` for `https://api.cymbal.com/mcp`).
- Allowed data sources: If project enforcement is enabled or the project is VPC Service Controls-protected, add `custom_mcp` to the allowed data sources.
- Agent Gateway: If routing egress through Agent Gateway, the organization policy must permit binding the app to the gateway.
- Admin role: Discovery Engine Editor (`roles/discoveryengine.editor`) to create the data store.
- OAuth client (only if you select **OAuth 2.0** under **Authentication settings**; not needed for **No authentication**): Register Gemini Enterprise as an OAuth client with your identity provider (for example Okta, Azure AD, or Google); authorization redirect URL `https://vertexaisearch.cloud.google.com/oauth-redirect`; obtain `client_id` and `client_secret`.
- Cloud Run: If hosted on Cloud Run with authentication, grant Cloud Run Invoker (`roles/run.invoker`) to the service agent `service-PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com` on the receiving service, where `PROJECT_NUMBER` is the number of the project that hosts your Gemini Enterprise app.

### Authentication headers sent to Cloud Run

- `X-Serverless-Authorization`: Google-signed ID token that authenticates the Gemini Enterprise service agent; sent only for a default Cloud Run URL ending in `.run.app` (not for custom domains). Not in the official docs: `.run.app` is the ending of the host name of the default Cloud Run service URL (such as `https://SERVICE_HOST.run.app`); in the **MCP Server URL** field enter the full HTTPS URL of the MCP endpoint, including its path, for example `https://SERVICE_HOST.run.app/mcp` if your server serves MCP at `/mcp`.
- `Authorization`: Preserves the user's OAuth token intact. Not in the official docs: a user OAuth token comes from the **OAuth 2.0** option under **Authentication settings** (step 8 of the console procedure); with **No authentication** the source asks for no OAuth values and does not say what this header carries. The user's token is separate from `X-Serverless-Authorization`, which authenticates the Gemini Enterprise service agent to Cloud Run (IAM; the service agent needs Cloud Run Invoker, see Prerequisites), not the user.

### Create the data store in your app (Console)

Create the data store from the app that uses it: "You can't link a standalone Custom MCP server data store to a Gemini Enterprise app. Create the data store directly within your app under **Connected Data Stores**." (Limitations in the source). The source's steps:

1. In the Google Cloud console, go to the **Gemini Enterprise** page.
2. In the navigation menu, click **Apps**, and then select the app that requires custom MCP data store connectivity.
3. Click **Connected Data Stores**.
4. Click **New data store**.
5. On the **Select a data source** page, enter *Custom MCP Server* into the **Search sources** field. The **Custom MCP Server** card displays.
6. Click **Add MCP server**. The **MCP Server Configuration** page displays.
7. Optional: select **Route egress through Agent Gateway** and enter the **Engine resource name** (see Configuration fields under Options / Props and the engines list command above).
8. In the **Authentication settings** section, select one of the following options, and with either one enter the **MCP Server URL**: "This is the endpoint where your MCP server is hosted. It must be an HTTPS URL. Gemini Enterprise only supports the `StreamableHTTP` transport. The URL often ends with `/mcp`. For example, `https://mcp.cymbal.com/mcp`." For Cloud Run: "If your server is hosted on Cloud Run, enter your default service URL ending in `.run.app`. Gemini Enterprise automatically sends a Google-signed ID token for IAM authentication." (see [Authentication headers sent to Cloud Run](#authentication-headers-sent-to-cloud-run); the ID token is not sent for a custom domain). Not in the official docs: `.run.app` is the ending of the host name of the default Cloud Run service URL (such as `https://SERVICE_HOST.run.app`); in the **MCP Server URL** field enter the full HTTPS URL of the MCP endpoint, including its path, for example `https://SERVICE_HOST.run.app/mcp` if your server serves MCP at `/mcp`.
   - **OAuth 2.0**: enter the **MCP Server URL** and the other required fields (see OAuth 2.0 fields under Options / Props), click **Verify Auth**, and then click **Continue**.
   - **No authentication**: "Select this option if your MCP server doesn't require authentication." Enter the **MCP Server URL**, and then click **Continue**.
9. Optional: In the **Advanced options** section, fill in **MCP Server Description** (see Configuration fields under Options / Props).
10. Click **Continue**.
11. In the **Configure your data connector** section, select the **Location of your data connector** from the **Multi-region** field list.
12. In the **Your data connector name** field, enter a name for your data store.
13. Optional: fill in **Tag** and **Sensitive data protection policy** (see Configuration fields under Options / Props).
14. Click **Create**. Gemini Enterprise creates your data store and displays your data stores on the **Connected Data Stores** page.

Then click your data store in the **Connected Data Stores** list and wait until its state changes from `Creating` to `Active`. "By default, no tools or actions from your custom MCP servers are enabled. You must enable the tools or actions." (the source).

## Options / Props

### Request placeholders

| Name | Description |
|---|---|
| `PROJECT_NUMBER` | The number of the project that hosts the Gemini Enterprise app: in the engine resource name, in the request URL of the engines list call and in the service agent address `service-PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com`. |
| `LOCATION` | Location of the app: `global`, `us`, or `eu`. |
| `APP_ID` | The ID of your app. |
| `ENDPOINT_HOST` | API host of the engines list call (replaces the source's `ENDPOINT_LOCATION-discoveryengine.googleapis.com`, where `ENDPOINT_LOCATION` is "the multi-region for your API request", `us`, `eu` or `global`): `discoveryengine.googleapis.com` for `global`, `us-discoveryengine.googleapis.com` for `us`, `eu-discoveryengine.googleapis.com` for `eu` (see the paragraph before the command). |
| `PROJECT_ID` | The ID of the project billed for quota in the engines list call (`X-Goog-User-Project` header); the source defines it as "the ID of your project". The account that runs the call needs `serviceusage.services.use` on this project to use it as the quota project (the official page on setting the quota project: "This predefined role contains the `serviceusage.services.use` permission, which is required to set a project as the quota project, or use that quota project in a request."); see the `PROJECT_ID` row of the request placeholders table in [connect-cloud-storage.md](./connect-cloud-storage.md#request-placeholders). |
| `POLICY_PROJECT_ID`, `POLICY_LOCATION`, `POLICY_ID` | The project, location and ID of the Sensitive Data Protection content policy (see **Sensitive data protection policy** under Configuration fields). |

### OAuth 2.0 fields

| Field | Description |
|---|---|
| **MCP Server URL** | Endpoint where the MCP server is hosted; must be an HTTPS URL; only `StreamableHTTP` transport; often ends with `/mcp`, for example `https://mcp.cymbal.com/mcp`. For Cloud Run enter the default `.run.app` URL. Not in the official docs: `.run.app` is the ending of the host name of the default Cloud Run service URL (such as `https://SERVICE_HOST.run.app`); in the **MCP Server URL** field enter the full HTTPS URL of the MCP endpoint, including its path, for example `https://SERVICE_HOST.run.app/mcp` if your server serves MCP at `/mcp`. |
| **Authorization URL** | Base URL for the user to authorize Gemini Enterprise, for example `https://mcp.cymbal.com/authorize`; enter only the base URL without query parameters (standard OAuth parameters such as `client_id`, `redirect_uri` and `scope` are appended automatically). |
| **Authorization URL Parameters** | Optional. Additional parameters, for example `&access_type=offline&prompt=consent` to get a refresh token from a Google MCP server, or `&audience=https://api.cymbal.com/v1/`. |
| **Token URL** | Endpoint used to exchange the authorization code for an access token, for example `https://mcp.cymbal.com/token`. |
| **Client ID** | Identifier of the OAuth app registered in your identity provider. |
| **Client Secret** | Confidential key of that OAuth app. |
| **Scopes** | Space-separated list, for example for Box `root_readwrite manage_managed_users manage_groups`; must be sufficient to sign in and use the enabled actions; a common scope is `offline_access`. |
| **Enable PKCE Support** | Optional. Enables PKCE (RFC 7636). |
| **Use HTTP Basic Authentication** | Optional. Selected by default. Sends the client ID and client secret in the HTTP `Authorization` header instead of the token request body. |

### Configuration fields

| Name | Description |
|---|---|
| **Route egress through Agent Gateway** | Optional: To route outbound traffic through Agent Gateway, select the **Route egress through Agent Gateway** checkbox. Select this option for either of the following scenarios: **Private network hosting**: You host your custom MCP server privately inside a VPC network. **Static IP egress**: You host your custom MCP server externally (such as on-premises or with a third-party provider) and require incoming requests to originate from reserved static IP addresses. Routing traffic through Agent Gateway into your VPC network lets you egress traffic through a gateway with fixed IP addresses, so you can configure IP-based firewall allowlists on your external server. Note: This setting only routes outbound requests for your custom MCP server (including tool calls, **Reload custom actions** `initialize` and `tools/list` discovery requests, and OAuth 2.0 token exchange and refresh requests) through Agent Gateway. Other traffic, such as AI model processing and document search, doesn't pass through the gateway. If you leave this checkbox unselected, Gemini Enterprise sends these requests directly over the public internet. |
| **Engine resource name** | In the **Engine resource name** field, enter the resource name of the engine that egress traffic routes to in the following format: `projects/PROJECT_NUMBER/locations/LOCATION/collections/default_collection/engines/APP_ID` (placeholders under Request placeholders). |
| **MCP Server Description** | Optional: In the **Advanced options** section, in the **MCP Server Description** field, describe what the MCP server does and how users can use it. |
| **Location of your data connector** | In the **Configure your data connector** section, select the **Location of your data connector** from the **Multi-region** field list. |
| **Your data connector name** | In the **Your data connector name** field, enter a name for your data store. |
| **Tag** | Optional: In the **Tag** field, enter a tag to uniquely identify this data connector across versions. This tag is immutable after you create it. |
| **Sensitive data protection policy** | Optional: In the **Sensitive data protection policy** field, enter the resource path of a Sensitive Data Protection content policy to inspect and block sensitive data that Gemini Enterprise retrieves through this data store. Use the following format: `projects/PROJECT_ID/locations/LOCATION/contentPolicies/POLICY_ID`. On this page the format is written `projects/POLICY_PROJECT_ID/locations/POLICY_LOCATION/contentPolicies/POLICY_ID` (see Request placeholders), so that they are not mixed up with `PROJECT_ID` of the engines list call and `LOCATION` of the app. |

### Tool annotations

| Name | Description |
|---|---|
| `readOnlyHint` | Add this annotation to your tool definition if the operation is non-destructive and only reads data. The tool execution bypasses user confirmation. |
| `destructiveHint` | Explicitly use this annotation if the tool modifies data. This maintains the default confirmation behavior. |

## Notes

- Preview: subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- By default no tools or actions are enabled. When you connect, all tools are imported and shown as actions; enable up to 100 at a time: open the data store, click **Actions > Reload custom actions** (performs a `tools/list` call), select the actions and click **Enable actions**. Reload after changing annotations.
- By default all calls to any action require user confirmation, because every operation is assumed to be potentially destructive. `readOnlyHint` skips it; only use it for genuinely read-only tools.
- Actions chosen by the model run against your own MCP server and can change data there; enable only the actions that users need.
- Verify the data store state: it moves from `Creating` to `Active` before it is ready.
- By default outbound traffic doesn't route through Agent Gateway unless **Route egress through Agent Gateway** is selected.
- Best practices: keep tool descriptions and schemas concise; use pagination or asynchronous polling (start-job tool returning a job ID plus a polling tool) for long-running operations; to get a refresh token, the source names the `offline_access` scope ("which lets the app request a refresh token") and, in **Authorization URL Parameters**, `&access_type=offline&prompt=consent` as the example for a Google MCP server ("for providers that require it"); whether a refresh token is issued depends on your identity provider; turn off unused or unhealthy actions and data stores.
- Next steps in the source: enable Model Armor, create or use a custom agent, configure citations for custom MCP data stores.
- This is Gemini Enterprise's custom MCP data store (a Gemini Enterprise connector); it does not describe the Model Context Protocol itself or Claude Code MCP configuration.
- The Python snippet from the source is a decorator without a function, so it is tagged `text`.
- The source also shows Console steps.
- Source inconsistency (global host): for `ENDPOINT_LOCATION` = `global`, the Gemini Enterprise pages on app IAM policies and ADK / A2A agent registration show example commands with `https://global-discoveryengine.googleapis.com/...`, while the streamAssist page says "If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)." The `discoveryengine` `v1` / `v1beta` / `v1alpha` Discovery documents give the `rootUrl` `https://discoveryengine.googleapis.com/`. Those pages keep both forms as written; this page's engines list command uses `ENDPOINT_HOST` with the bare host for `global` (see the paragraph before the command). The host prefix (`ENDPOINT_LOCATION`, `LOCATION` or here `ENDPOINT_HOST`) sets only the hostname; the `locations/...` segment of the resource path is a separate value.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the source defines `PROJECT_NUMBER` as "Your Google Cloud project number." in the engine resource name and "the number of your Google Cloud project." in the list call, and for the service agent says "Replace `PROJECT_NUMBER` with the project number of the Google Cloud project that hosts your Gemini Enterprise app."; the table uses that last wording for all three. The source writes the content policy format as `projects/PROJECT_ID/locations/LOCATION/contentPolicies/POLICY_ID` without defining those names; they are renamed `POLICY_PROJECT_ID` and `POLICY_LOCATION` because on this page `PROJECT_ID` is the quota project of the list call and `LOCATION` the app's location.
- Adapted from the official docs: the source lists the engines with `curl -s ... | jq -r '.engines[]? | ...'`. On an HTTP error such as 403, `.engines[]?` yields nothing for the error body and `-s` hides curl's message, so nothing is printed. The command here formats the list only on success and otherwise prints the API error body to standard error and exits non-zero.
- Adapted from the official docs: the console procedure keeps the source's steps 1-6, 10-12 and 15 as written (with the step-15 note) and shortens steps 7-9, 13 and 14 to the field names (step 8 states the **MCP Server URL** once for both authentication options, which the source gives in the OAuth 2.0 field table and as the first sub-step of **No authentication**, and adds the link to the Cloud Run header section of this page), whose details are in this page's configuration and OAuth 2.0 field lists; the source numbers the last step 15 because it lists Tag and the content policy as two steps (13 and 14).
- Not in the official docs: the source lists the OAuth client registration (redirect URL, scopes, `client_id` and `client_secret`) among the prerequisites without a condition; its steps use these values only for the **OAuth 2.0** option ("Select this option to add authentication."), while **No authentication** asks only for the **MCP Server URL**, so the prerequisite is marked as OAuth 2.0 only.
- Adapted from the official docs: the Configuration fields table gives the source's descriptions of the console steps 7, 9 and 11-14 (with the note of step 7, its two scenario bullets and its engine-name format block joined into the cells, and without the links), and the Tool annotations table its two annotation bullets; the `POLICY_*` names in the policy format are this page's, the source writes `projects/PROJECT_ID/locations/LOCATION/contentPolicies/POLICY_ID`.
- Not in the official docs: the `Authorization` header line limits the user's OAuth token to the **OAuth 2.0** option and separates it from the service agent's `X-Serverless-Authorization` ID token; the source's header descriptions are kept as written.
- Not in the official docs: the sentence after the `engines.list` command says that one call returns all engines, because the `discoveryengine` Discovery documents (`v1`, `v1beta`, `v1alpha`) mark its paging fields "Not supported."; the source does not mention paging.
- Not in the official docs: the three `.run.app` mentions add that `.run.app` is the host name of the default Cloud Run URL and that the field takes the full HTTPS URL including the MCP path (such as `/mcp`); the source's sentences ("enter your default service URL ending in `.run.app`", "The URL often ends with `/mcp`") are kept as written.
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/override-constraint-for-custom-mcp-data-stores (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Not in the official docs: the organization policy prerequisite adds when to change the constraint (only if the effective policy for the project blocks custom MCP), at which scope (the project) and how to see the effective policy (`gcloud org-policies describe CONSTRAINT --project=PROJECT_ID --effective`, from the gcloud CLI 593.0.0 help); the constraint ID is not given on the official pages.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta (revision 20261106; retrieved 2026-11-14)
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/docs/quotas/set-quota-project (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/set-up-custom-mcp-server (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/set-up-vpc-custom-mcp-server (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/cmek (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-streamassist (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [create-data-store.md](./create-data-store.md)
- [introduction-to-connectors-and-data-stores.md](./introduction-to-connectors-and-data-stores.md)
