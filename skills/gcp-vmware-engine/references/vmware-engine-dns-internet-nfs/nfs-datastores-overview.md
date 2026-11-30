---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/concepts-nfs-datastores-overview
---

# NFS Datastores overview

VMware Engine supports external Network File System (NFS) Datastores from Filestore and Google Cloud NetApp Volumes, so storage can scale independently of compute. The source describes them as a cost-effective way to scale storage for Tier-2 and Tier-3 applications, backups and archival workloads that do not need the performance of vSAN (the default storage). Adding vSAN capacity means adding a full node.

## Signature / Usage

### Grant the VMware Engine service account access to the NFS resources

VMware Engine uses a Google-managed service account, `service-PROJECT_NUMBER@gcp-sa-vmwareengine.iam.gserviceaccount.com`. For a Shared VPC configuration, grant `roles/compute.networkViewer` on the host project (replace the project ID in the example with the host project ID).

For Filestore:

```bash
gcloud projects add-iam-policy-binding FILESTORE_PROJECT_ID \
    --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-vmwareengine.iam.gserviceaccount.com \
    --role=roles/file.viewer

gcloud projects add-iam-policy-binding FILESTORE_PROJECT_ID \
    --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-vmwareengine.iam.gserviceaccount.com \
    --role=roles/compute.networkViewer
```

For Google Cloud NetApp Volumes:

```bash
gcloud projects add-iam-policy-binding NETAPP_PROJECT_ID \
    --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-vmwareengine.iam.gserviceaccount.com \
    --role=roles/netapp.viewer

gcloud projects add-iam-policy-binding NETAPP_PROJECT_ID \
    --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-vmwareengine.iam.gserviceaccount.com \
    --role=roles/compute.networkViewer
```

`FILESTORE_PROJECT_ID` is the project of the Filestore instance, `NETAPP_PROJECT_ID` the project of the Google Cloud NetApp Volumes volume, `PROJECT_NUMBER` the project number where VMware Engine is enabled.

## Options / Props

### NFS volume requirements

| Requirement | Detail |
|-------------|--------|
| Location | NFS volume (Filestore instance or Google Cloud NetApp Volumes volume) and VMware Engine cluster must be in the same Google Cloud region; cross-region mounting is not supported; stretched private clouds support only regional Datastores |
| Protocol | Only NFS version 3 (NFSv3); NFSv4.1 is not supported |
| Delete protection | Must be enabled on the Filestore or Google Cloud NetApp Volumes volume |

### IAM roles for the service account

| Role | Needed for | Grant on |
|------|------------|----------|
| `roles/compute.networkViewer` | All Datastore types (view network peerings) | Project of the NFS volume; the host project with Shared VPC |
| `roles/file.viewer` | Filestore-backed Datastores | Project where Filestore resides |
| `roles/netapp.viewer` | Google Cloud NetApp Volumes-backed Datastores | Project where Google Cloud NetApp Volumes resides |

### Service subnet requirements

| Requirement |
|-------------|
| Dedicated service subnet with a unique CIDR range for NFS traffic between ESXi hosts and the NFS volume |
| CIDR with enough IP addresses for one per node in the private cloud |
| Used only for NFS Datastore traffic; one subnet can serve several NFS Datastores |
| The reserved CIDR must be in the volume's allowed clients / export policy (Filestore: access control rule; Google Cloud NetApp Volumes: Allowed Clients in export rules) |
| NSX-T gateway and distributed firewall rules do not apply to service subnets |

### Network connection by VEN type

| VEN type | Connection |
|----------|-----------|
| Standard | VPC Network Peering to Filestore (using Private Service Access, PSA) or Google Cloud NetApp Volumes |
| Legacy | Private connection; deleting it while an NFS Datastore is in use disrupts access |

### Behavior across private cloud lifecycle events

| Event | Behavior |
|-------|----------|
| Cluster expansion | Datastores are mounted automatically on new nodes |
| Cluster contraction | vmknic IP addresses of removed nodes are released |
| Node reboot | NFS Datastore configuration persists |
| ESXi, vCenter, NSX-T upgrades | Mounted Datastores are unaffected |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/concepts-nfs-datastores-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Network charges for storage access within a region do not apply when using Filestore with Private Service Access (PSA).
- Migration: Datastores created in VMware Engine before January 1, 2026 use the legacy model; contact Cloud Customer Care to migrate to the supported and recommended model.
- Known issues: during private cloud soft deletion the network path to the Datastore is severed; after VPC Network Peering is established, route propagation to vSphere nodes can take up to 20 minutes.
- Source inconsistency: this page says only NFSv3 is supported, while `gcloud vmware private-clouds clusters mount-datastore --nfs-version` lists `NFS_V3, NFS_V4` (gcloud 593.0.0 help); the source's example uses `NFS_V3`.
- The IAM grants add viewer roles to a Google-managed service agent; apply them in a disposable project first if unsure.
- Filestore instances and Google Cloud NetApp Volumes volumes themselves (creation, tiers, export rules) are covered by `gcp-storage`. The Filestore and NetApp mounting how-tos are separate pages of the official docs: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-filestore-storage-for-vmware-engine-datastores and https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-cloud-volumes-datastores-vmware-engine
- Monitoring: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-monitor-nfs-datastores

## Related

- [manage-nfs-datastores.md](./manage-nfs-datastores.md)
