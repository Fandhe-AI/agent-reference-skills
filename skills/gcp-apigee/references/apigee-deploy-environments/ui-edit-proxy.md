---
source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/ui-edit-proxy
---

# Editing an API Proxy

Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). Edit an API proxy in the Apigee UI or with the Apigee API: configure policies, proxy endpoints, target endpoints and integration endpoints, add or remove flow hooks, and deploy. Changes can be saved without a new revision, or saved as a new revision for deployment.

## Signature / Usage

### Edit a proxy by importing a bundle (Apigee API)

Issue a `POST` request to:

```text
https://apigee.googleapis.com/v1/organizations/$ORG/apis
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export TOKEN="$(gcloud auth print-access-token)"
export ORG=ORGANIZATION_NAME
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

### Save options in the UI

| Action | Result |
|--------|--------|
| **Save** | Saves changes on the server without creating a new revision. |
| **Save as new revision** (drop-down next to Save) | Saves and generates a new revision; it is not deployed to the runtime until you deploy it. |

### API parameters

| Parameter | Description |
|-----------|-------------|
| `name` | Proxy name; restrict characters to `A-Za-z0-9._\-$ %`. |
| `action` | Set to `import` to import a configuration bundle, with `Content-type: multipart/form-data` and the bundle file name. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee and Apigee hybrid. Changes cannot be deployed without creating a new revision.
- UI steps: Apigee > Proxy development > API proxies, select the proxy, open the **Develop** tab (for example the **+** next to **Policies** to add a policy). The source also shows these Console steps.
- The source describes the API edit with the same `apis` create method (`apis.create`) as proxy creation: importing a bundle for the existing name. See ui-create-proxy.md.
- Suspected error left as written: the edit example response shows `"revision": "1"`, identical to the create example.
- Source inconsistency: the source restricts the API `name` to "the characters used in the name to the following: `A-Za-z0-9._\-$ %`"; the Apigee API Discovery document (`organizations.apis.create`, parameter `name`) says "Name of the API proxy. Restrict the characters used to: A-Za-z0-9._-".
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/ui-edit-proxy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [ui-create-proxy.md](./ui-create-proxy.md)
- [ui-deploy-new.md](./ui-deploy-new.md)
- [ui-deploy-overview.md](./ui-deploy-overview.md)
