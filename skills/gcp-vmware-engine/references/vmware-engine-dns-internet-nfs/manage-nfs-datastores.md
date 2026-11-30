---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-manage-nfs-datastores
---

# Use NFS volumes as vSphere Datastores in VMware Engine

Create and manage NFS Datastores backed by Filestore instances, Google Cloud NetApp Volumes volumes or third-party NFS shares with the VMware Engine API (`vmwareengine.googleapis.com`), the Google Cloud CLI or Terraform. Creating, updating, deleting, mounting and unmounting Datastores are asynchronous and return an operation object. See the overview page for prerequisites (same region, NFSv3, delete protection, service account roles, service subnet).

## Signature / Usage

### Monitor an operation

```bash
gcloud vmware operations describe OPERATION_ID --location=LOCATION --project=PROJECT_ID
```

```bash
curl -X GET \
-H "Authorization: Bearer $TOKEN" \
-H "Content-Type: application/json" \
https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID
```

### Create a Datastore

API: `POST https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datastores?datastoreId=DATASTORE_ID`. The body has an optional `description` and a required `nfs_datastore`. For Filestore, give `google_file_service.filestore_instance`:

```json
{
  "description": "Filestore Datastore example",
  "nfs_datastore": {
    "google_file_service": {
      "filestore_instance": "projects/FILESTORE_PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME"
    }
  }
}
```

```bash
gcloud vmware datastores create DATASTORE_ID \
--location=LOCATION --project=PROJECT_ID \
--filestore=projects/FILESTORE_PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME
```

```hcl
resource "google_vmwareengine_datastore" "DATASTORE_ID" {
  name        = "DATASTORE_ID"
  location    = "LOCATION"
  description = "DESCRIPTION"

  nfs_datastore {
    google_file_service {
      filestore_instance = "projects/FILESTORE_PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME"
    }
  }
}
```

Google Cloud NetApp Volumes (body field `google_file_service.netapp_volume`, format `projects/{project}/locations/{location}/volumes/{volume}`):

```bash
gcloud vmware datastores create DATASTORE_ID \
--location=LOCATION --project=PROJECT_ID \
--netapp=projects/NETAPP_PROJECT_ID/locations/LOCATION/volumes/VOLUME_NAME
```

Third-party NFS (body `nfs_datastore.third_party_file_service` (JSON `thirdPartyFileService`) with `network` as `projects/{project}/global/networks/{network}`, `file_share`, `servers`):

```bash
gcloud vmware datastores create DATASTORE_ID \
--third-party-nfs-network=NETWORK_NAME \
--third-party-nfs-file-share=FILE_SHARE_NAME \
--third-party-nfs-servers=SERVER_ADDRESSES \
--location=LOCATION --project=PROJECT_ID
```

### List, get and update

```bash
gcloud vmware datastores list \
--location=LOCATION --project=PROJECT_ID
```

```bash
gcloud vmware datastores describe DATASTORE_ID \
--location=LOCATION --project=PROJECT_ID
```

Only `description` can be updated (`PATCH .../datastores/DATASTORE_ID`):

```bash
gcloud vmware datastores update DATASTORE_ID \
--location=LOCATION --project=PROJECT_ID \
--description="DESCRIPTION"
```

### Mount a Datastore to a cluster

The Datastore resource and the network peering cannot be deleted until the Datastore is unmounted. API: `POST https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/privateClouds/PRIVATE_CLOUD_ID/clusters/CLUSTER_ID:mountDatastore`.

```json
{
  "datastore_mount_config": {
    "datastore": "projects/PROJECT_ID/locations/LOCATION/datastores/DATASTORE_ID",
    "datastore_network": {
      "subnet": "projects/PROJECT_ID/locations/LOCATION/privateClouds/PRIVATE_CLOUD_ID/subnets/SERVICE_SUBNET_NAME",
      "connection_count": 4
    },
    "access_mode": "READ_WRITE",
    "nfs_version": "NFS_V3"
  }
}
```

```bash
gcloud vmware private-clouds clusters mount-datastore CLUSTER_ID \
--location=LOCATION --project=PROJECT_ID \
--private-cloud=PRIVATE_CLOUD_ID \
--datastore=projects/PROJECT_ID/locations/LOCATION/datastores/DATASTORE_ID \
--subnet=SERVICE_SUBNET_NAME
```

Network configuration from a JSON file instead (`--datastore-network=network-config.json`):

```json
{
    "subnet": "SERVICE_SUBNET_NAME",
    "mtu": 1500,
    "connection-count": 4
}
```

After mounting, `gcloud vmware datastores describe` shows the clusters in the `clusters` field.

### Unmount and delete

```bash
gcloud vmware private-clouds clusters unmount-datastore CLUSTER_ID \
--location=LOCATION --project=PROJECT_ID \
--private-cloud=PRIVATE_CLOUD_ID \
--datastore=projects/PROJECT_ID/locations/LOCATION/datastores/DATASTORE_ID
```

The Datastore must not be mounted to any cluster before deletion.

```bash
gcloud vmware datastores delete DATASTORE_ID \
--location=LOCATION --project=PROJECT_ID
```

## Options / Props

### Location

| Placeholder | Description |
|-------------|-------------|
| `LOCATION` | The source uses one `LOCATION` per request: the location of the operation, of the Datastore, of the Filestore instance or NetApp Volumes volume (which must be the same as the Datastore location), and in the mount and unmount examples "The location of the resources." (Datastore, private cloud and subnet). The NFS volume and the VMware Engine cluster must be in the same region; for a stretched private cloud, only regional Datastores are supported |

