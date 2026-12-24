---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/slots
---

# gcloud compute reservations slots

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute reservations slots describe

```text
NAME
    gcloud compute reservations slots describe - describe a Compute Engine
        reservation slot

SYNOPSIS
    gcloud compute reservations slots describe RESERVATION
        --block-name=BLOCK_NAME --slot-name=SLOT_NAME
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Compute Engine reservation slot.

EXAMPLES
    To describe a reservation slot in reservation exr1 in my-zone with block
    name my-block, sub-block name my-sub-block, and slot name my-slot, run:

        $ gcloud compute reservations slots describe exr1 --zone=my-zone \
            --block-name=my-block --sub-block-name=my-sub-block \
            --slot-name=my-slot

POSITIONAL ARGUMENTS
     RESERVATION
        Name or URI of the existing Compute Engine reservation that contains
        the reservation slot that you want to describe.

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

     --slot-name=SLOT_NAME
        The name of the reservation slot.

     --sub-block-name=SUB_BLOCK_NAME
        The name of the reservation sub block.

OPTIONAL FLAGS
     --zone=ZONE
        Zone of the reservation to describe. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute reservations slots describe

        $ gcloud beta compute reservations slots describe
```

### gcloud compute reservations slots get-health

```text
NAME
    gcloud compute reservations slots get-health - get the health of a
        reservation slot

SYNOPSIS
    gcloud compute reservations slots get-health RESERVATION
        --block-name=BLOCK_NAME --slot-name=SLOT_NAME
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the health of a reservation slot.

EXAMPLES
    To get the health of a reservation slot in reservation exr-1 in ZONE with
    block name block-1, sub-block name sub-block-1 and slot name slot-1, run:

        $ gcloud compute reservations slots get-health exr-1 --zone=ZONE \
            --block-name=block-1 --sub-block-name=sub-block-1 \
            --slot-name=slot-1

POSITIONAL ARGUMENTS
     RESERVATION
        Name of the reservation to get-health.

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        Name of the reservation block.

     --slot-name=SLOT_NAME
        Name of the reservation slot.

     --sub-block-name=SUB_BLOCK_NAME
        Name of the reservation sub block.

OPTIONAL FLAGS
     --zone=ZONE
        Zone of the reservation to get-health. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute reservations slots get-health

        $ gcloud beta compute reservations slots get-health
```

### gcloud compute reservations slots get-version

```text
NAME
    gcloud compute reservations slots get-version - get the version of a
        reservation slot

SYNOPSIS
    gcloud compute reservations slots get-version RESERVATION
        --block-name=BLOCK_NAME --slot-name=SLOT_NAME
        --sub-block-name=SUB_BLOCK_NAME [--current] [--target] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the version of a reservation slot.

EXAMPLES
    To get the current version of a reservation slot in reservation exr-1 in
    ZONE with block name block-1, sub-block name sub-block-1 and slot name
    slot-1, run:

        $ gcloud compute reservations slots get-version exr-1 --zone=ZONE \
            --block-name=block-1 --sub-block-name=sub-block-1 \
            --slot-name=slot-1 --current

POSITIONAL ARGUMENTS
     RESERVATION
        The name or URI of the existing Compute Engine reservation that
        contains the slot that you want to view.

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

     --slot-name=SLOT_NAME
        The name of the reservation slot.

     --sub-block-name=SUB_BLOCK_NAME
        The name of the reservation sub block.

OPTIONAL FLAGS
     --current
        Return the applied component versions (currentComponentVersions) for
        the reservation slot. Specify either --current or --target; if you set
        both flags, then the command returns only currentComponentVersions.

     --target
        Return the target component versions (targetComponentVersions) for the
        reservation slot. Specify either --current or --target; if you set both
        flags, then the command returns only currentComponentVersions.

     --zone=ZONE
        Zone of the reservation to get-version. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute reservations slots get-version

        $ gcloud beta compute reservations slots get-version
```

### gcloud compute reservations slots list

```text
NAME
    gcloud compute reservations slots list - list Compute Engine reservation
        slots

SYNOPSIS
    gcloud compute reservations slots list RESERVATION --block-name=BLOCK_NAME
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute reservations slots list displays all Compute Engine
    reservation slots in an extended reservation's sub-block.

EXAMPLES
    To list all reservation slots in an extended reservation's block my-block
    and sub-block my-sub-block in table form, run:

        $ gcloud compute reservations slots list extended-reservation \
            --block-name=my-block --sub-block-name=my-sub-block \
            --zone=us-central1-a --project=my-project

    To list the URIs of all reservation slots in an extended reservation, run:

        $ gcloud compute reservations slots list extended-reservation \
            --block-name=my-block --sub-block-name=my-sub-block \
            --zone=us-central1-a --project=my-project --uri

POSITIONAL ARGUMENTS
     RESERVATION
        The name or URI of the existing Compute Engine reservation that
        contains the slots that you want to list.

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

     --sub-block-name=SUB_BLOCK_NAME
        The name of the reservation sub block.

FLAGS
     --zone=ZONE
        Zone of the reservation to list. If not specified and the compute/zone
        property isn't set, you might be prompted to select a zone (interactive
        mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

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

        $ gcloud alpha compute reservations slots list

        $ gcloud beta compute reservations slots list
```

