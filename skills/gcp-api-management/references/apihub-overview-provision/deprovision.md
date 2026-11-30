---
source: https://docs.cloud.google.com/apigee/docs/apihub/deprovision
---

# Deprovision an API hub instance

Deprovisioning removes all associated API hub resources, including APIs, versions and deployments, and any Apigee organizations (with no Apigee instances) from the project. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### Look up the instance

Adapted (not in the official docs): the missing `\` continuation after `curl --location` is restored and the `Authorization` header uses double quotes so `$(gcloud auth print-access-token)` expands.

```bash
curl --location \
  'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/apiHubInstances:lookup' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)"
```

Output:

```json
{
  "apiHubInstance": {
      "name": "projects/PROJECT_ID/locations/LOCATION/apiHubInstances/INSTANCE_ID",
      "createTime": "2024-05-10T06:22:43.790772Z",
      "updateTime": "2024-05-10T06:22:44.657220Z",
      "state": "ACTIVE",
      "config": {
          "cmekKeyName": "projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING_ID/cryptoKeys/KEY_ID",
          "vertexLocation": "VERTEX_LOCATION",
          "encryptionType": "CMEK"
      }
  }
}
```

### Delete the instance

Adapted (not in the official docs): the missing `\` continuations are restored and the `Authorization` header uses double quotes so `$(gcloud auth print-access-token)` expands.

```bash
curl --location --request DELETE \
  'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/apiHubInstances/INSTANCE_ID' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)"
```

Output (long-running operation):

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
      "@type": "type.googleapis.com/google.cloud.apihub.v1.OperationMetadata",
      "createTime": "2025-03-28T07:41:23.020949825Z",
      "target": "projects/PROJECT_ID/locations/LOCATION/apiHubInstances/INSTANCE_ID",
      "verb": "delete",
      "requestedCancellation": false,
      "apiVersion": "v1"
  },
  "done": false
}
```

### Check the deletion status

Adapted (not in the official docs): the missing `\` continuation is restored and the `Authorization` header uses double quotes so `$(gcloud auth print-access-token)` expands.

```bash
curl --location \
  'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)"
```

The API returns `"done": true` when the deletion is complete.

## Options / Props

### Prerequisites

| Requirement |
|---|
| `roles/apihub.admin` (Cloud API Hub Admin) on the project. |
| `roles/apihub.provisioningAdmin` on the default service account. |
| All plugin instances deleted from API hub. |
| With Apigee: all Apigee instances deleted (an active Apigee instance blocks deprovisioning). |
| The instance state must be `ACTIVE`. |

## Notes

- Corrected from the official docs: the source's curl commands break after `curl --location ` / `curl --location --request DELETE ` and put the header in single quotes (`'Authorization: Bearer $(gcloud auth print-access-token)'`), which prevents the command substitution.
- Irreversible (source): "Deprovisioning an API hub instance deletes only the API hub data associated with the instance. Any associated **Apigee organizations** (with no Apigee instances) are also deleted. This action can't be undone." Once deprovisioned you can provision again, but you must wait **7 days**. Try it in a disposable project first.
- Source: to exclude Apigee Gateway proxy data without deprovisioning, detach the gateway under **Settings > Project Association**; this deletes all existing Apigee Gateway data from API hub and stops syncing proxy data.
- The source also shows the Console steps (**Settings > Actions > Deprovision API hub**, type `deprovision`).
- Corrected from the official docs: the prerequisites write `roles/apiHub.admin`. The IAM roles and permissions reference lists "Cloud API Hub Admin (`roles/apihub.admin`)" (https://docs.cloud.google.com/iam/docs/roles-permissions/apihub, retrieved 2026-11-14), and the API hub IAM roles page (`iam-roles.md`) writes `roles/apihub.admin`.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/deprovision (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [provision-cli.md](./provision-cli.md)
- [provision-terraform.md](./provision-terraform.md)
- [manage-project-associations.md](./manage-project-associations.md)
