---
source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/manage-apigee-workspace
---

# Manage the Apigee workspace in Cloud Code

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). Before you develop Apigee APIs locally with Cloud Code you must create a new or open an existing Apigee workspace, which contains the directory structure required for local development. A workspace is either single-repository or multi-repository.

## Signature / Usage

### Create a workspace

1. Click **Create Apigee workspace** in the **Apigee** section, or use the Command Palette entry **Cloud Code: Create Apigee workspace**.
2. Select a single-repository or a multi-repository workspace.
3. Enter a name, choose the directory (a location in your source control repository if you use SCM) and click **Select workspace folder**.

A single-repository workspace creates a set of folders under `your-workspace-location`. A multi-repository workspace creates a file named `your-workspace-location.code-workspace` with the required JSON content.

### Open a workspace

Click **Open Apigee workspace** on the Apigee Explorer **Local development** node, or use **Cloud Code: Open Apigee Workspace**. For a single-repository workspace select the top level folder that contains the `src/main/apigee` folder; for a multi-repository workspace select the `.code-workspace` file. The structure is validated when a workspace is opened.

### Multi-repository workspace file

A multi-repository workspace works like a VS Code multi-root workspace and is a JSON text file with a `.code-workspace` extension. The example contains two API proxies, one shared flow, two environments and one test bundle:

```json
{
  "folders": [
    {
      "name": "authentication-proxy",
      "type": "proxy",
      "path": "/work/quickdemo/multi/authentication-proxy"
    },
    {
      "name": "products-proxy",
      "type": "proxy",
      "path": "/work/quickdemo/multi/products-proxy"
    },
    {
      "name": "SF-threat-protection",
      "type": "sharedflow",
      "path": "/work/quickdemo/multi/SF-threat-protection"
    },
    {
      "name": "dev",
      "type": "environment",
      "path": "/work/quickdemo/multi/dev"
    },
    {
      "name": "test",
      "type": "environment",
      "path": "/work/quickdemo/multi/test"
    },
    {
      "name": "test-products",
      "type": "test",
      "path": "/work/quickdemo/multi/test-products"
    }
  ]
}
```

Edit it with **Edit workspace** on the Apigee Explorer **Local development** node or **Cloud Code: Edit Workspace**.

### Manage folders and files

- Edit: click the file in the Apigee Explorer, edit, then **File > Save**.
- Copy / Rename: right-click and select **Copy** or **Rename**, enter a unique name and press Enter.
- Delete: right-click and select **Delete**; the item is removed from the workspace.
- Refresh (synchronize changes made outside Cloud Code): **Cloud Code: Refresh Apigee Explorer view** or the refresh icon on the Apigee Explorer title bar.

## Options / Props

### Single-repository workspace structure (root `your-workspace-folder/src/main/apigee`)

| Folder | Description |
|--------|-------------|
| `apiproxies` | A separate `apiproxy-name/apiproxy` folder for each API proxy, structured as in the API proxy configuration directory structure. Example: `helloworld/apiproxy`. |
| `environments` | Runtime execution contexts for deployment: API proxy and shared flow deployment definitions, environment-level resources, shared flow hooks, target servers, key stores. |
| `sharedflows` | A separate `sharedflow-name/sharedflowbundle` folder for each shared flow. Example: `mysharedflow/sharedflowbundle`. |
| `tests` | Test resources, such as API products or developers, required to test APIs locally. |

### Multi-repository folder types

| Folder type | Required folder structure |
|-------------|---------------------------|
| `environment` | Environment configuration; the folder name is the environment name. |
| `proxy` | API proxy structure; the folder name is the API proxy name. |
| `sharedflow` | Shared flow structure; the folder name is the shared flow name. |
| `test` | A set of test resources; the folder name is the test resource name. |

## Notes

- When managing a workspace outside Cloud Code, maintain the structure above to avoid validation errors.
- The source also shows the Console / UI click-paths and screenshots for these steps.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/manage-apigee-workspace (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [develop-apiproxies.md](./develop-apiproxies.md)
- [develop-sharedflows.md](./develop-sharedflows.md)
- [deploy-environment.md](./deploy-environment.md)
- [build-test-resources.md](./build-test-resources.md)
