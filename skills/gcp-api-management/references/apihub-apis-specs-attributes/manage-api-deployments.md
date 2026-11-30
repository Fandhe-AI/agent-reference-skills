---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-api-deployments
---

# Manage API deployments in API hub

Create, link, list, get, edit, unlink and delete deployment entities in API hub. After you create a deployment, you link it to one or more API versions. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Create a deployment

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
  curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" -d '{
  "display_name": "DISPLAY_NAME",
  "description": "DESCRIPTION",
  "deployment_type": {
    "enum_values": {
      "values": [
        {
          "id": "DEPLOYMENT_TYPE"
        }
      ]
    }
  },
  "resource_uri": "RESOURCE_URI",
  "endpoints": [
    "ENDPOINT"
  ]
}' 'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/deployments?deployment_id=DEPLOYMENT_ID'
```

### Link a deployment to a version

Adapted (not in the official docs): added the `\` continuation, `-d` and the required `updateMask=deployments`, removed the `Bearer:` colon, and wrote `deployments` as an array with one element per deployment resource name (as the unlink example and the Discovery document do).

```bash
curl -X PATCH "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_NAME/versions/VERSION_ID?updateMask=deployments" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" \
  -d '{
    "deployments": [
      "DEPLOYMENT_NAME_1",
      "DEPLOYMENT_NAME_2"
    ]
  }'
```

### List deployments

Adapted (not in the official docs): added the missing `\` line continuation and removed the stray colon in `Bearer:`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/deployments" \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"
```

### Get deployment details

Adapted (not in the official docs): added the missing `\` line continuation and removed the stray colon in `Bearer:`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/deployments/DEPLOYMENT_ID" \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"
```

### Edit a deployment

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
  curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" -d '{
  "name": "projects/HUB_PROJECT/locations/HUB_LOCATION/deployments/DEPLOYMENT_ID",
  "display_name" : "DISPLAY_NAME",
  "description":"DESCRIPTION",
  "endpoints": ["ENDPOINT"]
  } ' -X PATCH 'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/deployments/DEPLOYMENT_ID?update_mask=display_name,description,endpoints'
```

### Unlink a deployment from an API version

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
  curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" -d '{
  "deployments": [
    "DEPLOYMENT_NAME",
    "DEPLOYMENT_NAME"
  ]
}' -X PATCH 'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_NAME/versions/VERSION_ID?update_mask=deployments'
```

### Delete a deployment

Adapted (not in the official docs): added the missing `\` line continuation and removed the stray colon in `Bearer:`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/deployments/DEPLOYMENT_ID" \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" -X DELETE -H "Content-Type: application/json"
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `DISPLAY_NAME` | Required. The display name of the deployment. |
| `DESCRIPTION` | Optional. |
| `DEPLOYMENT_TYPE` | Required. Possible values are defined in a system attribute; modify them in manage-attributes (Deployment Type). |
| `RESOURCE_URI` | Required. The unique URI that identifies the deployed API resource. For deployments on Apigee the best practice is `organizations/([^/]+)/environments/([^/]+)/apis/([^/]+)`. |
| `ENDPOINT` | Required. Endpoints at which the deployment listens for API requests: complete URIs, hostnames or IP addresses. |
| `DEPLOYMENT_ID` | Optional on create (system-generated if omitted). 4-500 characters; letters, digits and hyphens. Last part of `projects/PROJECT/locations/LOCATION/deployments/DEPLOYMENT_ID`. |
| `HUB_PROJECT`, `HUB_LOCATION` | The API hub host project and its location. |
| `API_NAME`, `VERSION_ID` | The API and the version to edit. |
| `DEPLOYMENT_NAME_1`, `DEPLOYMENT_NAME_2` | In the link request: the fully qualified resource name of each deployment, one array element per deployment, for example `"projects/myproject/locations/us-central1/deployments/mydeployment-1"` and `"projects/myproject/locations/us-central1/deployments/mydeployment-2"`. The request replaces the version's list of linked deployments, so include the deployments that are already linked and should stay linked (see Notes). |
| `DEPLOYMENT_NAME` | In the unlink request: the deployment names that remain linked with the version. |

### Other Console fields

| Field | Description |
|-------|-------------|
| Environment | Maps to the system-defined environment attribute. |
| Documentation | Link beginning with `https://` or `http://`. |
| SLO | Maps to the SLO system-defined attribute. |
| Management URL | Maps to the `management_url` system-defined attribute (monitoring dashboard, playbook, admin console). |
| Source project / Source environment | Where the deployment is created. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-api-deployments (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Unlink from an API by unlinking from all of its versions. Unlinking and deleting remove the deployment from the list and from attribute filters; unlink the deployment from all APIs and versions before deleting it. Try deletes in a disposable project first.
- Corrected from the official docs: the link block was `curl "..." -H "Authorization: Bearer: ..." -X PATCH ... '{ "deployments": "DEPLOYMENTS" }'` (no `-d`, string value, no update mask); the added query parameter uses the Discovery name `updateMask` (the source's unlink example writes `?update_mask=deployments`).
- Corrected from the official docs: the list, get and delete blocks were written as `curl "https://apihub.googleapis.com/..."` followed by `-H "Authorization: Bearer: $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"` (or `-X DELETE`) on the next line, with no `\` and a colon after `Bearer`.
- Source inconsistency: the unlink section says "use the Patch deployment API" but the example patches the API version (`.../apis/API_NAME/versions/VERSION_ID?update_mask=deployments`); its text describes `DEPLOYMENT_NAMES` while the code uses `DEPLOYMENT_NAME`. The list must not contain the deployment to be unlinked.
- Source inconsistency: the edit text lists `DEPLOYMENT_ATTRIBUTES` and `UPDATE_MASK` placeholders that the code does not use (it hard-codes `update_mask=display_name,description,endpoints`).
- The source also shows the Console steps.
- The source writes the query parameters as `deployment_id` and `update_mask`; the Discovery document names them `deploymentId` and `updateMask`.
- ID characters: the Discovery document's `deploymentId` parameter (`projects.locations.deployments.create`) says "This value should be 4-500 characters, and valid characters are /a-z[0-9]-_/."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `deployment_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/apihub_service.proto`) says "This value should be 4-500 characters, and valid characters are `/[a-z][A-Z][0-9]-_/`.", so uppercase letters are allowed. Source inconsistency: the source above says "letters, digits and hyphens", without `_`, which the proto comment includes.
- Adapted from the official docs: the URLs that contain `?` are quoted; the source leaves them unquoted, and zsh (the macOS default shell) treats an unquoted `?` as a glob pattern and stops with `no matches found`.
- Corrected from the official docs: the source describes `DEPLOYMENTS` as "The fully qualified resource name of one or more deployments" with the example `"projects/myproject/locations/us-central1/deployments/mydeployment-1, projects/myproject/locations/us-central1/deployments/mydeployment-2"`, a single comma-joined string. In the Discovery document `GoogleCloudApihubV1Version.deployments` is an array whose items are resource names of the format `projects/{project}/locations/{location}/deployments/{deployment}`, so each deployment is a separate array element.
- The patch with `updateMask=deployments` sets the whole list: the source's unlink section sends "the comma-separated list of deployment names that should remain linked with the version. The name of the deployment that is to be unlinked should **NOT** be present in this list." When linking, list the deployments already linked to the version as well as the new ones (get the version first to read its `deployments`).

## Related

- [manage-versions.md](./manage-versions.md)
- [manage-attributes.md](./manage-attributes.md)
- [attach-manage-tags.md](./attach-manage-tags.md)
