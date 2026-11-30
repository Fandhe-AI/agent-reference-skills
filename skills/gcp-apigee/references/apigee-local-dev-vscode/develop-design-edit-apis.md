---
source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/develop-design-edit-apis
---

# Design and edit APIs in Cloud Code (API hub specs and mock servers)

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It explains how to design and edit APIs in Apigee in Cloud Code: create or edit OpenAPI specs (locally or from API hub), save them as API proxy bundles, publish them to API hub, and test them with a local or remote mock server. Complete the setup first, including the API hub roles.

## Signature / Usage

### Design APIs

- Create an Apigee API proxy as in the tutorial "Create an API proxy".
- Create an API hub API by clicking the plus icon in the row for your API hub host; this opens a spec editing window and a Swagger panel for the new spec, and lets you publish the API to API hub.
- You can also use Gemini Code Assist chat to create an OpenAPI specification and copy it into Apigee, for example with a prompt like `Create an OpenAPI spec for an API that lets customers schedule appointments with a dental office.`

### Edit APIs

Edit an API spec from API hub: select the project that has the API hub catalog, expand the **API Hub** tree in the Apigee section and select the API and version. Edit a local spec by opening the file in Cloud Code; if you created an Apigee proxy bundle from the spec, click the API proxy name under **apiproxies**. Changes can be published to API hub or saved as an Apigee API proxy bundle.

### Save as an API proxy bundle

Click **Create API proxy bundle** in the Swagger panel, name the API proxy, and find it under **apiproxies** in the local workspace.

### Publish to API hub

In the Swagger panel click **Publish to API hub**, complete the form, and click **Publish**. After a short delay the change appears in the **API Hub** tree.

### Use the local mock server

Select the local mock server in the **Servers** dropdown, open a path in the Swagger panel, click **Try it out**, fill request parameters and click **Execute**.

### Deploy a remote mock server

Select **Deploy mock server** in the Swagger panel, register the API in API hub if prompted, then set **Server Name**, **Secure Server**, **Service Account** (empty uses the default service account) and whether to add the server URL to the API spec; click **Create**. Creation takes several minutes (watch the Cloud Code **OUTPUT** panel). To share it, give other users the invoker role for the deployed Cloud Run service; to manage it, open the API in Apigee API hub and use the deployment **Resource URL**. You can also submit requests with `curl` using the address and port from the **Servers** dropdown.

```bash
gcloud apihub apis create --api=my-api --display-name="My API" \
    --project=my-project --location=us-central1
```

## Options / Props

### Publish to API hub form

| Field | Required | Description |
|-------|----------|-------------|
| API Display Name | Required | Name of the API, visible to other developers. |
| API Description | Optional | Description for internal / developer reference. |
| API Owner Name | Optional | Name of the API owner. |
| API Owner Email | Optional | The owner's email address. |
| API Version | Required | The API version. |
| Lifecycle Stage | Optional | Select a stage from the list. |

### Local and remote mock servers

| Item | Local mock server | Remote mock server |
|------|-------------------|--------------------|
| Setup | Installed and available by default; no setup or management and no costs. | You set up and manage it; creates a Cloud Run service, builds a container image with Cloud Build and uploads it to Artifact Registry in your project. |
| Scope | Usable only during the current session by the current user. | Persistent; can be shared with others in your organization. |
| Limits | Does not work in Cloud Shell Editor or Cloud Workstations; might not work correctly with VS Code Remote Explorer. | Only for APIs registered in API hub; does not update automatically after deployment, so add it after the API is fully created. |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/create (gcloud 593.0.0 help); the page's own steps are Console / Swagger panel steps (the source also shows these Console steps and screenshots), and registering an API in API hub is the matching command-line task.
- Important: you are responsible for any resulting costs and maintenance on the remote mock server after creation, and for deleting it once it is no longer needed or in use. Try it in a disposable project first.
- Important: do not create multiple remote mock servers with the same name, even though the user interface does not prevent it at this time.
- Specs generated or iterated with Gemini Code Assist do not incorporate enterprise context from your API hub.
- A remote mock server can use the default service account or a more restricted one you provide.
- Distance line: API hub itself (registering APIs, roles) is covered by `gcp-api-management`; Cloud Run, Cloud Build and Artifact Registry are covered by `gcp-run` and `gcp-devops`; Gemini Code Assist by `gcp-agent-platform`.
- Deprecated: the Gemini deprecations page (https://docs.cloud.google.com/gemini/docs/deprecations/features, retrieved 2026-11-21) says "After October 9, 2026, you can no longer purchase new Gemini Code Assist Standard or Enterprise subscriptions." The Gemini Code Assist tips on this page are kept as in the source.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/develop-design-edit-apis (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [develop-apiproxies.md](./develop-apiproxies.md)
