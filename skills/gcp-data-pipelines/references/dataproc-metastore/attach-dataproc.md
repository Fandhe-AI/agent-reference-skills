---
source: https://docs.cloud.google.com/dataproc-metastore/docs/attach-dataproc
---

# Attach a cluster to a Dataproc Metastore service

Attach a Managed Service for Apache Spark cluster (formerly Dataproc), or a self-managed Apache Hive, Apache Spark or Presto cluster, so it uses the Dataproc Metastore service as its Hive metastore.

## Signature / Usage

### Required roles and network requirements

- Full control of Dataproc Metastore resources: Dataproc Metastore Editor (`roles/metastore.editor`) or Dataproc Metastore Admin (`roles/metastore.admin`) on the user account or service account.
- To create a cluster: `roles/dataproc.worker` on the Managed Service for Apache Spark VM service account. To read and write the Hive warehouse directory: `roles/storage.objectAdmin` on the VM service account.
- Thrift endpoint: by default create the cluster and the service on the same network (the cluster can also use a subnet of the service's network). If the cluster belongs to a different project than the network, configure shared network permissions; if it belongs to a different project than the service, set up additional permissions before creating the cluster.
- gRPC endpoint: after you create the service, grant additional IAM roles. Dataproc Personal Cluster Authentication requires a service with the gRPC endpoint protocol. A cluster in a different project than the service needs additional permissions before creation.

### Create a cluster and attach a service

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --dataproc-metastore=projects/PROJECT_ID/locations/LOCATION/services/SERVICE \
    --region=LOCATION \
    --scopes=SCOPES
```

Replace `CLUSTER_NAME` with the name of the new cluster, `PROJECT_ID` with the project the Dataproc Metastore service was created in, `LOCATION` with the same region as the service, `SERVICE` with the name of the service to attach, and `SCOPES` (optional) with `cloud-platform` if the service uses the gRPC endpoint protocol.

### Attach with cluster properties (Private Service Connect or auxiliary version)

Adapted (not in the official docs): added `--region=LOCATION` (the region of the service, as in the source's other `clusters create` example); gcloud 593.0.0 otherwise takes the region from the `dataproc/region` property.

```bash
gcloud dataproc clusters create CLUSTER_NAME \
     --region=LOCATION \
     --properties="hive:hive.metastore.uris=ENDPOINT_URI,hive:hive.metastore.warehouse.dir=WAREHOUSE_DIR/hive-warehouse"
```

`ENDPOINT_URI` is the endpoint URI of the service and `WAREHOUSE_DIR` the location of the Hive warehouse directory.

### Edit `hive-site.xml` on an existing cluster

Connect to the `.*-m` cluster using SSH, open `/etc/hive/conf/hive-site.xml` and modify the following lines:

```xml
<property>
   <name>hive.metastore.uris</name>
   <!-- Update this value. -->
   <value>ENDPOINT_URI</value>
</property>
<!-- Add this property entry. -->
<property>
   <name>hive.metastore.warehouse.dir</name>
   <value>WAREHOUSE_DIR</value>
</property>
```

Then restart HiveServer2:

```bash
sudo systemctl restart hive-server2.service
```

### Self-managed clusters

Set the following values in your client configuration file:

```text
hive.metastore.uris=ENDPOINT_URI
hive.metastore.warehouse.dir=WAREHOUSE_DIR
```

## Notes

- Source: https://docs.cloud.google.com/dataproc-metastore/docs/attach-dataproc (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/clusters/create (gcloud 593.0.0 help)
- The Managed Service for Apache Spark image must be compatible with the Hive metastore version chosen for the service (image list: https://docs.cloud.google.com/dataproc/docs/concepts/versioning/dataproc-versions). Create the cluster in the same region as the service. Both must use the same region or the service doesn't appear in the console list.
- Permissions for the VM service account to access the warehouse directory per the source: `orgpolicy.policy.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `storage.objects.*`, `storage.multipartUploads.*`. Creating the metastore needs `metastore.services.create`; creating a cluster needs `dataproc.clusters.create`.
- Adapted from the official docs: the source's properties example is `gcloud dataproc clusters create CLUSTER_NAME --properties="hive:hive.metastore.uris=ENDPOINT_URI,hive:hive.metastore.warehouse.dir=WAREHOUSE_DIR/hive-warehouse"` without `--region`.
- Corrected from the official docs: the source writes `orgpolicy.policy.get1`. No such permission exists in the IAM roles reference; the permission there is `orgpolicy.policy.get`, which the Dataproc Metastore backup page also lists (https://docs.cloud.google.com/dataproc-metastore/docs/backup-metadata, retrieved 2026-11-28).
- In the console for gRPC services, enable the cloud-platform scope (Manage Security tab, Project Access).
- Cross-project: https://docs.cloud.google.com/dataproc-metastore/docs/cross-project-deployment. Private Service Connect: https://docs.cloud.google.com/dataproc-metastore/docs/psc-ilb. Auxiliary versions: https://docs.cloud.google.com/dataproc-metastore/docs/auxiliary-versions.
- The source also shows Console steps and REST via APIs Explorer.

## Related

- [create-service.md](./create-service.md)
- [endpoint-protocol.md](./endpoint-protocol.md)
- [version-policy.md](./version-policy.md)
