---
source: https://docs.cloud.google.com/dataproc-metastore/docs/create-service
---

# Create a Dataproc Metastore service

Create a Dataproc Metastore 2 or Dataproc Metastore 1 service with default or advanced settings (Thrift or gRPC endpoint, networks, Kerberos, CMEK, overrides, autoscaling, Shared VPC). Creating a service can take over 20 minutes; additional services in the same project, region, and VPC network can take less than 10 minutes.

## Signature / Usage

### Required roles

Grant, based on the principle of least privilege, Dataproc Metastore Editor (`roles/metastore.editor`, full control of Dataproc Metastore resources) or Dataproc Metastore Administrator (`roles/metastore.admin`, full access including IAM policy administration) on the project. The required permission is `metastore.services.create`.

### Defaults: Dataproc Metastore 2

Defaults configure an enterprise tier, a medium instance size, the latest Hive metastore version, a Thrift endpoint, and a data location of `us-central1`.

Adapted (not in the official docs): removed the `--scaling-factor` line because the source says to specify either `INSTANCE_SIZE` or `SCALING_FACTOR`, not both.

```bash
gcloud metastore services create SERVICE \
  --location=LOCATION \
  --instance-size=INSTANCE_SIZE
```

### Defaults: Dataproc Metastore 1

```bash
gcloud metastore services create SERVICE \
  --location=LOCATION
```

### Advanced settings (Dataproc Metastore 2 or 1)

The source lists every advanced flag in one block; it is kept as a `text` flag list because gcloud 593.0.0 rejects some of these flags together (see Notes):

```text
gcloud metastore services create SERVICE \
  --location=LOCATION \
  --instance-size=INSTANCE_SIZE \
  --scaling-factor=SCALING_FACTOR \
  --port=PORT \
  --tier=TIER \
  --endpoint-protocol=ENDPOINT_PROTOCOL \
  --database-type=DATABASE_TYPE \
  --hive-metastore-version=HIVE_METASTORE_VERSION \
  --data-catalog-sync=DATA_CATALOG_SYNC \
  --release-channel=RELEASE_CHANNEL \
  --hive-metastore-configs=METADATA_OVERRIDE \
  --labels=LABELS \
  --auxiliary-versions=AUXILIARY_VERSION \
  --network=NETWORK \
  --consumer-subnetworks="projects/PROJECT_ID/regions/LOCATION/subnetworks/SUBNET1, projects/PROJECT_ID/regions/LOCATION/subnetworks/SUBNET2" \
  --kerberos-principal=KERBEROS_PRINCIPAL \
  --krb5-config=KRB5_CONFIG \
  --keytab=CLOUD_SECRET \
  --encryption-kms-key=KMS_KEY
```

- Service settings: `SERVICE` is the service name; `LOCATION` the region (you can also set a default location); `PORT` (optional) the TCP port of the Thrift endpoint, `9083` if not set, changing automatically to `443` for a gRPC endpoint; `TIER` (optional for Dataproc Metastore 1) the service tier, `Developer` if not set; `ENDPOINT_PROTOCOL` (optional) the endpoint protocol; `DATABASE_TYPE` (optional) the database type (MySQL is the default, or Spanner); `DATA_CATALOG_SYNC` (optional) enables the Data Catalog sync feature; `HIVE_METASTORE_VERSION` (optional) for example `3.1.2`, the latest version of Hive if not set; `RELEASE_CHANNEL` (optional) `Stable` if not set; `METADATA_OVERRIDE` and `LABELS` (optional) comma-separated `k1=v1,k2=v2,k3=v3`; `AUXILIARY_VERSION` (optional) enables auxiliary versions.
- Scaling settings (optional for Dataproc Metastore 2): `INSTANCE_SIZE` (for example `small`, `medium` or `large`) or `SCALING_FACTOR` (for example `0.1`); if you specify one, don't specify the other.
- Network settings: `NETWORK` is the VPC network, `default` if not set; a network in a different project needs the entire relative resource name, for example `projects/HOST_PROJECT/global/networks/NETWORK_ID`. `SUBNET1`, `SUBNET2` (optional) are up to 5 subnetworks that can access the service (ID, fully-qualified URL or relative name); you can't use them if you specified `--network`.
- Kerberos settings (optional): `KERBEROS_PRINCIPAL` is a principal that exists in both the keytab and the KDC (typically `primary/instance@REALM`, but there is no exact format); `KRB5_CONFIG` the krb5.config file with the KDC and realm information; `CLOUD_SECRET` the relative resource name of a Secret Manager secret version; `KMS_KEY` the key resource ID.

### Hive warehouse override (warehouse directory on Cloud Storage)

`CUSTOMER_DIR` is the Cloud Storage location of the warehouse directory, for example `gs://my-bucket/path/to/location`.

```bash
gcloud metastore services create SERVICE \
  --location=LOCATION \
  --hive-metastore-configs="hive.metastore.warehouse.dir=CUSTOMER_DIR"
```

### Autoscaling (Dataproc Metastore 2, REST)

- Autoscaling and scaling factors are mutually exclusive options: if you turn on autoscaling, you can't manually set a scaling factor or size.
- Autoscaling is only available for single region instances.
- When autoscaling is enabled, existing scaling factors settings are cleared. When it is disabled, existing autoscaling settings are cleared and the scaling factor is set to the last `autoscaling_factor` configured on the service.
- The minimum and maximum autoscaling factors are optional; if not set, the defaults are `0.1` and `6`.

