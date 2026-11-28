---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/metastore/services/imports
---

# gcloud metastore services imports

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta metastore services imports create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services imports create - import metadata into a
        service

SYNOPSIS
    gcloud beta metastore services imports create
        (IMPORT : --location=LOCATION --service=SERVICE)
        --database-dump=DATABASE_DUMP [--async]
        [--database-dump-type=DATABASE_DUMP_TYPE; default="MYSQL"]
        [--database-type=DATABASE_TYPE; default="MYSQL"]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To import metadata with the name my-import and description testing
    description into service SERVICE_ID from a database dump with uri
    gs://database-dump and database type mysql, run:

        $ gcloud beta metastore services imports create my-import \
          --service=SERVICE_ID --description='testing description' \
          --database-type=mysql --database-dump=gs://database-dump \
          --project=PROJECT_ID \
          --location=LOCATION
```

### gcloud beta metastore services imports describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IMPORT_ID`, `SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services imports describe - describe a metadata
        import

SYNOPSIS
    gcloud beta metastore services imports describe
        (IMPORT : --location=LOCATION --service=SERVICE) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a metadata import with the ID IMPORT_ID under service
    my-service, run:

        $ gcloud beta metastore services imports describe IMPORT_ID \
            --service=SERVICE_ID \
            --project=PROJECT_ID \
            --location=LOCATION
```

### gcloud beta metastore services imports list

Adapted (not in the official docs): in this help text, the `list` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services imports list - list metadata imports under a
        Dataproc Metastore service

SYNOPSIS
    gcloud beta metastore services imports list
        (--service=SERVICE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all metadata imports under service my-service, run:

        $ gcloud beta metastore services imports list --service=my-service \
            --location=LOCATION

    To list all metadata imports under all services and all locations, run:

        $ gcloud beta metastore services imports list --service=- \
            --location=-
```

### gcloud beta metastore services imports update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IMPORT_ID`), and adds `--location=LOCATION`, `--service=SERVICE`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta metastore services imports update - update a metadata import

SYNOPSIS
    gcloud beta metastore services imports update
        (IMPORT : --location=LOCATION --service=SERVICE) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a metadata import with the name IMPORT_ID to have
    description New description, run:

        $ gcloud beta metastore services imports update IMPORT_ID \
          --description="New description" \
          --project=PROJECT_ID \
          --location=LOCATION \
          --service=SERVICE
```

### gcloud alpha metastore services imports create

```text
NAME
    gcloud alpha metastore services imports create - import metadata into a
        service

SYNOPSIS
    gcloud alpha metastore services imports create
        (IMPORT : --location=LOCATION --service=SERVICE)
        --database-dump=DATABASE_DUMP [--async]
        [--database-dump-type=DATABASE_DUMP_TYPE; default="MYSQL"]
        [--database-type=DATABASE_TYPE; default="MYSQL"]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services imports describe

```text
NAME
    gcloud alpha metastore services imports describe - describe a metadata
        import

SYNOPSIS
    gcloud alpha metastore services imports describe
        (IMPORT : --location=LOCATION --service=SERVICE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services imports list

```text
NAME
    gcloud alpha metastore services imports list - list metadata imports under
        a Dataproc Metastore service

SYNOPSIS
    gcloud alpha metastore services imports list
        (--service=SERVICE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services imports update

```text
NAME
    gcloud alpha metastore services imports update - update a metadata import

SYNOPSIS
    gcloud alpha metastore services imports update
        (IMPORT : --location=LOCATION --service=SERVICE) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta metastore services imports create` | `IMPORT` | POSITIONAL ARGUMENTS | ID of the import or fully qualified identifier for the import. |
| `gcloud beta metastore services imports create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services imports create` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud beta metastore services imports create` | `--database-dump=DATABASE_DUMP` | REQUIRED FLAGS | A Cloud Storage object URI that specifies a database dump from which to import metadata. |
| `gcloud beta metastore services imports create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta metastore services imports create` | `--database-dump-type=DATABASE_DUMP_TYPE` | OPTIONAL FLAGS | The type of the database dump. Default: "MYSQL". |
| `gcloud beta metastore services imports create` | `--database-type=DATABASE_TYPE` | OPTIONAL FLAGS | (DEPRECATED) The type of the database. Default: "MYSQL". |
| `gcloud beta metastore services imports create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description of this metadata import. |
| `gcloud beta metastore services imports describe` | `IMPORT` | POSITIONAL ARGUMENTS | ID of the import or fully qualified identifier for the import. |
| `gcloud beta metastore services imports describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services imports describe` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud beta metastore services imports list` | `--service=SERVICE` | REQUIRED FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud beta metastore services imports list` | `--location=LOCATION` | REQUIRED FLAGS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services imports list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta metastore services imports list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta metastore services imports list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta metastore services imports list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta metastore services imports list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta metastore services imports update` | `IMPORT` | POSITIONAL ARGUMENTS | ID of the import or fully qualified identifier for the import. |
| `gcloud beta metastore services imports update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services imports update` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud beta metastore services imports update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta metastore services imports update` | `--description=DESCRIPTION` | FLAGS | The description of the metadata import. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`IMPORT_ID`, `SERVICE_ID`), also in their descriptions. Examples that omit the `--location` / `--service` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`, `--service=SERVICE`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta metastore services imports create`: "This command has been deprecated. Please use gcloud metastore services import gcs instead."; `gcloud beta metastore services imports describe`: "This command has been deprecated. Please use gcloud metastore services import command group instead."; `gcloud beta metastore services imports list`: "This command has been deprecated. Please use gcloud metastore services import command group instead."; `gcloud beta metastore services imports update`: "This command has been deprecated. Please use gcloud metastore services import command group instead."; `gcloud alpha metastore services imports create`: "This command has been deprecated. Please use gcloud metastore services import gcs instead."; `gcloud alpha metastore services imports describe`: "This command has been deprecated. Please use gcloud metastore services import command group instead."; `gcloud alpha metastore services imports list`: "This command has been deprecated. Please use gcloud metastore services import command group instead."; `gcloud alpha metastore services imports update`: "This command has been deprecated. Please use gcloud metastore services import command group instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/metastore/services/imports (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
