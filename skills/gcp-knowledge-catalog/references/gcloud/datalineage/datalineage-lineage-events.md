---
source: https://docs.cloud.google.com/sdk/gcloud/reference/datalineage/lineage-events
---

# gcloud datalineage lineage-events

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud datalineage lineage-events create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROCESS_ID`, `RUN_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datalineage lineage-events create - create a Data Lineage event

SYNOPSIS
    gcloud datalineage lineage-events create
        (LINEAGE_EVENT : --location=LOCATION --process=PROCESS --run=RUN)
        --start-time=START_TIME [--end-time=END_TIME]
        [--links=[source=SOURCE],[target=TARGET]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Data Lineage event.

EXAMPLES
    To create a lineage event with ID my-event under run RUN_ID and process
    PROCESS_ID, run:

        $ gcloud datalineage lineage-events create my-event --run=RUN_ID \
            --process=PROCESS_ID --location=us-central1 \
            --start-time="2026-06-19T10:00:00Z" \
            --end-time="2026-06-19T10:30:00Z" \
            --project=PROJECT_ID

    To record a lineage link with column-level details:

        $ gcloud datalineage lineage-events create my-event --run=RUN_ID \
            --process=PROCESS_ID --location=us-central1 \
            --start-time="2026-06-19T10:00:00Z" \
            --links="source={fullyQualifiedName=my_source_fqn,field=[col1]},target={fullyQualifiedName=my_target_fqn,field=[col2]}" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Lineage event resource - The lineage event to create. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument lineage_event on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LINEAGE_EVENT
          ID of the lineage_event or fully qualified identifier for the
          lineage_event.

          To set the lineage_event attribute:
          + provide the argument lineage_event on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the lineage_event.

          To set the location attribute:
          + provide the argument lineage_event on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --process=PROCESS
          The name of the process.

          To set the process attribute:
          + provide the argument lineage_event on the command line with a
            fully specified name;
          + provide the argument --process on the command line.

       --run=RUN
          The name of the run.

          To set the run attribute:
          + provide the argument lineage_event on the command line with a
            fully specified name;
          + provide the argument --run on the command line.

REQUIRED FLAGS
     --start-time=START_TIME
        The start time of the lineage event.

OPTIONAL FLAGS
     --end-time=END_TIME
        The end time of the lineage event.

     --links=[source=SOURCE],[target=TARGET]
        A list of source-target links representing data lineage.

         source
            Required, The source entity.

             field
                The fields of the source entity.

             fullyQualifiedName
                Required, The fully qualified name of the source entity.

         target
            Required, The target entity.

             field
                The fields of the target entity.

             fullyQualifiedName
                Required, The fully qualified name of the target entity.

        Shorthand Example:

            --links=source={field=[string],fullyQualifiedName=string},target={field=[string],fullyQualifiedName=string} --links=source={field=[string],fullyQualifiedName=string},target={field=[string],fullyQualifiedName=string}

        JSON Example:

            --links='[{"source": {"field": ["string"], "fullyQualifiedName": "string"}, "target": {"field": ["string"], "fullyQualifiedName": "string"}}]'

        File Example:

            --links=path_to_file.(yaml|json)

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

        $ gcloud alpha datalineage lineage-events create

        $ gcloud beta datalineage lineage-events create
```

### gcloud datalineage lineage-events delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`LINEAGE_EVENT_ID`, `PROCESS_ID`, `RUN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datalineage lineage-events delete - delete a Data Lineage event

SYNOPSIS
    gcloud datalineage lineage-events delete
        (LINEAGE_EVENT : --location=LOCATION --process=PROCESS --run=RUN)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Data Lineage event.

EXAMPLES
    To delete a lineage event with ID 'LINEAGE_EVENT_ID' under run 'RUN_ID', process
    'my-process' in location 'us-central1', run:

        $ gcloud datalineage lineage-events delete LINEAGE_EVENT_ID --run=RUN_ID \
          --process=PROCESS_ID --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Lineage event resource - The lineage event to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument lineage_event on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LINEAGE_EVENT
          ID of the lineage_event or fully qualified identifier for the
          lineage_event.

          To set the lineage_event attribute:
          + provide the argument lineage_event on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the lineage_event.

          To set the location attribute:
          + provide the argument lineage_event on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --process=PROCESS
          The name of the process.

          To set the process attribute:
          + provide the argument lineage_event on the command line with a
            fully specified name;
          + provide the argument --process on the command line.

       --run=RUN
          The name of the run.

          To set the run attribute:
          + provide the argument lineage_event on the command line with a
            fully specified name;
          + provide the argument --run on the command line.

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

        $ gcloud alpha datalineage lineage-events delete

        $ gcloud beta datalineage lineage-events delete
```

### gcloud datalineage lineage-events describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`LINEAGE_EVENT_ID`, `PROCESS_ID`, `RUN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datalineage lineage-events describe - describe a Data Lineage event

SYNOPSIS
    gcloud datalineage lineage-events describe
        (LINEAGE_EVENT : --location=LOCATION --process=PROCESS --run=RUN)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display all metadata associated with a Data Lineage event.

EXAMPLES
    To describe a lineage event with ID 'LINEAGE_EVENT_ID' under run 'RUN_ID', process
    'PROCESS_ID', in location 'us-central1', run:

        $ gcloud datalineage lineage-events describe LINEAGE_EVENT_ID --run=RUN_ID \
          --process=PROCESS_ID --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Lineage event resource - The name of the lineage event to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument lineage_event on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LINEAGE_EVENT
          ID of the lineage_event or fully qualified identifier for the
          lineage_event.

          To set the lineage_event attribute:
          + provide the argument lineage_event on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the lineage_event.

          To set the location attribute:
          + provide the argument lineage_event on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --process=PROCESS
          The name of the process.

          To set the process attribute:
          + provide the argument lineage_event on the command line with a
            fully specified name;
          + provide the argument --process on the command line.

       --run=RUN
          The name of the run.

          To set the run attribute:
          + provide the argument lineage_event on the command line with a
            fully specified name;
          + provide the argument --run on the command line.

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

        $ gcloud alpha datalineage lineage-events describe

        $ gcloud beta datalineage lineage-events describe
```

### gcloud datalineage lineage-events list

```text
NAME
    gcloud datalineage lineage-events list - list Data Lineage events

SYNOPSIS
    gcloud datalineage lineage-events list
        (--run=RUN : --location=LOCATION --process=PROCESS)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Data Lineage events under the specified run.

EXAMPLES
    To list lineage events under run 'my-run', process 'my-process' in location
    'us-central1', run:

        $ gcloud datalineage lineage-events list --run=my-run \
          --process=my-process --location=us-central1

REQUIRED FLAGS
     Run resource - The run to list lineage events for. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --run on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --run=RUN
          ID of the run or fully qualified identifier for the run.

          To set the run attribute:
          + provide the argument --run on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location of the run.

          To set the location attribute:
          + provide the argument --run on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --process=PROCESS
          The name of the process.

          To set the process attribute:
          + provide the argument --run on the command line with a fully
            specified name;
          + provide the argument --process on the command line.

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

        $ gcloud alpha datalineage lineage-events list

        $ gcloud beta datalineage lineage-events list
```

### gcloud beta datalineage lineage-events create

```text
NAME
    gcloud beta datalineage lineage-events create - create a Data Lineage event

SYNOPSIS
    gcloud beta datalineage lineage-events create
        (LINEAGE_EVENT : --location=LOCATION --process=PROCESS --run=RUN)
        --start-time=START_TIME [--end-time=END_TIME]
        [--links=[source=SOURCE],[target=TARGET]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datalineage lineage-events delete

```text
NAME
    gcloud beta datalineage lineage-events delete - delete a Data Lineage event

SYNOPSIS
    gcloud beta datalineage lineage-events delete
        (LINEAGE_EVENT : --location=LOCATION --process=PROCESS --run=RUN)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datalineage lineage-events describe

```text
NAME
    gcloud beta datalineage lineage-events describe - describe a Data Lineage
        event

SYNOPSIS
    gcloud beta datalineage lineage-events describe
        (LINEAGE_EVENT : --location=LOCATION --process=PROCESS --run=RUN)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datalineage lineage-events list

```text
NAME
    gcloud beta datalineage lineage-events list - list Data Lineage events

SYNOPSIS
    gcloud beta datalineage lineage-events list
        (--run=RUN : --location=LOCATION --process=PROCESS)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datalineage lineage-events create

```text
NAME
    gcloud alpha datalineage lineage-events create - create a Data Lineage
        event

SYNOPSIS
    gcloud alpha datalineage lineage-events create
        (LINEAGE_EVENT : --location=LOCATION --process=PROCESS --run=RUN)
        --start-time=START_TIME [--end-time=END_TIME]
        [--links=[source=SOURCE],[target=TARGET]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datalineage lineage-events delete

```text
NAME
    gcloud alpha datalineage lineage-events delete - delete a Data Lineage
        event

SYNOPSIS
    gcloud alpha datalineage lineage-events delete
        (LINEAGE_EVENT : --location=LOCATION --process=PROCESS --run=RUN)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datalineage lineage-events describe

```text
NAME
    gcloud alpha datalineage lineage-events describe - describe a Data Lineage
        event

SYNOPSIS
    gcloud alpha datalineage lineage-events describe
        (LINEAGE_EVENT : --location=LOCATION --process=PROCESS --run=RUN)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha datalineage lineage-events list

```text
NAME
    gcloud alpha datalineage lineage-events list - list Data Lineage events

SYNOPSIS
    gcloud alpha datalineage lineage-events list
        (--run=RUN : --location=LOCATION --process=PROCESS)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud datalineage lineage-events create` | `LINEAGE_EVENT` | POSITIONAL ARGUMENTS | ID of the lineage\_event or fully qualified identifier for the lineage\_event. |
| `gcloud datalineage lineage-events create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the lineage\_event. |
| `gcloud datalineage lineage-events create` | `--process=PROCESS` | POSITIONAL ARGUMENTS | The name of the process. |
| `gcloud datalineage lineage-events create` | `--run=RUN` | POSITIONAL ARGUMENTS | The name of the run. |
| `gcloud datalineage lineage-events create` | `--start-time=START_TIME` | REQUIRED FLAGS | The start time of the lineage event. |
| `gcloud datalineage lineage-events create` | `--end-time=END_TIME` | OPTIONAL FLAGS | The end time of the lineage event. |
| `gcloud datalineage lineage-events create` | `--links=[source=SOURCE],[target=TARGET]` | OPTIONAL FLAGS | A list of source-target links representing data lineage. |
| `gcloud datalineage lineage-events delete` | `LINEAGE_EVENT` | POSITIONAL ARGUMENTS | ID of the lineage\_event or fully qualified identifier for the lineage\_event. |
| `gcloud datalineage lineage-events delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the lineage\_event. |
| `gcloud datalineage lineage-events delete` | `--process=PROCESS` | POSITIONAL ARGUMENTS | The name of the process. |
| `gcloud datalineage lineage-events delete` | `--run=RUN` | POSITIONAL ARGUMENTS | The name of the run. |
| `gcloud datalineage lineage-events describe` | `LINEAGE_EVENT` | POSITIONAL ARGUMENTS | ID of the lineage\_event or fully qualified identifier for the lineage\_event. |
| `gcloud datalineage lineage-events describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the lineage\_event. |
| `gcloud datalineage lineage-events describe` | `--process=PROCESS` | POSITIONAL ARGUMENTS | The name of the process. |
| `gcloud datalineage lineage-events describe` | `--run=RUN` | POSITIONAL ARGUMENTS | The name of the run. |
| `gcloud datalineage lineage-events list` | `--run=RUN` | REQUIRED FLAGS | ID of the run or fully qualified identifier for the run. |
| `gcloud datalineage lineage-events list` | `--location=LOCATION` | REQUIRED FLAGS | The location of the run. |
| `gcloud datalineage lineage-events list` | `--process=PROCESS` | REQUIRED FLAGS | The name of the process. |
| `gcloud datalineage lineage-events list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud datalineage lineage-events list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud datalineage lineage-events list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud datalineage lineage-events list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud datalineage lineage-events list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`LINEAGE_EVENT_ID`, `PROCESS_ID`, `RUN_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/datalineage/lineage-events (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