### Mount configuration fields

| Field | Description |
|-------|-------------|
| `datastore` | Resource name of the Datastore to mount |
| `subnet` | Resource name of the service subnet for NFS traffic |
| `connection_count` | Optional; default `4` |
| `access_mode` | Optional; `READ_WRITE` or `READ_ONLY`; default `READ_WRITE` |
| `nfs_version` | Optional; default `NFS_V3` |

### Create Datastore errors

| Error message | Solution |
|---------------|----------|
| The filestore NFS file-server instance can't be empty. | Provide the full resource name of the Filestore instance |
| The netapp NFS file-server volume can't be empty. | Provide the full resource name of the Google Cloud NetApp Volumes volume |
| Datastore and NFS volume are in different locations. | Put the NFS volume and the Datastore in the same location |
| User missing required permissions "file.instances.get" | Grant `roles/file.viewer` to the VMware Engine service agent |
| Permission 'netapp.volumes.get' denied on resource... | Grant `roles/netapp.viewer` to the VMware Engine service agent |
| The Filestore instance has an unsupported tier | Use a supported tier: Zonal or Regional |
| The Filestore instance has an unsupported NFS version / The Netapp volume ... has an unsupported NFS version ... | Create the volume with NFS version 3 |
| The Netapp volume ... has delete protection disabled. | Enable delete protection on the volume |

### Mount and unmount Datastore errors

| Error message | Solution |
|---------------|----------|
| Invalid MTU range, should be 1300 to 9000 | Specify an MTU between 1300 and 9000 |
| Datastore project is not equal to cluster project | Datastore and cluster must be in the same Google Cloud project |
| Invalid MTU, MTU should be consistent with the MTU of existing mounted Datastore in the cluster | Match the MTU of the Datastores already mounted on the cluster |
| Datastore should be present and should be in Ready state | Verify the Datastore status is `READY` |
| Network peering should exist in active state between file share VPC and VMware Engine network of cluster's private cloud | Confirm an `ACTIVE` VPC Network Peering exists |
| Mount operation fails on legacy networks | Ensure an active private connection to the tenant project exists; do not delete one a mounted Datastore uses |
| For First party, export option should added to allow pc subnet used for mount | Allow the private cloud's service subnet in the volume's export policy |
| Subnet should be present with valid ip CIDR configured to it | Use an existing service subnet with a CIDR large enough for all ESXi hosts in the cluster |
| Datastore not mounted on cluster | Confirm the Datastore is mounted on the target cluster before unmounting |

## Notes

- Source inconsistency: the gcloud 593.0.0 help for `gcloud vmware datastores create` creates a Datastore "in us-west2-a" (a zone) with `--location=us-west2-a` and reads the location from the property `compute/zone` when `--location` is omitted, while the Discovery document (`vmwareengine` v1) gives a region in its examples (`Datastore.name`: "For example: `projects/my-project/locations/us-central1/datastores/datastore`"; `DatastoreMountConfig.datastore` and `DatastoreNetwork.subnet` also use `us-central1`). The NFS Datastores overview (https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/concepts-nfs-datastores-overview, retrieved 2026-11-30) says "For stretched private clouds, only regional Datastores are supported." The examples keep the source's single `LOCATION`; whether a Datastore for a standard (zonal) private cloud is created in the zone or in the region is not stated in the source.
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-manage-nfs-datastores (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Deleting a Datastore removes only the Datastore resource from VMware Engine; the underlying Filestore instance or Google Cloud NetApp Volumes volume is not deleted.
- Terraform unmount: remove the `datastore_mount_config` block from the `google_vmwareengine_cluster` resource; Terraform unmounts on the next apply. For the management cluster, import it as a separate `google_vmwareengine_cluster` resource first (the source's example is tagged `bash` in the twin and is left out here).
- gcloud 593.0.0: `datastores create` needs exactly one of `--filestore`, `--netapp` or the three `--third-party-nfs-*` flags; `--async` is on by default; `mount-datastore` takes `--datastore-network` or `--subnet` (with optional `--connection-count`, `--mtu`), plus `--access-mode`, `--ignore-colocation` and `--nfs-version` (`NFS_V3` or `NFS_V4`).
- Source inconsistency: the source names the third-party NFS body field `third_party_nfs` ("**`third_party_nfs`:** (Required) Contains configuration for third-party NFS."); the Discovery document (`vmwareengine` v1, `NfsDatastore`) has only `googleFileService`, `googleVmwareFileService` and `thirdPartyFileService` ("Third party file service configuration", schema `ThirdPartyFileService` with `fileShare`, `network`, `servers`), so this page names the field `third_party_file_service` (`thirdPartyFileService`).
- Source inconsistency: the overview page says only NFSv3 is supported, while the gcloud help lists `NFS_V4` for `--nfs-version`.
- Left out: Terraform for NetApp and for mounting on a cluster, the JSON bodies for NetApp and third-party NFS (fields listed above), the unmount API body and Terraform, the mounted `datastoreMountConfig` output example (contains `...`).
- Mount, unmount and delete affect running VMs on the Datastore; try them in a disposable project first.
- Filestore and Google Cloud NetApp Volumes themselves are covered by `gcp-storage`.

## Related

- [nfs-datastores-overview.md](./nfs-datastores-overview.md)
