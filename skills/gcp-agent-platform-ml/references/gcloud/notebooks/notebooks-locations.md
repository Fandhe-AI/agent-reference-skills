---
source: https://docs.cloud.google.com/sdk/gcloud/reference/notebooks/locations
---

# gcloud notebooks locations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud notebooks locations list

Adapted (not in the official docs): in this help text, the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks locations list - request for listing locations

SYNOPSIS
    gcloud notebooks locations list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for listing locations.

EXAMPLES
    To list locations, run:

        $ gcloud notebooks locations list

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

        $ gcloud alpha notebooks locations list

        $ gcloud beta notebooks locations list
```

### gcloud beta notebooks locations list

```text
NAME
    gcloud beta notebooks locations list - request for listing locations

SYNOPSIS
    gcloud beta notebooks locations list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks locations list

```text
NAME
    gcloud alpha notebooks locations list - request for listing locations

SYNOPSIS
    gcloud alpha notebooks locations list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud notebooks locations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud notebooks locations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud notebooks locations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud notebooks locations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud notebooks locations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the help puts the `gcloud notebooks locations list` example on the same line as the sentence before it ("... run:        $ gcloud notebooks locations list ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 596.0.1 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta notebooks locations list`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks locations list`: "This command is deprecated. Please use gcloud notebooks instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Lifecycle (Vertex AI Workbench managed notebooks and user-managed notebooks only, not Workbench instances): the Agent Platform deprecations page says "On April 14, 2025, support for managed notebooks ended, and the ability to create managed notebooks instances was removed." and "Existing instances will continue to function until March 30, 2026, but patches, updates, and upgrades won't be available. On March 30, 2026, all managed notebooks instances and their associated data will be deleted.", lists user-managed notebooks with the same dates (deprecated January 16, 2024, shutdown April 14, 2025), and says "On March 30, 2026, your user-managed notebooks instances will be converted to standard Compute Engine virtual machines (VMs)." (https://docs.cloud.google.com/vertex-ai/docs/deprecations (retrieved 2026-11-28); the page still uses the future tense after that date). The successor is Workbench instances, which continue. `gcloud notebooks` calls the Notebooks API v1 (GA) or v1beta1 (alpha, beta) (`ApiVersionSelector` in `googlecloudsdk/api_lib/notebooks/util.py` of Google Cloud CLI 596.0.1); in the v1 Discovery document, `instances.migrate` is "Migrates an existing User-Managed Notebook to Workbench Instances.". The Google Cloud CLI 595.0.0 release notes (2026-12-08) say "Removed gcloud notebooks runtimes, gcloud notebooks instances and gcloud notebooks environments command groups"; `gcloud notebooks` keeps `locations list`. `gcloud workbench` calls v2 (`googlecloudsdk/api_lib/workbench/util.py`), the version of Workbench instances.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/notebooks/locations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