Adapted (not in the official docs): the URL is quoted; the query parameter and body fields use the `metastore` v1 Discovery names (`serviceId`, `scalingConfig`, `autoscalingConfig`, `autoscalingEnabled`, `limitConfig`, `maxScalingFactor`, `minScalingFactor`) instead of the source's snake_case names (see Notes).

```bash
curl -X POST -s -i -H "Authorization: Bearer $(gcloud auth print-access-token)" \
-d '{"scalingConfig":{"autoscalingConfig":{"autoscalingEnabled": true,"limitConfig":{"maxScalingFactor":MAX_SCALING_FACTOR,"minScalingFactor": MIN_SCALING_FACTOR}}}}' \
-H "Content-Type:application/json" \
"https://metastore.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/services?serviceId=SERVICE_ID"
```

### Shared VPC: grant the service agent in the network project

```bash
gcloud projects add-iam-policy-binding NETWORK_PROJECT_ID \
   --role "roles/metastore.serviceAgent" \
   --member "serviceAccount:service-SERVICE_PROJECT_NUMBER@gcp-sa-metastore.iam.gserviceaccount.com"
```

## Notes

- Source: https://docs.cloud.google.com/dataproc-metastore/docs/create-service (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source passes the URL `https://metastore.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/services?service_id=SERVICE_ID` without quotes; the `?` is a glob character in the shell (zsh stops with "no matches found"), so the URL is quoted.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/create (gcloud 593.0.0 help)
- Adapted from the official docs: the Dataproc Metastore 2 default command also showed `--scaling-factor=SCALING_FACTOR`; this page keeps `--instance-size=INSTANCE_SIZE` (the defaults use a medium instance size). Use `--scaling-factor=SCALING_FACTOR` instead of `--instance-size` if you want a scaling factor. In gcloud 593.0.0, `INSTANCE_SIZE` must be one of `extra-large`, `extra-small`, `large`, `medium` or `small`.
- The advanced flag list is not runnable as one command in gcloud 593.0.0. The help allows at most one of `--instance-size`, `--scaling-factor`, `--tier` or the pair `--max-scaling-factor` / `--min-scaling-factor`, and at most one of `--consumer-subnetworks`, `--network` or `--network-config-from-file`; `--data-catalog-sync` is a flag without a value, and `--tier` takes `developer` or `enterprise`. Pick one flag from each group.
- Source inconsistency: the autoscaling REST text defines `MIN_INSTANCES` / `MAX_INSTANCES` (defaults `0.1` / `6`) while the command uses `MIN_SCALING_FACTOR` / `MAX_SCALING_FACTOR`; the command is kept as written. The URL hard-codes `us-central1`.
- Corrected from the official docs: the autoscaling request sends `?service_id=SERVICE_ID` and the body `{"scaling_config":{"autoscaling_config":{"autoscaling_enabled": true,"limit_config":{"max_scaling_factor":...,"min_scaling_factor": ...}}}}`. The `metastore` v1 Discovery document names the `services.create` query parameter `serviceId` and the fields `Service.scalingConfig`, `ScalingConfig.autoscalingConfig`, `AutoscalingConfig.autoscalingEnabled` / `limitConfig` and `LimitConfig.maxScalingFactor` / `minScalingFactor`; the request uses those names.
- If the Hive warehouse directory is on Cloud Storage, set `hive.metastore.warehouse.dir` as a config override; the service needs object read and write permission on that directory.
- For gRPC endpoints, VPC networks are not relevant (network settings are disabled). For Thrift, the service and the cluster must use the same Shared VPC network; with Private Service Connect use subnetworks from the Shared VPC network.
- The Shared VPC grant lets users with `metastore.services.create` in the service project indirectly create addresses and peerings in the network project. If the service agent doesn't exist yet, attempt a creation with a non-existent network to trigger it, then rerun the binding.
- Troubleshooting: do not set an org policy constraint restricting VPC peering; an exhausted RFC 1918 allocated IP range also fails creation.
- Organization Policy itself is covered by the gcp-foundation skill. Try creating services in a disposable project first.
- The source also shows Console steps and REST via APIs Explorer (create method: https://docs.cloud.google.com/dataproc-metastore/docs/reference/rest/v1/projects.locations.services/create).
- Deprecated: Data Catalog metadata search and cataloging are shut down. The Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", and says the deprecation "applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates)" while "The Policy Tag Manager service (taxonomies and policy tags) ... isn't deprecated" (https://docs.cloud.google.com/data-catalog/docs/deprecations, as recorded in the gcp-knowledge-catalog skill, retrieved 2026-11-19). The Data Catalog sync of Dataproc Metastore described here is the earlier procedure; metadata search and cataloging now belong to Knowledge Catalog (formerly Dataplex Universal Catalog, see the gcp-knowledge-catalog skill).

## Related

- [endpoint-protocol.md](./endpoint-protocol.md)
- [attach-dataproc.md](./attach-dataproc.md)
- [version-policy.md](./version-policy.md)
- [backup-metadata.md](./backup-metadata.md)
