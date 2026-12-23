---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/create-a-vmware-source
---

# Migrate from an on-premises VMware source (5.0)

To migrate VMs from an on-premises vSphere data center you configure a migration source by installing and registering the Migrate Connector, after creating a vCenter user, two Google Cloud accounts, choosing a region and opening network access (Migrate to Virtual Machines documentation version 5.0).

## Signature / Usage

### Before you begin

- Enable Migrate to Virtual Machines on Google Cloud (see enable-services) and enable the VM Migration API (`vmmigration.googleapis.com`) on your host project.
- Review the supported VMware versions and the operating systems that support VMware as a source (supported-os-versions).

### Steps

1. On vSphere, create a vCenter user with the permissions the Migrate Connector needs.
2. On Google Cloud, define a user account (registration only) and a service account (run-time data transfer).
3. When registering the connector, provide the Google Cloud region that hosts the migrated VMs.
4. Enable network access for the Migrate Connector.
5. Install and register the Migrate Connector (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrate-connector).

### Configure the user account

The registration user account (any user account in the host project) requires `roles/iam.serviceAccountKeyAdmin`, `roles/iam.serviceAccountCreator`, `roles/iam.serviceAccountUser` and `roles/vmmigration.admin`. Replace `PROJECT_ID` and `USER_EMAIL_ADDRESS`.

Adapted (not in the official docs): added the missing `\` line continuation so the command is one command.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
  --member=user:USER_EMAIL_ADDRESS --role=roles/iam.serviceAccountKeyAdmin
```

Adapted (not in the official docs): added the missing `\` line continuation so the command is one command.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
  --member=user:USER_EMAIL_ADDRESS --role=roles/iam.serviceAccountCreator
```

Adapted (not in the official docs): added the missing `\` line continuation so the command is one command.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
  --member=user:USER_EMAIL_ADDRESS --role=roles/vmmigration.admin
```

`roles/iam.serviceAccountUser` gives the account `iam.serviceAccounts.actAs` on the connector service account. When you reuse an existing service account, grant it directly on that service account (least privilege); replace `SERVICE_ACCOUNT_EMAIL` with its email address:

```bash
gcloud iam service-accounts add-iam-policy-binding \
   SERVICE_ACCOUNT_EMAIL \
   --project=PROJECT_ID \
   --member=user:USER_EMAIL_ADDRESS \
   --role=roles/iam.serviceAccountUser
```

Only if you let Migrate Connector create a new service account during registration, grant the role on the host project (it then applies to every service account in that project):

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
   --member=user:USER_EMAIL_ADDRESS \
   --role=roles/iam.serviceAccountUser
```

### After the Migrate Connector is registered

The source uses the user account only at registration time, but it does not say to remove the roles. `roles/iam.serviceAccountKeyAdmin` lets the account create keys for every service account in the project, and `roles/iam.serviceAccountCreator` lets it create service accounts. After `m2vm register` completes and the source appears on the **Sources** tab, remove them together with the `roles/iam.serviceAccountUser` binding; grant them again before you run `m2vm register` again or register another connector. Remove `roles/vmmigration.admin` too if this account does not run migrations.

Adapted (not in the official docs): this removal step is not in the source (see Notes).

```bash
gcloud projects remove-iam-policy-binding PROJECT_ID \
  --member=user:USER_EMAIL_ADDRESS --role=roles/iam.serviceAccountKeyAdmin
gcloud projects remove-iam-policy-binding PROJECT_ID \
  --member=user:USER_EMAIL_ADDRESS --role=roles/iam.serviceAccountCreator
```

Adapted (not in the official docs): remove the `roles/iam.serviceAccountUser` binding where you added it. For a binding on the connector service account:

```bash
gcloud iam service-accounts remove-iam-policy-binding SERVICE_ACCOUNT_EMAIL \
  --project=PROJECT_ID --member=user:USER_EMAIL_ADDRESS --role=roles/iam.serviceAccountUser
```

Adapted (not in the official docs): for a binding on the host project:

```bash
gcloud projects remove-iam-policy-binding PROJECT_ID \
  --member=user:USER_EMAIL_ADDRESS --role=roles/iam.serviceAccountUser
