---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/update-autoscaling
---

# gcloud compute instance-groups managed update-autoscaling

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed update-autoscaling

Adapted (not in the official docs): in this help text, the `update-autoscaling` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed update-autoscaling - update
        autoscaling parameters of a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed update-autoscaling NAME
        [--cpu-utilization-predictive-method=CPU_UTILIZATION_PREDICTIVE_METHOD]
        [--max-num-replicas=MAX_NUM_REPLICAS]
        [--min-num-replicas=MIN_NUM_REPLICAS] [--mode=MODE]
        [--stabilization-period=STABILIZATION_PERIOD]
        [--clear-scale-in-control
          | --scale-in-control=[max-scaled-in-replicas=MAX-SCALED-IN-REPLICAS],
          [max-scaled-in-replicas-percent=MAX-SCALED-IN-REPLICAS-PERCENT],
          [time-window=TIME-WINDOW]]
        [--disable-schedule=SCHEDULE_NAME | --enable-schedule=SCHEDULE_NAME
          | --remove-schedule=SCHEDULE_NAME | --set-schedule=SCHEDULE_NAME
          | --update-schedule=SCHEDULE_NAME] [--region=REGION | --zone=ZONE]
        [--schedule-cron=CRON_EXPRESSION --schedule-description=DESCRIPTION
          --schedule-duration-sec=DURATION
          --schedule-min-required-replicas=MIN_REQUIRED_REPLICAS
          --schedule-time-zone=TIME_ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed update-autoscaling updates
    autoscaling parameters of specified managed instance group.

    Autoscalers can use one or more autoscaling signals. Information on using
    multiple autoscaling signals can be found here:
    https://cloud.google.com/compute/docs/autoscaler/multiple-signals

    In contrast to gcloud compute instance-groups managed set-autoscaling, this
    command only updates specified fields. For instance:

        $ gcloud compute instance-groups managed update-autoscaling \
          --mode only-scale-out

    would change the mode field of the autoscaler policy, but leave the rest of
    the settings intact.

EXAMPLES
    To update an existing instance group:

        $ gcloud compute instance-groups managed update-autoscaling \
          --mode=only-scale-out \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

FLAGS
     --cpu-utilization-predictive-method=CPU_UTILIZATION_PREDICTIVE_METHOD
        Predictive autoscaling method to use when scaling based on CPU
        utilization. Defaults to none for new autoscalers.
        CPU_UTILIZATION_PREDICTIVE_METHOD must be one of:

         none
            (Default) No predictions are made when calculating the number of VM
            instances.

         optimize-availability
            Predictive autoscaling predicts the future values of the scaling
            metric and scales the group in advance to ensure that new VM
            instances are ready in time to cover the predicted peak.

     --max-num-replicas=MAX_NUM_REPLICAS
        Maximum number of replicas that the autoscaler can provision for the
        managed instance group. Must be an integer greater than or equal to 0
        and must equal or exceed --min-num-replicas. The autoscaler does not
        create more instances than this cap.

     --min-num-replicas=MIN_NUM_REPLICAS
        Minimum number of replicas that the autoscaler can set for the managed
        instance group. Must be an integer greater than or equal to 0 and
        cannot exceed --max-num-replicas. During scale-down operations, the
        autoscaler never reduces the group size below this lower bound.

     --mode=MODE
        Set the mode of an autoscaler for a managed instance group.

        You can turn off or restrict a group's autoscaler activities without
        affecting your autoscaler configuration. The autoscaler configuration
        persists while the activities are turned off or restricted, and the
        activities resume when the autoscaler is turned on again or when the
        restrictions are lifted.

        MODE must be one of:

         off
            Turns off autoscaling, while keeping the new configuration.
         on
            Permits autoscaling to scale out and in (default for new
            autoscalers).
         only-scale-out
            Permits autoscaling to scale only out and not in.
         only-up
            (DEPRECATED) Permits autoscaling to scale only out and not in.

            Value only-up is deprecated. Use --mode only-scale-out instead.

     --stabilization-period=STABILIZATION_PERIOD
        The number of seconds that the autoscaler waits for load stabilization
        before making scale-in decisions. For more information, see
        stabilization period
        (https://cloud.google.com/compute/docs/autoscaler#stabilization_period).

     At most one of these can be specified:

       --clear-scale-in-control
          If specified, the scale-in-control field will be cleared. Using this
          flag will remove any configuration set by --scale-in-control flag.

       --scale-in-control=[max-scaled-in-replicas=MAX-SCALED-IN-REPLICAS],[max-scaled-in-replicas-percent=MAX-SCALED-IN-REPLICAS-PERCENT],[time-window=TIME-WINDOW]
          Configuration that allows slower scale in so that even if Autoscaler
          recommends an abrupt scale in of a managed instance group, it will be
          throttled as specified by the parameters.

           max-scaled-in-replicas
              Maximum allowed number of VMs that can be deducted from the peak
              recommendation during the window. Possibly all these VMs can be
              deleted at once so the application needs to be prepared to lose
              that many VMs in one step. Mutually exclusive with
              'max-scaled-in-replicas-percent'.

           max-scaled-in-replicas-percent
              Maximum allowed percent of VMs that can be deducted from the peak
              recommendation during the window. Possibly all these VMs can be
              deleted at once so the application needs to be prepared to lose
              that many VMs in one step. Mutually exclusive with
              'max-scaled-in-replicas'.

           time-window
              How long back autoscaling should look when computing
              recommendations. The autoscaler will not resize below the maximum
              allowed deduction subtracted from the peak size observed in this
              period. Measured in seconds.

     At most one of these can be specified:

       --disable-schedule=SCHEDULE_NAME
          Name of the scaling schedule to be disabled.

          When a scaling schedule is disabled its configuration persists but
          the scaling schedule itself never becomes active. If you disable a
          scaling schedule that is currently active the disabled scaling
          schedule stops being effective immediately after it moves into
          DISABLED state. If there is no need to maintain capacity, the
          autoscaler starts removing instances after the usual stabilization
          period and after scale-in controls (if configured). For more
          information, see Delays in scaling in
          (https://cloud.google.com/compute/docs/autoscaler/understanding-autoscaler-decisions#delays_in_scaling_in)
          and Scale-in controls
          (https://cloud.google.com/compute/docs/autoscaler/understanding-autoscaler-decisions#scale-in_controls).
          This ensures you don't accidentally lose capacity immediately after
          the scaling schedule ends.

       --enable-schedule=SCHEDULE_NAME
          Name of the scaling schedule to be enabled.

          See --disable-schedule for details.

       --remove-schedule=SCHEDULE_NAME
          Name of the scaling schedule to be removed.

          Be careful with this action as scaling schedule deletion cannot be
          undone.

          You can delete any schedule regardless of its status. If you delete a
          scaling schedule that is currently active, the deleted scaling
          schedule stops being effective immediately after it is deleted. If
          there is no need to maintain capacity, the autoscaler starts removing
          instances after the usual stabilization period and after scale-in
          controls (if configured). For more information, see Delays in scaling
          in
          (https://cloud.google.com/compute/docs/autoscaler/understanding-autoscaler-decisions#delays_in_scaling_in)
          and Scale-in controls
          (https://cloud.google.com/compute/docs/autoscaler/understanding-autoscaler-decisions#scale-in_controls).
          This ensures you don't accidentally lose capacity immediately after
          the scaling schedule ends.

       --set-schedule=SCHEDULE_NAME
          Unique name for the scaling schedule to create or replace on the
          managed instance group. If a schedule with this name already exists,
          its configuration is replaced and omitted optional fields are cleared
          (use --update-schedule to modify an existing schedule in place).
          Requires --schedule-cron, --schedule-duration-sec, and
          --schedule-min-required-replicas.

       --update-schedule=SCHEDULE_NAME
          Name of the scaling schedule to be updated.

     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to operate on. If not specified,
          you might be prompted to select a region (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to operate on. If not specified,
          you might be prompted to select a zone (interactive mode only).

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          Overrides the default compute/zone property value for this command
          invocation.

     --schedule-cron=CRON_EXPRESSION
        Start time of the scaling schedule in cron format.

        This is when the autoscaler starts creating new VMs, if the group's
        current size is less than the minimum required instances. Set the start
        time to allow enough time for new VMs to boot and initialize. For
        example if your workload takes 10 minutes from VM creation to start
        serving then set the start time 10 minutes earlier than the time you
        need VMs to be ready.

     --schedule-description=DESCRIPTION
        Detailed, human-readable explanation of the purpose and operational
        context of the scaling schedule. This parameter accepts a free-form
        plain text string that helps operators document the intent behind the
        autoscaling behavior, such as handling anticipated traffic spikes or
        scheduled batch processing. If the description contains spaces or
        shell-special characters, it must be enclosed in quotation marks.

     --schedule-duration-sec=DURATION
        How long should the scaling schedule be active, measured in seconds.

        Minimum duration is 5 minutes. A scaling schedule is active from its
        start time and for its configured duration. During this time, the
        autoscaler scales the group to have at least as many VMs as defined by
        the minimum required instances. After the configured duration, if there
        is no need to maintain capacity, the autoscaler starts removing
        instances after the usual stabilization period and after scale-in
        controls (if configured). For more information, see Delays in scaling
        in
        (https://cloud.google.com/compute/docs/autoscaler/understanding-autoscaler-decisions#delays_in_scaling_in)
        and Scale-in controls
        (https://cloud.google.com/compute/docs/autoscaler/understanding-autoscaler-decisions#scale-in_controls).
        This ensures you don't accidentally lose capacity immediately after the
        scaling schedule ends.

     --schedule-min-required-replicas=MIN_REQUIRED_REPLICAS
        How many VMs the autoscaler should provision for the duration of this
        scaling schedule.

        Autoscaler provides at least this number of instances when the scaling
        schedule is active. A managed instance group can have more VMs if there
        are other scaling schedules active with more required instances or if
        another signal (for example, scaling based on CPU) requires more
        instances to meet its target.

        This configuration does not change autoscaling minimum and maximum
        instance limits which are always in effect. Autoscaler does not create
        more than the maximum number of instances configured for a group.

     --schedule-time-zone=TIME_ZONE
        Name of the timezone that the scaling schedule's start time is in.

        It should be provided as a name from the IANA tz database (for example
        Europe/Paris or UTC). It automatically adjusts for daylight savings
        time (DST). If no time zone is provided, UTC is used as a default.

        See https://en.wikipedia.org/wiki/List_of_tz_database_time_zones for
        the list of valid timezones.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instance-groups managed update-autoscaling

        $ gcloud beta compute instance-groups managed update-autoscaling
```

### gcloud beta compute instance-groups managed update-autoscaling

```text
NAME
    gcloud beta compute instance-groups managed update-autoscaling - update
        autoscaling parameters of a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed update-autoscaling NAME
        [--clear-scale-down-control]
        [--cpu-utilization-predictive-method=CPU_UTILIZATION_PREDICTIVE_METHOD]
        [--max-num-replicas=MAX_NUM_REPLICAS]
        [--min-num-replicas=MIN_NUM_REPLICAS] [--mode=MODE]
        [--stabilization-period=STABILIZATION_PERIOD]
        [--clear-scale-in-control
          | --scale-in-control=[max-scaled-in-replicas=MAX-SCALED-IN-REPLICAS],
          [max-scaled-in-replicas-percent=MAX-SCALED-IN-REPLICAS-PERCENT],
          [time-window=TIME-WINDOW]]
        [--disable-schedule=SCHEDULE_NAME | --enable-schedule=SCHEDULE_NAME
          | --remove-schedule=SCHEDULE_NAME | --set-schedule=SCHEDULE_NAME
          | --update-schedule=SCHEDULE_NAME] [--region=REGION | --zone=ZONE]
        [--schedule-cron=CRON_EXPRESSION --schedule-description=DESCRIPTION
          --schedule-duration-sec=DURATION
          --schedule-min-required-replicas=MIN_REQUIRED_REPLICAS
          --schedule-time-zone=TIME_ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed update-autoscaling

```text
NAME
    gcloud alpha compute instance-groups managed update-autoscaling - update
        autoscaling parameters of a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed update-autoscaling NAME
        [--clear-scale-down-control]
        [--cpu-signal-aggregation=[percentile=PERCENTILE],
          [statistic=STATISTIC]]
        [--cpu-time-aggregation=[percentile=PERCENTILE],
          [statistic=STATISTIC],[time-window=TIME-WINDOW]]
        [--max-num-replicas=MAX_NUM_REPLICAS]
        [--min-num-replicas=MIN_NUM_REPLICAS] [--mode=MODE]
        [--stabilization-period=STABILIZATION_PERIOD]
        [--clear-scale-in-control
          | --scale-in-control=[max-scaled-in-replicas=MAX-SCALED-IN-REPLICAS],
          [max-scaled-in-replicas-percent=MAX-SCALED-IN-REPLICAS-PERCENT],
          [time-window=TIME-WINDOW]]
        [--cpu-utilization-predictive-method=CPU_UTILIZATION_PREDICTIVE_METHOD
          | --clear-cpu-range-boundaries
          | --max-cpu-utilization=MAX_CPU_UTILIZATION
          --min-cpu-utilization=MIN_CPU_UTILIZATION]
        [--disable-schedule=SCHEDULE_NAME | --enable-schedule=SCHEDULE_NAME
          | --remove-schedule=SCHEDULE_NAME | --set-schedule=SCHEDULE_NAME
          | --update-schedule=SCHEDULE_NAME] [--region=REGION | --zone=ZONE]
        [--schedule-cron=CRON_EXPRESSION --schedule-description=DESCRIPTION
          --schedule-duration-sec=DURATION
          --schedule-min-required-replicas=MIN_REQUIRED_REPLICAS
          --schedule-time-zone=TIME_ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed update-autoscaling` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed update-autoscaling` | `--cpu-utilization-predictive-method=CPU_UTILIZATION_PREDICTIVE_METHOD` | FLAGS | Predictive autoscaling method to use when scaling based on CPU utilization. |
| `gcloud compute instance-groups managed update-autoscaling` | `--max-num-replicas=MAX_NUM_REPLICAS` | FLAGS | Maximum number of replicas that the autoscaler can provision for the managed instance group. |
| `gcloud compute instance-groups managed update-autoscaling` | `--min-num-replicas=MIN_NUM_REPLICAS` | FLAGS | Minimum number of replicas that the autoscaler can set for the managed instance group. |
| `gcloud compute instance-groups managed update-autoscaling` | `--mode=MODE` | FLAGS | Set the mode of an autoscaler for a managed instance group. |
| `gcloud compute instance-groups managed update-autoscaling` | `--stabilization-period=STABILIZATION_PERIOD` | FLAGS | The number of seconds that the autoscaler waits for load stabilization before making scale-in decisions. |
| `gcloud compute instance-groups managed update-autoscaling` | `--clear-scale-in-control` | FLAGS | If specified, the scale-in-control field will be cleared. |
| `gcloud compute instance-groups managed update-autoscaling` | `--scale-in-control=[max-scaled-in-replicas=MAX-SCALED-IN-REPLICAS],[max-scaled-in-replicas-percent=MAX-SCALED-IN-REPLICAS-PERCENT],[time-window=TIME-WINDOW]` | FLAGS | Configuration that allows slower scale in so that even if Autoscaler recommends an abrupt scale in of a managed instance group, it will be throttled as specified by the parameters. |
| `gcloud compute instance-groups managed update-autoscaling` | `--disable-schedule=SCHEDULE_NAME` | FLAGS | Name of the scaling schedule to be disabled. |
| `gcloud compute instance-groups managed update-autoscaling` | `--enable-schedule=SCHEDULE_NAME` | FLAGS | Name of the scaling schedule to be enabled. |
| `gcloud compute instance-groups managed update-autoscaling` | `--remove-schedule=SCHEDULE_NAME` | FLAGS | Name of the scaling schedule to be removed. |
| `gcloud compute instance-groups managed update-autoscaling` | `--set-schedule=SCHEDULE_NAME` | FLAGS | Unique name for the scaling schedule to create or replace on the managed instance group. |
| `gcloud compute instance-groups managed update-autoscaling` | `--update-schedule=SCHEDULE_NAME` | FLAGS | Name of the scaling schedule to be updated. |
| `gcloud compute instance-groups managed update-autoscaling` | `--region=REGION` | FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed update-autoscaling` | `--zone=ZONE` | FLAGS | Zone of the managed instance group to operate on. |
| `gcloud compute instance-groups managed update-autoscaling` | `--schedule-cron=CRON_EXPRESSION` | FLAGS | Start time of the scaling schedule in cron format. |
| `gcloud compute instance-groups managed update-autoscaling` | `--schedule-description=DESCRIPTION` | FLAGS | Detailed, human-readable explanation of the purpose and operational context of the scaling schedule. |
| `gcloud compute instance-groups managed update-autoscaling` | `--schedule-duration-sec=DURATION` | FLAGS | How long should the scaling schedule be active, measured in seconds. |
| `gcloud compute instance-groups managed update-autoscaling` | `--schedule-min-required-replicas=MIN_REQUIRED_REPLICAS` | FLAGS | How many VMs the autoscaler should provision for the duration of this scaling schedule. |
| `gcloud compute instance-groups managed update-autoscaling` | `--schedule-time-zone=TIME_ZONE` | FLAGS | Name of the timezone that the scaling schedule's start time is in. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update-autoscaling` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute instance-groups managed update-autoscaling --mode only-up`: "Value only-up is deprecated. Use --mode only-scale-out instead.".
- The flag descriptions on this page are the `gcloud help` text of 596.0.1. Compared with 593.0.0, the descriptions of `--max-num-replicas`, `--min-num-replicas`, `--cpu-utilization-predictive-method`, `--set-schedule` and `--schedule-description` differ. The new text gives the allowed range of the two replica flags, and says that `--set-schedule` replaces an existing schedule of the same name and requires `--schedule-cron`, `--schedule-duration-sec` and `--schedule-min-required-replicas`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/update-autoscaling (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
