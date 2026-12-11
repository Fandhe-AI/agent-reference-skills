---
source: https://docs.cloud.google.com/sdk/gcloud/reference/essential-contacts/compute
---

# gcloud essential-contacts compute

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud essential-contacts compute

Adapted (not in the official docs): in this help text, the `compute` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud essential-contacts compute - compute the essential contacts that are
        subscribed to the specified notification categories for a resource

SYNOPSIS
    gcloud essential-contacts compute
        --notification-categories=[NOTIFICATION_CATEGORIES,...]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command will return the contacts subscribed to any of the notification
    categories that have been set on the requested resource or any of its
    ancestors.

EXAMPLES
    To compute contacts subscribed to the technical category for the current
    project, run:

        $ gcloud essential-contacts compute \
        --notification-categories=technical \
        --project=PROJECT_ID

    To compute contacts subscribed to the product-updates or billing categories
    for the folder with id 123, run:

        $ gcloud essential-contacts compute \
        --notification-categories=product-updates,billing --folder=123

    To compute contacts subscribed to the legal category for the organization
    with id 456, run:

        $ gcloud essential-contacts compute \
        --notification-categories=legal --organization=456

REQUIRED FLAGS
     --notification-categories=[NOTIFICATION_CATEGORIES,...]
        list of notification categories contact is subscribed to.
        NOTIFICATION_CATEGORIES must be one of: all, billing, legal,
        notification-category-unspecified, product-updates, security,
        suspension, technical, technical-incidents.

FLAGS
     At most one of these can be specified:

       --folder=FOLDER
          folder number where contacts are set. If neither --project, --folder,
          nor --organization are provided then the config property
          [core/project] will be used as the resource.

       --organization=ORGANIZATION
          organization number where contacts are set. If neither --project,
          --folder, nor --organization are provided then the config property
          [core/project] will be used as the resource.

       --project=PROJECT
          project number or id where contacts are set. If neither --project,
          --folder, nor --organization are provided then the config property
          [core/project] will be used as the resource.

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

NOTES
    These variants are also available:

        $ gcloud alpha essential-contacts compute

        $ gcloud beta essential-contacts compute
```

### gcloud beta essential-contacts compute

```text
NAME
    gcloud beta essential-contacts compute - compute the essential contacts
        that are subscribed to the specified notification categories for a
        resource

SYNOPSIS
    gcloud beta essential-contacts compute
        --notification-categories=[NOTIFICATION_CATEGORIES,...]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha essential-contacts compute

```text
NAME
    gcloud alpha essential-contacts compute - compute the essential contacts
        that are subscribed to the specified notification categories for a
        resource

SYNOPSIS
    gcloud alpha essential-contacts compute
        --notification-categories=[NOTIFICATION_CATEGORIES,...]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud essential-contacts compute` | `--notification-categories=[NOTIFICATION_CATEGORIES,...]` | REQUIRED FLAGS | list of notification categories contact is subscribed to. |
| `gcloud essential-contacts compute` | `--folder=FOLDER` | FLAGS | folder number where contacts are set. |
| `gcloud essential-contacts compute` | `--organization=ORGANIZATION` | FLAGS | organization number where contacts are set. |
| `gcloud essential-contacts compute` | `--project=PROJECT` | FLAGS | project number or id where contacts are set. |
| `gcloud essential-contacts compute` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud essential-contacts compute` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud essential-contacts compute` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud essential-contacts compute` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `compute` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/essential-contacts/compute (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
