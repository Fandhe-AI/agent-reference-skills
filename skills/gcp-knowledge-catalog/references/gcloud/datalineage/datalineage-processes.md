---
source: https://docs.cloud.google.com/sdk/gcloud/reference/datalineage/processes
---

# gcloud datalineage processes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud datalineage processes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datalineage processes create - create a Data Lineage process

SYNOPSIS
    gcloud datalineage processes create (PROCESS : --location=LOCATION)
        [--attributes=[ATTRIBUTES,...]] [--display-name=DISPLAY_NAME]
        [--origin-name=ORIGIN_NAME]
        [--origin-source-type=ORIGIN_SOURCE_TYPE; default="custom"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Data Lineage process.

EXAMPLES
    To create a process with ID my-process in location us-central1 with display
    name My Process and origin custom, run:

        $ gcloud datalineage processes create my-process \
          --location=us-central1 --display-name="My Process" \
          --origin-source-type=custom --origin-name="my-app" \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Process resource - The process to create. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument process on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PROCESS
          ID of the process or fully qualified identifier for the process.

          To set the process attribute:
          + provide the argument process on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the process.

          To set the location attribute:
          + provide the argument process on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --attributes=[ATTRIBUTES,...]
        Additional attributes for the process.

     --display-name=DISPLAY_NAME
        A human-readable name for the process.

     --origin-name=ORIGIN_NAME
        The name of the origin (e.g. the application or pipeline name).

     --origin-source-type=ORIGIN_SOURCE_TYPE; default="custom"
        Type of the source. Use of a source type other than custom for process
        creation or updating is highly discouraged. It might be restricted in
        the future without notice. There will be increase in cost if you use
        any of the source types other than custom. ORIGIN_SOURCE_TYPE must be
        one of: bigquery, composer, custom, dataflow, dataproc, data-fusion,
        looker-core, looker-studio, source-type-unspecified, vertex-ai.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datalineage/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog

NOTES
    These variants are also available:

        $ gcloud alpha datalineage processes create

        $ gcloud beta datalineage processes create
```

### gcloud datalineage processes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROCESS_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datalineage processes delete - delete a Data Lineage process

SYNOPSIS
    gcloud datalineage processes delete (PROCESS : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Data Lineage process. All associated runs and lineage events will
    also be deleted.

EXAMPLES
    To delete a process with ID PROCESS_ID in location us-central1, run:

        $ gcloud datalineage processes delete PROCESS_ID \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Process resource - The process to delete. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument process on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PROCESS
          ID of the process or fully qualified identifier for the process.

          To set the process attribute:
          + provide the argument process on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the process.

          To set the location attribute:
          + provide the argument process on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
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
    This command uses the datalineage/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog

NOTES
    These variants are also available:

        $ gcloud alpha datalineage processes delete

        $ gcloud beta datalineage processes delete
```

### gcloud datalineage processes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROCESS_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datalineage processes describe - describe a Data Lineage process

SYNOPSIS
    gcloud datalineage processes describe (PROCESS : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display all metadata associated with a Data Lineage process.

EXAMPLES
    To describe a process with ID PROCESS_ID in location us-central1, run:

        $ gcloud datalineage processes describe PROCESS_ID \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Process resource - The name of the process to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument process on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PROCESS
          ID of the process or fully qualified identifier for the process.

          To set the process attribute:
          + provide the argument process on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the process.

          To set the location attribute:
          + provide the argument process on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datalineage/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog

NOTES
    These variants are also available:

        $ gcloud alpha datalineage processes describe

        $ gcloud beta datalineage processes describe
```

### gcloud datalineage processes list

```text
NAME
    gcloud datalineage processes list - list Data Lineage processes

SYNOPSIS
    gcloud datalineage processes list --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Data Lineage processes in the specified location.

EXAMPLES
    To list processes in location us, run:

        $ gcloud datalineage processes list --location=us

REQUIRED FLAGS
     Location resource - The location of the processes to list. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datalineage/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog

NOTES
    These variants are also available:

        $ gcloud alpha datalineage processes list

        $ gcloud beta datalineage processes list
```

### gcloud datalineage processes update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROCESS_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datalineage processes update - update a data lineage process

SYNOPSIS
    gcloud datalineage processes update (PROCESS : --location=LOCATION)
        [--attributes=[ATTRIBUTES,...]] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a data lineage process.

EXAMPLES
    To update the display name of a process:

        $ gcloud datalineage processes update PROCESS_ID \
            --location=us-central1 --display-name="New Name" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Process resource - The process to update. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument process on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PROCESS
          ID of the process or fully qualified identifier for the process.

          To set the process attribute:
          + provide the argument process on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the process.

          To set the location attribute:
          + provide the argument process on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --attributes=[ATTRIBUTES,...]
        The new attributes of the process. This will replace any existing
        attributes.

     --display-name=DISPLAY_NAME
        The new display name of the process.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datalineage/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog

NOTES
    These variants are also available:

        $ gcloud alpha datalineage processes update

        $ gcloud beta datalineage processes update
```

### gcloud beta datalineage processes create

```text
NAME
    gcloud beta datalineage processes create - create a Data Lineage process

SYNOPSIS
    gcloud beta datalineage processes create (PROCESS : --location=LOCATION)
        [--attributes=[ATTRIBUTES,...]] [--display-name=DISPLAY_NAME]
        [--origin-name=ORIGIN_NAME]
        [--origin-source-type=ORIGIN_SOURCE_TYPE; default="custom"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datalineage processes delete

```text
NAME
    gcloud beta datalineage processes delete - delete a Data Lineage process

SYNOPSIS
    gcloud beta datalineage processes delete (PROCESS : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datalineage processes describe

```text
NAME
    gcloud beta datalineage processes describe - describe a Data Lineage
        process

SYNOPSIS
    gcloud beta datalineage processes describe (PROCESS : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datalineage processes list

```text
NAME
    gcloud beta datalineage processes list - list Data Lineage processes

SYNOPSIS
    gcloud beta datalineage processes list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datalineage processes update

```text
NAME
    gcloud beta datalineage processes update - update a data lineage process

SYNOPSIS
    gcloud beta datalineage processes update (PROCESS : --location=LOCATION)
        [--attributes=[ATTRIBUTES,...]] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datalineage processes create

```text
NAME
    gcloud alpha datalineage processes create - create a Data Lineage process

SYNOPSIS
    gcloud alpha datalineage processes create (PROCESS : --location=LOCATION)
        [--attributes=[ATTRIBUTES,...]] [--display-name=DISPLAY_NAME]
        [--origin-name=ORIGIN_NAME]
        [--origin-source-type=ORIGIN_SOURCE_TYPE; default="custom"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datalineage processes delete

```text
NAME
    gcloud alpha datalineage processes delete - delete a Data Lineage process

SYNOPSIS
    gcloud alpha datalineage processes delete (PROCESS : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datalineage processes describe

```text
NAME
    gcloud alpha datalineage processes describe - describe a Data Lineage
        process

SYNOPSIS
    gcloud alpha datalineage processes describe (PROCESS : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datalineage processes list

```text
NAME
    gcloud alpha datalineage processes list - list Data Lineage processes

SYNOPSIS
    gcloud alpha datalineage processes list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datalineage processes update

```text
NAME
    gcloud alpha datalineage processes update - update a data lineage process

SYNOPSIS
    gcloud alpha datalineage processes update (PROCESS : --location=LOCATION)
        [--attributes=[ATTRIBUTES,...]] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud datalineage processes create` | `PROCESS` | POSITIONAL ARGUMENTS | ID of the process or fully qualified identifier for the process. |
| `gcloud datalineage processes create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the process. |
| `gcloud datalineage processes create` | `--attributes=[ATTRIBUTES,...]` | FLAGS | Additional attributes for the process. |
| `gcloud datalineage processes create` | `--display-name=DISPLAY_NAME` | FLAGS | A human-readable name for the process. |
| `gcloud datalineage processes create` | `--origin-name=ORIGIN_NAME` | FLAGS | The name of the origin (e.g. the application or pipeline name). |
| `gcloud datalineage processes create` | `--origin-source-type=ORIGIN_SOURCE_TYPE` | FLAGS | Type of the source. Default: "custom". |
| `gcloud datalineage processes delete` | `PROCESS` | POSITIONAL ARGUMENTS | ID of the process or fully qualified identifier for the process. |
| `gcloud datalineage processes delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the process. |
| `gcloud datalineage processes delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud datalineage processes describe` | `PROCESS` | POSITIONAL ARGUMENTS | ID of the process or fully qualified identifier for the process. |
| `gcloud datalineage processes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the process. |
| `gcloud datalineage processes list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud datalineage processes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud datalineage processes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud datalineage processes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud datalineage processes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud datalineage processes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud datalineage processes update` | `PROCESS` | POSITIONAL ARGUMENTS | ID of the process or fully qualified identifier for the process. |
| `gcloud datalineage processes update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the process. |
| `gcloud datalineage processes update` | `--attributes=[ATTRIBUTES,...]` | FLAGS | The new attributes of the process. |
| `gcloud datalineage processes update` | `--display-name=DISPLAY_NAME` | FLAGS | The new display name of the process. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PROCESS_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/datalineage/processes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
