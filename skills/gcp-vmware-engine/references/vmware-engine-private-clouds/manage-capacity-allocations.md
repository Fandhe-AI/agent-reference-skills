---
source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-manage-capacity-allocations
---

# Manage capacity allocations

Preview. This product or feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms (https://docs.cloud.google.com/terms/service-terms#1). Pre-GA products and features are available "as is" and might have limited support.

A capacity allocation is a global reservation of physical nodes for your Cloud Billing account. Reserved nodes are organized into placement groups (PGs), which represent the specific physical hardware and location of the reserved capacity. You view allocations on the **Capacity allocations** page in the Google Cloud console and can filter by region and zone. If you require new or additional capacity allocations, contact your Google Cloud account team.

## Signature / Usage

### List capacity allocations

```bash
gcloud vmware capacity-allocations list --location=us-west1-a \
    --project=my-project
```

### BYOL license management

New capacity already requires BYOL except under CUDs for new nodes purchased on or before October 15, 2025, and BYOL becomes mandatory for all usage on June 30, 2027 (license-included CUDs run to the end of their term). Deadlines, quota restrictions and the licenses needed per node type are in [vcf-license-management.md](./vcf-license-management.md).

Register and manage Bring Your Own License (BYOL) license keys in the Google Cloud console to apply VMware Cloud Foundation (VCF) portable licenses, acquired from Broadcom or an authorized reseller, to VMware Engine. Registering keys tracks node CPU core capacity in entitlement usage reports. You manage licenses at the Cloud Billing account level, not per project; entitlements cover node CPU core capacity across all projects linked to that Cloud Billing account. For node options and pricing see the VMware Engine pricing page.

Enable the Enterprise Purchasing API (`enterprisepurchasing.googleapis.com`) before you manage or view license keys; the source enables it from the **API Library** in the Google Cloud console.

To register a license key, go to **License Management**, click **Add License Key**, then enter the **License Key String**, select the **Product Name**, enter **Quantity (Cores)**, the **Start Date** and **End Date**, and the Broadcom **Site ID**; select the compliance attestation checkbox and click **Submit**. The registered license capacity takes effect immediately for all project quota requests.

## Options / Props

### Fields of a capacity allocation entry

| Field | Description |
|-------|-------------|
| Placement group | The associated PG |
| Total capacity | Total capacity allocated within that PG |
| Usage | Current usage of that capacity |
| Private clouds | Number of provisioned private clouds using that capacity |

### Placement group selection in the Console

| Situation | Selection |
|-----------|-----------|
| Standard private cloud | Select an available PG for the selected zone |
| Stretched private cloud | Select a PG for each zone |
| No PG selection | Only select it if Google Cloud specifically allocated capacity to this private cloud; otherwise the creation attempt fails |

### BYOL license lifecycle operations

| Operation | Description |
|---|---|
| Add license key | Register a key with product type, key string, core quantity, effective start and end dates, and Broadcom Site ID |
| Update license key | Adjust core counts or extend expiration by re-entering the existing key string with updated parameters; the new entry supersedes the existing record |
| Sunset license key | Permanently mark an active key as retired so VMware Engine excludes it from future usage calculations |
| View dashboard | List registered keys, statuses (Active, Sunsetted, or Expired), and active core capacity across the billing account |

### BYOL required IAM

| Role or permission | Purpose |
|---|---|
| `roles/enterprisepurchasing.admin` | Add, update, or sunset license keys |
| `roles/enterprisepurchasing.viewer` | View license keys |
| `enterprisepurchasing.googleapis.com/licenseKeys.create`, `.delete`, `.get`, `.list` | Custom roles (written in the source as `enterprisepurchasing.googleapis.com/licenseKeys.create`, `...delete`, `...get`, `...list`) |
| `roles/owner` or `roles/editor` | Can enable the service by default |
| `roles/serviceusage.serviceUsageAdmin` | Minimum role to enable the service for viewer or resource-level roles |

### BYOL does not apply to

| Excluded |
|---|
| Underlying Google Cloud infrastructure spend |
| Storage and backups |
| IP addresses and network outbound data transfer |
| Third-party add-ons outside supported VCF components |

### BYOL troubleshooting

| Issue | Resolution |
|---|---|
| A license key was sunsetted by mistake | Sunsetting is permanent; re-enter the license key string with **Add License Key** |
| Unable to view or manage keys | Verify the Enterprise Purchasing API is enabled on the project and you have `roles/enterprisepurchasing.admin` or `roles/enterprisepurchasing.viewer` (or equivalent custom permissions) |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/capacity-allocations/list (gcloud 593.0.0 help). Its NOTES section states: "This command is an internal implementation detail and may change or disappear without notice." The twin itself shows Console steps only.
- The total allocated capacity and current usage values reflect the entire Cloud Billing account; the listed private clouds are only those within your selected project. You can also see the assigned PG for the clusters on the private cloud details page.
- To use an allocation when creating a private cloud: Console **Private clouds** > **Create private cloud**, enter name / region / zone, choose **Standard private cloud** or **Stretched private cloud**, set the node type and node count in **Primary cluster**, pick a PG in the **Placement group** list, finish the networking settings, and click **Create**. To use it when adding a cluster: open the private cloud, **Clusters** tab, **Add cluster**, name / node type / node count, choose the PG, click **Create**. The source shows only these Console steps.
- Hybrid private cloud (across multiple PGs): "A hybrid private cloud is a deployment model that lets you scale consumption or transition from retiring `ve1` hardware by adding clusters in a different PG. This self-service approach eliminates the need for manual support tickets." Create a standard private cloud with a primary cluster in the initial PG, then add a cluster and select a different PG where you have capacity allocated. ve1 / ve2 node type details are in the overview-concepts category (`node-types.md`).
- Source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-manage-capacity-allocations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

### BYOL license management notes

- The license management source page contains no code; the API is enabled from the console API Library.
- The Preview notice at the top of this page belongs to capacity allocations; the license management source page carries no Preview notice.
- Registering a key requires compliance attestation: you confirm the keys comply with your agreement with Broadcom. The console checks syntax and format but does not validate against Broadcom systems.
- You can't specify past expiration dates in the console. To retire a key before expiry use sunset; sunsetting is permanent and can't be undone. When a Broadcom license expires you must renew it directly with Broadcom.
- Permissive: `roles/owner` and `roles/editor` are mentioned only as roles that can enable the API by default; prefer the narrower admin or viewer roles above.
- For Broadcom licensing questions contact Broadcom or your reseller; for VMware Engine support contact Customer Care. See also the committed use discounts, quotas and pricing pages.
- Distance: IAM and Service Usage are in `gcp-foundation`.
- BYOL license management is generally available (release note of October 1, 2026).
- Source: https://docs.cloud.google.com/vmware-engine/docs/release-notes (October 1 and November 24, 2026 entries; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/license-management (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [vcf-license-management.md](./vcf-license-management.md)
- [create-private-cloud.md](./create-private-cloud.md)
- [manage-private-cloud.md](./manage-private-cloud.md)
- [migrate-ve1-hardware.md](../vmware-engine-private-cloud-operations/migrate-ve1-hardware.md)
