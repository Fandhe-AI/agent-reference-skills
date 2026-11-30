---
source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-elevate-privilege
---

# Elevate privileges: solution user accounts and vSphere permissions

VMware Engine privileges give vCenter users what they need for normal operations; some administrative functions need more. The Google Cloud console integration does not provide the **Elevate privilege** feature, so use a solution user account to configure identity sources, perform user management, delete a distributed port group and create service accounts. When you create a private cloud, VMware Engine also creates solution user accounts with administrative privileges for third-party tools such as VMware Site Recovery Manager (SRM), VMware Cloud Director and Zerto; using one account per application lets you audit each application's actions.

## Signature / Usage

### Get a solution user password (API)

Adapted (not in the official docs): the official block was the bare URL `https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_NAME:showVcenterCredentials?username=USERNAME_ID`; it is written as a `GET` request with the authorization header. The source's gcloud form `gcloud vmware private-clouds vcenter credentials describe ... --username=USERNAME_ID` is left out because the `--username` flag does not exist in the gcloud 593.0.0 help for that command.

```bash
curl -X GET -H "Authorization: Bearer TOKEN" "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_NAME:showVcenterCredentials?username=USERNAME_ID"
```

### Reset a solution user password (API)

Adapted (not in the official docs): the official block was a bare URL followed by the body `{ "username": :"USERNAME_ID" }`, which has a stray colon and is not valid JSON; it is written as a `POST` request with a valid body. The gcloud form with `--username` is left out for the same reason as above.

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json; charset=utf-8" "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_NAME:resetVcenterCredentials" -d '{
  "username": "USERNAME_ID"
}'
```

### Credentials without a solution user (gcloud)

Snippet from the gcloud 593.0.0 help for the default vCenter user:

```bash
gcloud vmware private-clouds vcenter credentials describe \
    --private-cloud=my-private-cloud --location=us-west2-a \
    --project=my-project
```

## Options / Props

### Built-in solution user IDs

| User ID |
|---|
| `solution-user-01@gve.local` |
| `solution-user-02@gve.local` |
| `solution-user-03@gve.local` |
| `solution-user-04@gve.local` |
| `solution-user-05@gve.local` |

### Forbidden actions (VMware Engine reverts them)

| Area | Forbidden actions |
|---|---|
| Cluster | Removing a cluster from vCenter; changing vSphere HA or DRS on a cluster; adding or removing a host from vCenter; creating new Data Centers in VMware Engine; sharing vSAN datastores across two or more clusters |
| Host | Adding or removing datastores on an ESXi host (you can mount a temporary disaster recovery datastore, but SLAs won't apply); uninstalling the vCenter agent; modifying the host configuration or host profiles; placing a host in maintenance mode |
| Network (vCenter) | Deleting the default distributed virtual switch (DVS); removing a host from, importing, reconfiguring or upgrading any DVS setting; deleting or editing the management portgroup |
| Network (NSX Manager) | Adding a new NSX Edge node; changing an existing NSX Edge node |
| Roles and permissions | Modifying or deleting permission to any management objects; modifying or removing any default roles; increasing a role's privileges above `Cloud-Owner-Role`; adding users and groups, including Active Directory users and groups, to the Administrator group on vCenter |
| Other | Removing default licenses (vCenter Server, ESXi nodes, NSX, HCX); modifying or deleting the management resource pool; cloning or deleting management VMs; deleting NSX-T Edge VMs; assigning a management network, or an IP address from the management internal range, to a workload VM; renaming the data center or cluster; syslog forwarding over TLS, through VAMI, or configured directly on ESXi hosts in vCenter (use the portal or `gcloud vmware private-clouds logging-servers create`); joining vCenter to an Active Directory domain; resetting vCenter or NSX sign-in credentials with VMware tools, API calls or management appliances; changing statistics collection intervals or levels in the vSphere Client |

### vCenter groups (managing permissions)

| Group | Notes |
|---|---|
| `Cloud-Owner-Group` | Administers parts of vSphere; automatically has `Cloud-Owner-Role`; the `CloudOwner` user is a member |
| `Cloud-Global-Cluster-Admin-Group` | Add a user account to grant an individual user cluster management permissions |
| `Cloud-Global-Storage-Admin-Group` | Same, for storage |
| `Cloud-Global-Network-Admin-Group` | Same, for network |
| `Cloud-Global-VM-Admin-Group` | Same, for VMs |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-elevate-privilege (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-platform/howto-permissions-model (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). Its prose is merged here (it has no code of its own): to manage vSphere permissions, first elevate your privileges. Users added to the **Administrators** group are automatically removed; it must contain only service accounts created by Google. New user groups must have permissions lower than `Cloud-Owner-Role`; groups with higher permissions are automatically reset to `Cloud-Owner-Role`. If a tool needs privileges already in `Cloud-Owner-Role`, create a new user and add it to `Cloud-Owner-Group` instead of using a solution user. Pre-created groups and privileges are described in `vmware-engine-overview-concepts` (`permission-model.md`).
- Permissive: solution user accounts have administrator privileges in vSphere. Use them only for their intended purpose. VMware Engine support may not be able to help you recover access to your private cloud if a forbidden action causes an issue; some actions, such as deleting management VMs, are irreversible, and support may recommend disaster recovery or creating a new private cloud.
- To disable or re-enable all solution user accounts, contact Cloud Customer Care. Passwords are retrieved and reset with the credentials methods; keep them out of source control.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/vcenter/credentials/describe (gcloud 593.0.0 help)
- Adapted from the official docs: the reset body was `{ "username": :"USERNAME_ID" }` and the get/reset URLs were bare. The source's `gcloud ... credentials describe/reset --username=USERNAME_ID` examples were omitted (no such flag in the 593.0.0 help).
- Suspected error left as written in the Discovery-backed REST description: the Discovery document lists `CloudOwner@gve.local` and `zertoadmin@gve.local` as valid usernames besides the five solution users; the source lists only the five.
- Distance: IAM in general is in `gcp-foundation`.

## Related

- [identity-sources.md](./identity-sources.md)
- [access-management.md](./access-management.md)
