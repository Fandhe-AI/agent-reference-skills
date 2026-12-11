---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/hubs/route-tables
---

# gcloud network-connectivity hubs route-tables

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-connectivity hubs route-tables describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--hub=HUB`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity hubs route-tables describe - describe a route
        table

SYNOPSIS
    gcloud network-connectivity hubs route-tables describe
        (ROUTE_TABLE : --hub=HUB) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve and display details about a route table.

EXAMPLES
    To display details about a route table named my-route-table, run:

        $ gcloud network-connectivity hubs route-tables describe \
            my-route-table \
            --hub=HUB

POSITIONAL ARGUMENTS
     Route table resource - Name of the route table to describe. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument route_table on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ROUTE_TABLE
          ID of the route table or fully qualified identifier for the route
          table.

          To set the route_table attribute:
          + provide the argument route_table on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --hub=HUB
          Id of the hub.

          To set the hub attribute:
          + provide the argument route_table on the command line with a fully
            specified name;
          + provide the argument --hub on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity hubs route-tables describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-connectivity hubs route-tables describe my-route-table \
    --hub=my-hub
```

### gcloud network-connectivity hubs route-tables list

```text
NAME
    gcloud network-connectivity hubs route-tables list - list route tables

SYNOPSIS
    gcloud network-connectivity hubs route-tables list [--hub=HUB]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve and display a list of all route tables in the specified hub.

EXAMPLES
    To list all route tables across all hubs, run:

        $ gcloud network-connectivity hubs route-tables list --hub=-

    To list all route tables in hub my-hub, run:

        $ gcloud network-connectivity hubs route-tables list --hub=my-hub

FLAGS
     Hub resource - Parent hub of the route tables to display. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --hub on the command line with a fully specified
        name;
      * if hub is empty, will use the wildcard '-' to indicate all hubs with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --hub=HUB
        ID of the hub or fully qualified identifier for the hub.

        To set the hub attribute:
        * provide the argument --hub on the command line;
        * if hub is empty, will use the wildcard '-' to indicate all hubs.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity hubs route-tables list
```

### gcloud network-connectivity hubs route-tables routes describe

```text
NAME
    gcloud network-connectivity hubs route-tables routes describe - describe a
        route

SYNOPSIS
    gcloud network-connectivity hubs route-tables routes describe
        (ROUTE : --hub=HUB --route_table=ROUTE_TABLE) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve and display details about a route.

EXAMPLES
    To display details about a route named my-route, run:

        $ gcloud network-connectivity hubs route-tables routes describe \
            my-route

POSITIONAL ARGUMENTS
     Route resource - Name of the route to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument route on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ROUTE
          ID of the route or fully qualified identifier for the route.

          To set the route attribute:
          + provide the argument route on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --hub=HUB
          Id of the hub.

          To set the hub attribute:
          + provide the argument route on the command line with a fully
            specified name;
          + provide the argument --hub on the command line.

       --route_table=ROUTE_TABLE
          Id of the route table.

          To set the route_table attribute:
          + provide the argument route on the command line with a fully
            specified name;
          + provide the argument --route_table on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity hubs route-tables routes describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-connectivity hubs route-tables routes describe my-route \
    --hub=my-hub \
    --route_table=my-route-table
```

### gcloud network-connectivity hubs route-tables routes list

```text
NAME
    gcloud network-connectivity hubs route-tables routes list - list routes

SYNOPSIS
    gcloud network-connectivity hubs route-tables routes list
        [--effective-location=EFFECTIVE_LOCATION]
        [--hub=HUB --route_table=ROUTE_TABLE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve and display a list of all routes in the specified route table.

EXAMPLES
    To list all routes across all route tables, run:

        $ gcloud network-connectivity hubs route-tables routes list \
            --hub=- --route_table=-

    To list all routes in route table my-route-table, run:

        $ gcloud network-connectivity hubs route-tables routes list \
            --hub=my-hub --route_table=my-route-table

    To list all routes in route table my-route-table, effective at a
    location/region run:

        $ gcloud network-connectivity hubs route-tables routes list \
            --hub=my-hub --route_table=my-route-table \
            --effective-location=location

FLAGS
     --effective-location=EFFECTIVE_LOCATION
        The effective location/region to limit the list of routes. The
        effective location must be a valid region name. To list valid region
        names, use 'gcloud compute regions list'.

     Route table resource - Parent route table of the routes to display. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --route_table on the command line with a fully
        specified name;
      * if route table is empty, will use wildcard '-' to list all route
        tables with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --hub=HUB
        Id of the hub.

        To set the hub attribute:
        * provide the argument --route_table on the command line with a fully
          specified name;
        * if route table is empty, will use wildcard '-' to list all route
          tables with a fully specified name;
        * provide the argument --hub on the command line;
        * if hub is empty, will use the wildcard '-' to indicate all hubs.

     --route_table=ROUTE_TABLE
        ID of the route table or fully qualified identifier for the route
        table.

        To set the route_table attribute:
        * provide the argument --route_table on the command line;
        * if route table is empty, will use wildcard '-' to list all route
          tables .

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity hubs route-tables routes list
```

