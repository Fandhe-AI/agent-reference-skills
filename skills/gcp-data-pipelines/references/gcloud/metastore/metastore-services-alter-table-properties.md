---
source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/alter-table-properties
---

# gcloud metastore services alter-table-properties

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud metastore services alter-table-properties

Adapted (not in the official docs): in this help text, the `alter-table-properties` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services alter-table-properties - alter metadata table
        properties

SYNOPSIS
    gcloud metastore services alter-table-properties
        (SERVICE : --location=LOCATION) --properties=[KEY=VALUE,...]
        --table-name=TABLE_NAME --update-mask=UPDATE_MASK [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Alter metadata table properties from a Dataproc Metastore service's
    underlying metadata store.

    If run asynchronously with --async, exits after printing one operation name
    that can be used to poll the status of the creation via:

        gcloud metastore operations describe

EXAMPLES
    To alter metadata table properties a and b on table-name
    databases/{database_id}/tables/{table_id} , use the update-mask
    properties.a,properties.b , and run:

        $ gcloud metastore services alter-table-properties \
          SERVICE_ID --location=us-central1 \
          --table-name=databases/my-database/tables/my-table \
          --update-mask=properties.a,properties.b --properties=a=1,b=2 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - Arguments and flags that specify the table you want to
     alter. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

REQUIRED FLAGS
     --properties=[KEY=VALUE,...]
        A string where field names are separated by a comma. Describes the
        desired values to mutate. If update-mask is empty, the properties will
        not update. Otherwise, the properties only alter the values whose
        associated paths exist in the update mask.

        For example, the desired key-value pairs.

        a=2,b=3,c=4

     --table-name=TABLE_NAME
        The name of the table containing the properties you're altering in the
        following format.

        databases/{database_id}/tables/{table_id}

     --update-mask=UPDATE_MASK
        A string where field names are separated by a comma. Specifies the
        metadata table properties fields that are overwritten by the update.
        Fields specified in the update-mask are relative to the resource (not
        to the full request). A field is overwritten if it is in the mask.

        For example, given the target properties:

            properties {
              a: 1
              b: 2
            }

        And an update properties:

            properties {
              a: 2
              b: 3
              c: 4
            }

        then if the field mask is:

        properties.b,properties.c

        then the updated result will be:

            properties {
              a: 1
              b: 3
              c: 4
            }

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services alter-table-properties

        $ gcloud beta metastore services alter-table-properties
```

### gcloud beta metastore services alter-table-properties

```text
NAME
    gcloud beta metastore services alter-table-properties - alter metadata
        table properties

SYNOPSIS
    gcloud beta metastore services alter-table-properties
        (SERVICE : --location=LOCATION) --properties=[KEY=VALUE,...]
        --table-name=TABLE_NAME --update-mask=UPDATE_MASK [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services alter-table-properties

```text
NAME
    gcloud alpha metastore services alter-table-properties - alter metadata
        table properties

SYNOPSIS
    gcloud alpha metastore services alter-table-properties
        (SERVICE : --location=LOCATION) --properties=[KEY=VALUE,...]
        --table-name=TABLE_NAME --update-mask=UPDATE_MASK [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud metastore services alter-table-properties` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud metastore services alter-table-properties` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services alter-table-properties` | `--properties=[KEY=VALUE,...]` | REQUIRED FLAGS | A string where field names are separated by a comma. |
| `gcloud metastore services alter-table-properties` | `--table-name=TABLE_NAME` | REQUIRED FLAGS | The name of the table containing the properties you're altering in the following format. |
| `gcloud metastore services alter-table-properties` | `--update-mask=UPDATE_MASK` | REQUIRED FLAGS | A string where field names are separated by a comma. |
| `gcloud metastore services alter-table-properties` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `alter-table-properties` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERVICE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/alter-table-properties (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
