---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/set-autoscaling
---

# gcloud compute instance-groups managed set-autoscaling

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed set-autoscaling

```text
NAME
    gcloud compute instance-groups managed set-autoscaling - set autoscaling
        parameters of a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed set-autoscaling NAME
        --max-num-replicas=MAX_NUM_REPLICAS
        [--cool-down-period=COOL_DOWN_PERIOD]
        [--cpu-utilization-predictive-method=CPU_UTILIZATION_PREDICTIVE_METHOD]
        [--custom-metric-utilization=[metric=METRIC],
          [utilization-target=UTILIZATION-TARGET],
          [utilization-target-type=UTILIZATION-TARGET-TYPE]]
        [--description=DESCRIPTION] [--min-num-replicas=MIN_NUM_REPLICAS]
        [--mode=MODE] [--remove-stackdriver-metric=METRIC]
        [--scale-based-on-cpu] [--scale-based-on-load-balancing]
        [--scale-in-control=[max-scaled-in-replicas=MAX-SCALED-IN-REPLICAS],
          [max-scaled-in-replicas-percent=MAX-SCALED-IN-REPLICAS-PERCENT],
          [time-window=TIME-WINDOW]] [--set-schedule=SCHEDULE_NAME]
        [--stabilization-period=STABILIZATION_PERIOD]
        [--stackdriver-metric-filter=FILTER]
        [--stackdriver-metric-single-instance-assignment=ASSIGNMENT]
        [--stackdriver-metric-utilization-target=TARGET]
        [--stackdriver-metric-utilization-target-type=TARGET_TYPE]
        [--target-cpu-utilization=TARGET_CPU_UTILIZATION]
        [--target-load-balancing-utilization=TARGET_LOAD_BALANCING_UTILIZATION]
        [--update-stackdriver-metric=METRIC] [--region=REGION | --zone=ZONE]
        [--schedule-cron=CRON_EXPRESSION --schedule-description=DESCRIPTION
          --schedule-duration-sec=DURATION
          --schedule-min-required-replicas=MIN_REQUIRED_REPLICAS
          --schedule-time-zone=TIME_ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed set-autoscaling sets autoscaling
    parameters of specified managed instance group.

    Autoscalers can use one or more autoscaling signals. Information on using
    multiple autoscaling signals can be found here:
    https://cloud.google.com/compute/docs/autoscaler/multiple-signals

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

REQUIRED FLAGS
     --max-num-replicas=MAX_NUM_REPLICAS
        Maximum number of replicas that the autoscaler can provision for the
        managed instance group. Must be an integer greater than or equal to 0
        and must equal or exceed --min-num-replicas. The autoscaler does not
        create more instances than this cap.

OPTIONAL FLAGS
     --cool-down-period=COOL_DOWN_PERIOD
        The number of seconds that your application takes to initialize on a VM
        instance. This is referred to as the initialization period
        (https://cloud.google.com/compute/docs/autoscaler#cool_down_period).
        Specifying an accurate initialization period improves autoscaler
        decisions. For example, when scaling out, the autoscaler ignores data
        from VMs that are still initializing because those VMs might not yet
        represent normal usage of your application. The default initialization
        period is 60 seconds. See $ gcloud topic datetimes for information on
        duration formats. Initialization periods might vary because of numerous
        factors. We recommend that you test how long your application may take
        to initialize. To do this, create a VM and time your application's
        startup process.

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

     --custom-metric-utilization=[metric=METRIC],[utilization-target=UTILIZATION-TARGET],[utilization-target-type=UTILIZATION-TARGET-TYPE]
        Adds a target metric value for the Autoscaler to use.

         metric
            Protocol-free URL of a Google Cloud Monitoring metric.

         utilization-target
            Value of the metric Autoscaler aims to maintain (greater than 0.0).

         utilization-target-type
            How target is expressed. Valid values: DELTA_PER_MINUTE,
            DELTA_PER_SECOND, GAUGE.

            Mutually exclusive with --update-stackdriver-metric.

     --description=DESCRIPTION
        Notes about Autoscaler.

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

     --remove-stackdriver-metric=METRIC
        Stackdriver metric to remove from autoscaling configuration. If the
        metric is the only input used for autoscaling the command will fail.

     --scale-based-on-cpu
        Enable autoscaling based on average CPU utilization across the managed
        instance group. Pair with --target-cpu-utilization to set the target
        CPU utilization threshold (for example, 0.75 for 75%).

     --scale-based-on-load-balancing
        Enable autoscaling based on load balancing utilization so the managed
        instance group scales to maintain a target fraction of the backend
        service's serving capacity. Requires the instance group to serve as a
        backend for a supported load balancer. Pair with
        --target-load-balancing-utilization to set the utilization threshold.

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

     --set-schedule=SCHEDULE_NAME
        Unique name for the scaling schedule to configure on the managed
        instance group. This name must be unique among all schedules configured
        on the autoscaler. Requires --schedule-cron, --schedule-duration-sec,
        and --schedule-min-required-replicas.

     --stabilization-period=STABILIZATION_PERIOD
        The number of seconds that the autoscaler waits for load stabilization
        before making scale-in decisions. For more information, see
        stabilization period
        (https://cloud.google.com/compute/docs/autoscaler#stabilization_period).

     --stackdriver-metric-filter=FILTER
        Expression for filtering samples used to autoscale, see
        https://cloud.google.com/monitoring/api/v3/filters.

     --stackdriver-metric-single-instance-assignment=ASSIGNMENT
        Value that indicates the amount of work that each instance is expected
        to handle. Autoscaler maintains enough VMs by dividing the available
        work by this value. Mutually exclusive with
        -stackdriver-metric-utilization-target-type,
        -stackdriver-metric-utilization-target-type, and
        --custom-metric-utilization.

     --stackdriver-metric-utilization-target=TARGET
        Value of the metric Autoscaler aims to maintain. When specifying this
        flag you must also provide
        --stackdriver-metric-utilization-target-type. Mutually exclusive with
        --stackdriver-metric-single-instance-assignment and
        --custom-metric-utilization.

     --stackdriver-metric-utilization-target-type=TARGET_TYPE
        Value of the metric Autoscaler aims to maintain. When specifying this
        flag you must also provide --stackdriver-metric-utilization-target.
        Mutually exclusive with --stackdriver-metric-single-instance-assignment
        and --custom-metric-utilization. TARGET_TYPE must be one of:
        delta-per-minute, delta-per-second, gauge.

     --target-cpu-utilization=TARGET_CPU_UTILIZATION
        Autoscaler aims to maintain CPU utilization at target level (0.0 to
        1.0).

     --target-load-balancing-utilization=TARGET_LOAD_BALANCING_UTILIZATION
        Autoscaler aims to maintain the load balancing utilization level
        (greater than 0.0).

     --update-stackdriver-metric=METRIC
        Stackdriver metric to use as an input for autoscaling. When using this
        flag, the target value of the metric must also be specified by using
        the following flags: --stackdriver-metric-single-instance-assignment or
        --stackdriver-metric-utilization-target and
        --stackdriver-metric-utilization-target-type. Mutually exclusive with
        --custom-metric-utilization.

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

        $ gcloud alpha compute instance-groups managed set-autoscaling

        $ gcloud beta compute instance-groups managed set-autoscaling
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute instance-groups managed set-autoscaling NAME_ID \
    --max-num-replicas=MAX_NUM_REPLICAS
```

