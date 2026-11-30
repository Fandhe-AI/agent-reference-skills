---
source: https://docs.cloud.google.com/vmware-engine/docs/concepts-permission-model
---

# Private cloud vSphere permission model and IAM roles

VMware Engine retains full administrative access to the private cloud and grants you enough administrator privileges to deploy and manage VMs. You can temporarily elevate privileges for advanced administrative functions. Access to the Google Cloud console and API is controlled separately with IAM roles and permissions on the project.

## Signature / Usage

### vCenter default user

```bash
gcloud vmware private-clouds vcenter credentials describe \
    --private-cloud=my-private-cloud --location=us-west2-a \
    --project=my-project
```

- A private cloud is created with the default user `CloudOwner@gve.local` in the vCenter Single Sign-On domain, with `Cloud-Owner-Role` access.
- Roles with a name containing "Global" apply at the `vCenter` object level; all other roles apply at the `Datacenter` object level.
- Deploying a private cloud creates the group `Cloud-Owner-Group` (automatically given `Cloud-Owner-Role`; the `CloudOwner` user is a member) and additional pre-created groups with limited privileges. Adding a user to a pre-created group assigns the group's privileges.
- Third-party tools may need administrative vSphere privileges: VMware Engine creates solution user accounts with administrative privileges for that purpose.

### Grant IAM access (Google Cloud console)

1. Go to **IAM & Admin > IAM** and click **Add**.
2. Enter an email address (individuals, service accounts or Google Groups).
3. Select the `VMware Engine Service Viewer` or `VMware Engine Service Admin` role and click **Save**.

To revoke access, open **IAM & Admin > IAM**, click **Edit member** for the user or group, click **Delete** for each role, then **Save**.

## Options / Props

### Pre-created vCenter user groups

| Group name | Purpose | Role | Scope |
| --- | --- | --- | --- |
| Cloud-Owner-Group | Administrative privileges for the private cloud vCenter | Cloud-Owner-Global-Role | `vCenter` object |
| Cloud-Owner-Group | Administrative privileges for the private cloud vCenter | Cloud-Owner-Role | `Datacenter` object |
| Cloud-Global-Cluster-Admin-Group | Administrative privileges for clusters in the private cloud vCenter | Cloud-Storage-Admin-Global-Role | `vCenter` object |
| Cloud-Global-Cluster-Admin-Group | Administrative privileges for clusters in the private cloud vCenter | Cloud-Cluster-Admin-Role | `Datacenter` object |
| Cloud-Global-Storage-Admin-Group | Management privileges for VMs in the private cloud vCenter | Cloud-Storage-Admin-Role | `Datacenter` object |
| Cloud-Global-Network-Admin-Group | Management privileges for networks and distributed port groups in the private cloud vCenter | Cloud-Network-Admin-Role | `Datacenter` object |
| Cloud-Global-VM-Admin-Group | Management privileges for VMs in the private cloud vCenter | Cloud-VM-Admin-Global-Role | `vCenter` object |
| Cloud-Global-VM-Admin-Group | Management privileges for VMs in the private cloud vCenter | Cloud-VM-Admin-Role | `Datacenter` object |

### vCenter privileges per role

#### Cloud-Owner-Global-Role

| Category | Privilege |
| --- | --- |
| Alarms | Acknowledge alarm |
| Content Library | Add library item, Create local library, Create subscribed library, Delete library item, Delete local library, Delete subscribed library, Download files, Evict library item, Evict subscribed library, Import storage, Probe subscription information, Read storage, Sync library item, Sync subscribed library, Type introspection, Update configuration settings, Update files, Update library, Update library item, Update local library, Update subscribed library, View configuration settings |
| Cryptographic operations | Manage KMS, Manage encryption policies |
| Datastore | Allocate space, Browse datastore, Configure datastore, Low-level file operations, Move datastore, Remove datastore, Remove file, Rename datastore, Update VM files, Update VM metadata |
| Global | Cancel task, Diagnostics, Global tag, Manage custom attributes, Set custom attribute |
| Host > vSphere Replication | Manage replication |
| vSphere tagging | Assign or unassign vSphere tag, Assign or unassign vSphere tag on Object, Create vSphere tag, Create vSphere tag category, Edit vSphere tag, Edit vSphere tag category |
| Resource | Assign VM to resource pool |
| Profile-driven storage | Profile-driven storage update, Profile-driven storage view |
| Virtual machine > Provisioning | Customize guest, Modify customization specification, Read customization specifications |

#### Cloud-Storage-Admin-Global-Role and Cloud-VM-Admin-Global-Role (identical privileges)

| Category | Privilege |
| --- | --- |
| Content Library | Add library item, Delete library item, Update library item |
| vSphere tagging | Assign or unassign vSphere tag on Object |
| Profile-driven storage | Profile-driven storage view |
| Virtual machine > Provisioning | Customize guest, Modify customization specification, Read customization specifications |

