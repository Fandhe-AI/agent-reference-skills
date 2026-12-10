---
source: https://docs.cloud.google.com/sdk/gcloud/reference/observability/trace-scopes
---

# gcloud observability trace-scopes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud observability trace-scopes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability trace-scopes create - create traceScopes

SYNOPSIS
    gcloud observability trace-scopes create
        (TRACE_SCOPE : --location=LOCATION)
        --resource-names=[RESOURCE_NAMES,...] [--description=DESCRIPTION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a traceScope

EXAMPLES
    To create the traceScope, run:

        $ gcloud observability trace-scopes create \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TraceScope resource - Identifier. The resource name of the trace scope.

     For example:

         projects/my-project/locations/global/traceScopes/my-trace-scope The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument trace_scope on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRACE_SCOPE
          ID of the traceScope or fully qualified identifier for the
          traceScope.

          To set the trace_scope attribute:
          + provide the argument trace_scope on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the traceScope resource.

          To set the location attribute:
          + provide the argument trace_scope on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --resource-names=[RESOURCE_NAMES,...]
        Names of the projects that are included in this trace scope.

        * projects/[PROJECT_ID]

        A trace scope can include a maximum of 20 projects.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Describes this trace scope.

        The maximum length of the description is 8000 characters.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    These variants are also available:

        $ gcloud alpha observability trace-scopes create

        $ gcloud beta observability trace-scopes create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud observability trace-scopes create TRACE_SCOPE \
    --location=LOCATION \
    --resource-names=RESOURCE_NAMES \
    --project=PROJECT_ID
```

### gcloud observability trace-scopes delete

Adapted (not in the official docs): in this help text, the `gcloud observability trace-scopes delete` example adds the arguments that the SYNOPSIS requires (`TRACE_SCOPE --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability trace-scopes delete - delete traceScopes

SYNOPSIS
    gcloud observability trace-scopes delete
        (TRACE_SCOPE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a traceScope

EXAMPLES
    To delete the traceScope, run:

        $ gcloud observability trace-scopes delete TRACE_SCOPE --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TraceScope resource - The full resource name of the trace scope to delete:

         projects/[PROJECT_ID]/locations/[LOCATION_ID]/traceScopes/[TRACE_SCOPE_ID]

     For example:

         projects/my-project/locations/global/traceScopes/my-trace-scope The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument trace_scope on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRACE_SCOPE
          ID of the traceScope or fully qualified identifier for the
          traceScope.

          To set the trace_scope attribute:
          + provide the argument trace_scope on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the traceScope resource.

          To set the location attribute:
          + provide the argument trace_scope on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    These variants are also available:

        $ gcloud alpha observability trace-scopes delete

        $ gcloud beta observability trace-scopes delete
```

### gcloud observability trace-scopes describe

Adapted (not in the official docs): in this help text, the `gcloud observability trace-scopes describe` example adds the arguments that the SYNOPSIS requires (`TRACE_SCOPE --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability trace-scopes describe - describe traceScopes

SYNOPSIS
    gcloud observability trace-scopes describe
        (TRACE_SCOPE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a traceScope

EXAMPLES
    To describe the traceScope, run:

        $ gcloud observability trace-scopes describe TRACE_SCOPE --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TraceScope resource - The resource name of the trace scope:

         projects/[PROJECT_ID]/locations/[LOCATION_ID]/traceScopes/[TRACE_SCOPE_ID]

     For example:

         projects/my-project/locations/global/traceScopes/my-trace-scope The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument trace_scope on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRACE_SCOPE
          ID of the traceScope or fully qualified identifier for the
          traceScope.

          To set the trace_scope attribute:
          + provide the argument trace_scope on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the traceScope resource.

          To set the location attribute:
          + provide the argument trace_scope on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    These variants are also available:

        $ gcloud alpha observability trace-scopes describe

        $ gcloud beta observability trace-scopes describe
```

### gcloud observability trace-scopes list

Adapted (not in the official docs): in this help text, the `gcloud observability trace-scopes list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability trace-scopes list - list traceScopes

SYNOPSIS
    gcloud observability trace-scopes list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List traceScopes

EXAMPLES
    To list all traceScopes, run:

        $ gcloud observability trace-scopes list --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The full resource name of the location to look for
     trace scopes:

         projects/[PROJECT_ID]/locations/[LOCATION_ID]

     For example:

         projects/my-project/locations/global This represents a Cloud resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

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
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    These variants are also available:

        $ gcloud alpha observability trace-scopes list

        $ gcloud beta observability trace-scopes list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud observability trace-scopes list \
    --location=LOCATION
```

### gcloud observability trace-scopes update

Adapted (not in the official docs): in this help text, the `gcloud observability trace-scopes update` example adds the arguments that the SYNOPSIS requires and a field to change (`TRACE_SCOPE --location=LOCATION --description=DESCRIPTION`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability trace-scopes update - update traceScopes

SYNOPSIS
    gcloud observability trace-scopes update
        (TRACE_SCOPE : --location=LOCATION) [--description=DESCRIPTION]
        [--resource-names=[RESOURCE_NAMES,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a traceScope

EXAMPLES
    To update the description of the traceScope, run:

        $ gcloud observability trace-scopes update TRACE_SCOPE --location=LOCATION --description=DESCRIPTION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TraceScope resource - Identifier. The resource name of the trace scope.

     For example:

         projects/my-project/locations/global/traceScopes/my-trace-scope The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument trace_scope on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRACE_SCOPE
          ID of the traceScope or fully qualified identifier for the
          traceScope.

          To set the trace_scope attribute:
          + provide the argument trace_scope on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the traceScope resource.

          To set the location attribute:
          + provide the argument trace_scope on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --description=DESCRIPTION
        Describes this trace scope.

        The maximum length of the description is 8000 characters.

     --resource-names=[RESOURCE_NAMES,...]
        Names of the projects that are included in this trace scope.

        * projects/[PROJECT_ID]

        A trace scope can include a maximum of 20 projects.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    These variants are also available:

        $ gcloud alpha observability trace-scopes update

        $ gcloud beta observability trace-scopes update
```

### gcloud beta observability trace-scopes create

```text
NAME
    gcloud beta observability trace-scopes create - create traceScopes

SYNOPSIS
    gcloud beta observability trace-scopes create
        (TRACE_SCOPE : --location=LOCATION)
        --resource-names=[RESOURCE_NAMES,...] [--description=DESCRIPTION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability trace-scopes delete

```text
NAME
    gcloud beta observability trace-scopes delete - delete traceScopes

SYNOPSIS
    gcloud beta observability trace-scopes delete
        (TRACE_SCOPE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability trace-scopes describe

```text
NAME
    gcloud beta observability trace-scopes describe - describe traceScopes

SYNOPSIS
    gcloud beta observability trace-scopes describe
        (TRACE_SCOPE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability trace-scopes list

```text
NAME
    gcloud beta observability trace-scopes list - list traceScopes

SYNOPSIS
    gcloud beta observability trace-scopes list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability trace-scopes update

```text
NAME
    gcloud beta observability trace-scopes update - update traceScopes

SYNOPSIS
    gcloud beta observability trace-scopes update
        (TRACE_SCOPE : --location=LOCATION) [--description=DESCRIPTION]
        [--resource-names=[RESOURCE_NAMES,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha observability trace-scopes create

```text
NAME
    gcloud alpha observability trace-scopes create - create traceScopes

SYNOPSIS
    gcloud alpha observability trace-scopes create
        (TRACE_SCOPE : --location=LOCATION)
        --resource-names=[RESOURCE_NAMES,...] [--description=DESCRIPTION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha observability trace-scopes delete

```text
NAME
    gcloud alpha observability trace-scopes delete - delete traceScopes

SYNOPSIS
    gcloud alpha observability trace-scopes delete
        (TRACE_SCOPE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha observability trace-scopes describe

```text
NAME
    gcloud alpha observability trace-scopes describe - describe traceScopes

SYNOPSIS
    gcloud alpha observability trace-scopes describe
        (TRACE_SCOPE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha observability trace-scopes list

```text
NAME
    gcloud alpha observability trace-scopes list - list traceScopes

SYNOPSIS
    gcloud alpha observability trace-scopes list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha observability trace-scopes update

```text
NAME
    gcloud alpha observability trace-scopes update - update traceScopes

SYNOPSIS
    gcloud alpha observability trace-scopes update
        (TRACE_SCOPE : --location=LOCATION) [--description=DESCRIPTION]
        [--resource-names=[RESOURCE_NAMES,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud observability trace-scopes create` | `TRACE_SCOPE` | POSITIONAL ARGUMENTS | ID of the traceScope or fully qualified identifier for the traceScope. |
| `gcloud observability trace-scopes create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the traceScope resource. |
| `gcloud observability trace-scopes create` | `--resource-names=[RESOURCE_NAMES,...]` | REQUIRED FLAGS | Names of the projects that are included in this trace scope. |
| `gcloud observability trace-scopes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Describes this trace scope. |
| `gcloud observability trace-scopes delete` | `TRACE_SCOPE` | POSITIONAL ARGUMENTS | ID of the traceScope or fully qualified identifier for the traceScope. |
| `gcloud observability trace-scopes delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the traceScope resource. |
| `gcloud observability trace-scopes describe` | `TRACE_SCOPE` | POSITIONAL ARGUMENTS | ID of the traceScope or fully qualified identifier for the traceScope. |
| `gcloud observability trace-scopes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the traceScope resource. |
| `gcloud observability trace-scopes list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud observability trace-scopes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud observability trace-scopes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud observability trace-scopes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud observability trace-scopes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud observability trace-scopes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud observability trace-scopes update` | `TRACE_SCOPE` | POSITIONAL ARGUMENTS | ID of the traceScope or fully qualified identifier for the traceScope. |
| `gcloud observability trace-scopes update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the traceScope resource. |
| `gcloud observability trace-scopes update` | `--description=DESCRIPTION` | FLAGS | Describes this trace scope. |
| `gcloud observability trace-scopes update` | `--resource-names=[RESOURCE_NAMES,...]` | FLAGS | Names of the projects that are included in this trace scope. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud observability trace-scopes delete` (added: `TRACE_SCOPE --location=LOCATION`); `gcloud observability trace-scopes describe` (added: `TRACE_SCOPE --location=LOCATION`); `gcloud observability trace-scopes list` (added: `--location=LOCATION`); `gcloud observability trace-scopes update` (added: `TRACE_SCOPE --location=LOCATION --description=DESCRIPTION`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (update example): the `gcloud observability trace-scopes update` example names no field to change; the example here adds `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud observability trace-scopes update` example in `gcloud help` ("To update the traceScope, run:") does not match the arguments that the example now passes; this page writes "To update the description of the traceScope, run:" (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` example gives only the command, without the trace scope, `--location` and `--resource-names` that the SYNOPSIS requires (`gcloud observability trace-scopes create (TRACE_SCOPE : --location=LOCATION) --resource-names=[RESOURCE_NAMES,...]`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `delete` example gives only the command, without the trace scope and `--location` that the SYNOPSIS requires (`gcloud observability trace-scopes delete (TRACE_SCOPE : --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `describe` example gives only the command, without the trace scope and `--location` that the SYNOPSIS requires (`gcloud observability trace-scopes describe (TRACE_SCOPE : --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `list` example gives only the command, without the `--location` that the SYNOPSIS requires (`gcloud observability trace-scopes list --location=LOCATION`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `update` example gives only the command, without the trace scope and `--location` that the SYNOPSIS requires (`gcloud observability trace-scopes update (TRACE_SCOPE : --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders, and `--description` (the only optional change flag), since an update without a change flag has nothing to apply.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/observability/trace-scopes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
