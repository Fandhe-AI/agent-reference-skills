---
source: https://docs.cloud.google.com/sdk/gcloud/reference/memcache/instances/create
---

# gcloud memcache instances create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud memcache instances create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memcache instances create - create a Memorystore Memcached instance

SYNOPSIS
    gcloud memcache instances create (INSTANCE : --region=REGION)
        --node-count=NODE_COUNT --node-cpu=NODE_CPU --node-memory=NODE_MEMORY
        [--async] [--authorized-network=AUTHORIZED_NETWORK]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY]
        [--maintenance-window-duration=MAINTENANCE_WINDOW_DURATION]
        [--maintenance-window-start-time=MAINTENANCE_WINDOW_START_TIME]
        [--memcached-version=MEMCACHED_VERSION] [--parameters=KEY=VALUE]
        [--reserved-ip-range-id=[RESERVED_IP_RANGE_ID,...]]
        [--tags=[KEY=VALUE,...]] [--zones=[ZONES,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Memorystore Memcached instance.

    This command can fail for the following reasons:
      o An instance with the same name already exists.
      o The active account does not have the necessary permissions to create
        instances.

EXAMPLES
    To create a Memcached instance named 'my-memcache-instance' in region
    'us-central1' with 3 nodes, each with 2 CPUs and 2GB of memory, run:

        $ gcloud memcache instances create my-memcache-instance \
            --region=us-central1 --node-count=3 --node-cpu=2 \
            --node-memory=2GB \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - Arguments and flags that specify the Memcached
     instance to create. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Memcached region of the instance. Overrides the
          default memcache/region property value for this command invocation.

          To set the region attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property memcache/region.

REQUIRED FLAGS
     --node-count=NODE_COUNT
        Number of memcache nodes in this instance. Valid values range from 1 to
        20.

     --node-cpu=NODE_CPU
        Number of cpus per node in this instance. Valid values are 1 or even
        number between 2-32. Value of 1 is not supported in all regions.

     --node-memory=NODE_MEMORY
        Amount of memory allocated per node in this instance. The value must be
        a whole number followed by a size unit of 'MB' for megabyte, or 'GB'
        for gigabyte, ie '3072MB' or '9GB'. The value must be between 1024MB
        and 307200MB.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --authorized-network=AUTHORIZED_NETWORK
        Full name of the Google Compute Engine network to which the instance is
        connected. If unspecified, the default network will be used.

     --display-name=DISPLAY_NAME
        An arbitrary and optional user provided name for the instance.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

     --maintenance-window-day=MAINTENANCE_WINDOW_DAY
        The day of week when the window starts, e.g. sunday.
        MAINTENANCE_WINDOW_DAY must be one of: friday, monday, saturday,
        sunday, thursday, tuesday, wednesday.

     --maintenance-window-duration=MAINTENANCE_WINDOW_DURATION
        Duration in integer hours (3 to 8) of the maintenance window.

     --maintenance-window-start-time=MAINTENANCE_WINDOW_START_TIME
        Hour of day (0 to 23) for the start of maintenance window, in UTC time
        zone.

     --memcached-version=MEMCACHED_VERSION
        Optional major version of Memcached software to use with the instance.
        If not provided, default of "1.5" will be used. MEMCACHED_VERSION must
        be one of:

         1.5
            Memcached major version 1.5
         1.6.15
            Memcached version 1.6.15

     --parameters=KEY=VALUE
        User defined parameters to apply to the memcached process on each node.
        Possible attributes include:

         listen-backlog
            The backlog queue limit for the instance.

         disable-flush-all
            If enabled, flush_all command will be disabled. Applicable to
            1.4.24 and higher.

         max-item-size
            Max bytes of the instance. Must at least be equal to slab_chunk_max
            (which defaults to 524288 bytes) and less than 134217728 bytes.
            Additionally it must be a multiple of slab_chunk_max.

         slab-min-size
            This is an integer in the range [1, 1024].

         slab-growth-factor
            This is a float in the range [1.01, 100].

         protocol
            This is an enum with acceptable values of ["ascii", "auto"].

         disable-cas
            This is a boolean value.

         disable-evictions
            This is a boolean value.

         max-reqs-per-event
            This is an integer in the range [1, 1000].

         track-sizes
            This is a boolean value.

         worker-logbuf-size
            This is an integer in the range [48, 524288].

         watcher-logbuf-size
            This is an integer in the range [0, 2097151].

         lru-crawler
            This is a boolean value.

         idle-timeout
            This is an integer in the range [1,86400].

         lru-maintainer
            This is a boolean value.

         maxconns-fast
            This is a boolean value.

         hash-algorithm
            This is an enum with accepted values of ["jenkins", "murmur3"].

     --reserved-ip-range-id=[RESERVED_IP_RANGE_ID,...]
        Contains the name of allocated IP address ranges associated with the
        private service access connection for example, "test-default"
        associated with IP range 10.0.0.0/29.

     --tags=[KEY=VALUE,...]
        List of tag KEY=VALUE pairs to add.

     --zones=[ZONES,...]
        List of zones for the memcache nodes. The nodes will be divided equally
        across the given zones up to --node-count value. If not provided, the
        service will by default create nodes in all zones in the region
        specified by --region flag.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the memcache/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memcache instances create

        $ gcloud beta memcache instances create
```

### gcloud beta memcache instances create

```text
NAME
    gcloud beta memcache instances create - create a Memorystore Memcached
        instance

SYNOPSIS
    gcloud beta memcache instances create (INSTANCE : --region=REGION)
        --node-count=NODE_COUNT --node-cpu=NODE_CPU --node-memory=NODE_MEMORY
        [--async] [--authorized-network=AUTHORIZED_NETWORK]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY]
        [--maintenance-window-duration=MAINTENANCE_WINDOW_DURATION]
        [--maintenance-window-start-time=MAINTENANCE_WINDOW_START_TIME]
        [--memcached-version=MEMCACHED_VERSION] [--parameters=KEY=VALUE]
        [--reserved-ip-range-id=[RESERVED_IP_RANGE_ID,...]]
        [--tags=[KEY=VALUE,...]] [--zones=[ZONES,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memcache instances create

```text
NAME
    gcloud alpha memcache instances create - create a Memorystore Memcached
        instance

SYNOPSIS
    gcloud alpha memcache instances create (INSTANCE : --region=REGION)
        --node-count=NODE_COUNT --node-cpu=NODE_CPU --node-memory=NODE_MEMORY
        [--async] [--authorized-network=AUTHORIZED_NETWORK]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY]
        [--maintenance-window-duration=MAINTENANCE_WINDOW_DURATION]
        [--maintenance-window-start-time=MAINTENANCE_WINDOW_START_TIME]
        [--memcached-version=MEMCACHED_VERSION] [--parameters=KEY=VALUE]
        [--reserved-ip-range-id=[RESERVED_IP_RANGE_ID,...]]
        [--tags=[KEY=VALUE,...]] [--zones=[ZONES,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud memcache instances create` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud memcache instances create` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Memcached region of the instance. |
| `gcloud memcache instances create` | `--node-count=NODE_COUNT` | REQUIRED FLAGS | Number of memcache nodes in this instance. |
| `gcloud memcache instances create` | `--node-cpu=NODE_CPU` | REQUIRED FLAGS | Number of cpus per node in this instance. |
| `gcloud memcache instances create` | `--node-memory=NODE_MEMORY` | REQUIRED FLAGS | Amount of memory allocated per node in this instance. |
| `gcloud memcache instances create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud memcache instances create` | `--authorized-network=AUTHORIZED_NETWORK` | OPTIONAL FLAGS | Full name of the Google Compute Engine network to which the instance is connected. |
| `gcloud memcache instances create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | An arbitrary and optional user provided name for the instance. |
| `gcloud memcache instances create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud memcache instances create` | `--maintenance-window-day=MAINTENANCE_WINDOW_DAY` | OPTIONAL FLAGS | The day of week when the window starts, e.g. sunday. |
| `gcloud memcache instances create` | `--maintenance-window-duration=MAINTENANCE_WINDOW_DURATION` | OPTIONAL FLAGS | Duration in integer hours (3 to 8) of the maintenance window. |
| `gcloud memcache instances create` | `--maintenance-window-start-time=MAINTENANCE_WINDOW_START_TIME` | OPTIONAL FLAGS | Hour of day (0 to 23) for the start of maintenance window, in UTC time zone. |
| `gcloud memcache instances create` | `--memcached-version=MEMCACHED_VERSION` | OPTIONAL FLAGS | Optional major version of Memcached software to use with the instance. |
| `gcloud memcache instances create` | `--parameters=KEY=VALUE` | OPTIONAL FLAGS | User defined parameters to apply to the memcached process on each node. |
| `gcloud memcache instances create` | `--reserved-ip-range-id=[RESERVED_IP_RANGE_ID,...]` | OPTIONAL FLAGS | Contains the name of allocated IP address ranges associated with the private service access connection for example, "test-default" associated with IP range 10.0.0.0/29. |
| `gcloud memcache instances create` | `--tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of tag KEY=VALUE pairs to add. |
| `gcloud memcache instances create` | `--zones=[ZONES,...]` | OPTIONAL FLAGS | List of zones for the memcache nodes. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/memcache/instances/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
