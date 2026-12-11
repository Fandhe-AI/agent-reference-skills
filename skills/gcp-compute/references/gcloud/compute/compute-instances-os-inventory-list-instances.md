---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/os-inventory/list-instances
---

# gcloud compute instances os-inventory list-instances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances os-inventory list-instances

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances os-inventory list-instances - list instances with
        specific OS inventory data values

SYNOPSIS
    gcloud compute instances os-inventory list-instances
        [--inventory-filter=INVENTORY_FILTER]
        [--kernel-version=KERNEL_VERSION --os-shortname=OS_SHORTNAME
          --os-version=OS_VERSION
          --package-name=PACKAGE_NAME --package-version=PACKAGE_VERSION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances os-inventory list-instances displays all Compute
    Engine instances in a project matching an inventory filter. Run $ gcloud
    topic filters to see the supported filter syntax.

EXAMPLES
    To list all instances with OS inventory data in a project in table form,
    run:

        $ gcloud compute instances os-inventory list-instances

    To list the URIs of all instances whose OS short name contains rhel, run:

        $ gcloud compute instances os-inventory list-instances \
        --inventory-filter="ShortName:rhel" --uri

    To list the URIs of all instances whose OS short name is equal to rhel,
    run:

        $ gcloud compute instances os-inventory list-instances \
        --os-shortname="rhel" --uri

    To list all instances with package google-cloud-sdk of version 235.0.0-0
    installed, run:

        $ gcloud compute instances os-inventory list-instances \
        --package-name="google-cloud-sdk" --package-version="235.0.0-0"

    To list all instances with package name matching a regex ^google-cloud
    available for update through apt, run:

        $ gcloud compute instances os-inventory list-instances \
        --inventory-filter="PackageUpdates.apt[].Name~^google-cloud*"

    To list all instances with package update google-cloud-sdk of version
    greater than or equal to 235.0.0-0 available through apt, run:

        $ gcloud compute instances os-inventory list-instances \
        --inventory-filter="PackageUpdates.apt[].['google-cloud-sdk'].Version>=235.0.0-0"

    To list all instances missing the Stackdriver monitoring package
    stackdriver-agent, run:

        $ gcloud compute instances os-inventory list-instances \
        --inventory-filter="NOT(InstalledPackages:stackdriver-agent)"

    To list all Windows instances with an installed qfe hotfix whose ID equals
    KB4462930, run:

        $ gcloud compute instances os-inventory list-instances \
        --inventory-filter="InstalledPackages.qfe[].HotFixID=KB4462930"

    To list all Windows instances with a wua update whose description contains
    the word Security, run:

        $ gcloud compute instances os-inventory list-instances \
        --inventory-filter="InstalledPackages.wua[].Description:Security"

FLAGS
     --inventory-filter=INVENTORY_FILTER
        Filter expression for matching against OS inventory criteria

     Exact match values for OS inventory data:

     --kernel-version=KERNEL_VERSION
        If specified, only instances with this kernel version in their
        inventory data will be displayed.

     --os-shortname=OS_SHORTNAME
        If specified, only instances with this OS shortname in their inventory
        data will be displayed.

     --os-version=OS_VERSION
        If specified, only instances with this OS version in their inventory
        data will be displayed.

     --package-name=PACKAGE_NAME
        If specified, only instances with an installed package of this name in
        their inventory data will be displayed.

     --package-version=PACKAGE_VERSION
        If specified with a package name, only instances with the installed
        package of this version in their inventory data will be displayed.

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

        $ gcloud alpha compute instances os-inventory list-instances

        $ gcloud beta compute instances os-inventory list-instances
```

### gcloud beta compute instances os-inventory list-instances

```text
NAME
    gcloud beta compute instances os-inventory list-instances - list instances
        with specific OS inventory data values

SYNOPSIS
    gcloud beta compute instances os-inventory list-instances
        [--inventory-filter=INVENTORY_FILTER]
        [--kernel-version=KERNEL_VERSION --os-shortname=OS_SHORTNAME
          --os-version=OS_VERSION
          --package-name=PACKAGE_NAME --package-version=PACKAGE_VERSION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances os-inventory list-instances

```text
NAME
    gcloud alpha compute instances os-inventory list-instances - list instances
        with specific OS inventory data values

SYNOPSIS
    gcloud alpha compute instances os-inventory list-instances
        [--inventory-filter=INVENTORY_FILTER]
        [--kernel-version=KERNEL_VERSION --os-shortname=OS_SHORTNAME
          --os-version=OS_VERSION
          --package-name=PACKAGE_NAME --package-version=PACKAGE_VERSION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances os-inventory list-instances` | `--inventory-filter=INVENTORY_FILTER` | FLAGS | Filter expression for matching against OS inventory criteria |
| `gcloud compute instances os-inventory list-instances` | `--kernel-version=KERNEL_VERSION` | FLAGS | If specified, only instances with this kernel version in their inventory data will be displayed. |
| `gcloud compute instances os-inventory list-instances` | `--os-shortname=OS_SHORTNAME` | FLAGS | If specified, only instances with this OS shortname in their inventory data will be displayed. |
| `gcloud compute instances os-inventory list-instances` | `--os-version=OS_VERSION` | FLAGS | If specified, only instances with this OS version in their inventory data will be displayed. |
| `gcloud compute instances os-inventory list-instances` | `--package-name=PACKAGE_NAME` | FLAGS | If specified, only instances with an installed package of this name in their inventory data will be displayed. |
| `gcloud compute instances os-inventory list-instances` | `--package-version=PACKAGE_VERSION` | FLAGS | If specified with a package name, only instances with the installed package of this version in their inventory data will be displayed. |
| `gcloud compute instances os-inventory list-instances` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute instances os-inventory list-instances` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute instances os-inventory list-instances` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute instances os-inventory list-instances` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute instances os-inventory list-instances` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/os-inventory/list-instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
