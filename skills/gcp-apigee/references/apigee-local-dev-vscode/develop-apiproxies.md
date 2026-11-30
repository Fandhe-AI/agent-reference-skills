---
source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/develop-apiproxies
---

# Develop API proxies and attach policies in Cloud Code

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It covers creating and uploading API proxies, managing proxy and target endpoints, and creating and attaching policies with Apigee in Cloud Code for VS Code. It merges the "develop API proxies" and "manage policies" pages. Create a local development workspace first.

## Signature / Usage

### Create an API proxy

Position the cursor over the **apiproxies** folder and click the create icon, or select **Cloud Code: Create Apigee proxy bundle** in the Command Palette. In the **Create proxy** wizard select a type (see Options), answer each prompt (Enter confirms, Esc cancels). The new `apiproxy-name` folder is added under `apiproxies`, structured as the API proxy configuration directory structure.

### Upload an API proxy bundle

Click the import icon on **apiproxies** or select **Cloud Code: Import Apigee proxy bundle**, then select the bundle (structured as the API proxy configuration directory structure). By default the zip file name minus its extension is the API proxy name; if it is not unique you are prompted for a unique name.

### Create a proxy endpoint

Use **Create proxy endpoint** on the `apiproxy-name` bundle, `apiproxy-name/apiproxy`, or the `apiproxy-name/apiproxy/proxies` folder, then answer `Proxy endpoint name`, `API proxy base path` and `Target endpoint` (`no target` or `default`). Before adding multiple proxy endpoints, review "Antipattern: Define multiple ProxyEndpoints in an API proxy".

### Create a target endpoint

Use **Create target endpoint** on the `apiproxy-name` bundle, `apiproxy-name/apiproxy`, or the `apiproxy-name/apiproxy/targets` folder, then choose a type:

- External HTTP(s) target: select **HTTP(s) target**, enter **Target endpoint name** and **Backend target URL**.
- Proxy chaining: select **Proxy chaining**, enter the name, select a locally deployed API proxy and its proxy endpoint.
- Load balanced target: select **Load balanced target** and enter the name; uses target servers defined in the environment.

### Create a policy

Position the cursor over the `apiproxy-name` bundle, `apiproxy-name/apiproxy` or `apiproxy-name/apiproxy/policies` (for a shared flow: `sharedflow-name` bundle, `sharedflow-name/sharedflowbundle` or `.../policies`), click create and select **Create policy**. Select the policy category, enter a unique name, edit the file and save. Create resources if the policy type requires them.

### Attach a policy to a flow

Policies are not executed until attached to a flow by adding a `<Step>` element to the request or response flow in a ProxyEndpoint or TargetEndpoint. The following attaches a QuotaPolicy to the `<PreFlow>` of the ProxyEndpoint:

```xml
<ProxyEndpoint name="default">
  <PreFlow>
    <Request>
      <Step><Name>QuotaPolicy</Name></Step>
    </Request>
  </PreFlow>
  <HTTPProxyConnection>
    <BasePath>/weather</BasePath>
  </HTTPProxyConnection>
  <RouteRule name="default">
    <TargetEndpoint>default</TargetEndpoint>
  </RouteRule>
</ProxyEndpoint>
```

## Options / Props

### API proxy types in the Create proxy wizard

| Type | Description |
|------|-------------|
| `Access token-based authentication` | Adds OAuth 2.0 based authentication. Apigee adds Quota (manage quota), AssignMessage (strip the API key supplied as a query parameter from the request forwarded to the backend) and OAuthV2 (authentication method). |
| `API key-based authentication` | Simple API key verification. Apigee adds Quota, VerifyAPIKey (validate API keys presented by apps) and AssignMessage (strip the API key query parameter from the forwarded request). |
| `Echo request` | Echoes requests. No target / API backend and no authentication; you are not prompted for a backend URL (`Target (Existing API)`) and the default target endpoint configuration is not included. |
| `Simple reverse proxy` | Passes requests to a backend target. No authentication: requests are passed without any security checks. |
| `OpenAPI 3.0 spec` | Create a proxy by loading an existing OpenAPI 3.0 spec. |

### Default configuration files

| Configuration file | Purpose |
|--------------------|---------|
| `proxies/default.xml` | Default proxy endpoint configuration. |
| `targets/default.xml` | Default target endpoint configuration. |
| `impose-quota.xml` | Quota policy to define a default quota. |
| `remove-header-authorization.xml` | AssignMessage policy to remove the `Authorization` header passed for authentication. |
| `remove-query-param-apikey.xml` | AssignMessage policy to remove the `apikey` query parameter passed for authentication. |
| `verify-api-key.xml` | VerifyAPIKey policy to enforce verification of API keys. |
| `verify-oauth-v2-access-token.xml` | OAuthV2 policy to validate OAuth V2 access tokens. |

### Create proxy endpoint prompts

| Field | Description |
|-------|-------------|
| `Proxy endpoint name` | Name used to identify the proxy endpoint. |
| `API proxy base path` | Part of the URL used to make requests to your API; Apigee uses it to match and route incoming requests to the proper API proxy. |
| `Target endpoint` | `no target` or `default`. |

## Notes

- Which of the files above each proxy type includes is shown by check marks in a table in the source; the marks are not present in the retrieved text, so they are not reproduced here.
- A reverse proxy gets a default target endpoint. A proxy created with no backend target gets only the default proxy endpoint. An API proxy does not need a target endpoint: proxy endpoints can call URLs directly, usually through Java or JavaScript.
- A `Simple reverse proxy` and `Echo request` perform no authentication. The source states that requests are passed to the backend without any security checks.
- Apigee in Cloud Code does not validate dependencies; see `develop-sharedflows.md` for the shared flow dependency note.
- The source also shows the Console / UI click-paths and screenshots for these wizards.
- Distance line: policy elements and error codes are covered by the policy reference pages of `gcp-apigee`; endpoint load balancing and target servers are configured in `deploy-environment.md`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/develop-apiproxies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/manage-policies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [develop-sharedflows.md](./develop-sharedflows.md)
- [deploy-environment.md](./deploy-environment.md)
- [manage-apigee-workspace.md](./manage-apigee-workspace.md)
