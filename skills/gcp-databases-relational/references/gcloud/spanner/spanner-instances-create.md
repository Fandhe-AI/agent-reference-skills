---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/instances/create
---

# gcloud spanner instances create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner instances create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner instances create - create a Cloud Spanner instance

SYNOPSIS
    gcloud spanner instances create INSTANCE --config=CONFIG
        --description=DESCRIPTION [--async]
        [--default-backup-schedule-type=DEFAULT_BACKUP_SCHEDULE_TYPE]
        [--edition=EDITION] [--expire-behavior=EXPIRE_BEHAVIOR]
        [--instance-type=INSTANCE_TYPE] [--labels=[KEY=VALUE,...]]
        [--nodes=NODES | --processing-units=PROCESSING_UNITS
          | [--autoscaling-storage-target=AUTOSCALING_STORAGE_TARGET
          (--autoscaling-high-priority-cpu-target=AUTOSCALING_HIGH_PRIORITY_CPU_TARGET --autoscaling-total-cpu-target=AUTOSCALING_TOTAL_CPU_TARGET) (--autoscaling-max-nodes=AUTOSCALING_MAX_NODES --autoscaling-min-nodes=AUTOSCALING_MIN_NODES | --autoscaling-max-processing-units=AUTOSCALING_MAX_PROCESSING_UNITS --autoscaling-min-processing-units=AUTOSCALING_MIN_PROCESSING_UNITS) : --asymmetric-autoscaling-option=[disable_high_priority_cpu_autoscaling=DISABLE_HIGH_PRIORITY_CPU_AUTOSCALING],
          [disable_total_cpu_autoscaling=DISABLE_TOTAL_CPU_AUTOSCALING],
          [high_priority_cpu_target=HIGH_PRIORITY_CPU_TARGET],
          [location=LOCATION],[max_nodes=MAX_NODES],
          [max_processing_units=MAX_PROCESSING_UNITS],[min_nodes=MIN_NODES],
          [min_processing_units=MIN_PROCESSING_UNITS],
          [total_cpu_target=TOTAL_CPU_TARGET] --[no-]disable-downscaling]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Cloud Spanner instance.

EXAMPLES
    To create a Cloud Spanner instance, run:

        $ gcloud spanner instances create my-instance-id \
            --config=regional-us-east1 \
            --description=my-instance-display-name --nodes=3 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud Spanner instance ID.

REQUIRED FLAGS
     --config=CONFIG
        Instance configuration defines the geographic placement and replication
        of the databases in that instance. Available configurations can be
        found by running "gcloud spanner instance-configs list"

     --description=DESCRIPTION
        Description of the instance.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --default-backup-schedule-type=DEFAULT_BACKUP_SCHEDULE_TYPE
        The default backup schedule type that is used in the instance.
        DEFAULT_BACKUP_SCHEDULE_TYPE must be one of:

         AUTOMATIC
            A default backup schedule is created automatically when a new
            database is created in an instance. You can edit or delete the
            default backup schedule once it's created. The default backup
            schedule creates a full backup every 24 hours. These full backups
            are retained for 7 days.
         DEFAULT_BACKUP_SCHEDULE_TYPE_UNSPECIFIED
            Not specified.
         NONE
            No default backup schedule is created automatically when a new
            database is created in an instance.

     --edition=EDITION
        Spanner edition. EDITION must be one of:

         EDITION_UNSPECIFIED
            Spanner's legacy pricing model. For more information, see the
            Spanner editions overview
            (https://cloud.google.com/spanner/docs/editions-overview)
         ENTERPRISE
            Enterprise edition
         ENTERPRISE_PLUS
            Enterprise Plus edition
         STANDARD
            Standard edition

     --expire-behavior=EXPIRE_BEHAVIOR
        The expire behavior of a free trial instance. EXPIRE_BEHAVIOR must be
        one of:

         free-to-provisioned
            When the free trial instance expires, upgrade the instance to a
            provisioned instance.
         remove-after-grace-period
            When the free trial instance expires, disable the instance, and
            delete it after the grace period passes if it has not been upgraded
            to a provisioned instance.

     --instance-type=INSTANCE_TYPE
        Specifies the type for this instance. INSTANCE_TYPE must be one of:

         free-instance
            Free trial instances provide no guarantees for dedicated resources,
            both node_count and processing_units should be 0. They come with
            stricter usage limits and limited support.
         provisioned
            Provisioned instances have dedicated resources, standard usage
            limits, and support.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --nodes=NODES
          Number of nodes for the instance.

       --processing-units=PROCESSING_UNITS
          Number of processing units for the instance.

       Or at least one of these can be specified:

         Autoscaling

         --autoscaling-storage-target=AUTOSCALING_STORAGE_TARGET
            Specifies the target percentage of storage the autoscaled instance
            can utilize.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --asymmetric-autoscaling-option=[disable_high_priority_cpu_autoscaling=DISABLE_HIGH_PRIORITY_CPU_AUTOSCALING],[disable_total_cpu_autoscaling=DISABLE_TOTAL_CPU_AUTOSCALING],[high_priority_cpu_target=HIGH_PRIORITY_CPU_TARGET],[location=LOCATION],[max_nodes=MAX_NODES],[max_processing_units=MAX_PROCESSING_UNITS],[min_nodes=MIN_NODES],[min_processing_units=MIN_PROCESSING_UNITS],[total_cpu_target=TOTAL_CPU_TARGET]
            Specifies the asymmetric autoscaling option for the instance.

         --[no-]disable-downscaling
            Set the flag to disable downscaling for the autoscaled instance.
            Use --disable-downscaling to enable and --no-disable-downscaling to
            disable.

         Specify one or both CPU targets:

         At least one of these must be specified:

           --autoscaling-high-priority-cpu-target=AUTOSCALING_HIGH_PRIORITY_CPU_TARGET
              Specifies the target percentage of high-priority CPU the
              autoscaled instance can utilize.

           --autoscaling-total-cpu-target=AUTOSCALING_TOTAL_CPU_TARGET
              Specifies the target percentage of total CPU the autoscaled
              instance can utilize.

         Autoscaling limits can be defined in either nodes or processing units.

         Exactly one of these must be specified:

           Autoscaling limits in nodes:

           --autoscaling-max-nodes=AUTOSCALING_MAX_NODES
              Maximum number of nodes for the autoscaled instance.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --autoscaling-min-nodes=AUTOSCALING_MIN_NODES
              Minimum number of nodes for the autoscaled instance.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           Autoscaling limits in processing units:

           --autoscaling-max-processing-units=AUTOSCALING_MAX_PROCESSING_UNITS
              Maximum number of processing units for the autoscaled instance.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --autoscaling-min-processing-units=AUTOSCALING_MIN_PROCESSING_UNITS
              Minimum number of processing units for the autoscaled instance.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner instances create

        $ gcloud beta spanner instances create
```

### gcloud beta spanner instances create

```text
NAME
    gcloud beta spanner instances create - create a Cloud Spanner instance

SYNOPSIS
    gcloud beta spanner instances create INSTANCE --config=CONFIG
        --description=DESCRIPTION [--async]
        [--default-backup-schedule-type=DEFAULT_BACKUP_SCHEDULE_TYPE]
        [--edition=EDITION] [--expire-behavior=EXPIRE_BEHAVIOR]
        [--instance-type=INSTANCE_TYPE] [--labels=[KEY=VALUE,...]]
        [--nodes=NODES | --processing-units=PROCESSING_UNITS
          | [--autoscaling-storage-target=AUTOSCALING_STORAGE_TARGET
          (--autoscaling-high-priority-cpu-target=AUTOSCALING_HIGH_PRIORITY_CPU_TARGET --autoscaling-total-cpu-target=AUTOSCALING_TOTAL_CPU_TARGET) (--autoscaling-max-nodes=AUTOSCALING_MAX_NODES --autoscaling-min-nodes=AUTOSCALING_MIN_NODES | --autoscaling-max-processing-units=AUTOSCALING_MAX_PROCESSING_UNITS --autoscaling-min-processing-units=AUTOSCALING_MIN_PROCESSING_UNITS) : --asymmetric-autoscaling-option=[disable_high_priority_cpu_autoscaling=DISABLE_HIGH_PRIORITY_CPU_AUTOSCALING],
          [disable_total_cpu_autoscaling=DISABLE_TOTAL_CPU_AUTOSCALING],
          [high_priority_cpu_target=HIGH_PRIORITY_CPU_TARGET],
          [location=LOCATION],[max_nodes=MAX_NODES],
          [max_processing_units=MAX_PROCESSING_UNITS],[min_nodes=MIN_NODES],
          [min_processing_units=MIN_PROCESSING_UNITS],
          [total_cpu_target=TOTAL_CPU_TARGET] --[no-]disable-downscaling]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner instances create

```text
NAME
    gcloud alpha spanner instances create - create a Cloud Spanner instance

SYNOPSIS
    gcloud alpha spanner instances create INSTANCE --config=CONFIG
        --description=DESCRIPTION [--async]
        [--default-backup-schedule-type=DEFAULT_BACKUP_SCHEDULE_TYPE]
        [--edition=EDITION] [--expire-behavior=EXPIRE_BEHAVIOR]
        [--instance-type=INSTANCE_TYPE] [--labels=[KEY=VALUE,...]]
        [--nodes=NODES | --processing-units=PROCESSING_UNITS
          | [--autoscaling-storage-target=AUTOSCALING_STORAGE_TARGET
          (--autoscaling-high-priority-cpu-target=AUTOSCALING_HIGH_PRIORITY_CPU_TARGET --autoscaling-total-cpu-target=AUTOSCALING_TOTAL_CPU_TARGET) (--autoscaling-max-nodes=AUTOSCALING_MAX_NODES --autoscaling-min-nodes=AUTOSCALING_MIN_NODES | --autoscaling-max-processing-units=AUTOSCALING_MAX_PROCESSING_UNITS --autoscaling-min-processing-units=AUTOSCALING_MIN_PROCESSING_UNITS) : --asymmetric-autoscaling-option=[disable_high_priority_cpu_autoscaling=DISABLE_HIGH_PRIORITY_CPU_AUTOSCALING],
          [disable_total_cpu_autoscaling=DISABLE_TOTAL_CPU_AUTOSCALING],
          [high_priority_cpu_target=HIGH_PRIORITY_CPU_TARGET],
          [location=LOCATION],[max_nodes=MAX_NODES],
          [max_processing_units=MAX_PROCESSING_UNITS],[min_nodes=MIN_NODES],
          [min_processing_units=MIN_PROCESSING_UNITS],
          [total_cpu_target=TOTAL_CPU_TARGET] --[no-]disable-downscaling]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud spanner instances create` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud Spanner instance ID. |
| `gcloud spanner instances create` | `--config=CONFIG` | REQUIRED FLAGS | Instance configuration defines the geographic placement and replication of the databases in that instance. |
| `gcloud spanner instances create` | `--description=DESCRIPTION` | REQUIRED FLAGS | Description of the instance. |
| `gcloud spanner instances create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud spanner instances create` | `--default-backup-schedule-type=DEFAULT_BACKUP_SCHEDULE_TYPE` | OPTIONAL FLAGS | The default backup schedule type that is used in the instance. |
| `gcloud spanner instances create` | `--edition=EDITION` | OPTIONAL FLAGS | Spanner edition. |
| `gcloud spanner instances create` | `--expire-behavior=EXPIRE_BEHAVIOR` | OPTIONAL FLAGS | The expire behavior of a free trial instance. |
| `gcloud spanner instances create` | `--instance-type=INSTANCE_TYPE` | OPTIONAL FLAGS | Specifies the type for this instance. |
| `gcloud spanner instances create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud spanner instances create` | `--nodes=NODES` | OPTIONAL FLAGS | Number of nodes for the instance. |
| `gcloud spanner instances create` | `--processing-units=PROCESSING_UNITS` | OPTIONAL FLAGS | Number of processing units for the instance. |
| `gcloud spanner instances create` | `--autoscaling-storage-target=AUTOSCALING_STORAGE_TARGET` | OPTIONAL FLAGS | Specifies the target percentage of storage the autoscaled instance can utilize. |
| `gcloud spanner instances create` | `--asymmetric-autoscaling-option=[disable_high_priority_cpu_autoscaling=DISABLE_HIGH_PRIORITY_CPU_AUTOSCALING],[disable_total_cpu_autoscaling=DISABLE_TOTAL_CPU_AUTOSCALING],[high_priority_cpu_target=HIGH_PRIORITY_CPU_TARGET],[location=LOCATION],[max_nodes=MAX_NODES],[max_processing_units=MAX_PROCESSING_UNITS],[min_nodes=MIN_NODES],[min_processing_units=MIN_PROCESSING_UNITS],[total_cpu_target=TOTAL_CPU_TARGET]` | OPTIONAL FLAGS | Specifies the asymmetric autoscaling option for the instance. |
| `gcloud spanner instances create` | `--[no-]disable-downscaling` | OPTIONAL FLAGS | Set the flag to disable downscaling for the autoscaled instance. |
| `gcloud spanner instances create` | `--autoscaling-high-priority-cpu-target=AUTOSCALING_HIGH_PRIORITY_CPU_TARGET` | OPTIONAL FLAGS | Specifies the target percentage of high-priority CPU the autoscaled instance can utilize. |
| `gcloud spanner instances create` | `--autoscaling-total-cpu-target=AUTOSCALING_TOTAL_CPU_TARGET` | OPTIONAL FLAGS | Specifies the target percentage of total CPU the autoscaled instance can utilize. |
| `gcloud spanner instances create` | `--autoscaling-max-nodes=AUTOSCALING_MAX_NODES` | OPTIONAL FLAGS | Maximum number of nodes for the autoscaled instance. |
| `gcloud spanner instances create` | `--autoscaling-min-nodes=AUTOSCALING_MIN_NODES` | OPTIONAL FLAGS | Minimum number of nodes for the autoscaled instance. |
| `gcloud spanner instances create` | `--autoscaling-max-processing-units=AUTOSCALING_MAX_PROCESSING_UNITS` | OPTIONAL FLAGS | Maximum number of processing units for the autoscaled instance. |
| `gcloud spanner instances create` | `--autoscaling-min-processing-units=AUTOSCALING_MIN_PROCESSING_UNITS` | OPTIONAL FLAGS | Minimum number of processing units for the autoscaled instance. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/instances/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
