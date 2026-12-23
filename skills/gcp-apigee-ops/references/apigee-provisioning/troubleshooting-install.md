---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/troubleshooting-install
---

# Troubleshoot Apigee installation and provisioning

Common errors and resolutions when you install and configure Apigee: creating a new instance, creating an organization, and deploying samples. It applies to **Apigee**, but not to **Apigee hybrid**. Apigee Edge is documented separately.

## Signature / Usage

### 401 (UNAUTHENTICATED): renew the token

Your credentials may have timed out. Renew the authorization token:

Adapted (not in the official docs): `AUTH` holds only the access token, as on the CLI provisioning pages, which send it as `-H "Authorization: Bearer $AUTH"`.

```bash
AUTH="$(gcloud auth print-access-token)"
```

### Inspect the long-running operation

Instance, organization and environment provisioning run as long-running operations. If one fails with a generic error, list the operations, then describe the failed one; when `done` is `true`, read the `error` object. With data residency, the API equivalent (`organizations.operations.get`) uses the regional endpoint.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta apigee operations list --organization="${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta apigee operations describe OPERATION_ID --organization="${PROJECT_ID}"
```

### Locked resource: wait, then retry serially

A `400` / `FAILED_PRECONDITION` error with `the resource is locked by another operation` means that another operation is in progress on the organization or instance (common with concurrent Terraform requests). Wait until it finishes, then retry.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta apigee operations list \
  --organization="${PROJECT_ID}" \
  --filter="metadata.state=IN_PROGRESS"
```

### RANGES_EXHAUSTED: request a new peering range

The range of IP addresses initially requested (in the networking step) could not be accommodated (also reported as `couldn't find a free IP space of /22 to launch an instance`). Paid instances with VPC peering each need a dedicated, non-overlapping `/22` and `/28` range, which cannot be changed after the instance is created. Set variables, verify the existing ranges do not overlap with the new one, request a second range and update the peering connection.

```bash
RANGE_NAME_1=YOUR_RANGE_NAME_1
  RANGE_NAME_2=YOUR_RANGE_NAME_2
  NETWORK_NAME=YOUR_NETWORK_NAME
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses list --global --project="${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses describe "${RANGE_NAME_1}" --global --project="${PROJECT_ID}"
```

Adapted (not in the official docs): the continuation backslashes were missing in the source, so each flag line would run as a separate command; they were added. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute addresses create "${RANGE_NAME_2}" \
  --project="${PROJECT_ID}" --global --prefix-length=16 \
  --description="additional peering range for Google services" --network="${NETWORK_NAME}" \
  --purpose=VPC_PEERING
```

The command creates a new range named `$RANGE_NAME_2`. Verify the existing VPC peering details:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud services vpc-peerings list \
           --network="${NETWORK_NAME}" \
           --service=servicenetworking.googleapis.com \
           --project="${PROJECT_ID}"
```

Adapted (not in the official docs): the continuation backslashes were missing in the source; they were added. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud services vpc-peerings update \
  --service=servicenetworking.googleapis.com --network="${NETWORK_NAME}" \
  --ranges="${RANGE_NAME_1},${RANGE_NAME_2}" --project="${PROJECT_ID}"
