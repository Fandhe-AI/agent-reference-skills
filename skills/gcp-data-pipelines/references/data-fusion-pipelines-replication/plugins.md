---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/plugins
---

# Cloud Data Fusion plugins and plugin types

Plugins move and manage data as it flows from source to sink in a pipeline. Each stage, known as a node, is a customizable module. In the web interface you reach default plugins on the **Studio** page, browse the **Hub** for more, or explore all Cloud Data Fusion plugins. The default plugins are installed in the default namespace of every instance and in any new namespace you create. This page merges the plugins overview and the default plugin types page.

## Signature / Usage

A plugin stage as it appears in a pipeline configuration, with the plugin `name`, `type`, `artifact` and `properties` (the BigQuery target stage of the replication job example in the Replication API reference):

```json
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
```

### Plugin categories (left-hand panel of the Studio page)

- **Source**: source plugins connect to databases, files, or real-time streams where your pipeline reads data. You set up sources for a data pipeline using the web interface, so you don't have to use code to configure low-level connections.
- **Transform**: transformation plugins change data after it's loaded from a source, for example to clone a record, change the file format to JSON, or create a custom transformation using JavaScript.
- **Analytics**: analytics plugins perform aggregations, such as joining data from different sources and running analytics and machine learning operations.
- **Sink**: sink plugins write data to resources such as Cloud Storage, BigQuery, Spanner, relational databases, file systems, and mainframes. You can query the data written to the sink using the web interface or REST API.
- **Conditions and actions**: condition and action plugins schedule actions that take place during a workflow but don't directly manipulate data in the workflow. Examples: schedule a database command to run at the end of your pipeline with the Database action plugin; move files within Cloud Storage with the File Move plugin.
- **Error handlers and alerts**: when stages encounter null values, logical errors, or other errors, error handler plugins catch them. Use them to find errors in the output after a transform or analytics plugin; you can write the errors to a database for analysis.

## Notes

- The plugins page lists the categories as Sources, Transformations, Analytics, Sinks, Conditions and actions, Error handlers and alerts; the plugin types page names them Source, Transform, Analytics, Sink, Conditions and actions, Error handlers and alerts.
- Additional plugins can be downloaded from the Hub (see the "Deploy a plugin" page of the Cloud Data Fusion docs).
- Neither source page has a code block. The borrowed block is one stage of a replication job (a `cdcTarget` plugin from the `bigquery-delta-plugins` artifact).
- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/plugins (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/plugin-types (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/data-fusion/docs/reference/replication-ref

## Related

- [studio-overview.md](./studio-overview.md)
- [replication-ref.md](./replication-ref.md)