### gcloud beta compute instance-groups managed set-autoscaling

```text
NAME
    gcloud beta compute instance-groups managed set-autoscaling - set
        autoscaling parameters of a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed set-autoscaling NAME
        [--autoscaling-file=PATH] [--cool-down-period=COOL_DOWN_PERIOD]
        [--cpu-utilization-predictive-method=CPU_UTILIZATION_PREDICTIVE_METHOD]
        [--custom-metric-utilization=[metric=METRIC],
          [utilization-target=UTILIZATION-TARGET],
          [utilization-target-type=UTILIZATION-TARGET-TYPE]]
        [--description=DESCRIPTION] [--max-num-replicas=MAX_NUM_REPLICAS]
        [--min-num-replicas=MIN_NUM_REPLICAS] [--mode=MODE]
        [--remove-stackdriver-metric=METRIC] [--scale-based-on-cpu]
        [--scale-based-on-load-balancing]
        [--scale-in-control=[max-scaled-in-replicas=MAX-SCALED-IN-REPLICAS],
          [max-scaled-in-replicas-percent=MAX-SCALED-IN-REPLICAS-PERCENT],
          [time-window=TIME-WINDOW]] [--set-schedule=SCHEDULE_NAME]
        [--stabilization-period=STABILIZATION_PERIOD]
        [--stackdriver-metric-filter=FILTER]
        [--stackdriver-metric-single-instance-assignment=ASSIGNMENT]
        [--stackdriver-metric-utilization-target=TARGET]
        [--stackdriver-metric-utilization-target-type=TARGET_TYPE]
        [--target-cpu-utilization=TARGET_CPU_UTILIZATION]
        [--target-load-balancing-utilization=TARGET_LOAD_BALANCING_UTILIZATION]
        [--update-stackdriver-metric=METRIC] [--region=REGION | --zone=ZONE]
        [--schedule-cron=CRON_EXPRESSION --schedule-description=DESCRIPTION
          --schedule-duration-sec=DURATION
          --schedule-min-required-replicas=MIN_REQUIRED_REPLICAS
          --schedule-time-zone=TIME_ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed set-autoscaling

```text
NAME
    gcloud alpha compute instance-groups managed set-autoscaling - set
        autoscaling parameters of a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed set-autoscaling NAME
        [--autoscaling-file=PATH] [--cool-down-period=COOL_DOWN_PERIOD]
        [--cpu-signal-aggregation=[percentile=PERCENTILE],
          [statistic=STATISTIC]]
        [--cpu-time-aggregation=[percentile=PERCENTILE],
          [statistic=STATISTIC],[time-window=TIME-WINDOW]]
        [--custom-metric-utilization=[metric=METRIC],
          [utilization-target=UTILIZATION-TARGET],
          [utilization-target-type=UTILIZATION-TARGET-TYPE]]
        [--description=DESCRIPTION] [--max-num-replicas=MAX_NUM_REPLICAS]
        [--min-num-replicas=MIN_NUM_REPLICAS] [--mode=MODE]
        [--remove-stackdriver-metric=METRIC] [--scale-based-on-cpu]
        [--scale-based-on-load-balancing]
        [--scale-in-control=[max-scaled-in-replicas=MAX-SCALED-IN-REPLICAS],
          [max-scaled-in-replicas-percent=MAX-SCALED-IN-REPLICAS-PERCENT],
          [time-window=TIME-WINDOW]] [--set-schedule=SCHEDULE_NAME]
        [--stabilization-period=STABILIZATION_PERIOD]
        [--stackdriver-metric-filter=FILTER]
        [--stackdriver-metric-single-instance-assignment=ASSIGNMENT]
        [--stackdriver-metric-utilization-target=TARGET]
        [--stackdriver-metric-utilization-target-type=TARGET_TYPE]
        [--target-cpu-utilization=TARGET_CPU_UTILIZATION]
        [--target-load-balancing-utilization=TARGET_LOAD_BALANCING_UTILIZATION]
        [--update-stackdriver-metric=METRIC]
        [--cpu-utilization-predictive-method=CPU_UTILIZATION_PREDICTIVE_METHOD
          | --max-cpu-utilization=MAX_CPU_UTILIZATION
          --min-cpu-utilization=MIN_CPU_UTILIZATION]
        [--region=REGION | --zone=ZONE]
        [--schedule-cron=CRON_EXPRESSION --schedule-description=DESCRIPTION
          --schedule-duration-sec=DURATION
          --schedule-min-required-replicas=MIN_REQUIRED_REPLICAS
          --schedule-time-zone=TIME_ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed set-autoscaling` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed set-autoscaling` | `--max-num-replicas=MAX_NUM_REPLICAS` | REQUIRED FLAGS | Maximum number of replicas that the autoscaler can provision for the managed instance group. |
| `gcloud compute instance-groups managed set-autoscaling` | `--cool-down-period=COOL_DOWN_PERIOD` | OPTIONAL FLAGS | The number of seconds that your application takes to initialize on a VM instance. |
| `gcloud compute instance-groups managed set-autoscaling` | `--cpu-utilization-predictive-method=CPU_UTILIZATION_PREDICTIVE_METHOD` | OPTIONAL FLAGS | Predictive autoscaling method to use when scaling based on CPU utilization. |
| `gcloud compute instance-groups managed set-autoscaling` | `--custom-metric-utilization=[metric=METRIC],[utilization-target=UTILIZATION-TARGET],[utilization-target-type=UTILIZATION-TARGET-TYPE]` | OPTIONAL FLAGS | Adds a target metric value for the Autoscaler to use. |
| `gcloud compute instance-groups managed set-autoscaling` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Notes about Autoscaler. |
| `gcloud compute instance-groups managed set-autoscaling` | `--min-num-replicas=MIN_NUM_REPLICAS` | OPTIONAL FLAGS | Minimum number of replicas that the autoscaler can set for the managed instance group. |
| `gcloud compute instance-groups managed set-autoscaling` | `--mode=MODE` | OPTIONAL FLAGS | Set the mode of an autoscaler for a managed instance group. |
| `gcloud compute instance-groups managed set-autoscaling` | `--remove-stackdriver-metric=METRIC` | OPTIONAL FLAGS | Stackdriver metric to remove from autoscaling configuration. |
| `gcloud compute instance-groups managed set-autoscaling` | `--scale-based-on-cpu` | OPTIONAL FLAGS | Enable autoscaling based on average CPU utilization across the managed instance group. |
| `gcloud compute instance-groups managed set-autoscaling` | `--scale-based-on-load-balancing` | OPTIONAL FLAGS | Enable autoscaling based on load balancing utilization so the managed instance group scales to maintain a target fraction of the backend service's serving capacity. |
| `gcloud compute instance-groups managed set-autoscaling` | `--scale-in-control=[max-scaled-in-replicas=MAX-SCALED-IN-REPLICAS],[max-scaled-in-replicas-percent=MAX-SCALED-IN-REPLICAS-PERCENT],[time-window=TIME-WINDOW]` | OPTIONAL FLAGS | Configuration that allows slower scale in so that even if Autoscaler recommends an abrupt scale in of a managed instance group, it will be throttled as specified by the parameters. |
| `gcloud compute instance-groups managed set-autoscaling` | `--set-schedule=SCHEDULE_NAME` | OPTIONAL FLAGS | Unique name for the scaling schedule to configure on the managed instance group. |
| `gcloud compute instance-groups managed set-autoscaling` | `--stabilization-period=STABILIZATION_PERIOD` | OPTIONAL FLAGS | The number of seconds that the autoscaler waits for load stabilization before making scale-in decisions. |
| `gcloud compute instance-groups managed set-autoscaling` | `--stackdriver-metric-filter=FILTER` | OPTIONAL FLAGS | Expression for filtering samples used to autoscale, see https://cloud.google.com/monitoring/api/v3/filters. |
| `gcloud compute instance-groups managed set-autoscaling` | `--stackdriver-metric-single-instance-assignment=ASSIGNMENT` | OPTIONAL FLAGS | Value that indicates the amount of work that each instance is expected to handle. |
| `gcloud compute instance-groups managed set-autoscaling` | `--stackdriver-metric-utilization-target=TARGET` | OPTIONAL FLAGS | Value of the metric Autoscaler aims to maintain. |
| `gcloud compute instance-groups managed set-autoscaling` | `--stackdriver-metric-utilization-target-type=TARGET_TYPE` | OPTIONAL FLAGS | Value of the metric Autoscaler aims to maintain. |
| `gcloud compute instance-groups managed set-autoscaling` | `--target-cpu-utilization=TARGET_CPU_UTILIZATION` | OPTIONAL FLAGS | Autoscaler aims to maintain CPU utilization at target level (0.0 to 1.0). |
| `gcloud compute instance-groups managed set-autoscaling` | `--target-load-balancing-utilization=TARGET_LOAD_BALANCING_UTILIZATION` | OPTIONAL FLAGS | Autoscaler aims to maintain the load balancing utilization level (greater than 0.0). |
| `gcloud compute instance-groups managed set-autoscaling` | `--update-stackdriver-metric=METRIC` | OPTIONAL FLAGS | Stackdriver metric to use as an input for autoscaling. |
| `gcloud compute instance-groups managed set-autoscaling` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed set-autoscaling` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to operate on. |
| `gcloud compute instance-groups managed set-autoscaling` | `--schedule-cron=CRON_EXPRESSION` | OPTIONAL FLAGS | Start time of the scaling schedule in cron format. |
| `gcloud compute instance-groups managed set-autoscaling` | `--schedule-description=DESCRIPTION` | OPTIONAL FLAGS | Detailed, human-readable explanation of the purpose and operational context of the scaling schedule. |
| `gcloud compute instance-groups managed set-autoscaling` | `--schedule-duration-sec=DURATION` | OPTIONAL FLAGS | How long should the scaling schedule be active, measured in seconds. |
| `gcloud compute instance-groups managed set-autoscaling` | `--schedule-min-required-replicas=MIN_REQUIRED_REPLICAS` | OPTIONAL FLAGS | How many VMs the autoscaler should provision for the duration of this scaling schedule. |
| `gcloud compute instance-groups managed set-autoscaling` | `--schedule-time-zone=TIME_ZONE` | OPTIONAL FLAGS | Name of the timezone that the scaling schedule's start time is in. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute instance-groups managed set-autoscaling` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute instance-groups managed set-autoscaling`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute instance-groups managed set-autoscaling --mode only-up`: "Value only-up is deprecated. Use --mode only-scale-out instead.".
- The flag descriptions on this page are the `gcloud help` text of 596.0.1. Compared with 593.0.0, the descriptions of `--max-num-replicas`, `--min-num-replicas`, `--cpu-utilization-predictive-method`, `--scale-based-on-cpu`, `--scale-based-on-load-balancing`, `--set-schedule` and `--schedule-description` differ. The new text gives the allowed range of the two replica flags, and says that `--set-schedule` requires `--schedule-cron`, `--schedule-duration-sec` and `--schedule-min-required-replicas`.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/set-autoscaling (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