```

Verify the old and new ranges and the peering details again with the list / describe commands above (the source repeats them, and also runs `gcloud compute addresses describe $RANGE_NAME_2 --global --project=$PROJECT_ID`).

### Organization creation: API not enabled

```text
Apigee API (staging) has not been used in project 59387731598 before or it is disabled.
Enable it by visiting https://console.developers.google.com/apis/api/staging-apigee.sandbox.googleapis.com/overview?project=59387731598 then retry.
If you enabled this API recently, wait a few minutes for the action to propagate to our systems and retry.
```

## Options / Props

### Errors and resolutions

| Error | Context | Cause and resolution |
|---|---|---|
| `401 (UNAUTHENTICATED)` | Creating an instance or organization | Credentials may have timed out; renew the token. |
| `RANGES_EXHAUSTED` | Creating an instance | The requested IP range could not be accommodated; request a new range (see above). |
| API not enabled message | Creating an organization | One or more required APIs are not enabled; enable all APIs listed in the enable-APIs step. |
| `404 (Not Found)` | Creating an organization | Wrong endpoint or URL (use `apigee.googleapis.com` for the API call's domain; for an organization with data residency, use the regional endpoint, see drz-concepts.md), or your project might not yet be provisioned (contact Apigee Sales). |
| `409 (Conflict)` | Creating an organization | `org ORG_NAME already associated with another project` or `ALREADY_EXISTS`: the project is already bound to an organization (active, soft-deleted paid one still in retention, or an expired evaluation one). The organization name must match the project ID. To check for an active organization, run `gcloud apigee organizations list` or call `organizations.get` (`GET https://apigee.googleapis.com/v1/organizations/ORG_NAME`); `list` doesn't return soft-deleted organizations during the retention period. To restore, permanently delete, or recreate one, see [Recover or recreate a soft-deleted or expired evaluation organization](https://docs.cloud.google.com/apigee/docs/api-platform/get-started/troubleshooting-install#recover-org). |
| `'global' violates constraint 'constraints/gcp.resourceLocations' on the resource 'projects/PROJECT_ID'` | Creating an organization | The project inherits an organization policy that restricts resource locations and excludes `global`, and the Apigee control plane is global by default. Provision with [data residency](https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts#drz-org-policy) in a permitted region, or update the `constraints/gcp.resourceLocations` policy to allow `global`. |
| `403 (Permission Denied)` | Checking organization status | The organization may not yet be created; wait another minute and try again. A `403` on first creation can mean one or more APIs are not enabled. |
| `502 (Bad Gateway)` | Deploying a sample proxy | Load balancer not healthy: check load balancer health (a yellow triangle indicates the backend service is unhealthy), check the VMs of your runtime instance, look at the logs, and do a rolling restart of the instance group (**Rolling Restart/Replace**, then **Restart**, which restarts the Envoy instance). |
| Incorrect instance IP | Deploying samples | If you delete and recreate the Apigee instance, its IP changes and can become out of sync with the managed instance group (MIG) template's `ENDPOINT` IP (under **Custom metadata** of the instance template). Change the template IP to match the instance IP (see Changing instance IPs in the Apigee documentation). |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source inconsistency: the source's first `RANGES_EXHAUSTED` command block indents `RANGE_NAME_2` and `NETWORK_NAME` by two spaces; copied as written.
- Corrected from the official docs: the source writes `gcloud compute addresses create $RANGE_NAME_2` and `gcloud services vpc-peerings update` followed by flag lines without `\` continuations; the fixed forms are shown above.
- The `staging` API name and project number in the error message are the source's example; the real message names the Apigee API of your project.
- Creating peering ranges and updating the peering connection alter your VPC network; try them in a disposable project first. The source's `--prefix-length=16` request is copied as written.
- Flags checked against the gcloud 593.0.0 help for `gcloud compute addresses list`, `gcloud compute addresses describe`, `gcloud compute addresses create`, `gcloud services vpc-peerings list` and `gcloud services vpc-peerings update`. VPC and peering are covered by `gcp-networking`.
- Corrected from the official docs: the source renews the token with `AUTH="Authorization: Bearer $(gcloud auth print-access-token)"`, which stores the whole header, while the CLI provisioning pages set `AUTH="$(gcloud auth print-access-token)"` and send `-H "Authorization: Bearer $AUTH"` (see the `apigee-provisioning-cli` category); renewing with the source's form makes those requests send `Bearer Bearer ...`. The bare-token form is shown.
- Adapted from the official docs: the `404` row adds the data residency regional endpoint (`CONTROL_PLANE_LOCATION-apigee.googleapis.com` or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com`, https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts, retrieved 2026-11-30); the source names only `apigee.googleapis.com`.
- The source also shows Console click-paths for the load balancer and instance group steps.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/troubleshooting-install (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-service-networking.md](./configure-service-networking.md)
- [one-click.md](./one-click.md)
- [accessing-internal-proxies.md](./accessing-internal-proxies.md)
