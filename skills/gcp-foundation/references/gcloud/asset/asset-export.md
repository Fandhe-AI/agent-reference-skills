---
source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/export
---

# gcloud asset export

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud asset export

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset export - export the cloud assets to Google Cloud
        Storage/BigQuery

SYNOPSIS
    gcloud asset export
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID)
        (--output-path=OUTPUT_PATH | --output-path-prefix=OUTPUT_PATH_PREFIX
          | [(--bigquery-table=BIGQUERY_TABLE
          : --bigquery-dataset=BIGQUERY_DATASET) : --output-bigquery-force
          --partition-key=PARTITION_KEY --per-asset-type])
        [--asset-types=[ASSET_TYPES,...]] [--content-type=CONTENT_TYPE]
        [--relationship-types=[RELATIONSHIP_TYPES,...]]
        [--snapshot-time=SNAPSHOT_TIME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export the cloud assets to Google Cloud Storage or BigQuery. Use gcloud
    asset operations describe to get the latest status of the operation. Note
    that to export a project different from the project you want to bill, you
    can use --billing-project or authenticate with a service account. See
    https://cloud.google.com/resource-manager/docs/cloud-asset-inventory/gcloud-asset
    for examples of using a service account.

EXAMPLES
    To export a snapshot of assets of type 'compute.googleapis.com/Disk' in
    project 'test-project' at '2019-03-05T00:00:00Z' to
    'gs://bucket-name/object-name' and only export the asset metadata, run:

        $ gcloud asset export --project='test-project' \
            --asset-types='compute.googleapis.com/Disk' \
            --snapshot-time='2019-03-05T00:00:00Z' \
            --output-path='gs://bucket-name/object-name' \
            --content-type='resource'

    To export a snapshot of assets of type 'compute.googleapis.com/Disk' in
    project 'test-project' at '2019-03-05T00:00:00Z' to
    'projects/projectId/datasets/datasetId/tables/table_name', overwrite the
    table if existed, run:

        $ gcloud asset export --project='test-project' \
            --asset-types='compute.googleapis.com/Disk' \
            --snapshot-time='2019-03-05T00:00:00Z' \
            --bigquery-table='projects/projectId/datasets/datasetId/tables/table_name' --output-bigquery-force --content-type='resource'

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          The ID of the folder which is the root asset.

       --organization=ORGANIZATION_ID
          The ID of the organization which is the root asset.

       --project=PROJECT_ID
          The project which is the root asset.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

     The destination path for exporting assets.

     Exactly one of these must be specified:

       --output-path=OUTPUT_PATH
          Google Cloud Storage URI where the results will go. URI must start
          with "gs://". For example, "gs://bucket_name/object_name"

       --output-path-prefix=OUTPUT_PATH_PREFIX
          Google Cloud Storage URI where the results will go. URI must start
          with "gs://". For example, "gs://bucket_name/object_name_prefix", in
          which case each exported object uri is in format:
          "gs://bucket_name/object_name_prefix/<asset type>/<shard number>" and
          it only contains assets for that type.

       Or at least one of these can be specified:

         The BigQuery destination for exporting assets.

         --output-bigquery-force
            If the destination table already exists and this flag is specified,
            the table will be overwritten by the contents of assets snapshot.
            If the flag is not specified and the destination table already
            exists, the export call returns an error.

         --partition-key=PARTITION_KEY
            If specified. the snapshot results will be written to partitioned
            table(s) with two additional timestamp columns, readTime and
            requestTime, one of which will be the partition key. PARTITION_KEY
            must be one of: read-time, request-time.

         --per-asset-type
            If the flag is specified, the snapshot results will be written to
            one or more tables, each of which contains results of one asset
            type.

         Table resource - The bigquery-table export to. The arguments in this
         group can be used to specify the attributes of this resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument --bigquery-table on the command line with a
            fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         This must be specified.

           --bigquery-table=BIGQUERY_TABLE
              ID of the table or fully qualified identifier for the table.

              To set the table attribute:
              o provide the argument --bigquery-table on the command line.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --bigquery-dataset=BIGQUERY_DATASET
              The id of the BigQuery dataset.

              To set the bigquery-dataset attribute:
              o provide the argument --bigquery-table on the command line
                with a fully specified name;
              o provide the argument --bigquery-dataset on the command line.

OPTIONAL FLAGS
     --asset-types=[ASSET_TYPES,...]
        A list of asset types (i.e., "compute.googleapis.com/Disk") to take a
        snapshot. If specified and non-empty, only assets matching the
        specified types will be returned. See
        http://cloud.google.com/asset-inventory/docs/supported-asset-types for
        supported asset types.

     --content-type=CONTENT_TYPE
        Asset content type. If specified, only content matching the specified
        type will be returned. Otherwise, no content but the asset name will be
        returned. Specifying resource will export resource metadata, specifying
        iam-policy will export the IAM policy for each child asset, specifying
        org-policy will export the Org Policy set on child assets, specifying
        access-policy will export the Access Policy set on child assets,
        specifying os-inventory will export the OS inventory of VM instances,
        and specifying relationship will export relationships of the assets.
        CONTENT_TYPE must be one of: resource, iam-policy, org-policy,
        access-policy, os-inventory, relationship.

     --relationship-types=[RELATIONSHIP_TYPES,...]
        A list of relationship types (i.e., "INSTANCE_TO_INSTANCEGROUP") to
        take a snapshot. This argument will only be honoured if
        content_type=RELATIONSHIP. If specified and non-empty, only
        relationships matching the specified types will be returned. See
        http://cloud.google.com/asset-inventory/docs/supported-asset-types for
        supported relationship types.

     --snapshot-time=SNAPSHOT_TIME
        Timestamp to take a snapshot on assets. This can only be a current or
        past time. If not specified, the current time will be used. Due to
        delays in resource data collection and indexing, there is a volatile
        window during which running the same query at different times may
        return different results. See $ gcloud topic datetimes for information
        on time formats.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset export

        $ gcloud beta asset export
```

### gcloud beta asset export

```text
NAME
    gcloud beta asset export - export the cloud assets to Google Cloud
        Storage/BigQuery

SYNOPSIS
    gcloud beta asset export
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID)
        (--output-path=OUTPUT_PATH | --output-path-prefix=OUTPUT_PATH_PREFIX
          | [(--bigquery-table=BIGQUERY_TABLE
          : --bigquery-dataset=BIGQUERY_DATASET) : --output-bigquery-force
          --partition-key=PARTITION_KEY --per-asset-type])
        [--asset-types=[ASSET_TYPES,...]] [--content-type=CONTENT_TYPE]
        [--relationship-types=[RELATIONSHIP_TYPES,...]]
        [--snapshot-time=SNAPSHOT_TIME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset export

```text
NAME
    gcloud alpha asset export - export the cloud assets to Google Cloud
        Storage/BigQuery

SYNOPSIS
    gcloud alpha asset export
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID)
        (--output-path=OUTPUT_PATH | --output-path-prefix=OUTPUT_PATH_PREFIX
          | [(--bigquery-table=BIGQUERY_TABLE
          : --bigquery-dataset=BIGQUERY_DATASET) : --output-bigquery-force
          --partition-key=PARTITION_KEY --per-asset-type])
        [--asset-types=[ASSET_TYPES,...]] [--content-type=CONTENT_TYPE]
        [--relationship-types=[RELATIONSHIP_TYPES,...]]
        [--snapshot-time=SNAPSHOT_TIME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud asset export` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The ID of the folder which is the root asset. |
| `gcloud asset export` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The ID of the organization which is the root asset. |
| `gcloud asset export` | `--project=PROJECT_ID` | REQUIRED FLAGS | The project which is the root asset. |
| `gcloud asset export` | `--output-path=OUTPUT_PATH` | REQUIRED FLAGS | Google Cloud Storage URI where the results will go. |
| `gcloud asset export` | `--output-path-prefix=OUTPUT_PATH_PREFIX` | REQUIRED FLAGS | Google Cloud Storage URI where the results will go. |
| `gcloud asset export` | `--output-bigquery-force` | REQUIRED FLAGS | If the destination table already exists and this flag is specified, the table will be overwritten by the contents of assets snapshot. |
| `gcloud asset export` | `--partition-key=PARTITION_KEY` | REQUIRED FLAGS | If specified. the snapshot results will be written to partitioned table(s) with two additional timestamp columns, readTime and requestTime, one of which will be the partition key. |
| `gcloud asset export` | `--per-asset-type` | REQUIRED FLAGS | If the flag is specified, the snapshot results will be written to one or more tables, each of which contains results of one asset type. |
| `gcloud asset export` | `--bigquery-table=BIGQUERY_TABLE` | REQUIRED FLAGS | ID of the table or fully qualified identifier for the table. |
| `gcloud asset export` | `--bigquery-dataset=BIGQUERY_DATASET` | REQUIRED FLAGS | The id of the BigQuery dataset. |
| `gcloud asset export` | `--asset-types=[ASSET_TYPES,...]` | OPTIONAL FLAGS | A list of asset types (i.e., "compute.googleapis.com/Disk") to take a snapshot. |
| `gcloud asset export` | `--content-type=CONTENT_TYPE` | OPTIONAL FLAGS | Asset content type. |
| `gcloud asset export` | `--relationship-types=[RELATIONSHIP_TYPES,...]` | OPTIONAL FLAGS | A list of relationship types (i.e., "INSTANCE\_TO\_INSTANCEGROUP") to take a snapshot. |
| `gcloud asset export` | `--snapshot-time=SNAPSHOT_TIME` | OPTIONAL FLAGS | Timestamp to take a snapshot on assets. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/export (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
