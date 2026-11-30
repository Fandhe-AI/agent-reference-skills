---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/discovered-api-observations
---

# gcloud apihub discovered-api-observations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub discovered-api-observations describe

```text
NAME
    gcloud apihub discovered-api-observations describe - describe a Discovered
        Api Observation

SYNOPSIS
    gcloud apihub discovered-api-observations describe
        (DISCOVERED_API_OBSERVATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a discovered api observation

EXAMPLES
    To describe a discovered API observation with the ID my-observation, run:

        $ gcloud apihub discovered-api-observations describe \
            my-observation --project=my-project --location=us-central1

POSITIONAL ARGUMENTS
     DiscoveredApiObservation resource - The name of the
     DiscoveredApiObservation to retrieve. Format:
     projects/{project}/locations/{location}/discoveredApiObservations/{discovered_api_observation}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument discovered_api_observation on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DISCOVERED_API_OBSERVATION
          ID of the discoveredApiObservation or fully qualified identifier for
          the discoveredApiObservation.

          To set the discovered_api_observation attribute:
          + provide the argument discovered_api_observation on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the discoveredApiObservation resource.

          To set the location attribute:
          + provide the argument discovered_api_observation on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub discovered-api-observations describe
```

### gcloud apihub discovered-api-observations discovered-api-operations describe

Adapted (not in the official docs): in this help text, the `discovered-api-operations` examples write the command words without the backslash in the middle of the line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub discovered-api-observations discovered-api-operations
        describe - describe a Discovered Api Operation

