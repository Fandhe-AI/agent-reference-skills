---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/components/overview
---

# Components overview

Clusters feature installed components (in the image, active at creation), optional components (selected at creation) and initialization action components (installed by an init action you specify).

## Signature / Usage

### Add optional components

```text
gcloud dataproc clusters create CLUSTER_NAME \
  --optional-components=COMPONENT-NAME(s) \
  ... other flags
```

Use the component names from the table below. In the REST API use `SoftwareConfig.Component` in a `clusters.create` request.

## Options / Props

### Available optional components

| Optional component | Name in gcloud commands and API requests | Image version | Release stage |
|---|---|---|---|
| Delta Lake | DELTA | 2.2.46 and later | GA |
| Docker | DOCKER | 1.5 and later | GA |
| Flink | FLINK | 1.5 and later | GA |
| HBase | HBASE | 1.5 and later (not available in 2.1 and later) | Deprecated |
| Hive WebHCat | HIVE_WEBHCAT | 1.3 and later | GA |
| Hudi | HUDI | 1.5 and later | GA |
| Iceberg | ICEBERG | 2.2 and later | GA |
| Jupyter Notebook | JUPYTER | 1.3 and later | GA |
| Pig | PIG | 1.5* and later | GA |
| Presto | PRESTO | 1.3 and later (not available in 2.1 and later) | GA |
| Ranger | RANGER | 1.3 and later | GA |
| Solr | SOLR | 1.3 and later | GA |
| Trino | TRINO | 2.1 and later | GA |
| Zeppelin Notebook | ZEPPELIN | 1.3 and later | GA |
| ZooKeeper | ZOOKEEPER | 1.0 and later | GA |

## Notes

- Installation by image version: on `2.2` and earlier image versions, optional components are automatically installed; selected ones are activated and non-selected ones are uninstalled at cluster creation. On `2.3` and later, all optional components are installed during cluster creation except Jupyter, Iceberg and Delta Lake, which are pre-installed; pre-installed optional components are removed if they are not enabled when the cluster is created.
- The source's gcloud block elides the remaining flags (`... other flags`); `gcloud dataproc clusters create` needs `--region=REGION` (gcloud 593.0.0 help), so add it with your other flags.
- To avoid increased startup time on `2.3`+ images, create a custom image with optional components pre-installed by running `generate_custom_image.py` with the `--optional-components` flag.
- Optional components are installed before initialization actions run. They are tested as compatible with specific versions and enabled with a creation parameter (initialization actions require a script).
- Apache Pig is an optional component in image versions 2.3 and later; it was pre-installed in `2.2` and earlier.
- The usage examples apply to GA components. The source's prose names `gcloud beta dataproc clusters create`; the example uses the GA `gcloud dataproc clusters create`, which has `--optional-components` in gcloud 593.0.0.
- Component web interfaces can be reached through Component Gateway without SSH tunnels or firewall changes.
- The source also shows Console steps (select checkboxes under Optional components). The gcloud block uses `...` and is shown as `text`.
- Naming: formerly Dataproc.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/components/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [gateways.md](./gateways.md)
- [init-actions.md](./init-actions.md)
- [versioning-overview.md](./versioning-overview.md)
