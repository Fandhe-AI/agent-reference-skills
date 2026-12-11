---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/bq/tables
---

# gcloud bq tables

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha bq tables config export

Adapted (not in the official docs): in this help text, the `export` examples name the target project with the `PROJECT_ID` placeholder, and the single-table examples add `--dataset=DATASET`, which the SYNOPSIS requires with the short ID; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq tables config export - export the configuration for a
        Google BigQuery table

SYNOPSIS
    gcloud alpha bq tables config export ([TABLE : --dataset=DATASET] --all)
        [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a table, run:

        $ gcloud alpha bq tables config export my-table \
            --project=PROJECT_ID \
            --dataset=DATASET

    To export the configuration for a table to a file, run:

        $ gcloud alpha bq tables config export my-table --path=/path/to/dir/ \
            --project=PROJECT_ID --dataset=DATASET

    To export the configuration for a table in Terraform HCL format, run:

        $ gcloud alpha bq tables config export my-table \
            --resource-format=terraform \
            --project=PROJECT_ID --dataset=DATASET

    To export the configurations for all tables within a project, run:

        $ gcloud alpha bq tables config export --all \
            --project=PROJECT_ID
```

### gcloud alpha bq tables copy

Adapted (not in the official docs): in this help text, the `copy` example names the target project with the `PROJECT_ID` placeholder, adds `--destination-dataset=DESTINATION_DATASET`, which the SYNOPSIS requires, and words the description to match (source table in `my-dataset`, destination in `DESTINATION_DATASET`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq tables copy - copy one BigQuery table to another

SYNOPSIS
    gcloud alpha bq tables copy
        (--destination=DESTINATION : --destination-dataset=DESTINATION_DATASET)
        (--source=SOURCE : --source-dataset=SOURCE_DATASET) [--async]
        [--job-id=JOB_ID] [--overwrite] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following copies table my-table in dataset my-dataset to table
    my-other-table in dataset DESTINATION_DATASET, overwriting destination if
    it exists:

        $ gcloud alpha bq tables copy --source my-table \
            --destination my-other-table --source-dataset my-dataset \
            --overwrite \
            --project=PROJECT_ID \
            --destination-dataset=DESTINATION_DATASET
```

### gcloud alpha bq tables create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATASET_ID`, `TABLE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq tables create - create a new BigQuery table

SYNOPSIS
    gcloud alpha bq tables create (TABLE : --dataset=DATASET)
        [--description=DESCRIPTION] [--expiration=EXPIRATION] [--overwrite]
        [--schema=[FIELD_NAME=FIELD_TYPE,...] | --schema-file=PATH_TO_FILE
          | [--view=VIEW : --use-legacy-sql]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates a table with ID TABLE_ID in DATASET_ID:

        $ gcloud alpha bq tables create \
            /projects/PROJECT_ID/datasets/DATASET_ID/tables/TABLE_ID \
            --description 'My New Table' \
            --project=PROJECT_ID

    The following command creates a view with ID my-view in dataset
    my-other-dataset:

        $ gcloud alpha bq tables create my-view --dataset my-other-dataset \
            --view \
            'SELECT field1, field3 FROM
         `my-project.my-other-dataset.my-table`' \
            --project=PROJECT_ID
```

### gcloud alpha bq tables delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TABLE_ID`), and adds `--dataset=DATASET`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq tables delete - delete a BigQuery table

SYNOPSIS
    gcloud alpha bq tables delete (TABLE : --dataset=DATASET)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command deletes a table with ID TABLE_ID

        $ gcloud alpha bq tables delete TABLE_ID \
            --project=PROJECT_ID \
            --dataset=DATASET
```

### gcloud alpha bq tables describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TABLE_ID`), and adds `--dataset=DATASET`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq tables describe - describe a BigQuery table

SYNOPSIS
    gcloud alpha bq tables describe (TABLE : --dataset=DATASET)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command fetches details about a table with ID TABLE_ID

        $ gcloud alpha bq tables describe TABLE_ID \
            --project=PROJECT_ID \
            --dataset=DATASET
```

### gcloud alpha bq tables insert

Adapted (not in the official docs): in this help text, the `insert` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATASET_ID`, `TABLE_ID`), also in its description, and drops `--table`, which `insert` does not have (TABLE is a positional argument); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq tables insert - insert records specified into an existing
        table

