---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-profiles
---

# gcloud compute network-profiles

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute network-profiles describe

Adapted (not in the official docs): in this help text, the example starts on its own line instead of after "command:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-profiles describe - describe a network profile

SYNOPSIS
    gcloud compute network-profiles describe NETWORK_PROFILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a network profile.

EXAMPLES
    To retrieve a single network profile and print its properties, run the
    following command:

        $ gcloud compute network-profiles describe my-network-profile

POSITIONAL ARGUMENTS
     Network profile resource - Unique identifier or fully qualified resource
     path of the network profile to describe. This value can be provided as a
     simple string representing the short name of the profile (for example,
     core-network-profile) or as a complete structural resource identifier (for
     example,
     projects/production-project/global/networkProfiles/core-network-profile).
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument network_profile on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_PROFILE
          ID of the network_profile or fully qualified identifier for the
          network_profile.

          To set the network_profile attribute:
          + provide the argument network_profile on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute network-profiles describe

        $ gcloud beta compute network-profiles describe
```

### gcloud compute network-profiles list

```text
NAME
    gcloud compute network-profiles list - list network profiles

SYNOPSIS
    gcloud compute network-profiles list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List network profiles.

EXAMPLES
    The following command lists all network profiles:

        $ gcloud compute network-profiles list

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
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute network-profiles list

        $ gcloud beta compute network-profiles list
```

### gcloud beta compute network-profiles describe

```text
NAME
    gcloud beta compute network-profiles describe - describe a network profile

SYNOPSIS
    gcloud beta compute network-profiles describe NETWORK_PROFILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-profiles list

```text
NAME
    gcloud beta compute network-profiles list - list network profiles

SYNOPSIS
    gcloud beta compute network-profiles list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-profiles describe

```text
NAME
    gcloud alpha compute network-profiles describe - describe a network profile

SYNOPSIS
    gcloud alpha compute network-profiles describe NETWORK_PROFILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-profiles list

```text
NAME
    gcloud alpha compute network-profiles list - list network profiles

SYNOPSIS
    gcloud alpha compute network-profiles list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute network-profiles describe` | `NETWORK_PROFILE` | POSITIONAL ARGUMENTS | ID of the network\_profile or fully qualified identifier for the network\_profile. |
| `gcloud compute network-profiles list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute network-profiles list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute network-profiles list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute network-profiles list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute network-profiles list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the help puts the `gcloud compute network-profiles describe` example on the same line as the sentence before it ("... command:        $ gcloud compute network-profiles describe ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-profiles (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