```

### Select the Google Cloud region

When you install the Migrate Connector you select a region; source VMs migrated with that connector are associated with it. To migrate to multiple regions: create a host project, install and configure a separate Migrate Connector for each supported region (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/resources/locations), then migrate and deploy VMs choosing the supported region per VM or group.

## Options / Props

### vCenter permissions for the Migrate Connector user

| Permission | UI permission |
|---|---|
| `Global.DisableMethods` | Global -\> Disable methods |
| `Global.EnableMethods` | Global -\> Enable methods |
| `VirtualMachine.Config.ChangeTracking` | Virtual machine -\> Change Configuration -\> Toggle disk change tracking |
| `VirtualMachine.Interact.PowerOff` | Virtual machine -\> Interaction -\> Power off |
| `VirtualMachine.Provisioning.DiskRandomRead` | Virtual machine -\> Provisioning -\> Allow read-only disk access |
| `VirtualMachine.Provisioning.GetVmFiles` | Virtual machine -\> Provisioning -\> Allow virtual machine download. |
| `VirtualMachine.State.CreateSnapshot` | Virtual machine -\> Snapshot management -\> Create snapshot |
| `VirtualMachine.State.RemoveSnapshot` | Virtual machine -\> Snapshot management -\> Remove snapshot |
| `Cryptographer.Access*` | Cryptographic operations -\> Direct Access (only if the source VM is an encrypted VM, vCenter 6.5 and later) |

### Network access for the Migrate Connector

| Source | Destination | Firewall scope | Protocol | Port |
|---|---|---|---|---|
| Migrate Connector | vCenter Server | Corp LAN | HTTPS | TCP/443 |
| Migrate Connector | vCenter Server | Corp LAN | VMW NBD | TCP/902 |
| Migrate Connector | vSphere ESXi | Corp LAN | VMW NBD | TCP/902 |
| Migrate Connector (see Notes) | Google Cloud APIs and Artifact Registry (`*.googleapis.com`, `gcr.io`) | Internet, Cloud VPN, or Cloud Interconnect | HTTPS | TCP/443 |
| Migrate Connector | Corp DNS Server | Corp LAN | DNS | TCP/UDP/53 |

### Supported VMware versions (latest release)

| Product | Versions |
|---|---|
| vCenter | 6.0.\*, 6.5.\*, 6.7.\*, 7.0.\*, 8.0.\* |
| ESXi | 5.5.\*, 6.0.\*, 6.5.\*, 6.7.\*, 7.0.\*, 8.0.\* |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0; VMware source = on-premises vSphere data center. For Google Cloud VMware Engine as a source see [create-a-gcve-source.md](../migrate-vms-migrations/create-a-gcve-source.md) (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/create-a-gcve-source).
- `Global.DisableMethods` and `Global.EnableMethods` must be set at the Global (root) level with propagation; the remaining permissions can be applied at the VM level. You pass the vCenter user credentials to the Migrate Connector at install time.
- The service account used by the Migrate Connector is limited to 19 sources; to register more than 19 sources on the same host project you need additional service accounts. You can specify an existing service account or let the Migrate Connector create one and apply the necessary permissions. The user account is used only at registration time.
- Permissive roles: `roles/iam.serviceAccountKeyAdmin` can create keys for service accounts and `roles/iam.serviceAccountCreator` can create service accounts; `roles/vmmigration.admin` allows creating sources and all migration operations. `roles/iam.serviceAccountUser` granted on the project lets the account act as every service account in that project, so grant it on the connector service account where possible. The source requires them for the registration user only; the removal step above is not in the source.
- Corrected from the official docs: the three `gcloud projects add-iam-policy-binding` commands were written as `gcloud projects add-iam-policy-binding PROJECT_ID` followed by `--member=user:USER_EMAIL_ADDRESS --role=...` on the next line without a `\` continuation.
- IAM binding prompts may ask for a condition; source: "Often selecting the option of None is correct, but confirm that with your security team."
- Network note (source): the asterisk row applies if the Migrate Connector VM on vSphere or VMware Engine uses a proxy server for Google Cloud APIs; then direct connectivity to Google Cloud APIs over port 443 is not required by the connector. On-premises or VMware Engine hosts might also use Private Google Access (Cloud VPN or Cloud Interconnect; set Google API Address DNS to Private or Restricted). Firewall rules must allow `*.googleapis.com` and `gcr.io`.
- Each Migrate Connector connected to a Google Cloud project facilitates migration to a specific region; migrating to multiple regions needs one connector per region, so if one region goes down you can migrate using a source associated with another region.
- Next step: migrating individual VMs (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vms). Try registration in a disposable project first.
- Distance: VPC, Cloud VPN, Private Google Access are covered by `gcp-networking`; VMware Engine itself by `gcp-vmware-engine`.
- Adapted from the official docs: the source grants `roles/iam.serviceAccountKeyAdmin`, `roles/iam.serviceAccountCreator`, `roles/iam.serviceAccountUser` and `roles/vmmigration.admin` and says the user account is used only at registration time, but it has no step to remove them. The examples remove the three IAM roles after registration: `roles/iam.serviceAccountKeyAdmin` and `roles/iam.serviceAccountCreator` with `gcloud projects remove-iam-policy-binding` (gcloud 593.0.0 help, `gcp-foundation`), and `roles/iam.serviceAccountUser` with `gcloud iam service-accounts remove-iam-policy-binding` when it was granted on the service account, or with `gcloud projects remove-iam-policy-binding` when it was granted on the project; registration applies the roles the connector's service account needs, and `m2vm register` is run again to change registration properties (see [migrate-connector.md](../migrate-vms-migrations/migrate-connector.md)).
- The grant of `roles/iam.serviceAccountUser` to the registration user account (both commands) is taken from the HTML version of the source page; the `.md.txt` twin retrieved 2026-12-24 does not contain it.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/create-a-vmware-source (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-services.md](./enable-services.md)
- [supported-os-versions.md](./supported-os-versions.md)
- [architecture-lifecycle.md](./architecture-lifecycle.md)
- [create-an-azure-source.md](./create-an-azure-source.md)
- [create-a-gcve-source.md](../migrate-vms-migrations/create-a-gcve-source.md)