SYNOPSIS
    gcloud alpha bq tables insert (TABLE : --dataset=DATASET)
        --data=PATH_TO_FILE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command inserts rows from data_file.json into TABLE_ID in
    DATASET_ID:

        $ gcloud alpha bq tables insert \
            /projects/PROJECT_ID/datasets/DATASET_ID/tables/TABLE_ID \
            --data data_file.json \
            --project=PROJECT_ID
```

### gcloud alpha bq tables list

```text
NAME
    gcloud alpha bq tables list - list all BigQuery tables and views in a
        dataset

SYNOPSIS
    gcloud alpha bq tables list --dataset=DATASET [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command list all tables the specified dataset

        $ gcloud alpha bq tables list --dataset my-dataset
```

### gcloud alpha bq tables show-rows

```text
NAME
    gcloud alpha bq tables show-rows - display selected rows in a specified
        table or view

SYNOPSIS
    gcloud alpha bq tables show-rows (--table=TABLE : --dataset=DATASET)
        [--limit=LIMIT; default=100] [--start=START] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command displays 150 rows of my-table in my-dataset starting
    from row 10:

        $ gcloud alpha bq tables show-rows \
            --table \
            /projects/myproject/datasets/my-dataset/tables/my-table \
            --limit 150 --start 10
```

### gcloud alpha bq tables update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATASET_ID`, `TABLE_ID`), also in its description, and changes `--relax-columns name,tags` to `value,tags` so that the columns match the description (the help text says the `value` and `tags` columns); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq tables update - update a new BigQuery table