#### Cloud-Owner-Role

| Category | Privilege |
| --- | --- |
| Alarms | Acknowledge alarm, Create alarm, Disable alarm action, Modify alarm, Remove alarm, Set alarm status |
| Permissions | Modify permission |
| Content library | Add library item, Create local library, Create subscribed library, Delete library item, Delete local library, Delete subscribed library, Download files, Evict library item, Evict subscribed library, Import storage, Probe subscription information, Read storage, Sync library item, Sync subscribed library, Type introspection, Update configuration settings, Update files, Update library, Update library item, Update local library, Update subscribed library, View configuration settings |
| Cryptographic operations | Add disk, Clone, Decrypt, Direct access, Encrypt, Encrypt new, Manage KMS, Manage encryption policies, Manage keys, Migrate, Recrypt, Register VM, Register host |
| dvPort group | Create, Delete, Modify, Policy operation, Scope operation |
| Datastore | Allocate space, Browse datastore, Configure datastore, Low-level file operations, Move datastore, Remove datastore, Remove file, Rename datastore, Update VM files, Update VM metadata |
| ESX Agent Manager | Config, Modify, View |
| Extension | Register extension, Unregister extension, Update extension |
| External stats provider | Register, Unregister, Update |
| Folder | Create folder, Delete folder, Move folder, Rename folder |
| Global | Cancel task, Capacity planning, Diagnostics, Disable methods, Enable methods, Global tag, Health, Licenses, Log event, Manage custom attributes, Proxy, Script action, Service managers, Set custom attribute, System tag |
| Health update provider | Register, Unregister, Update |
| Host > Inventory | Modify cluster |
| vSphere tagging | Assign or unassign vSphere tag, Create vSphere tag, Create vSphere tag category, Delete vSphere tag, Delete vSphere tag category, Edit vSphere tag, Edit vSphere tag category, Modify UsedBy field for category, Modify UsedBy field for tag |
| Network | Assign network, Configure, Move network, Remove |
| Performance | Modify intervals |
| Host profile | View |
| Resource | Apply recommendation, Assign vApp to resource pool, Assign VM to resource pool, Create resource pool, Migrate powered off virtual machine, Migrate powered on virtual machine, Modify resource pool, Move resource pool, Query vMotion, Remove resource pool, Rename resource pool |
| Scheduled task | Create tasks, Modify task, Remove task, Run task |
| Sessions | Impersonate user, Message, Validate session, View and stop sessions |
| Datastore cluster | Configure a datastore cluster |
| Profile-driven storage | Profile-driven storage update, Profile-driven storage view |
| Storage views | Configure service, View |
| Tasks | Create task, Update task |
| Transfer service | Manage, Monitor |
| vApp | Add VM, Assign resource pool, Assign vApp, Clone, Create, Delete, Export, Import, Move, Power off, Power on, Rename, Suspend, Unregister, View OVF environment, vApp application configuration, vApp instance configuration, vApp managedBy configuration, vApp resource configuration |
| VRMPolicy | Query VRMPolicy, Update VRMPolicy |
| Virtual machine > Configuration | Add existing disk, Add new disk, Add or remove device, Advanced, Change CPU count, Change resource, Configure managedBy, Disk change tracking, Disk lease, Display connection settings, Extend virtual disk, Host USB device, Memory, Modify device settings, Query fault tolerance compatibility, Query unowned files, Raw device, Reload from path, Remove disk, Rename, Reset guest information, Set annotation, Settings, Swapfile placement, Toggle fork parent, Unlock VM, Upgrade VM compatibility |
| Virtual machine > Guest operations | Guest operation alias modification, Guest operation alias query, Guest operation modifications, Guest operation program execution, Guest operation queries |
| Virtual machine > Interaction | Answer question, Backup operation on VM, Configure CD media, Configure floppy media, Console interaction, Create screenshot, Defragment all disks, Device connection, Drag and drop, Guest operating system management by VIX API, Inject USB HID scan codes, Pause or Unpause, Perform wipe or shrink operations, Power off, Power on, Record session on VM, Replay session on VM, Reset, Resume fault tolerance, Suspend, Suspend fault tolerance, Test failover, Test restart secondary VM, Turn off fault tolerance, Turn on fault tolerance, VMware tools installation |
| Virtual machine > Inventory | Create from existing, Create new, Move, Register, Remove, Unregister |
| Virtual machine > Provisioning | Allow disk access, Allow file access, Allow read-only disk access, Allow VM download, Allow VM files upload, Clone template, Clone VM, Create template from VM, Customize, Deploy template, Mark as template, Mark as VM, Modify customization specification, Promote disks, Read customization specifications |
| Virtual machine > Service configuration | Allow notifications, Allow polling of global event notifications, Manage service configurations, Modify service configuration, Query service configurations, Read service configuration |
| Virtual machine > Snapshot management | Create snapshot, Remove snapshot, Rename snapshot, Revert to snapshot |
| Virtual machine > vSphere replication | Configure replication, Manage replication, Monitor replication |
| vService | Create dependency, Destroy dependency, Reconfigure dependency configuration, Update dependency |

