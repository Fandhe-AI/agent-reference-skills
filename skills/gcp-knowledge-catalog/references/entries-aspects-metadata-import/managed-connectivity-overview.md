---
source: https://docs.cloud.google.com/knowledge-catalog/docs/managed-connectivity-overview
---

# Open source connectors and managed connectivity pipelines

Two ways to import metadata from third-party sources that have no managed connector: Google-contributed, self-hosted **open source connectors** (release note of December 18, 2026), and your own custom connector run by a Workflows pipeline.

Open source connectors extract metadata from 28 third-party data sources (NoSQL and relational databases, BI tools, messaging systems, orchestration tools and lakehouse platforms, such as MongoDB, MariaDB, Tableau, Apache Kafka, Apache Flink and Apache Iceberg). They are distributed through the `kc-connector` Python CLI and can run in your own environment or with an orchestrator such as Managed Service for Apache Airflow. The CLI uses unmodified DataHub extractors (`acryl-datahub`), converts the output to a metadata import file, uploads it to Cloud Storage and starts a metadata import job. It doesn't create the target entry group: create it first, and read the deletion and access behavior under Options / Props before the first import. Roles, installation and flags are in the `kc-connector` README (https://github.com/GoogleCloudPlatform/knowledge-catalog, `kc-connector/`), which also lists the supported sources.

Managed connectivity pipelines extract and import metadata at scale from third-party data sources into Knowledge Catalog (formerly Dataplex Universal Catalog) using custom connectors and Workflows. Run them on demand or on a recurring schedule to keep the catalog synchronized.

## Signature / Usage

How it works:

1. Build a custom connector that extracts metadata from a data source (for example MySQL, SQL Server or Oracle). The connector must be an Artifact Registry image that can run on Managed Service for Apache Spark.
2. Run the managed connectivity pipeline in Workflows.
3. The pipeline runs the connector, which generates a metadata import file in Cloud Storage, and then runs a metadata import job. It creates the target entry group if it doesn't exist only when `CREATE_ENTRY_GROUP_BOOLEAN` is set to `true`.

The pipeline uses Managed Service for Apache Spark to run the connector and the metadata import API methods to run the import job. The imported metadata consists of entries and their aspects.

The final step is a metadata import job. A request that creates one (Snippet taken from the metadata import API page):

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dataplex.googleapis.com/v1/projects/TARGET_PROJECT_NUMBER/locations/LOCATION_ID/metadataJobs?metadataJobId=METADATA_JOB_ID"
```

## Options / Props

### Import behavior of the open source connectors

| Point | Detail |
|---|---|
| Sync mode | Import jobs run with entry sync mode `FULL` and aspect sync mode `INCREMENTAL`. **Each import deletes any existing entry of the job's entry types in the target entry group that isn't in the import file** |
| Entry group | Use one dedicated entry group per source instance, or an existing group that holds no entries of the same entry types from another source |
| Deletion safety threshold | The CLI stops a run if the import deletes more than 20% of the existing entries in the target entry group (`--max-delete-percent` changes it). Deletions below the threshold aren't blocked |
| Access control | Source roles and ACLs aren't mirrored: any principal with read access to the target entry group can view all entries imported into it. Filter out sensitive assets in the connector recipe |

## Notes

- The CLI is open source software that Google maintains; it isn't covered by a Google Cloud GA service level agreement, and Google doesn't support the underlying `acryl-datahub` extractors. The metadata import API calls and jobs remain covered under the Google Cloud Terms of Service.
- On 2026-12-24 only the HTML page of the source URL described the open source connectors; its `.md.txt` twin still returned the earlier text about managed connectivity pipelines. The custom connector and Workflows material comes from the two guides listed below.
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/managed-connectivity-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/dataplex-release-notes.xml (December 18, 2026 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/knowledge-catalog/docs/import-metadata (the `metadataJobs.create` curl request; it needs a `request.json` body, see import-metadata.md).
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/develop-custom-connector (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/import-using-workflows-custom-source (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [import-metadata.md](./import-metadata.md)
- [connectors.md](./connectors.md)
