---
source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/ui-create-proxy
---

# Creating an API Proxy

Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). Create an API proxy in the Apigee UI wizard (for example template **Reverse proxy (Most common)**, or **LLM**) or with the Apigee API by importing a configuration bundle.

## Signature / Usage

### Create a proxy (Apigee API)

Issue a `POST` request to:

```text
https://apigee.googleapis.com/v1/organizations/$ORG/apis
```

Import a configuration bundle (`helloworld-config.zip`) from the local file system:

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/apis?name=helloworld&action=import" \
  -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-type: multipart/form-data" \
  -F "file=@helloworld-config.zip"
```

Example response:

```json
{
  "basepaths": [
    "/helloworld"
  ],
  "configurationVersion": {
    "majorVersion": 4
  },
  "createdAt": "1559145292799",
  "displayName": "helloworld",
  "entityMetaDataAsProperties": {
    "bundle_type": "zip",
    "subType": "Proxy",
    "lastModifiedAt": "1559145292799",
    "createdAt": "1559145292799"
  },
  "lastModifiedAt": "1559145292799",
  "name": "helloworld",
  "policies": [
    "verify-api-key",
    "remove-query-param-apikey",
    "OAuth-v20-1"
  ],
  "proxies": [
    "default"
  ],
  "proxyEndpoints": [
    "default"
  ],
  "resourceFiles": {},
  "targetEndpoints": [
    "default"
  ],
  "targets": [
    "default"
  ],
  "type": "Application",
  "revision": "1",
  "description": "Hello world"
}
```

## Options / Props

### API proxy primary fields

| Field | Description |
|-------|-------------|
| API proxy name | Alphanumeric characters, dash (-) or underscore (_). Must not match the name of any API proxy in the organization that can be deployed to an environment with Proxy deployment enabled. |
| API proxy base path | URI fragment after `http://[host]` or `https://[host]`; Apigee uses it to match and route requests. Must be unique: two proxies with the same base path cannot be deployed, and editing a deployed proxy to a conflicting base path automatically undeploys it when saved. A single `*` wildcard between two `/` characters (`/*/`) is allowed in each path segment, for example `/team/*/members`, and any number of tokens in the base path can be replaced following this pattern; `/**`, `/something*` and `/*something` are not supported. |
| Description | Optional. |
| Target/Backend target URL | URL (including HTTP or HTTPS) of the backend service. |
| Space | Optional; if Apigee Spaces is enabled, associate the proxy with a Space. |

### API query parameters

| Parameter | Description |
|-----------|-------------|
| `name` | Proxy name; restrict characters to `A-Za-z0-9._\-$ %`. |
| `action` | Set to `import` to import a configuration bundle (with `Content-type: multipart/form-data`). |

## Notes

- Applies to Apigee and Apigee hybrid. In environments enabled for archive deployments you cannot develop proxies with the Apigee UI, API or gcloud; use Apigee in VS Code (see manage-archive-deployments.md).
- UI steps: Apigee > Proxy development > API proxies > **+ Create**. The wizard is **Template** (for a standard reverse proxy, **Reverse proxy (Most common)**; **LLM** fronts a large language model), **Continue**, **Proxy details** (name, for example `myproxy`; base path, which defaults to the name; description; target `https://mocktarget.apigee.net`, an Apigee-hosted service that needs no API key or access token; optional Space), **Continue**, any extra steps of the template (such as **LLM**), then the optional **Deploy** step (environments and service account; for the **LLM** template, skip it until a caller authentication policy is attached) and **Create**. The source also shows these Console steps. If the page shows "Welcome to Apigee API Management", provision the Apigee organization first.
- After creating a proxy, add policies and features, or deploy it (see ui-deploy-new.md).
- Distance: provisioning the organization is covered in `gcp-apigee-ops`.
- Source inconsistency: the source says the UI proxy name takes "alphanumeric characters, dash (-), or underscore (_)" and the API `name` "the characters used in the name to the following: `A-Za-z0-9._\-$ %`"; the Apigee API Discovery document (`organizations.apis.create`, parameter `name`) says "Name of the API proxy. Restrict the characters used to: A-Za-z0-9._-".
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/ui-create-proxy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [ui-edit-proxy.md](./ui-edit-proxy.md)
- [ui-deploy-new.md](./ui-deploy-new.md)