SYNOPSIS
    gcloud apihub discovered-api-observations discovered-api-operations
        describe
        (DISCOVERED_API_OPERATION
          : --discovered-api-observation=DISCOVERED_API_OBSERVATION
          --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a discovered api operation

EXAMPLES
    To describe a discovered API operation with the ID my-operation for
    observation my-observation, run:

    $ gcloud apihub discovered-api-observations discovered-api-operations describe my-operation \
        --discovered-api-observation=my-observation \
        --project=my-project --location=us-central1

POSITIONAL ARGUMENTS
     DiscoveredApiOperation resource - The name of the DiscoveredApiOperation
     to retrieve. Format:
     projects/{project}/locations/{location}/discoveredApiObservations/{discovered_api_observation}/discoveredApiOperations/{discovered_api_operation}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument discovered_api_operation on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DISCOVERED_API_OPERATION
          ID of the discoveredApiOperation or fully qualified identifier for
          the discoveredApiOperation.

          To set the discovered_api_operation attribute:
          + provide the argument discovered_api_operation on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --discovered-api-observation=DISCOVERED_API_OBSERVATION
          The discoveredApiObservation id of the discoveredApiOperation
          resource.

          To set the discovered-api-observation attribute:
          + provide the argument discovered_api_operation on the command line
            with a fully specified name;
          + provide the argument --discovered-api-observation on the command
            line.

       --location=LOCATION
          The location id of the discoveredApiOperation resource.

          To set the location attribute:
          + provide the argument discovered_api_operation on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub discovered-api-observations \
            discovered-api-operations describe
```

### gcloud apihub discovered-api-observations discovered-api-operations list

Adapted (not in the official docs): in this help text, the `discovered-api-operations` examples write the command words without the backslash in the middle of the line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub discovered-api-observations discovered-api-operations list -
        list Discovered Api Operations

SYNOPSIS
    gcloud apihub discovered-api-observations discovered-api-operations list
        (--discovered-api-observation=DISCOVERED_API_OBSERVATION
          : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List discovered api operations

EXAMPLES
    To list all discovered API operations for observation my-observation, run:

    $ gcloud apihub discovered-api-observations discovered-api-operations list \
        --discovered-api-observation=my-observation \
        --project=my-project --location=us-central1

REQUIRED FLAGS
     DiscoveredApiObservation resource - The parent, which owns this collection
     of DiscoveredApiOperations. Format:
     projects/{project}/locations/{location}/discoveredApiObservations/{discovered_api_observation}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --discovered-api-observation on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --discovered-api-observation=DISCOVERED_API_OBSERVATION
          ID of the discoveredApiObservation or fully qualified identifier for
          the discoveredApiObservation.

          To set the discovered-api-observation attribute:
          + provide the argument --discovered-api-observation on the command
            line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the discoveredApiObservation resource.

          To set the location attribute:
          + provide the argument --discovered-api-observation on the command
            line with a fully specified name;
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
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub discovered-api-observations \
            discovered-api-operations list
```

### gcloud apihub discovered-api-observations list

```text
NAME
    gcloud apihub discovered-api-observations list - list Discovered Api
        Observations

SYNOPSIS
    gcloud apihub discovered-api-observations list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List discovered api observations

EXAMPLES
    To list all discovered API observations in project my-project and location
    us-central1, run:

        $ gcloud apihub discovered-api-observations list \
            --project=my-project --location=us-central1

REQUIRED FLAGS
     Location resource - The parent, which owns this collection of
     ApiObservations. Format: projects/{project}/locations/{location} This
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
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub discovered-api-observations list
```

### gcloud alpha apihub discovered-api-observations describe

```text
NAME
    gcloud alpha apihub discovered-api-observations describe - describe a
        Discovered Api Observation

SYNOPSIS
    gcloud alpha apihub discovered-api-observations describe
        (DISCOVERED_API_OBSERVATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub discovered-api-observations discovered-api-operations describe

```text
NAME
    gcloud alpha apihub discovered-api-observations discovered-api-operations
        describe - describe a Discovered Api Operation

SYNOPSIS
    gcloud alpha apihub discovered-api-observations discovered-api-operations
        describe
        (DISCOVERED_API_OPERATION
          : --discovered-api-observation=DISCOVERED_API_OBSERVATION
          --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub discovered-api-observations discovered-api-operations list

```text
NAME
    gcloud alpha apihub discovered-api-observations discovered-api-operations
        list - list Discovered Api Operations

SYNOPSIS
    gcloud alpha apihub discovered-api-observations discovered-api-operations
        list
        (--discovered-api-observation=DISCOVERED_API_OBSERVATION
          : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub discovered-api-observations list

```text
NAME
    gcloud alpha apihub discovered-api-observations list - list Discovered Api
        Observations

SYNOPSIS
    gcloud alpha apihub discovered-api-observations list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub discovered-api-observations describe` | `DISCOVERED_API_OBSERVATION` | POSITIONAL ARGUMENTS | ID of the discoveredApiObservation or fully qualified identifier for the discoveredApiObservation. |
| `gcloud apihub discovered-api-observations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the discoveredApiObservation resource. |
| `gcloud apihub discovered-api-observations discovered-api-operations describe` | `DISCOVERED_API_OPERATION` | POSITIONAL ARGUMENTS | ID of the discoveredApiOperation or fully qualified identifier for the discoveredApiOperation. |
| `gcloud apihub discovered-api-observations discovered-api-operations describe` | `--discovered-api-observation=DISCOVERED_API_OBSERVATION` | POSITIONAL ARGUMENTS | The discoveredApiObservation id of the discoveredApiOperation resource. |
| `gcloud apihub discovered-api-observations discovered-api-operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the discoveredApiOperation resource. |
| `gcloud apihub discovered-api-observations discovered-api-operations list` | `--discovered-api-observation=DISCOVERED_API_OBSERVATION` | REQUIRED FLAGS | ID of the discoveredApiObservation or fully qualified identifier for the discoveredApiObservation. |
| `gcloud apihub discovered-api-observations discovered-api-operations list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the discoveredApiObservation resource. |
| `gcloud apihub discovered-api-observations discovered-api-operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apihub discovered-api-observations discovered-api-operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apihub discovered-api-observations discovered-api-operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apihub discovered-api-observations discovered-api-operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apihub discovered-api-observations discovered-api-operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud apihub discovered-api-observations list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud apihub discovered-api-observations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apihub discovered-api-observations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apihub discovered-api-observations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apihub discovered-api-observations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apihub discovered-api-observations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the `describe` and `list` examples of `gcloud apihub discovered-api-observations discovered-api-operations` in `gcloud help` write `discovered-api-observations \        discovered-api-operations`, a backslash followed by spaces in the middle of a line; a shell turns the backslash and the next space into an argument that is a single space, and gcloud 593.0.0 rejects the example ("Invalid choice: ' '."). This page writes the two command words separated by one space (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/discovered-api-observations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
