---
source: https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/configs
---

# gcloud endpoints configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud endpoints configs describe

```text
NAME
    gcloud endpoints configs describe - describes the configuration for a given
        version of a service

SYNOPSIS
    gcloud endpoints configs describe CONFIG_ID [--service=SERVICE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command prints out the configuration for the given version of a given
    service. You specify the name of the service and the ID of the
    configuration, and the command will print out the specified config.

EXAMPLES
    To print the configuration with ID 2017-01-01R0 for the service called
    my-service, run:

        $ gcloud endpoints configs describe --service=my-service 2017-01-01R0

POSITIONAL ARGUMENTS
     CONFIG_ID
        The configuration ID to retrieve.

FLAGS
     --service=SERVICE
        The name of the service from which to retrieve the configuration..

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha endpoints configs describe

        $ gcloud beta endpoints configs describe
```

### gcloud endpoints configs list

```text
NAME
    gcloud endpoints configs list - lists the configurations for a given
        service

SYNOPSIS
    gcloud endpoints configs list --service=SERVICE [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists all the configurations for a given service by ID.

    To get more detailed information about a specific configuration, run:

        $ gcloud endpoints configs describe

EXAMPLES
    To list the configurations for a service named my-service, run:

        $ gcloud endpoints configs list --service=my-service

REQUIRED FLAGS
     --service=SERVICE
        The name of service for which to list existing configurations.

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

NOTES
    These variants are also available:

        $ gcloud alpha endpoints configs list

        $ gcloud beta endpoints configs list
```

### gcloud beta endpoints configs describe

```text
NAME
    gcloud beta endpoints configs describe - describes the configuration for a
        given version of a service

SYNOPSIS
    gcloud beta endpoints configs describe CONFIG_ID [--service=SERVICE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta endpoints configs list

```text
NAME
    gcloud beta endpoints configs list - lists the configurations for a given
        service

SYNOPSIS
    gcloud beta endpoints configs list --service=SERVICE [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints configs describe

```text
NAME
    gcloud alpha endpoints configs describe - describes the configuration for a
        given version of a service

SYNOPSIS
    gcloud alpha endpoints configs describe CONFIG_ID [--service=SERVICE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints configs list

```text
NAME
    gcloud alpha endpoints configs list - lists the configurations for a given
        service

SYNOPSIS
    gcloud alpha endpoints configs list --service=SERVICE [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud endpoints configs describe` | `CONFIG_ID` | POSITIONAL ARGUMENTS | The configuration ID to retrieve. |
| `gcloud endpoints configs describe` | `--service=SERVICE` | FLAGS | The name of the service from which to retrieve the configuration.. |
| `gcloud endpoints configs list` | `--service=SERVICE` | REQUIRED FLAGS | The name of service for which to list existing configurations. |
| `gcloud endpoints configs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud endpoints configs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud endpoints configs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud endpoints configs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud endpoints configs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