### gcloud beta network-connectivity hubs route-tables describe

```text
NAME
    gcloud beta network-connectivity hubs route-tables describe - describe a
        route table

SYNOPSIS
    gcloud beta network-connectivity hubs route-tables describe
        (ROUTE_TABLE : --hub=HUB) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity hubs route-tables list

```text
NAME
    gcloud beta network-connectivity hubs route-tables list - list route tables

SYNOPSIS
    gcloud beta network-connectivity hubs route-tables list [--hub=HUB]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity hubs route-tables routes describe

```text
NAME
    gcloud beta network-connectivity hubs route-tables routes describe -
        describe a route

SYNOPSIS
    gcloud beta network-connectivity hubs route-tables routes describe
        (ROUTE : --hub=HUB --route_table=ROUTE_TABLE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity hubs route-tables routes list

```text
NAME
    gcloud beta network-connectivity hubs route-tables routes list - list
        routes

SYNOPSIS
    gcloud beta network-connectivity hubs route-tables routes list
        [--effective-location=EFFECTIVE_LOCATION]
        [--hub=HUB --route_table=ROUTE_TABLE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-connectivity hubs route-tables describe` | `ROUTE_TABLE` | POSITIONAL ARGUMENTS | ID of the route table or fully qualified identifier for the route table. |
| `gcloud network-connectivity hubs route-tables describe` | `--hub=HUB` | POSITIONAL ARGUMENTS | Id of the hub. |
| `gcloud network-connectivity hubs route-tables list` | `--hub=HUB` | FLAGS | ID of the hub or fully qualified identifier for the hub. |
| `gcloud network-connectivity hubs route-tables list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-connectivity hubs route-tables list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-connectivity hubs route-tables list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-connectivity hubs route-tables list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-connectivity hubs route-tables routes describe` | `ROUTE` | POSITIONAL ARGUMENTS | ID of the route or fully qualified identifier for the route. |
| `gcloud network-connectivity hubs route-tables routes describe` | `--hub=HUB` | POSITIONAL ARGUMENTS | Id of the hub. |
| `gcloud network-connectivity hubs route-tables routes describe` | `--route_table=ROUTE_TABLE` | POSITIONAL ARGUMENTS | Id of the route table. |
| `gcloud network-connectivity hubs route-tables routes list` | `--effective-location=EFFECTIVE_LOCATION` | FLAGS | The effective location/region to limit the list of routes. |
| `gcloud network-connectivity hubs route-tables routes list` | `--hub=HUB` | FLAGS | Id of the hub. |
| `gcloud network-connectivity hubs route-tables routes list` | `--route_table=ROUTE_TABLE` | FLAGS | ID of the route table or fully qualified identifier for the route table. |
| `gcloud network-connectivity hubs route-tables routes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-connectivity hubs route-tables routes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-connectivity hubs route-tables routes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-connectivity hubs route-tables routes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--hub`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--hub=HUB` and leave the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the route `describe` example omits `--hub` and `--route_table`, which the SYNOPSIS requires for the resource (no property sets them); gcloud 593.0.0 fails with "Failed to find attribute [hub]" without them, so the runnable form adds `--hub=my-hub --route_table=my-route-table`, the values of the `routes list` examples on this page (the SYNOPSIS spells the flag `--route_table`).
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the route table `describe` example omits `--hub`, which the SYNOPSIS requires for the resource (no property sets it); gcloud 593.0.0 fails with "Failed to find attribute [hub]" without it, so the runnable form adds `--hub=my-hub`, the hub of the `list` examples on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/hubs/route-tables (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
