---
source: https://docs.cloud.google.com/bigquery/docs/connect-to-spark
---

# Connect BigQuery to Apache Spark (Spark connection)

An Apache Spark connection in BigQuery connects BigQuery to Managed Service for Apache Spark so that you can run stored procedures for Apache Spark. You create the connection, grant its service account the needed permissions, and share the connection with users. This is a BigQuery connection resource (BigQuery Connection API), not the Spark BigQuery connector library.

## Signature / Usage

### Create a connection with bq

Adapted (not in the official docs): added the missing `\` after `--location=LOCATION` so that `CONNECTION_ID` is part of the command (the source breaks the continuation).

```bash
bq mk --connection --connection_type='SPARK' \
 --properties=PROPERTIES \
 --project_id=PROJECT_ID \
 --location=LOCATION \
 CONNECTION_ID
```

Example `PROPERTIES` value (optional Dataproc Metastore and Persistent History Server):

```text
--properties='{
"metastoreServiceConfig": {"metastoreService": "METASTORE_SERVICE_NAME"},
"sparkHistoryServerConfig": {"dataprocCluster": "MANAGED_SERVICE_FOR_APACHE_SPARK_CLUSTER_NAME"}
}'
```

### Retrieve the service account ID

```bash
bq show --location=LOCATION --connection PROJECT_ID.LOCATION.CONNECTION_ID
```

The output lists a `serviceAccountId` such as `bqserver@example.iam.gserviceaccount.com` in the connection properties.

## Notes

- Before you begin: enable the BigQuery Connection API; creating a connection needs `roles/bigquery.connectionAdmin` on the project. Optional: create a Dataproc Metastore service, and a Managed Service for Apache Spark Persistent History Server (PHS).
- Placeholders: `PROPERTIES` is a key-value pair with connection-specific parameters in JSON format; `METASTORE_SERVICE_NAME` is the Dataproc Metastore with a gRPC network configuration, for example `projects/my-project-id/locations/us-central1/services/my-service`; `MANAGED_SERVICE_FOR_APACHE_SPARK_CLUSTER_NAME` is the Spark History Server configuration, for example `projects/my-project-id/regions/us-central1/clusters/my-cluster`; `LOCATION` is where the connection is stored, for example `US`; `CONNECTION_ID` is the last section of the fully qualified connection ID, for example `myconnection`.
- Locations: a connection in the BigQuery US multi-region can reference a Spark History Server or a Dataproc Metastore in any single region in the US geographic area, such as `us-central1`, `us-east4`, or `us-west2`; a connection in the BigQuery EU multi-region can reference them in member states of the European Union, such as `europe-north1` or `europe-west3`; a connection in a single region (for example `us-east4`) can only reference resources in the same region.
- Grant the connection's service account: to read and write BigQuery, `bigquery.tables.*` on your tables and `bigquery.readsessions.*` on your project (`roles/bigquery.admin` includes them), plus `bigquery.jobs.create` on your project if the procedure writes to a temporary Cloud Storage bucket and then loads the data to BigQuery; to read and write Cloud Storage, `storage.objects.*` on your objects (`roles/storage.objectAdmin` includes it); if the connection specifies Dataproc Metastore, `metastore.services.get` on the metastore (`roles/metastore.metadataViewer` includes it) and `roles/storage.objectAdmin` on the bucket of the Hive warehouse directory (`hive.metastore.warehouse.dir`), and operations on the metastore might need additional permissions; if the connection specifies a Persistent History Server, `roles/dataproc.viewer` on the server (contains `dataproc.clusters.get`) and `roles/storage.objectAdmin` on the bucket set for `spark:spark.history.fs.logDirectory`.
- Share connections: `roles/bigquery.connectionUser` enables users to use connections to connect with external data sources and run queries on them; `roles/bigquery.connectionAdmin` enables users to manage connections.
- You cannot share a connection with the bq command-line tool. Use the Console or the BigQuery Connections REST API method `projects.locations.connections.setIAM` with a `policy` resource.
- Corrected from the official docs: the source's `bq mk` block ends `--location=LOCATION` followed by a new line with `CONNECTION_ID` and no `\`.
- A custom service account can be used for data access instead (see the stored-procedures page).
- Managed Service for Apache Spark was formerly named Dataproc; the gcloud group is still `dataproc`.
- Omitted: Console creation and sharing steps, and the Java `ShareConnection` client sample.
- Source: https://docs.cloud.google.com/bigquery/docs/connect-to-spark (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [spark-procedures.md](./spark-procedures.md)
