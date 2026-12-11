---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/operations
---

# gcloud design-center operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center operations cancel

Adapted (not in the official docs): in this help text, the `gcloud design-center operations cancel` example adds the arguments that the SYNOPSIS requires (`OPERATION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center operations cancel - cancel operations

SYNOPSIS
    gcloud design-center operations cancel (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel an operation

EXAMPLES
    To cancel the operation, run:

        $ gcloud design-center operations cancel OPERATION --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Operation resource - The name of the operation resource to be cancelled.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the operation resource.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the designcenter/v1 API. The full documentation for this
    API can be found at: http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center operations cancel
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud design-center operations cancel OPERATION_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud design-center operations delete

Adapted (not in the official docs): in this help text, the `gcloud design-center operations delete` example adds the arguments that the SYNOPSIS requires (`OPERATION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center operations delete - delete operations

SYNOPSIS
    gcloud design-center operations delete (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an operation

EXAMPLES
    To delete the operation, run:

        $ gcloud design-center operations delete OPERATION --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Operation resource - The name of the operation resource to be deleted. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the operation resource.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the designcenter/v1 API. The full documentation for this
    API can be found at: http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center operations delete
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud design-center operations delete OPERATION_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud design-center operations describe

Adapted (not in the official docs): in this help text, the `gcloud design-center operations describe` example adds the arguments that the SYNOPSIS requires (`OPERATION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center operations describe - describe operations

SYNOPSIS
    gcloud design-center operations describe (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an operation

EXAMPLES
    To describe the operation, run:

        $ gcloud design-center operations describe OPERATION --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Operation resource - The name of the operation resource. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the operation resource.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the designcenter/v1 API. The full documentation for this
    API can be found at: http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center operations describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud design-center operations describe OPERATION_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud design-center operations list

Adapted (not in the official docs): in this help text, the `gcloud design-center operations list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center operations list - list operations

SYNOPSIS
    gcloud design-center operations list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List operations

EXAMPLES
    To list all operations, run:

        $ gcloud design-center operations list --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The name of the operation's parent resource. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
    This command uses the designcenter/v1 API. The full documentation for this
    API can be found at: http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center operations list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud design-center operations list \
    --location=us-central1
```

### gcloud design-center operations wait

```text
NAME
    gcloud design-center operations wait - wait for an operation to complete

SYNOPSIS
    gcloud design-center operations wait (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Wait for an operation to complete

EXAMPLES
    To wait for the operation myOperation to complete in project my-project and
    location us-central1, run:

        $ gcloud design-center operations wait myOperation \
            --project=my-project --location=us-central1

POSITIONAL ARGUMENTS
     Operation resource - The name of the operation resource to wait on. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the operation resource.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the designcenter/v1 API. The full documentation for this
    API can be found at: http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center operations wait
```

### gcloud alpha design-center operations cancel

```text
NAME
    gcloud alpha design-center operations cancel - cancel operations

SYNOPSIS
    gcloud alpha design-center operations cancel
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha design-center operations delete

```text
NAME
    gcloud alpha design-center operations delete - delete operations

SYNOPSIS
    gcloud alpha design-center operations delete
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha design-center operations describe

```text
NAME
    gcloud alpha design-center operations describe - describe operations

SYNOPSIS
    gcloud alpha design-center operations describe
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha design-center operations list

```text
NAME
    gcloud alpha design-center operations list - list operations

SYNOPSIS
    gcloud alpha design-center operations list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha design-center operations wait

```text
NAME
    gcloud alpha design-center operations wait - wait for an operation to
        complete

SYNOPSIS
    gcloud alpha design-center operations wait
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center operations cancel` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud design-center operations cancel` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud design-center operations delete` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud design-center operations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud design-center operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud design-center operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud design-center operations list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud design-center operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud design-center operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud design-center operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud design-center operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud design-center operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud design-center operations wait` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud design-center operations wait` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`OPERATION_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud design-center operations cancel` (added: `OPERATION --location=LOCATION`); `gcloud design-center operations delete` (added: `OPERATION --location=LOCATION`); `gcloud design-center operations describe` (added: `OPERATION --location=LOCATION`); `gcloud design-center operations list` (added: `--location=LOCATION`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example gives only the command, without the `--location` that the SYNOPSIS requires (gcloud 593.0.0: "argument --location: Must be specified"); the runnable form adds sample values.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example gives only the command, without the operation name and `--location` that the SYNOPSIS requires (gcloud 593.0.0: "argument (OPERATION : --location=LOCATION): Must be specified"); the runnable form adds sample values.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