SYNOPSIS
    gcloud alpha bq tables update (TABLE : --dataset=DATASET)
        [--description=DESCRIPTION] [--expiration=EXPIRATION]
        [--relax-columns=[FIELD_NAME,...]]
        [--add-columns=[FIELD_NAME=FIELD_TYPE,...]
          | --add-columns-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command updates the description on a table with ID TABLE_ID
    in DATASET_ID:

        $ gcloud alpha bq tables update \
            /projects/PROJECT_ID/datasets/DATASET_ID/tables/TABLE_ID \
            --description 'My New Table' \
            --project=PROJECT_ID

    The following command changes the schema mode from REQUIRED to NULLABLE on
    the value and tags columns in a table with ID TABLE_ID in dataset
    my-other-dataset:

        $ gcloud alpha bq tables update TABLE_ID \
            --dataset my-other-dataset --relax-columns value,tags \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha bq tables config export` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud alpha bq tables config export` | `--dataset=DATASET` | POSITIONAL ARGUMENTS | The id of the BigQuery dataset. |
| `gcloud alpha bq tables config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha bq tables config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha bq tables config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |
| `gcloud alpha bq tables copy` | `--destination=DESTINATION` | REQUIRED FLAGS | ID of the table or fully qualified identifier for the table. |
| `gcloud alpha bq tables copy` | `--destination-dataset=DESTINATION_DATASET` | REQUIRED FLAGS | The id of the BigQuery dataset. |
| `gcloud alpha bq tables copy` | `--source=SOURCE` | REQUIRED FLAGS | ID of the table or fully qualified identifier for the table. |
| `gcloud alpha bq tables copy` | `--source-dataset=SOURCE_DATASET` | REQUIRED FLAGS | The id of the BigQuery dataset. |
| `gcloud alpha bq tables copy` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha bq tables copy` | `--job-id=JOB_ID` | OPTIONAL FLAGS | A unique job ID to use for the request. |
| `gcloud alpha bq tables copy` | `--overwrite` | OPTIONAL FLAGS | Overwrite if the resource already exists. |
| `gcloud alpha bq tables create` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud alpha bq tables create` | `--dataset=DATASET` | POSITIONAL ARGUMENTS | The id of the BigQuery dataset. |
| `gcloud alpha bq tables create` | `--description=DESCRIPTION` | FLAGS | Description of the table. |
| `gcloud alpha bq tables create` | `--expiration=EXPIRATION` | FLAGS | How long after creation should this table or view expire e.g. 1d, 2w etc. |
| `gcloud alpha bq tables create` | `--overwrite` | FLAGS | Overwrite if the resource already exists. |
| `gcloud alpha bq tables create` | `--schema=[FIELD_NAME=FIELD_TYPE,...]` | FLAGS | A comma-separated list of entries of the form FIELD\_NAME\[=FIELD\_TYPE\] specifying field names and types for the table being created. |
| `gcloud alpha bq tables create` | `--schema-file=PATH_TO_FILE` | FLAGS | The name of a JSON file containing a single object containing an array each element of which is an object with properties name, type, and, optionally a mode (one of: NULLABLE, REQUIRED or REPEATED), specifying a schema for the table being created. |
| `gcloud alpha bq tables create` | `--view=VIEW` | FLAGS | Create a view with this SQL query. |
| `gcloud alpha bq tables create` | `--use-legacy-sql` | FLAGS | If specified, query will use BigQuery's legacy SQL syntax. |
| `gcloud alpha bq tables delete` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud alpha bq tables delete` | `--dataset=DATASET` | POSITIONAL ARGUMENTS | The id of the BigQuery dataset. |
| `gcloud alpha bq tables describe` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud alpha bq tables describe` | `--dataset=DATASET` | POSITIONAL ARGUMENTS | The id of the BigQuery dataset. |
| `gcloud alpha bq tables insert` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud alpha bq tables insert` | `--dataset=DATASET` | POSITIONAL ARGUMENTS | The id of the BigQuery dataset. |
| `gcloud alpha bq tables insert` | `--data=PATH_TO_FILE` | REQUIRED FLAGS | The file containing the newline-delimited array of JSON objects representing rows to insert. |
| `gcloud alpha bq tables list` | `--dataset=DATASET` | REQUIRED FLAGS | ID of the dataset or fully qualified identifier for the dataset. |
| `gcloud alpha bq tables list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha bq tables list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha bq tables list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha bq tables list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha bq tables show-rows` | `--table=TABLE` | REQUIRED FLAGS | ID of the table or fully qualified identifier for the table. |
| `gcloud alpha bq tables show-rows` | `--dataset=DATASET` | REQUIRED FLAGS | The id of the BigQuery dataset. |
| `gcloud alpha bq tables show-rows` | `--limit=LIMIT` | OPTIONAL FLAGS | How many rows to return in the result. Default: 100. |
| `gcloud alpha bq tables show-rows` | `--start=START` | OPTIONAL FLAGS | First row to return in the result. |
| `gcloud alpha bq tables update` | `TABLE` | POSITIONAL ARGUMENTS | ID of the table or fully qualified identifier for the table. |
| `gcloud alpha bq tables update` | `--dataset=DATASET` | POSITIONAL ARGUMENTS | The id of the BigQuery dataset. |
| `gcloud alpha bq tables update` | `--description=DESCRIPTION` | FLAGS | Description of the table. |
| `gcloud alpha bq tables update` | `--expiration=EXPIRATION` | FLAGS | How long after creation should this table or view expire e.g. 1d, 2w etc. |
| `gcloud alpha bq tables update` | `--relax-columns=[FIELD_NAME,...]` | FLAGS | A comma-separated list of field names in the current schema that should have their mode changed from REQUIRED to NULLABLE. |
| `gcloud alpha bq tables update` | `--add-columns=[FIELD_NAME=FIELD_TYPE,...]` | FLAGS | A comma-separated list of entries of the form FIELD\_NAME\[=FIELD\_TYPE\] specifying field names and types for the columns being added to the table. |
| `gcloud alpha bq tables update` | `--add-columns-file=PATH_TO_FILE` | FLAGS | The name of a JSON file containing a single object containing an array each element of which is an object with properties name, type, and, optionally a mode (one of: NULLABLE or REPEATED), specifying the columns to be added to the table. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `copy` / `create` / `delete` / `export` / `insert` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The `update` example's `--relax-columns name,tags` is changed to `value,tags` to match its description (the columns the help text says it relaxes). Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DATASET_ID`, `TABLE_ID`), also in their descriptions. Examples that name the resource by a short ID and omit the `--dataset` / `--destination-dataset` that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--dataset=DATASET`, `--destination-dataset=DESTINATION_DATASET`; the `copy` example's description is reworded to name `my-dataset` as the source and `DESTINATION_DATASET` as the destination, since the command overwrites the destination. The `insert` example drops `--table`, which that command does not have (TABLE is a positional argument).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that name the resource by a short ID and omit the `--dataset` that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--dataset=DATASET`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/bq/tables (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
