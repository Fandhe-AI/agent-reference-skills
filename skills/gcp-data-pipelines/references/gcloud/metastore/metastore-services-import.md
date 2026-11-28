---
source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/import
---

# gcloud metastore services import

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud metastore services import gcs

Adapted (not in the official docs): in this help text, the `gcs` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IMPORT_ID`, `SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services import gcs - import metadata into a Dataproc
        Metastore service from Google Cloud Storage

SYNOPSIS
    gcloud metastore services import gcs (SERVICE : --location=LOCATION)
        --database-dump=DATABASE_DUMP --import-id=IMPORT_ID [--async]
        [--description=DESCRIPTION] [--dump-type=DUMP_TYPE; default="mysql"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import metadata into a Dataproc Metastore service from Google Cloud
    Storage.

    If run asynchronously with --async, exits after printing the operation name
    that can be used to poll the status of the export via:

        gcloud metastore operations describe

EXAMPLES
    To import metadata with the name IMPORT_ID and description testing
    description into service SERVICE_ID from a database dump with uri
    gs://database-dump and database type mysql, run:

        $ gcloud metastore services import gcs SERVICE_ID \
          --import-id=IMPORT_ID --description='testing description' \
          --dump-type=mysql --database-dump=gs://database-dump \
          --project=PROJECT_ID \
          --location=LOCATION

POSITIONAL ARGUMENTS
     Service resource - Arguments and flags that specify the Dataproc Metastore
     service you want to import. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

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
     --database-dump=DATABASE_DUMP
        A Cloud Storage object URI that specifies a database dump from which to
        import metadata. It must begin with gs://.

     --import-id=IMPORT_ID
        The ID of this metadata import.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description of this metadata import.

     --dump-type=DUMP_TYPE; default="mysql"
        The type of the database dump;. If unspecified, defaults to mysql.
        DUMP_TYPE must be one of:

         avro
            Database dump contains AVRO files.

         mysql
            Database dump is a MYSQL dump file.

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

        $ gcloud alpha metastore services import gcs

        $ gcloud beta metastore services import gcs
```

### gcloud beta metastore services import gcs

```text
NAME
    gcloud beta metastore services import gcs - import metadata into a Dataproc
        Metastore service from Google Cloud Storage

SYNOPSIS
    gcloud beta metastore services import gcs (SERVICE : --location=LOCATION)
        --database-dump=DATABASE_DUMP --import-id=IMPORT_ID [--async]
        [--description=DESCRIPTION] [--dump-type=DUMP_TYPE; default="mysql"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services import gcs

```text
NAME
    gcloud alpha metastore services import gcs - import metadata into a
        Dataproc Metastore service from Google Cloud Storage

SYNOPSIS
    gcloud alpha metastore services import gcs (SERVICE : --location=LOCATION)
        --database-dump=DATABASE_DUMP --import-id=IMPORT_ID [--async]
        [--description=DESCRIPTION] [--dump-type=DUMP_TYPE; default="mysql"]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud metastore services import gcs` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud metastore services import gcs` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services import gcs` | `--database-dump=DATABASE_DUMP` | REQUIRED FLAGS | A Cloud Storage object URI that specifies a database dump from which to import metadata. |
| `gcloud metastore services import gcs` | `--import-id=IMPORT_ID` | REQUIRED FLAGS | The ID of this metadata import. |
| `gcloud metastore services import gcs` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud metastore services import gcs` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description of this metadata import. |
| `gcloud metastore services import gcs` | `--dump-type=DUMP_TYPE` | OPTIONAL FLAGS | The type of the database dump;. Default: "mysql". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `gcs` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`IMPORT_ID`, `SERVICE_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/import (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
