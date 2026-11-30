---
source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-delete-private-cloud
---

# Delete, restore and permanently delete a private cloud

Deleting a private cloud deletes the entire private cloud, including all of its nodes, virtual machines, management VLANs and subnets, workload subnets, all user data stored on the private cloud and all external access rules. Deletion happens in two stages: a seven-day soft deletion that you can cancel, then permanent deletion. Back up any data you want to keep to another private cloud, Google Cloud storage, or on-premises or other storage before you start.

## Signature / Usage

### Delete a private cloud (start soft deletion)

If you want your workload network IP CIDRs to be available right away, shut down all your VMs in your private cloud before starting the deletion.

Adapted (not in the official docs): removed the `[` `]` optional-argument brackets around `--delay-hours`, which a shell would read literally.

```bash
gcloud vmware private-clouds delete PRIVATE_CLOUD_ID \
   --location=ZONE --delay-hours=HOURS
```

- `PRIVATE_CLOUD_ID`: the private cloud ID for this request
- `ZONE`: the zone for this private cloud
- `HOURS`: the number of hours to delay this request. The default is 3 hours; you can set 0 to 8 hours. 0 means the deletion request starts immediately.

Adapted (not in the official docs): the official URL was `privateClouds?privateCloudId=PRIVATE_CLOUD_ID&mps;delayHours=HOUR`, which is not the delete method path in the Discovery document (`v1/{+name}` with a `delayHours` query parameter); the URL is quoted.

```bash
curl -X DELETE -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json; charset=utf-8" "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID?delayHours=HOUR"
```

### Cancel deletion during the soft-deletion period

```bash
gcloud vmware private-clouds undelete PRIVATE_CLOUD_ID \
   --location=ZONE
```

Adapted (not in the official docs): the official URL was `privateClouds?privateCloudId=PRIVATE_CLOUD_ID:undelete`; the Discovery document defines `undelete` on `v1/{+name}:undelete`.

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json; charset=utf-8" "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID:undelete"
```

### Permanently delete a soft-deleted private cloud now

```bash
gcloud vmware private-clouds delete-now PRIVATE_CLOUD_ID \
   --location=ZONE
```

```bash
curl -X POST -H "Authorization: Bearer TOKEN"  -H "Content-Type: application/json; charset=utf-8" https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID:privateCloudDeletionNow
```

`TOKEN` is the authorization token for the request.

## Options / Props

### Deletion stages

| Stage | What happens |
|---|---|
| Soft deletion (seven days) | Billing stops immediately. All connectivity to NSX segments and workloads is severed. Access to the private cloud's user interface and API is disabled. External IP addresses are disabled. The private cloud's configuration and data are preserved and your VMs continue to run. You can restore the private cloud to its previous state. |
| Permanent deletion | After seven days, the private cloud and its resources are permanently deleted. |

### Limits and permissions

| Item | Value |
|---|---|
| Delay before deletion, Console | 1 to 8 hours; you can cancel within that period by clicking **Cancel** |
| Delay before deletion, gcloud / API | 0 to 8 hours, default 3; 0 starts the deletion request immediately |
| Soft-deletion period | Seven days |
| Accelerated permanent deletion | Privileged Access Manager entitlement granting a role with `vmwareengine.privateClouds.deleteNow`, for example `roles/vmwareengine.vmwareenginePrivilegedUser`; or contact support |
| State required for `delete-now` | `Temporarily deleted` (Console) / soft-deleted |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-delete-private-cloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Irreversible: after the seven-day soft-deletion period "the private cloud and its resources are permanently deleted". `delete-now` removes the private cloud and its resources permanently. Try deletion in a disposable project first.
- Source inconsistency: the Console accepts a delay of 1-8 hours, while gcloud and the API accept 0-8 hours with a default of 3.
- Adapted from the official docs: the gcloud delete command was written `--location=ZONE [--delay-hours=HOURS]`; the brackets mark an optional flag and are not typed.
- Corrected from the official docs: the delete URL `privateClouds?privateCloudId=PRIVATE_CLOUD_ID&mps;delayHours=HOUR` and the undelete URL `privateClouds?privateCloudId=PRIVATE_CLOUD_ID:undelete`.
- Accelerating deletion uses Privileged Access Manager: you need an entitlement that defines the roles you can request, who can request them and who approves; a grant needs a justification and approval and is valid for a specified duration (see the Privileged Access Manager overview and "Request and manage grants" in the IAM docs; `gcp-foundation` covers IAM in general).
- The source also shows the Console steps, the gcloud / API / Python setup steps (the setup curl example puts escaped quotes around the token, so it is not reproduced) and two Python samples (`delete_private_cloud`, which sets `request.force = True` for a cascading delete, and `cancel_private_cloud_deletion`).
- Source inconsistency: the source names the permission `vmwareengine.privateClouds.deleteNow`; the IAM roles and permissions reference (https://docs.cloud.google.com/iam/docs/roles-permissions/vmwareengine, retrieved 2026-11-14) lists `vmwareengine.privateClouds.privateCloudDeletionNow` in VMware Engine Service Privileged User (`roles/vmwareengine.vmwareenginePrivilegedUser`), matching the `privateClouds.privateCloudDeletionNow` method in the Discovery document.

## Related

- [manage-stretched-private-cloud.md](./manage-stretched-private-cloud.md)
- [elevate-privilege.md](./elevate-privilege.md)
