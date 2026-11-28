---
source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/query-metadata
---

# gcloud metastore services query-metadata

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud metastore services query-metadata

```text
NAME
    gcloud metastore services query-metadata - execute a SQL query against a
        Dataproc Metastore Service's metadata

SYNOPSIS
    gcloud metastore services query-metadata (SERVICE : --location=LOCATION)
        --query=QUERY [--format=FORMAT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Execute a SQL query against a Dataproc Metastore Service's metadata.

EXAMPLES
    To query metadata against a Dataproc Metastore service with the name
    my-metastore-service in location us-central1, and the sql query "show
    tables;", run:

        $ gcloud metastore services query-metadata my-metastore-service \
            --location=us-central1 --query="show tables;"

POSITIONAL ARGUMENTS
     Service resource - The service to query metadata. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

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
          Location to which the service belongs.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

REQUIRED FLAGS
     --query=QUERY
        Use Google Standard SQL query for Cloud Spanner and MySQL query syntax
        for Cloud SQL. Cloud Spanner SQL is described at
        https://cloud.google.com/spanner/docs/query-syntax)"

COMMONLY USED FLAGS
     --format=FORMAT
        Sets the format for printing command output resources. The default is a
        command-specific human-friendly output format. If both core/format and
        --format are specified, --format takes precedence. --format and
        core/format both take precedence over core/default_format. The
        supported formats are limited to: config, csv, default, diff, disable,
        flattened, get, json, list, multi, none, object, table, text, value,
        yaml. For more details run $ gcloud topic formats. Run $ gcloud config
        set --help to see more information about core/format.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha metastore services query-metadata

        $ gcloud beta metastore services query-metadata
```

### gcloud beta metastore services query-metadata

```text
NAME
    gcloud beta metastore services query-metadata - execute a SQL query against
        a Dataproc Metastore Service's metadata

SYNOPSIS
    gcloud beta metastore services query-metadata
        (SERVICE : --location=LOCATION) --query=QUERY [--format=FORMAT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services query-metadata

```text
NAME
    gcloud alpha metastore services query-metadata - execute a SQL query
        against a Dataproc Metastore Service's metadata

SYNOPSIS
    gcloud alpha metastore services query-metadata
        (SERVICE : --location=LOCATION) --query=QUERY [--format=FORMAT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud metastore services query-metadata` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud metastore services query-metadata` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location to which the service belongs. |
| `gcloud metastore services query-metadata` | `--query=QUERY` | REQUIRED FLAGS | Use Google Standard SQL query for Cloud Spanner and MySQL query syntax for Cloud SQL. |
| `gcloud metastore services query-metadata` | `--format=FORMAT` | COMMONLY USED FLAGS | Sets the format for printing command output resources. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/query-metadata (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
