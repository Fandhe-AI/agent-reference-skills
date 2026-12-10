---
source: https://docs.cloud.google.com/sdk/gcloud/reference/memcache/instances/update
---

# gcloud memcache instances update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud memcache instances update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), and adds `--region=us-central1`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memcache instances update - update a Memorystore Memcached instance

SYNOPSIS
    gcloud memcache instances update (INSTANCE : --region=REGION)
        (--parameters=KEY=VALUE | --display-name=DISPLAY_NAME
          --labels=[KEY=VALUE,...] --maintenance-version=MAINTENANCE_VERSION
          --node-count=NODE_COUNT --maintenance-window-any
          | --maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-duration=MAINTENANCE_WINDOW_DURATION
          --maintenance-window-start-time=MAINTENANCE_WINDOW_START_TIME)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Memcached instance with one or more of the following actions:
      o Scale up or down the number of nodes in the instance.
      o Stage an update to instance configuration parameters.
      o Update the instance metadata (display name, labels).

    Updating parameters cannot be combined with any other update actions in the
    same call. All other update actions can be combined in the same call.

EXAMPLES
    To scale a Memcached instance named 'INSTANCE_ID' in region
    'us-central1' to have 3 nodes, run:

        $ gcloud memcache instances update INSTANCE_ID \
            --node-count=3 --region=us-central1 \
            --project=PROJECT_ID

    To stage an update to the parameters 'protocol' and 'track-sizes' for a
    Memcached instance named 'INSTANCE_ID' in region 'us-central1',
    run:

        $ gcloud memcache instances update INSTANCE_ID \
            --parameters="protocol=ascii,track-sizes=true" \
            --region=us-central1 \
            --project=PROJECT_ID

    To update a Memcached instance named 'INSTANCE_ID' in region
    'us-central1' to have the display name "Foo Cache Service" and the labels
    'env' and 'service', run:

        $ gcloud memcache instances update INSTANCE_ID \
            --display-name="Foo Cache Service" \
            --labels="env=test,service=foo" \
            --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Instance resource - Arguments and flags that specify the Memcached
     instance to update. The arguments in this group can be used to specify the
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
     Exactly one of these must be specified:

       --parameters=KEY=VALUE
          User defined parameters to apply to the memcached process on each
          node. Possible attributes include:

           listen-backlog
              The backlog queue limit for the instance.

           disable-flush-all
              If enabled, flush_all command will be disabled. Applicable to
              1.4.24 and higher.

           max-item-size
              Max bytes of the instance. Must at least be equal to
              slab_chunk_max (which defaults to 524288 bytes) and less than
              134217728 bytes. Additionally it must be a multiple of
              slab_chunk_max.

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

       Or at least one of these can be specified:

         --display-name=DISPLAY_NAME
            An arbitrary and optional user provided name for the instance.

         --labels=[KEY=VALUE,...]
            List of label KEY=VALUE pairs to add.

         --maintenance-version=MAINTENANCE_VERSION
            The maintenance version to update to.

         --node-count=NODE_COUNT
            Number of memcache nodes in this instance. Valid values range from
            1 to 20.

         At most one of these can be specified:

           --maintenance-window-any
              Removes the user-specified maintenance window.

           Or at least one of these can be specified:

             --maintenance-window-day=MAINTENANCE_WINDOW_DAY
                The day of week when the window starts, e.g. 'sunday'.
                MAINTENANCE_WINDOW_DAY must be one of: friday, monday,
                saturday, sunday, thursday, tuesday, wednesday.

             --maintenance-window-duration=MAINTENANCE_WINDOW_DURATION
                Duration in integer hours (3 to 8) of the maintenance window.

             --maintenance-window-start-time=MAINTENANCE_WINDOW_START_TIME
                Hour of day (0 to 23) for the start of maintenance window, in
                UTC time zone.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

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

        $ gcloud alpha memcache instances update

        $ gcloud beta memcache instances update
```

### gcloud beta memcache instances update

```text
NAME
    gcloud beta memcache instances update - update a Memorystore Memcached
        instance

SYNOPSIS
    gcloud beta memcache instances update (INSTANCE : --region=REGION)
        (--parameters=KEY=VALUE | --display-name=DISPLAY_NAME
          --labels=[KEY=VALUE,...] --maintenance-version=MAINTENANCE_VERSION
          --node-count=NODE_COUNT --maintenance-window-any
          | --maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-duration=MAINTENANCE_WINDOW_DURATION
          --maintenance-window-start-time=MAINTENANCE_WINDOW_START_TIME)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memcache instances update

```text
NAME
    gcloud alpha memcache instances update - update a Memorystore Memcached
        instance

SYNOPSIS
    gcloud alpha memcache instances update (INSTANCE : --region=REGION)
        (--parameters=KEY=VALUE | --display-name=DISPLAY_NAME
          --labels=[KEY=VALUE,...] --maintenance-version=MAINTENANCE_VERSION
          --node-count=NODE_COUNT --maintenance-window-any
          | --maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-duration=MAINTENANCE_WINDOW_DURATION
          --maintenance-window-start-time=MAINTENANCE_WINDOW_START_TIME)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud memcache instances update` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud memcache instances update` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Memcached region of the instance. |
| `gcloud memcache instances update` | `--parameters=KEY=VALUE` | REQUIRED FLAGS | User defined parameters to apply to the memcached process on each node. |
| `gcloud memcache instances update` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | An arbitrary and optional user provided name for the instance. |
| `gcloud memcache instances update` | `--labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud memcache instances update` | `--maintenance-version=MAINTENANCE_VERSION` | REQUIRED FLAGS | The maintenance version to update to. |
| `gcloud memcache instances update` | `--node-count=NODE_COUNT` | REQUIRED FLAGS | Number of memcache nodes in this instance. |
| `gcloud memcache instances update` | `--maintenance-window-any` | REQUIRED FLAGS | Removes the user-specified maintenance window. |
| `gcloud memcache instances update` | `--maintenance-window-day=MAINTENANCE_WINDOW_DAY` | REQUIRED FLAGS | The day of week when the window starts, e.g. 'sunday'. |
| `gcloud memcache instances update` | `--maintenance-window-duration=MAINTENANCE_WINDOW_DURATION` | REQUIRED FLAGS | Duration in integer hours (3 to 8) of the maintenance window. |
| `gcloud memcache instances update` | `--maintenance-window-start-time=MAINTENANCE_WINDOW_START_TIME` | REQUIRED FLAGS | Hour of day (0 to 23) for the start of maintenance window, in UTC time zone. |
| `gcloud memcache instances update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=us-central1`.
- Adapted from the official docs: a `--region` / `--location` that this page adds where the SYNOPSIS requires it takes the value of the full resource name in the example before an "Or with flags" example, or the region or location that the description of the example names; the `REGION` / `LOCATION` placeholder is used only when neither gives one.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/memcache/instances/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
