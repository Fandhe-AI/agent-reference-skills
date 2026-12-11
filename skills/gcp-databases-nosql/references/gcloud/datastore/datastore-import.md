---
source: https://docs.cloud.google.com/sdk/gcloud/reference/datastore/import
---

# gcloud datastore import

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud datastore import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastore import - import Cloud Datastore entities from Google Cloud
        Storage

SYNOPSIS
    gcloud datastore import INPUT_URL [--async] [--kinds=[KIND,...]]
        [--namespaces=[NAMESPACE,...]]
        [--operation-labels=[OPERATION_LABEL,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Imports entities into Google Cloud Datastore. Existing entities with the
    same key are overwritten. The import occurs in the background and its
    progress can be monitored and managed via the Operation resource that is
    created. If an Import operation is cancelled, it is possible that a subset
    of the data has already been imported to Cloud Datastore. This data will
    not be removed.

EXAMPLES
    To import all data exported to the output URL
    gs://exampleBucket/exampleExport/exampleExport.overall_export_metadata,
    run:

        $ gcloud datastore import \
            gs://exampleBucket/exampleExport/exampleExport.overall_export_metadata \
            --project=PROJECT_ID

    To import all data exported to the output URL
    gs://exampleBucket/exampleExport/exampleExport.overall_export_metadata
    without waiting for the operation to complete, run:

        $ gcloud datastore import \
            gs://exampleBucket/exampleExport/exampleExport.overall_export_metadata --async \
            --project=PROJECT_ID

    To import only the exampleKind from the data exported to the output URL
    gs://exampleBucket/exampleExport/exampleExport.overall_export_metadata,
    run:

        $ gcloud datastore import \
            gs://exampleBucket/exampleExport/exampleExport.overall_export_metadata --kinds='exampleKind' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INPUT_URL
        Location of the import metadata. Must be a valid Google Cloud Storage
        object. The file extension is 'overall_export_metadata'.

        This location is the 'output_url' field of a previous export, and can
        be found via the 'operations describe' command.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --kinds=[KIND,...]
        A list specifying what kinds will be included in the operation. When
        omitted, all Kinds are included. For example, to operate on only the
        'Customer' and 'Order' Kinds:

            $ gcloud datastore import --kinds='Customer','Order'

     --namespaces=[NAMESPACE,...]
        A list specifying what namespaces will be included in the operation.
        When omitted, all namespaces are included in the operation, including
        the default namespace. To specify that only the default namespace
        should be operated on, use the special symbol '(default)'. For example,
        to operate on entities from both the 'customers' and default
        namespaces:

            $ gcloud datastore import --namespaces='(default)','customers'

     --operation-labels=[OPERATION_LABEL,...]
        A string:string map of custom labels to associate with this operation.
        For example:

            $ gcloud datastore import \
                --operation-labels=comment='customer orders','sales rep'=pending

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha datastore import

        $ gcloud beta datastore import
```

### gcloud beta datastore import

```text
NAME
    gcloud beta datastore import - import Cloud Datastore entities from Google
        Cloud Storage

SYNOPSIS
    gcloud beta datastore import INPUT_URL [--async] [--kinds=[KIND,...]]
        [--namespaces=[NAMESPACE,...]]
        [--operation-labels=[OPERATION_LABEL,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datastore import

```text
NAME
    gcloud alpha datastore import - import Cloud Datastore entities from Google
        Cloud Storage

SYNOPSIS
    gcloud alpha datastore import INPUT_URL [--async] [--kinds=[KIND,...]]
        [--namespaces=[NAMESPACE,...]]
        [--operation-labels=[OPERATION_LABEL,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud datastore import` | `INPUT_URL` | POSITIONAL ARGUMENTS | Location of the import metadata. |
| `gcloud datastore import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud datastore import` | `--kinds=[KIND,...]` | FLAGS | A list specifying what kinds will be included in the operation. |
| `gcloud datastore import` | `--namespaces=[NAMESPACE,...]` | FLAGS | A list specifying what namespaces will be included in the operation. |
| `gcloud datastore import` | `--operation-labels=[OPERATION_LABEL,...]` | FLAGS | A string:string map of custom labels to associate with this operation. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/datastore/import (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
