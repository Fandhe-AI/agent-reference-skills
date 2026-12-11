---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/providers/scim-tenants/list
---

# gcloud iam workforce-pools providers scim-tenants list

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workforce-pools providers scim-tenants list

```text
NAME
    gcloud iam workforce-pools providers scim-tenants list - list IAM workforce
        identity pool provider SCIM tenants

SYNOPSIS
    gcloud iam workforce-pools providers scim-tenants list
        (--provider=PROVIDER
          : --location=LOCATION --workforce-pool=WORKFORCE_POOL)
        [--show-deleted] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all SCIM tenants associated with a specific workforce identity pool
    provider.

EXAMPLES
    To list all SCIM tenants under provider my-okta-provider in pool my-pool
    located in global:

        $ gcloud iam workforce-pools providers scim-tenants list \
            --location=global --workforce-pool=my-pool \
            --provider=my-okta-provider

    To list deleted SCIM tenants as well:

        $ gcloud iam workforce-pools providers scim-tenants list \
            --location=global --workforce-pool=my-pool \
            --provider=my-okta-provider --show-deleted

REQUIRED FLAGS
     Workforce pool provider resource - The workforce identity pool provider
     under which to list SCIM tenants. The arguments in this group can be used
     to specify the attributes of this resource.

     This must be specified.

       --provider=PROVIDER
          ID of the workforce pool provider or fully qualified identifier for
          the workforce pool provider.

          To set the provider attribute:
          + provide the argument --provider on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location for the workforce pool.

          To set the location attribute:
          + provide the argument --provider on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --workforce-pool=WORKFORCE_POOL
          The ID to use for the workforce pool, which becomes the final
          component of the resource name. This value must be a globally unique
          string of 6 to 63 lowercase letters, digits, or hyphens. It must
          start with a letter, and cannot have a trailing hyphen. The prefix
          gcp- is reserved for use by Google, and may not be specified.

          To set the workforce-pool attribute:
          + provide the argument --provider on the command line with a fully
            specified name;
          + provide the argument --workforce-pool on the command line.

FLAGS
     --show-deleted
        Include SCIM tenants that have been deleted.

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
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    These variants are also available:

        $ gcloud alpha iam workforce-pools providers scim-tenants list

        $ gcloud beta iam workforce-pools providers scim-tenants list
```

### gcloud beta iam workforce-pools providers scim-tenants list

```text
NAME
    gcloud beta iam workforce-pools providers scim-tenants list - list IAM
        workforce identity pool provider SCIM tenants

SYNOPSIS
    gcloud beta iam workforce-pools providers scim-tenants list
        (--provider=PROVIDER
          : --location=LOCATION --workforce-pool=WORKFORCE_POOL)
        [--show-deleted] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools providers scim-tenants list

```text
NAME
    gcloud alpha iam workforce-pools providers scim-tenants list - list IAM
        workforce identity pool provider SCIM tenants

SYNOPSIS
    gcloud alpha iam workforce-pools providers scim-tenants list
        (--provider=PROVIDER
          : --location=LOCATION --workforce-pool=WORKFORCE_POOL)
        [--show-deleted] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workforce-pools providers scim-tenants list` | `--provider=PROVIDER` | REQUIRED FLAGS | ID of the workforce pool provider or fully qualified identifier for the workforce pool provider. |
| `gcloud iam workforce-pools providers scim-tenants list` | `--location=LOCATION` | REQUIRED FLAGS | The location for the workforce pool. |
| `gcloud iam workforce-pools providers scim-tenants list` | `--workforce-pool=WORKFORCE_POOL` | REQUIRED FLAGS | The ID to use for the workforce pool, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants list` | `--show-deleted` | FLAGS | Include SCIM tenants that have been deleted. |
| `gcloud iam workforce-pools providers scim-tenants list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iam workforce-pools providers scim-tenants list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iam workforce-pools providers scim-tenants list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iam workforce-pools providers scim-tenants list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/providers/scim-tenants/list (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
