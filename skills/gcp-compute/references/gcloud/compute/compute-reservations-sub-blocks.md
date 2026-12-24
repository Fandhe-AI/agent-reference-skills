---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/sub-blocks
---

# gcloud compute reservations sub-blocks

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute reservations sub-blocks describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute reservations sub-blocks describe - describe a Compute Engine
        reservation sub-block

SYNOPSIS
    gcloud compute reservations sub-blocks describe RESERVATION
        --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME
        [--full-view=FULL_VIEW; default="SUB_BLOCK_VIEW_UNSPECIFIED"]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Compute Engine reservation sub-block.

EXAMPLES
    To describe a reservation sub-block in reservation exr1 in my-zone with
    block name my-block and sub-block name my-sub-block, run:

        $ gcloud compute reservations sub-blocks describe exr1 \
            --zone=my-zone --block-name=my-block \
            --sub-block-name=my-sub-block \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESERVATION
        The name or URI of the existing Compute Engine reservation that
        contains the sub-block that you want to describe.

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

     --sub-block-name=SUB_BLOCK_NAME
        The name of the reservation sub block.

OPTIONAL FLAGS
     --full-view=FULL_VIEW; default="SUB_BLOCK_VIEW_UNSPECIFIED"
        The view type for the reservation sub-block. FULL_VIEW must be one of:

         SUB_BLOCK_VIEW_BASIC
            Basic default view of the reservation sub-block.
         SUB_BLOCK_VIEW_FULL
            Full detailed view of the reservation sub-block.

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

        $ gcloud alpha compute reservations sub-blocks describe

        $ gcloud beta compute reservations sub-blocks describe
```

### gcloud compute reservations sub-blocks get-version

```text
NAME
    gcloud compute reservations sub-blocks get-version - get the version of a
        reservation sub-block

SYNOPSIS
    gcloud compute reservations sub-blocks get-version RESERVATION
        --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME [--current]
        [--target] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the version of a reservation sub-block.

EXAMPLES
    To get the current version of a reservation sub-block in reservation exr-1
    in ZONE with block name block-1 and sub-block name sub-block-1, run:

        $ gcloud compute reservations sub-blocks get-version exr-1 \
            --zone=ZONE --block-name=block-1 --sub-block-name=sub-block-1 \
            --current

POSITIONAL ARGUMENTS
     RESERVATION
        The name or URI of the existing Compute Engine reservation that
        contains the sub-block that you want to view.

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

     --sub-block-name=SUB_BLOCK_NAME
        The name of the reservation sub block.

OPTIONAL FLAGS
     --current
        Return the applied component versions (currentComponentVersions) for
        the reservation sub-block. Specify either --current or --target; if you
        set both flags, then the command returns only currentComponentVersions.

     --target
        Return the target component versions (targetComponentVersions) for the
        reservation sub-block. Specify either --current or --target; if you set
        both flags, then the command returns only currentComponentVersions.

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

        $ gcloud alpha compute reservations sub-blocks get-version

        $ gcloud beta compute reservations sub-blocks get-version
```

### gcloud compute reservations sub-blocks list

```text
NAME
    gcloud compute reservations sub-blocks list - list Compute Engine
        reservation sub-blocks

