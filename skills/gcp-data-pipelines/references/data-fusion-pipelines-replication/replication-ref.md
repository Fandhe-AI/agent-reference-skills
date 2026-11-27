---
source: https://docs.cloud.google.com/data-fusion/docs/reference/replication-ref
---

# Replication API reference (CDAP REST)

A Cloud Data Fusion replication job is a CDAP application and can be managed with the CDAP REST APIs. The commands below use `AUTH_TOKEN` (Google Cloud CLI access credentials) and `CDAP_ENDPOINT` (CDAP API endpoint); set up these environment variables before using the REST API (see the CDAP REST API reference).

## Signature / Usage

### Create a replication job

Use the CDAP application deployment API:

```text
PUT -H "Authorization: Bearer ${AUTH_TOKEN}" "${CDAP_ENDPOINT}/v3/namespaces/namespace-id/apps/replicator-name"
```

Example (partial) config sent in the request body:

```json
{
    "name": "my-sample-pipeline",
    "artifact": {
        "name": "delta-app",
        "version": "0.6.2",
        "scope": "SYSTEM"
    },
    "config": {
        "connections": [
            {
                "from": "Oracle (by Datastream)",
                "to": "BigQuery"
            }
        ],
        "stages": [
            {
                "name": "Oracle (by Datastream)",
                "plugin": {
                    "name": "OracleDatastream",
                    "type": "cdcSource",
                    "artifact": {
                        "name": "datastream-delta-plugins",
                        "version": "0.4.2",
                        "scope": "SYSTEM"
                    },
                    "properties": {
                        "usingExistingStream": "false",
                        "region": "us-central1",
                        "connectivityMethod": "ip-allowlisting",
                        "port": "1521",
                        "sid": "ORCL",
                        "replicateExistingData": "true",
                        "project": "auto-detect",
                        "dsServiceAccountKey": "auto-detect",
                        "gcsServiceAccountKey": "auto-detect",
                        "host": "",
                        "user": "",
                        "password": ""
                    }
                }
            },
            {
                "name": "BigQuery",
                "plugin": {
                    "name": "bigquery",
                    "type": "cdcTarget",
                    "artifact": {
                        "name": "bigquery-delta-plugins",
                        "version": "0.6.3",
                        "scope": "SYSTEM"
                    },
                    "properties": {
                        "project": "auto-detect",
                        "serviceAccountKey": "auto-detect",
                        "stagingBucketLocation": "us",
                        "loadInterval": "90",
                        "stagingTablePrefix": "_staging_",
                        "requireManualDrops": "false",
                        "softDeletes": "false",
                        "datasetName": "mysampledataset"
                    }
                }
            }
        ],
        "tables": [
            {
                "database": "ORCL",
                "table": "MYTABLE1",
                "schema": "HR"
            },
            {
                "database": "ORCL",
                "table": "MYTABLE2",
                "schema": "HR"
            }
        ],
        "parallelism": {
            "numInstances": 1
        },
        "tableTransformations": []
    }
}
```

### List replication jobs

```text
GET -H "Authorization: Bearer ${AUTH_TOKEN}" "${CDAP_ENDPOINT}/v3/namespaces/namespace-id/apps"
```

### View replication job details

```text
GET -H "Authorization: Bearer ${AUTH_TOKEN}" "${CDAP_ENDPOINT}/v3/namespaces/namespace-id/apps/replicator-name"
```

### Start a replication job

```text
POST -H "Authorization: Bearer ${AUTH_TOKEN}" "${CDAP_ENDPOINT}/v3/namespaces/namespace-id/apps/replicator-name/workers/DeltaWorker/start"
```

### Stop a replication job

```text
POST -H "Authorization: Bearer ${AUTH_TOKEN}" "${CDAP_ENDPOINT}/v3/namespaces/namespace-id/apps/replicator-name/workers/DeltaWorker/stop"
```

## Notes

- Parameters: `namespace-id` is the namespace in which to create the replication job (create), of the replication jobs to list (list), or of the replication job to view, start or stop. If your pipeline belongs to a Basic edition instance, the namespace ID is always `default`; if it belongs to an Enterprise edition instance, you can create a namespace. `replicator-name` is the replicator name (create, view, start, stop).
- Source: https://docs.cloud.google.com/data-fusion/docs/reference/replication-ref (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The request lines are CDAP REST calls in `METHOD -H header URL` form, not runnable `curl` commands; they are kept verbatim and tagged `text`, and the JSON body is a separate block in the source.
- The example config is partial. Its contents depend on the Cloud Data Fusion instance and plugin versions; to get started, export an existing replication job or draft to use as a template for the request body.
- The example leaves `host`, `user` and `password` empty. The macros page describes `${secure(password)}`, which pulls a password from the Secure Store at runtime in plugin properties; this page does not say whether replication job properties accept macros (not confirmed in the official docs).
- The artifact versions shown (`delta-app` 0.6.2, `datastream-delta-plugins` 0.4.2, `bigquery-delta-plugins` 0.6.3) are as written in the source.
- Start and stop act on the replication worker `DeltaWorker`. Stopping a job stops it from processing changes from the source.

## Related

- [replication.md](./replication.md)
- [enable-replication.md](./enable-replication.md)
- [plugins.md](./plugins.md)
