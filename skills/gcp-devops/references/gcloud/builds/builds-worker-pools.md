---
source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/worker-pools
---

# gcloud builds worker-pools

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud builds worker-pools create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description, and writes the project of the peered network as the `NETWORK_PROJECT_NUMBER` placeholder (the `peeredNetwork` format takes a project number, not a project ID; `rest-schemas/cloudbuild/cloudbuild-1.md` `NetworkConfig`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds worker-pools create - create a worker pool for use by Google
        Cloud Build

SYNOPSIS
    gcloud builds worker-pools create WORKER_POOL [--region=REGION]
        [--config-from-file=CONFIG_FROM_FILE
          | --worker-disk-size=WORKER_DISK_SIZE
          --worker-machine-type=WORKER_MACHINE_TYPE
          --worker-ranked-machine-series=MACHINE_SERIES,[...]
          --worker-release=WORKER_RELEASE --peered-network=PEERED_NETWORK
          --peered-network-ip-range=PEERED_NETWORK_IP_RANGE --no-public-egress]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a worker pool for use by Google Cloud Build.

EXAMPLES
    To create a worker pool named wp1 in region us-central1, run:

        $ gcloud builds worker-pools create wp1 --region=us-central1 \
            --project=PROJECT_ID

    To create a worker pool in project PROJECT_ID in region us-central1 where workers
    are of machine type e2-standard-2 and are peered to the VPC network
    projects/NETWORK_PROJECT_NUMBER/global/networks/default within the IP range 192.168.0.0/28 and
    have a disk size of 64GB, run:

        $ gcloud builds worker-pools create wp1 --project=PROJECT_ID \
            --region=us-central1 \
            --peered-network=projects/NETWORK_PROJECT_NUMBER/global/networks/default \
            --peered-network-ip-range=192.168.0.0/28 \
            --worker-machine-type=e2-standard-2 --worker-disk-size=64GB

POSITIONAL ARGUMENTS
     WORKER_POOL
        Unique identifier for the worker pool to create. This value should be
        1-63 characters, and valid characters are [a-z][0-9]-

FLAGS
     --region=REGION
        Cloud region where the worker pool is created. See
        https://cloud.google.com/build/docs/locations for available locations.

     At most one of these can be specified:

       --config-from-file=CONFIG_FROM_FILE
          File that contains the configuration for the worker pool to be
          created. See
          https://cloud.google.com/build/docs/private-pools/worker-pool-config-file-schema
          for options.

       Or at least one of these can be specified:

         Command-line flags to configure the private pool:

         Configuration to be used for creating workers in the worker pool:

         --worker-disk-size=WORKER_DISK_SIZE
            Size of the disk attached to the worker.

            If unspecified, Cloud Build uses a standard disk size.

         --worker-machine-type=WORKER_MACHINE_TYPE
            Compute Engine machine type for a worker pool.

            If unspecified, Cloud Build uses a standard machine type.

         --worker-ranked-machine-series=MACHINE_SERIES,[...]
            Ordered, comma-separated list of Compute Engine machine series to
            consider when provisioning workers, from highest to lowest priority
            (for example, e,n,c).

            If unspecified, Cloud Build uses a sensible default.

            MACHINE_SERIES must be one of:

             c
                Performance-optimized machines such as C4.
             e
                Cost-optimized machines such as E2.
             n
                General-purpose machines such as N4.

         --worker-release=WORKER_RELEASE
            Specifies the release channel or version to use for builds in this
            worker pool. Accepts release channel names (rapid, regular, stable)
            or specific release versions (for example, 2026.09, legacy). See
            https://docs.cloud.google.com/build/docs/release-channels.

         Network configuration for Service Networking:

         --peered-network=PEERED_NETWORK
            Existing network to which workers are peered. The network is
            specified in resource URL format
            projects/{network_project}/global/networks/{network_name}.

            If not specified, the workers are not peered to any network.

         --peered-network-ip-range=PEERED_NETWORK_IP_RANGE
            An IP range for your peered network. Specify the IP range using
            Classless Inter-Domain Routing (CIDR) notation with a slash and the
            subnet prefix size, such as /29.

            Your subnet prefix size must be between 1 and 29. Optional: you can
            specify an IP address before the subnet prefix value - for example
            192.168.0.0/24.

            If no IP address is specified, your VPC automatically determines
            the starting IP for the range. If no IP range is specified, Cloud
            Build uses /24 as the default network IP range.

         --no-public-egress
            If set, workers in the worker pool are created without an external
            IP address.

            If the worker pool is within a VPC Service Control perimeter, use
            this flag.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds worker-pools create

        $ gcloud beta builds worker-pools create
```

### gcloud builds worker-pools delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds worker-pools delete - delete a worker pool from Cloud Build

SYNOPSIS
    gcloud builds worker-pools delete WORKER_POOL [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a worker pool from Cloud Build.

EXAMPLES
    To delete a worker pool named wp1 in region us-central1, run:

        $ gcloud builds worker-pools delete wp1 --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     WORKER_POOL
        The ID of the worker pool to delete.

FLAGS
     --region=REGION
        The Cloud region where the worker pool is.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds worker-pools delete

        $ gcloud beta builds worker-pools delete
```

### gcloud builds worker-pools describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds worker-pools describe - describe a worker pool used by Cloud
        Build

SYNOPSIS
    gcloud builds worker-pools describe WORKER_POOL [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a worker pool used by Cloud Build.

EXAMPLES
    To get information about a worker pool named wp1 in region us-central1,
    run:

        $ gcloud builds worker-pools describe wp1 --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     WORKER_POOL
        The ID of the worker pool to describe.

FLAGS
     --region=REGION
        The Cloud region where the worker pool is.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds worker-pools describe

        $ gcloud beta builds worker-pools describe
```

### gcloud builds worker-pools list

```text
NAME
    gcloud builds worker-pools list - list all worker pools in a Google Cloud
        project

SYNOPSIS
    gcloud builds worker-pools list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all worker pools in a Google Cloud project.

EXAMPLES
    To fetch a list of worker pools running in region us-central1, run:

        $ gcloud builds worker-pools list --region=us-central1

FLAGS
     --region=REGION
        The Cloud region to list worker pools in.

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

        $ gcloud alpha builds worker-pools list

        $ gcloud beta builds worker-pools list
```

### gcloud builds worker-pools update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds worker-pools update - update a worker pool used by Cloud
        Build

SYNOPSIS
    gcloud builds worker-pools update WORKER_POOL
        (--config-from-file=CONFIG_FROM_FILE | --[no-]public-egress
          --worker-disk-size=WORKER_DISK_SIZE
          --worker-machine-type=WORKER_MACHINE_TYPE
          --worker-release=WORKER_RELEASE --clear-worker-ranked-machine-series
          | --worker-ranked-machine-series=MACHINE_SERIES,[...])
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a worker pool used by Cloud Build.

EXAMPLES
    To change the machine type and disk size of workers in a worker pool named
    wp1, run:

        $ gcloud builds worker-pools update wp1 --region=us-central1 \
            --worker-machine-type=e2-standard-2 --worker-disk-size=64GB \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     WORKER_POOL
        Unique identifier for the worker pool to update. This value should be
        1-63 characters, and valid characters are [a-z][0-9]-

REQUIRED FLAGS
     Exactly one of these must be specified:

       --config-from-file=CONFIG_FROM_FILE
          File that contains updates to the configuration for the worker pool.
          See
          https://cloud.google.com/build/docs/private-pools/worker-pool-config-file-schema
          for options.

       Or at least one of these can be specified:

         Command-line flags to configure the private pool:

         --[no-]public-egress
            If set to true, workers in the worker pool are created with an
            external IP address.

            If set to false, workers in the worker pool are created without an
            external IP address. If the worker pool is within a VPC Service
            Control perimeter, use this flag.

            Use --public-egress to enable and --no-public-egress to disable.

         Configuration to be used for creating workers in the worker pool:

         --worker-disk-size=WORKER_DISK_SIZE
            Size of the disk attached to the worker.

            If unspecified, Cloud Build uses a standard disk size.

         --worker-machine-type=WORKER_MACHINE_TYPE
            Compute Engine machine type for a worker pool.

            If unspecified, Cloud Build uses a standard machine type.

         --worker-release=WORKER_RELEASE
            Specifies the release channel or version to use for builds in this
            worker pool. Accepts release channel names (rapid, regular, stable)
            or specific release versions (for example, 2026.09, legacy). See
            https://docs.cloud.google.com/build/docs/release-channels.

         At most one of these can be specified:

           --clear-worker-ranked-machine-series
              Clear the ranked machine series list and revert to the Cloud
              Build default.

           --worker-ranked-machine-series=MACHINE_SERIES,[...]
              Ordered, comma-separated list of Compute Engine machine series to
              consider when provisioning workers, from highest to lowest
              priority (for example, e,n,c). MACHINE_SERIES must be one of:

               c
                  Performance-optimized machines such as C4.
               e
                  Cost-optimized machines such as E2.
               n
                  General-purpose machines such as N4.

OPTIONAL FLAGS
     --region=REGION
        Cloud region where the worker pool is updated. See
        https://cloud.google.com/build/docs/locations for available locations.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds worker-pools update

        $ gcloud beta builds worker-pools update
```

### gcloud beta builds worker-pools create

```text
NAME
    gcloud beta builds worker-pools create - create a worker pool for use by
        Cloud Build

SYNOPSIS
    gcloud beta builds worker-pools create WORKER_POOL
        [--generation=GENERATION; default=1] [--region=REGION]
        [--config-from-file=CONFIG_FROM_FILE
          | --worker-disk-size=WORKER_DISK_SIZE
          --worker-machine-type=WORKER_MACHINE_TYPE
          --worker-ranked-machine-series=MACHINE_SERIES,[...]
          --worker-release=WORKER_RELEASE --peered-network=PEERED_NETWORK
          --peered-network-ip-range=PEERED_NETWORK_IP_RANGE --no-public-egress]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds worker-pools delete

```text
NAME
    gcloud beta builds worker-pools delete - delete a worker pool from Google
        Cloud Build

SYNOPSIS
    gcloud beta builds worker-pools delete WORKER_POOL
        [--generation=GENERATION; default=1] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds worker-pools describe

```text
NAME
    gcloud beta builds worker-pools describe - describe a worker pool used by
        Cloud Build

SYNOPSIS
    gcloud beta builds worker-pools describe WORKER_POOL
        [--generation=GENERATION; default=1] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds worker-pools list

```text
NAME
    gcloud beta builds worker-pools list - list all worker pools in a Google
        Cloud project

SYNOPSIS
    gcloud beta builds worker-pools list [--generation=GENERATION; default=1]
        [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds worker-pools update

```text
NAME
    gcloud beta builds worker-pools update - update a worker pool used by Cloud
        Build

SYNOPSIS
    gcloud beta builds worker-pools update WORKER_POOL
        (--config-from-file=CONFIG_FROM_FILE | --[no-]public-egress
          --worker-disk-size=WORKER_DISK_SIZE
          --worker-machine-type=WORKER_MACHINE_TYPE
          --worker-release=WORKER_RELEASE --clear-worker-ranked-machine-series
          | --worker-ranked-machine-series=MACHINE_SERIES,[...])
        [--generation=GENERATION; default=1] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds worker-pools create

```text
NAME
    gcloud alpha builds worker-pools create - create a private pool for use by
        Cloud Build

SYNOPSIS
    gcloud alpha builds worker-pools create WORKER_POOL
        [--generation=GENERATION; default=1] [--region=REGION]
        [--config-from-file=CONFIG_FROM_FILE
          | --worker-disk-size=WORKER_DISK_SIZE
          --worker-machine-type=WORKER_MACHINE_TYPE
          --worker-ranked-machine-series=MACHINE_SERIES,[...]
          --worker-release=WORKER_RELEASE --peered-network=PEERED_NETWORK
          --peered-network-ip-range=PEERED_NETWORK_IP_RANGE --no-public-egress]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds worker-pools delete

```text
NAME
    gcloud alpha builds worker-pools delete - delete a private worker pool from
        Google Cloud Build

SYNOPSIS
    gcloud alpha builds worker-pools delete WORKER_POOL
        [--generation=GENERATION; default=1] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds worker-pools describe

```text
NAME
    gcloud alpha builds worker-pools describe - describe a worker pool used by
        Cloud Build

SYNOPSIS
    gcloud alpha builds worker-pools describe WORKER_POOL
        [--generation=GENERATION; default=1] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds worker-pools list

```text
NAME
    gcloud alpha builds worker-pools list - list all worker pools in a Google
        Cloud project

SYNOPSIS
    gcloud alpha builds worker-pools list [--generation=GENERATION; default=1]
        [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds worker-pools update

```text
NAME
    gcloud alpha builds worker-pools update - update a private pool used by
        Cloud Build

SYNOPSIS
    gcloud alpha builds worker-pools update WORKER_POOL
        (--config-from-file=CONFIG_FROM_FILE | --[no-]public-egress
          --worker-disk-size=WORKER_DISK_SIZE
          --worker-machine-type=WORKER_MACHINE_TYPE
          --worker-release=WORKER_RELEASE --clear-worker-ranked-machine-series
          | --worker-ranked-machine-series=MACHINE_SERIES,[...])
        [--generation=GENERATION; default=1] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud builds worker-pools create` | `WORKER_POOL` | POSITIONAL ARGUMENTS | Unique identifier for the worker pool to create. |
| `gcloud builds worker-pools create` | `--region=REGION` | FLAGS | Cloud region where the worker pool is created. |
| `gcloud builds worker-pools create` | `--config-from-file=CONFIG_FROM_FILE` | FLAGS | File that contains the configuration for the worker pool to be created. |
| `gcloud builds worker-pools create` | `--worker-disk-size=WORKER_DISK_SIZE` | FLAGS | Size of the disk attached to the worker. |
| `gcloud builds worker-pools create` | `--worker-machine-type=WORKER_MACHINE_TYPE` | FLAGS | Compute Engine machine type for a worker pool. |
| `gcloud builds worker-pools create` | `--worker-ranked-machine-series=MACHINE_SERIES,[...]` | FLAGS | Ordered, comma-separated list of Compute Engine machine series to consider when provisioning workers, from highest to lowest priority (for example, e,n,c). |
| `gcloud builds worker-pools create` | `--worker-release=WORKER_RELEASE` | FLAGS | Specifies the release channel or version to use for builds in this worker pool. |
| `gcloud builds worker-pools create` | `--peered-network=PEERED_NETWORK` | FLAGS | Existing network to which workers are peered. |
| `gcloud builds worker-pools create` | `--peered-network-ip-range=PEERED_NETWORK_IP_RANGE` | FLAGS | An IP range for your peered network. |
| `gcloud builds worker-pools create` | `--no-public-egress` | FLAGS | If set, workers in the worker pool are created without an external IP address. |
| `gcloud builds worker-pools delete` | `WORKER_POOL` | POSITIONAL ARGUMENTS | The ID of the worker pool to delete. |
| `gcloud builds worker-pools delete` | `--region=REGION` | FLAGS | The Cloud region where the worker pool is. |
| `gcloud builds worker-pools describe` | `WORKER_POOL` | POSITIONAL ARGUMENTS | The ID of the worker pool to describe. |
| `gcloud builds worker-pools describe` | `--region=REGION` | FLAGS | The Cloud region where the worker pool is. |
| `gcloud builds worker-pools list` | `--region=REGION` | FLAGS | The Cloud region to list worker pools in. |
| `gcloud builds worker-pools list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud builds worker-pools list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud builds worker-pools list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud builds worker-pools list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud builds worker-pools list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud builds worker-pools update` | `WORKER_POOL` | POSITIONAL ARGUMENTS | Unique identifier for the worker pool to update. |
| `gcloud builds worker-pools update` | `--config-from-file=CONFIG_FROM_FILE` | REQUIRED FLAGS | File that contains updates to the configuration for the worker pool. |
| `gcloud builds worker-pools update` | `--[no-]public-egress` | REQUIRED FLAGS | If set to true, workers in the worker pool are created with an external IP address. |
| `gcloud builds worker-pools update` | `--worker-disk-size=WORKER_DISK_SIZE` | REQUIRED FLAGS | Size of the disk attached to the worker. |
| `gcloud builds worker-pools update` | `--worker-machine-type=WORKER_MACHINE_TYPE` | REQUIRED FLAGS | Compute Engine machine type for a worker pool. |
| `gcloud builds worker-pools update` | `--worker-release=WORKER_RELEASE` | REQUIRED FLAGS | Specifies the release channel or version to use for builds in this worker pool. |
| `gcloud builds worker-pools update` | `--clear-worker-ranked-machine-series` | REQUIRED FLAGS | Clear the ranked machine series list and revert to the Cloud Build default. |
| `gcloud builds worker-pools update` | `--worker-ranked-machine-series=MACHINE_SERIES,[...]` | REQUIRED FLAGS | Ordered, comma-separated list of Compute Engine machine series to consider when provisioning workers, from highest to lowest priority (for example, e,n,c). |
| `gcloud builds worker-pools update` | `--region=REGION` | OPTIONAL FLAGS | Cloud region where the worker pool is updated. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (peered network): the `create` example's `--peered-network` value is `projects/NETWORK_PROJECT_NUMBER/global/networks/default`, where `NETWORK_PROJECT_NUMBER` is the project number (not the ID) of the project that owns the VPC network, as `NetworkConfig.peeredNetwork` requires (`projects/{project}/global/networks/{network}`, `{project}` a project number); it is distinct from `--project=PROJECT_ID`, which names the project of the worker pool. Source: https://docs.cloud.google.com/build/docs/api/reference/rest/v1/projects.locations.workerPools (retrieved 2026-12-11)
- Incomplete example: the `--worker-disk-size=64GB` example is rejected by gcloud 593.0.0 ("argument --worker-disk-size: value must be greater than or equal to 100GB; received: 64GB"); the minimum is not stated in the help text, so the examples are kept as written. Use a size of at least 100GB.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/worker-pools (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