#### Cloud-Cluster-Admin-Role

The Virtual machine rows (Configuration, Guest operations, Interaction, Inventory, Provisioning, Service configuration, Snapshot management, vSphere Replication), the vApp row, the Resource row, VRMPolicy and vService rows have the same privileges as in Cloud-Owner-Role. The remaining rows are:

| Category | Privilege |
| --- | --- |
| Datastore | Allocate space, Browse datastore, Configure datastore, Low-level file operations, Remove datastore, Rename datastore, Update VM files, Update VM metadata |
| Folder | Create folder, Delete folder, Move folder, Rename folder |
| Host > Configuration | Storage partition configuration |
| vSphere tagging | Assign or unassign vSphere tag, Create vSphere tag, Create vSphere tag category, Delete vSphere tag, Delete vSphere tag category, Edit vSphere tag, Edit vSphere tag category, Modify UsedBy field for category, Modify UsedBy field for tag |
| Network | Assign network |

#### Cloud-Storage-Admin-Role

| Category | Privilege |
| --- | --- |
| Datastore | Allocate space, Browse datastore, Configure datastore, Low-level file operations, Remove datastore, Rename datastore, Update VM files, Update VM metadata |
| Host > Configuration | Storage partition configuration |
| Datastore cluster | Configure a datastore cluster |
| Profile-driven storage | Profile-driven storage update, Profile-driven storage view |
| Storage views | Configure service, View |

#### Cloud-Network-Admin-Role

| Category | Privilege |
| --- | --- |
| dvPort group | Create, Delete, Modify, Policy operation, Scope operation |
| Network | Assign network, Configure, Move network, Remove |
| Virtual machine > Configuration | Modify device settings |

#### Cloud-VM-Admin-Role

The Virtual machine rows (Configuration, Guest operations, Interaction, Inventory, Provisioning, Service configuration, Snapshot management, vSphere replication) and the vService row have the same privileges as in Cloud-Owner-Role. The remaining rows are:

| Category | Privilege |
| --- | --- |
| Datastore | Allocate space, Browse datastore |
| Network | Assign network |
| Resource | Assign VM to resource pool, Migrate powered off VM, Migrate powered on VM |
| vApp | Export, Import |

### IAM role types for VMware Engine

| Role type | Description |
| --- | --- |
| Predefined roles | Granular access for a specific service, managed by Google Cloud (for example `VMware Engine Service Viewer`, `VMware Engine Service Admin`). They apply only to the Google Cloud CLI and VMware Engine API. |
| Custom roles | Granular access from a list of permissions you choose; permissions use the prefix `vmwareengine`. |
| Basic roles | Project-level Owner, Editor and Viewer roles with broad permissions on all resources. |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-permission-model (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/iam (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/vcenter/credentials/describe (gcloud 593.0.0 help)
- New user groups must have permissions lower than `Cloud-Owner-Role`: groups with higher permissions are automatically reset to `Cloud-Owner-Role`.
- IAM roles apply to VMware Engine resources at the project level; a role can't be applied to an individual private cloud when a project contains multiple private clouds. Google recommends predefined or custom roles over basic roles.
- Basic roles (Owner, Editor) are broad: they grant access to all resources in the project, not only VMware Engine.
- The role table in the source lists the Cloud-Cluster-Admin-Role and Cloud-VM-Admin-Role privileges row by row; the shared rows are referenced above as identical to Cloud-Owner-Role (the source lists them with minor wording differences only, for example "Pause or unpause" and "VMware tools install" versus "Pause or Unpause" and "VMware tools installation", "VM" versus "virtual machine").
- The source also shows Console steps for the IAM grant and revoke.
- Distance: general IAM concepts are in `gcp-foundation`; the predefined roles list is at https://docs.cloud.google.com/iam/docs/roles-permissions/vmwareengine. Elevation of privileges: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-elevate-privilege. vCenter permission management: https://docs.cloud.google.com/vmware-engine/docs/vmware-platform/howto-permissions-model.
- Credentials printed by the command are secrets: don't paste them into tickets or shell history.
- Deprecated: "You can temporarily elevate privileges" is kept as in the source. The release notes (https://docs.cloud.google.com/vmware-engine/docs/release-notes, November 14, 2023, retrieved 2026-11-30) say "Elevate privilege option is no longer available. You can sign in using one of the solution users to perform elevated privileges actions."; the elevate-privilege page now describes solution user accounts (`elevate-privilege.md` in the vmware-engine-private-cloud-operations category).

## Related

- [vmware-components.md](./vmware-components.md)
- [security.md](./security.md)
