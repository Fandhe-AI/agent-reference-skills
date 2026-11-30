---
source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/develop-sharedflows
---

# Develop shared flows and manage resources in Cloud Code

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). A shared flow combines policies and resources that can be consumed from multiple API proxies and from other shared flows. It is like a proxy but has no endpoint, and it can be used only from an API proxy or shared flow in the same organization. This page merges the "develop shared flows" and "manage resources" pages.

## Signature / Usage

### Create a shared flow

Position the cursor over the **sharedflows** folder and click create, or select **Cloud Code: Create Apigee shared flow bundle**. Enter a unique name at the prompt. The folder is structured as the shared flow bundle directory structure.

### Upload a shared flow bundle

Click the upload icon on **sharedflows** or select **Cloud Code: Import Apigee shared flow bundle**, select the bundle and click **Import shared flow**. By default the zip file name minus its extension is the shared flow name; if it is not unique you are prompted for a unique name.

### Use a shared flow

Call a shared flow with the FlowCallout policy, or attach it to a flow hook to run it before a proxy or target request or after a proxy or target response. Flow hooks are configured in the environment's `flowhooks.json`:

```json
{
  "PreProxyFlowHook": {
    "continueOnError": true,
    "sharedFlow": "mysharedflow",
    "description": "Shared enforced before a proxy endpoint executes."
  }
}
```

### Create a resource

Resources are the files that implement code or configuration executed by a policy. Create them at the API proxy, shared flow or environment level:

- API proxy: `apiproxy-name` bundle, `apiproxy-name/apiproxy` or `apiproxy-name/apiproxy/resources`.
- Shared flow: `sharedflow-name` bundle, `sharedflow-name/sharedflowbundle` or `.../resources`.
- Environment: the `env-name` folder or `env-name/resources`.

Click create and select **Create resource**, select the resource type, and enter a unique name without a file extension (it is appended from the resource type). Edit the file and save.

### Import a resource

Click the upload icon on `apiproxy-name/apiproxy`, `sharedflow-name/sharedflowbundle`, `env-name` or the matching `resources` folder. Select the resource type (for JAR files select **javacallout jar**), choose the local file, click **Import** and enter a unique name without an extension.

## Notes

- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/deploy-environment (the `flowhooks.json` example that attaches `mysharedflow` to `PreProxyFlowHook`).
- Apigee does not validate the dependencies between shared flows and API proxies at deploy time. If the FlowCallout policy in an API proxy references a shared flow that does not exist or is not deployed, deployment still succeeds. When Apigee checks the dependency at runtime and validation fails, it throws an API proxy error with a `500` HTTP status code.
- JAR files cannot be created in the editor; they must be imported.
- How a policy accesses a resource depends on the resource type; see the policy reference for the resource type.
- A flow hook attaches a shared flow for every proxy deployed to the environment (see `deploy-environment.md`).
- The source also shows the Console / UI click-paths and screenshots.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/develop-sharedflows (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/manage-resources (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [develop-apiproxies.md](./develop-apiproxies.md)
- [deploy-environment.md](./deploy-environment.md)