### gcloud beta compute reservations slots describe

```text
NAME
    gcloud beta compute reservations slots describe - describe a Compute Engine
        reservation slot

SYNOPSIS
    gcloud beta compute reservations slots describe RESERVATION
        --block-name=BLOCK_NAME --slot-name=SLOT_NAME
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations slots get-health

```text
NAME
    gcloud beta compute reservations slots get-health - get the health of a
        reservation slot

SYNOPSIS
    gcloud beta compute reservations slots get-health RESERVATION
        --block-name=BLOCK_NAME --slot-name=SLOT_NAME
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations slots get-version

```text
NAME
    gcloud beta compute reservations slots get-version - get the version of a
        reservation slot

SYNOPSIS
    gcloud beta compute reservations slots get-version RESERVATION
        --block-name=BLOCK_NAME --slot-name=SLOT_NAME
        --sub-block-name=SUB_BLOCK_NAME [--current] [--target] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations slots list

```text
NAME
    gcloud beta compute reservations slots list - list Compute Engine
        reservation slots

SYNOPSIS
    gcloud beta compute reservations slots list RESERVATION
        --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations slots describe

```text
NAME
    gcloud alpha compute reservations slots describe - describe a Compute
        Engine reservation slot

SYNOPSIS
    gcloud alpha compute reservations slots describe RESERVATION
        --block-name=BLOCK_NAME --slot-name=SLOT_NAME
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations slots get-health

```text
NAME
    gcloud alpha compute reservations slots get-health - get the health of a
        reservation slot

SYNOPSIS
    gcloud alpha compute reservations slots get-health RESERVATION
        --block-name=BLOCK_NAME --slot-name=SLOT_NAME
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations slots get-version

```text
NAME
    gcloud alpha compute reservations slots get-version - get the version of a
        reservation slot

SYNOPSIS
    gcloud alpha compute reservations slots get-version RESERVATION
        --block-name=BLOCK_NAME --slot-name=SLOT_NAME
        --sub-block-name=SUB_BLOCK_NAME [--current] [--target] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations slots list

```text
NAME
    gcloud alpha compute reservations slots list - list Compute Engine
        reservation slots

SYNOPSIS
    gcloud alpha compute reservations slots list RESERVATION
        --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute reservations slots describe` | `RESERVATION` | POSITIONAL ARGUMENTS | Name or URI of the existing Compute Engine reservation that contains the reservation slot that you want to describe. |
| `gcloud compute reservations slots describe` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations slots describe` | `--slot-name=SLOT_NAME` | REQUIRED FLAGS | The name of the reservation slot. |
| `gcloud compute reservations slots describe` | `--sub-block-name=SUB_BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation sub block. |
| `gcloud compute reservations slots describe` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to describe. |
| `gcloud compute reservations slots get-health` | `RESERVATION` | POSITIONAL ARGUMENTS | Name of the reservation to get-health. |
| `gcloud compute reservations slots get-health` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | Name of the reservation block. |
| `gcloud compute reservations slots get-health` | `--slot-name=SLOT_NAME` | REQUIRED FLAGS | Name of the reservation slot. |
| `gcloud compute reservations slots get-health` | `--sub-block-name=SUB_BLOCK_NAME` | REQUIRED FLAGS | Name of the reservation sub block. |
| `gcloud compute reservations slots get-health` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to get-health. |
| `gcloud compute reservations slots get-version` | `RESERVATION` | POSITIONAL ARGUMENTS | The name or URI of the existing Compute Engine reservation that contains the slot that you want to view. |
| `gcloud compute reservations slots get-version` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations slots get-version` | `--slot-name=SLOT_NAME` | REQUIRED FLAGS | The name of the reservation slot. |
| `gcloud compute reservations slots get-version` | `--sub-block-name=SUB_BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation sub block. |
| `gcloud compute reservations slots get-version` | `--current` | OPTIONAL FLAGS | Return the applied component versions (currentComponentVersions) for the reservation slot. |
| `gcloud compute reservations slots get-version` | `--target` | OPTIONAL FLAGS | Return the target component versions (targetComponentVersions) for the reservation slot. |
| `gcloud compute reservations slots get-version` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to get-version. |
| `gcloud compute reservations slots list` | `RESERVATION` | POSITIONAL ARGUMENTS | The name or URI of the existing Compute Engine reservation that contains the slots that you want to list. |
| `gcloud compute reservations slots list` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations slots list` | `--sub-block-name=SUB_BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation sub block. |
| `gcloud compute reservations slots list` | `--zone=ZONE` | FLAGS | Zone of the reservation to list. |
| `gcloud compute reservations slots list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute reservations slots list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute reservations slots list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute reservations slots list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute reservations slots list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/slots (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