SYNOPSIS
    gcloud compute reservations sub-blocks list RESERVATION
        --block-name=BLOCK_NAME [--zone=ZONE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute reservations sub-blocks list displays all Compute Engine
    reservation sub-blocks in an extended reservation's block.

EXAMPLES
    To list all reservation sub-blocks in an extended reservation's block
    my-block in table form, run:

        $ gcloud compute reservations sub-blocks list extended-reservation \
            --block-name=my-block --zone=us-central1-a --project=my-project

    To list the URIs of all reservation blocks in an extended reservation, run:

        $ gcloud compute reservations sub-blocks list extended-reservation \
            --block-name=my-block --zone=us-central1-a \
            --project=my-project --uri

POSITIONAL ARGUMENTS
     RESERVATION
        The name or URI of the existing Compute Engine reservation that
        contains the sub-blocks that you want to list.

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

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

        $ gcloud alpha compute reservations sub-blocks list

        $ gcloud beta compute reservations sub-blocks list
```

### gcloud compute reservations sub-blocks perform-maintenance

Adapted (not in the official docs): in this help text, the `perform-maintenance` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute reservations sub-blocks perform-maintenance - perform
        maintenance on a reservation sub-block

SYNOPSIS
    gcloud compute reservations sub-blocks perform-maintenance RESERVATION
        --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Perform maintenance on a reservation sub-block.

EXAMPLES
    To perform maintenance on a reservation sub-block in reservation exr-1 in
    ZONE with block name block-1 and sub-block name sub-block-1, run:

        $ gcloud compute reservations sub-blocks perform-maintenance exr-1 \
            --zone=ZONE --block-name=block-1 --sub-block-name=sub-block-1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESERVATION
        The name or URI of the existing Compute Engine reservation that
        contains the sub-block on which you want to perform maintenance.

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

     --sub-block-name=SUB_BLOCK_NAME
        The name of the reservation sub block.

OPTIONAL FLAGS
     --zone=ZONE
        Zone of the reservation to perform-maintenance. If not specified and
        the compute/zone property isn't set, you might be prompted to select a
        zone (interactive mode only).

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

        $ gcloud alpha compute reservations sub-blocks perform-maintenance

        $ gcloud beta compute reservations sub-blocks perform-maintenance
```

### gcloud compute reservations sub-blocks report-subblock-as-faulty

Adapted (not in the official docs): in this help text, the `report-subblock-as-faulty` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute reservations sub-blocks report-subblock-as-faulty - report a
        sub-block within a reservation as faulty

SYNOPSIS
    gcloud compute reservations sub-blocks report-subblock-as-faulty
        RESERVATION --block-name=BLOCK_NAME
        --disruption-schedule=DISRUPTION_SCHEDULE
        --failure-component=FAILURE_COMPONENT
        --fault-reasons=[behavior=BEHAVIOR],[description=DESCRIPTION]
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Report a sub-block within a reservation as faulty.

EXAMPLES
    To report reservation exr-1 in ZONE with block name block-1 and sub block
    name sub-block-1 as faulty, run:

        $ gcloud compute reservations sub-blocks report-subblock-as-faulty \
            exr-1 --zone=ZONE --block-name=block-1 \
            --sub-block-name=sub-block-1 --disruption-schedule=IMMEDIATE \
            --fault-reasons=behavior=PERFORMANCE,description="performance issues" --failure-component=NVLINK_SWITCH \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESERVATION
        The name of the reservation containing the sub-block to report as
        faulty

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

     --disruption-schedule=DISRUPTION_SCHEDULE
        The disruption schedule for the sub-block. DISRUPTION_SCHEDULE must be
        (only one value is supported):

         IMMEDIATE
            All VMs are immediately disrupted.

     --failure-component=FAILURE_COMPONENT
        The component that experienced the fault. FAILURE_COMPONENT must be one
        of:

         MULTIPLE_FAULTY_HOSTS
            Multiple hosts experienced the fault.
         NVLINK_SWITCH
            The NVLink switch experienced the fault.

     --fault-reasons=[behavior=BEHAVIOR],[description=DESCRIPTION]
        The reasons for reporting the sub-block as faulty. You can repeat this
        flag. Each flag must specify a "behavior" attribute and can optionally
        include a "description" attribute. The possible values for "behavior"
        are: PERFORMANCE, SWITCH_FAILURE, GPU_ERROR.

     --sub-block-name=SUB_BLOCK_NAME
        The name of the reservation sub block.

OPTIONAL FLAGS
     --zone=ZONE
        Zone of the reservation to report-subblock-as-faulty. If not specified
        and the compute/zone property isn't set, you might be prompted to
        select a zone (interactive mode only).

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

        $ gcloud alpha compute reservations sub-blocks \
            report-subblock-as-faulty

        $ gcloud beta compute reservations sub-blocks \
            report-subblock-as-faulty
```

### gcloud compute reservations sub-blocks set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute reservations sub-blocks set-iam-policy - set the IAM policy
        binding for a Compute Engine reservation sub-block

SYNOPSIS
    gcloud compute reservations sub-blocks set-iam-policy RESERVATION
        POLICY_FILE --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given reservation sub-block as defined in a
    JSON or YAML file.

POSITIONAL ARGUMENTS
     RESERVATION
        Name of the reservation to set-iam-policy.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

     --sub-block-name=SUB_BLOCK_NAME
        The name of the reservation sub block.

OPTIONAL FLAGS
     --zone=ZONE
        Zone of the reservation to set-iam-policy. If not specified and the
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
    This variant is also available:

        $ gcloud beta compute reservations sub-blocks set-iam-policy
```

### gcloud compute reservations sub-blocks test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute reservations sub-blocks test-iam-permissions - test IAM
        permissions on a Compute Engine reservation sub-block

SYNOPSIS
    gcloud compute reservations sub-blocks test-iam-permissions RESERVATION
        --block-name=BLOCK_NAME --permissions=[PERMISSION,...]
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns the subset of permissions that the caller has on the specified
    Compute Engine reservation sub-block.

EXAMPLES
    To test the 'compute.reservations.get' and 'compute.reservations.update'
    permissions on a reservation sub-block named 'my-sub-block', which is part
    of block 'my-block' under reservation 'my-reservation' in zone
    'us-central1-a', run:

        $ gcloud compute reservations sub-blocks test-iam-permissions \
            my-reservation --zone=us-central1-a --block-name=my-block \
            --sub-block-name=my-sub-block \
            --permissions=compute.reservations.get,compute.reservations.update \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESERVATION
        Name of the reservation to test-iam-permissions.

REQUIRED FLAGS
     --block-name=BLOCK_NAME
        The name of the reservation block.

     --permissions=[PERMISSION,...]
        Set of permissions to check for the resource.

     --sub-block-name=SUB_BLOCK_NAME
        The name of the reservation sub block.

OPTIONAL FLAGS
     --zone=ZONE
        Zone of the reservation to test-iam-permissions. If not specified and
        the compute/zone property isn't set, you might be prompted to select a
        zone (interactive mode only).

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
    This variant is also available:

        $ gcloud beta compute reservations sub-blocks test-iam-permissions
```

### gcloud beta compute reservations sub-blocks describe

```text
NAME
    gcloud beta compute reservations sub-blocks describe - describe a Compute
        Engine reservation sub-block

SYNOPSIS
    gcloud beta compute reservations sub-blocks describe RESERVATION
        --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME
        [--full-view=FULL_VIEW; default="SUB_BLOCK_VIEW_UNSPECIFIED"]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations sub-blocks get-version

```text
NAME
    gcloud beta compute reservations sub-blocks get-version - get the version
        of a reservation sub-block

SYNOPSIS
    gcloud beta compute reservations sub-blocks get-version RESERVATION
        --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME [--current]
        [--target] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations sub-blocks list

```text
NAME
    gcloud beta compute reservations sub-blocks list - list Compute Engine
        reservation sub-blocks

SYNOPSIS
    gcloud beta compute reservations sub-blocks list RESERVATION
        --block-name=BLOCK_NAME [--zone=ZONE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations sub-blocks perform-maintenance

```text
NAME
    gcloud beta compute reservations sub-blocks perform-maintenance - perform
        maintenance on a reservation sub-block

SYNOPSIS
    gcloud beta compute reservations sub-blocks perform-maintenance RESERVATION
        --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations sub-blocks report-subblock-as-faulty

```text
NAME
    gcloud beta compute reservations sub-blocks report-subblock-as-faulty -
        report a sub-block within a reservation as faulty

SYNOPSIS
    gcloud beta compute reservations sub-blocks report-subblock-as-faulty
        RESERVATION --block-name=BLOCK_NAME
        --disruption-schedule=DISRUPTION_SCHEDULE
        --failure-component=FAILURE_COMPONENT
        --fault-reasons=[behavior=BEHAVIOR],[description=DESCRIPTION]
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations sub-blocks set-iam-policy

```text
NAME
    gcloud beta compute reservations sub-blocks set-iam-policy - set the IAM
        policy binding for a Compute Engine reservation sub-block

SYNOPSIS
    gcloud beta compute reservations sub-blocks set-iam-policy RESERVATION
        POLICY_FILE --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations sub-blocks test-iam-permissions

```text
NAME
    gcloud beta compute reservations sub-blocks test-iam-permissions - test IAM
        permissions on a Compute Engine reservation sub-block

SYNOPSIS
    gcloud beta compute reservations sub-blocks test-iam-permissions
        RESERVATION --block-name=BLOCK_NAME --permissions=[PERMISSION,...]
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations sub-blocks describe

```text
NAME
    gcloud alpha compute reservations sub-blocks describe - describe a Compute
        Engine reservation sub-block

SYNOPSIS
    gcloud alpha compute reservations sub-blocks describe RESERVATION
        --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME
        [--full-view=FULL_VIEW; default="SUB_BLOCK_VIEW_UNSPECIFIED"]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations sub-blocks get-version

```text
NAME
    gcloud alpha compute reservations sub-blocks get-version - get the version
        of a reservation sub-block

SYNOPSIS
    gcloud alpha compute reservations sub-blocks get-version RESERVATION
        --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME [--current]
        [--target] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations sub-blocks list

```text
NAME
    gcloud alpha compute reservations sub-blocks list - list Compute Engine
        reservation sub-blocks

SYNOPSIS
    gcloud alpha compute reservations sub-blocks list RESERVATION
        --block-name=BLOCK_NAME [--zone=ZONE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations sub-blocks perform-maintenance

```text
NAME
    gcloud alpha compute reservations sub-blocks perform-maintenance - perform
        maintenance on a reservation sub-block

SYNOPSIS
    gcloud alpha compute reservations sub-blocks perform-maintenance
        RESERVATION --block-name=BLOCK_NAME --sub-block-name=SUB_BLOCK_NAME
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations sub-blocks report-subblock-as-faulty

```text
NAME
    gcloud alpha compute reservations sub-blocks report-subblock-as-faulty -
        report a sub-block within a reservation as faulty

SYNOPSIS
    gcloud alpha compute reservations sub-blocks report-subblock-as-faulty
        RESERVATION --block-name=BLOCK_NAME
        --disruption-schedule=DISRUPTION_SCHEDULE
        --failure-component=FAILURE_COMPONENT
        --fault-reasons=[behavior=BEHAVIOR],[description=DESCRIPTION]
        --sub-block-name=SUB_BLOCK_NAME [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute reservations sub-blocks describe` | `RESERVATION` | POSITIONAL ARGUMENTS | The name or URI of the existing Compute Engine reservation that contains the sub-block that you want to describe. |
| `gcloud compute reservations sub-blocks describe` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations sub-blocks describe` | `--sub-block-name=SUB_BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation sub block. |
| `gcloud compute reservations sub-blocks describe` | `--full-view=FULL_VIEW` | OPTIONAL FLAGS | The view type for the reservation sub-block. Default: "SUB\_BLOCK\_VIEW\_UNSPECIFIED". |
| `gcloud compute reservations sub-blocks describe` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to describe. |
| `gcloud compute reservations sub-blocks get-version` | `RESERVATION` | POSITIONAL ARGUMENTS | The name or URI of the existing Compute Engine reservation that contains the sub-block that you want to view. |
| `gcloud compute reservations sub-blocks get-version` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations sub-blocks get-version` | `--sub-block-name=SUB_BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation sub block. |
| `gcloud compute reservations sub-blocks get-version` | `--current` | OPTIONAL FLAGS | Return the applied component versions (currentComponentVersions) for the reservation sub-block. |
| `gcloud compute reservations sub-blocks get-version` | `--target` | OPTIONAL FLAGS | Return the target component versions (targetComponentVersions) for the reservation sub-block. |
| `gcloud compute reservations sub-blocks get-version` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to get-version. |
| `gcloud compute reservations sub-blocks list` | `RESERVATION` | POSITIONAL ARGUMENTS | The name or URI of the existing Compute Engine reservation that contains the sub-blocks that you want to list. |
| `gcloud compute reservations sub-blocks list` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations sub-blocks list` | `--zone=ZONE` | FLAGS | Zone of the reservation to list. |
| `gcloud compute reservations sub-blocks list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute reservations sub-blocks list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute reservations sub-blocks list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute reservations sub-blocks list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute reservations sub-blocks list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute reservations sub-blocks perform-maintenance` | `RESERVATION` | POSITIONAL ARGUMENTS | The name or URI of the existing Compute Engine reservation that contains the sub-block on which you want to perform maintenance. |
| `gcloud compute reservations sub-blocks perform-maintenance` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations sub-blocks perform-maintenance` | `--sub-block-name=SUB_BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation sub block. |
| `gcloud compute reservations sub-blocks perform-maintenance` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to perform-maintenance. |
| `gcloud compute reservations sub-blocks report-subblock-as-faulty` | `RESERVATION` | POSITIONAL ARGUMENTS | The name of the reservation containing the sub-block to report as faulty |
| `gcloud compute reservations sub-blocks report-subblock-as-faulty` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations sub-blocks report-subblock-as-faulty` | `--disruption-schedule=DISRUPTION_SCHEDULE` | REQUIRED FLAGS | The disruption schedule for the sub-block. |
| `gcloud compute reservations sub-blocks report-subblock-as-faulty` | `--failure-component=FAILURE_COMPONENT` | REQUIRED FLAGS | The component that experienced the fault. |
| `gcloud compute reservations sub-blocks report-subblock-as-faulty` | `--fault-reasons=[behavior=BEHAVIOR],[description=DESCRIPTION]` | REQUIRED FLAGS | The reasons for reporting the sub-block as faulty. |
| `gcloud compute reservations sub-blocks report-subblock-as-faulty` | `--sub-block-name=SUB_BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation sub block. |
| `gcloud compute reservations sub-blocks report-subblock-as-faulty` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to report-subblock-as-faulty. |
| `gcloud compute reservations sub-blocks set-iam-policy` | `RESERVATION` | POSITIONAL ARGUMENTS | Name of the reservation to set-iam-policy. |
| `gcloud compute reservations sub-blocks set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud compute reservations sub-blocks set-iam-policy` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations sub-blocks set-iam-policy` | `--sub-block-name=SUB_BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation sub block. |
| `gcloud compute reservations sub-blocks set-iam-policy` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to set-iam-policy. |
| `gcloud compute reservations sub-blocks test-iam-permissions` | `RESERVATION` | POSITIONAL ARGUMENTS | Name of the reservation to test-iam-permissions. |
| `gcloud compute reservations sub-blocks test-iam-permissions` | `--block-name=BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation block. |
| `gcloud compute reservations sub-blocks test-iam-permissions` | `--permissions=[PERMISSION,...]` | REQUIRED FLAGS | Set of permissions to check for the resource. |
| `gcloud compute reservations sub-blocks test-iam-permissions` | `--sub-block-name=SUB_BLOCK_NAME` | REQUIRED FLAGS | The name of the reservation sub block. |
| `gcloud compute reservations sub-blocks test-iam-permissions` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to test-iam-permissions. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `perform-maintenance` / `report-subblock-as-faulty` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/sub-blocks (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
