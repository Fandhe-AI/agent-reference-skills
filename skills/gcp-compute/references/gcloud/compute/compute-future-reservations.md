---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/future-reservations
---

# gcloud compute future-reservations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute future-reservations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FUTURE_RESERVATION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute future-reservations cancel - cancel a Compute Engine future
        reservation

SYNOPSIS
    gcloud compute future-reservations cancel
        (FUTURE_RESERVATION : --zone=ZONE) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel a Compute Engine future reservation.

EXAMPLES
    To cancel a given Compute Engine future reservation, run:

        $ gcloud compute future-reservations cancel FUTURE_RESERVATION_ID \
            --zone=ZONE \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Future reservation resource - The name of the future reservation to
     cancel. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument future_reservation on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FUTURE_RESERVATION
          ID of the future reservation or fully qualified identifier for the
          future reservation.

          To set the future_reservation attribute:
          + provide the argument future_reservation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument future_reservation on the command line with
            a fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

FLAGS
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
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute future-reservations cancel

        $ gcloud beta compute future-reservations cancel
```

### gcloud compute future-reservations create

```text
NAME
    gcloud compute future-reservations create - create a Compute Engine
        reservation

SYNOPSIS
    gcloud compute future-reservations create FUTURE_RESERVATION
        --[no-]auto-delete-auto-created-reservations
        (--source-instance-template=SOURCE_INSTANCE_TEMPLATE
          | [--machine-type=MACHINE_TYPE
          : --accelerator=[count=COUNT],[type=TYPE]
          --local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]
          --min-cpu-platform=MIN_CPU_PLATFORM] | [--tpu-version=TPU_VERSION
          : --chip-count=CHIP_COUNT --workload-type=WORKLOAD_TYPE])
        (--start-time=START_TIME (--duration=DURATION | --end-time=END_TIME))
        [--deployment-type=DEPLOYMENT_TYPE] [--description=DESCRIPTION]
        [--name-prefix=NAME_PREFIX] [--planning-status=PLANNING_STATUS]
        [--[no-]require-specific-reservation]
        [--reservation-mode=RESERVATION_MODE]
        [--reservation-name=RESERVATION_NAME]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--scheduling-type=SCHEDULING_TYPE] [--total-count=TOTAL_COUNT]
        [--zone=ZONE]
        [--auto-created-reservations-delete-time=AUTO_CREATED_RESERVATIONS_DELETE_TIME | --auto-created-reservations-duration=AUTO_CREATED_RESERVATIONS_DURATION]
        [--commitment-name=COMMITMENT_NAME --commitment-plan=COMMITMENT_PLAN
          --previous-commitment-terms=PREVIOUS_COMMITMENT_TERMS]
        [--share-setting=SHARE_SETTING --share-with=PROJECT,[PROJECT,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Compute Engine reservation.

POSITIONAL ARGUMENTS
     FUTURE_RESERVATION
        Name of the future reservation to create.

REQUIRED FLAGS
     --[no-]auto-delete-auto-created-reservations
        If specified, the auto-created reservations for a future reservation
        are deleted at the end time (default) or at a specified delete time.
        Use --auto-delete-auto-created-reservations to enable and
        --no-auto-delete-auto-created-reservations to disable.

     To create a future reservation request, specify the properties of the
     resources that you want to reserve and when you want to start using them.
     After the request is approved, Compute Engine automatically creates
     reservations for your requested resources at your specified start time.

     Exactly one of these must be specified:

       --source-instance-template=SOURCE_INSTANCE_TEMPLATE
          The url of the instance template that will be used to populate the
          fields of the reservation. Instance properties can not be defined in
          addition to source instance template.

       Or at least one of these can be specified:

         Define individual instance properties for the specific SKU
         reservation.

         --machine-type=MACHINE_TYPE
            The predefined or custom machine type that you want to reserve. To
            supply a custom machine type, the string must be formatted
            precisely with the word custom, a hyphen, the integer number of
            vCPUs, a hyphen, and the integer amount of memory in megabytes. For
            example, custom-32-29440 configures 32 vCPUs and 29440 MB of
            memory. Only future reservations support custom machine types.
            Future reservations in calendar mode only support predefined
            machine types.

            Different reservation types restrict the available machine series.
            To review the machine series and types that each reservation type
            supports, see
            https://docs.cloud.google.com/compute/docs/instances/choose-reservation-type#comparison

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --accelerator=[count=COUNT],[type=TYPE]
            Manage the configuration of the type and number of accelerator
            cards attached.
             count
                The number of accelerators to attach to each instance in the
                reservation.
             type
                The specific type (e.g. nvidia-tesla-k80 for nVidia Tesla K80)
                of accelerator to attach to instances in the reservation. Use
                gcloud compute accelerator-types list to learn about all
                available accelerator types.

         --local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]
            Manage the size and the interface of local SSD to use. See
            https://cloud.google.com/compute/docs/disks/local-ssd for more
            information.
             interface
                The kind of disk interface exposed to the VM for this SSD.
                Valid values are scsi and nvme. SCSI is the default and is
                supported by more guest operating systems. NVME may provide
                higher performance.
             size
                The size of the local SSD in base-2 GB.
             count
                The number of local SSD to use per VM. If you don't specify
                this argument, then the default value is 1.

         --min-cpu-platform=MIN_CPU_PLATFORM
            Optional minimum CPU platform of the reservation to create.

       Or at least one of these can be specified:

         You must define the version and number of TPUs to reserve.

         --tpu-version=TPU_VERSION
            The version of Cloud TPU to reserve. TPU_VERSION must be one of:

             TPU7X
                Cloud TPU v7x
             V5E
                Cloud TPU v5e Lite
             V5P
                Cloud TPU v5p
             V6E
                Cloud TPU v6e

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --chip-count=CHIP_COUNT
            Exact number of accelerator chips (such as GPUs or TPUs) to
            allocate for the future reservation. This value must be a positive
            integer defining the dedicated hardware capacity, and it must align
            with the valid configurations and increments supported by the
            selected zone and resource type.

            Example: $ gcloud compute future-reservations create
            ai-training-reservation --zone=us-central1-a --chip-count=16

         --workload-type=WORKLOAD_TYPE
            The workload type of the TPU reservation. WORKLOAD_TYPE must be one
            of:

             BATCH
                Reserved resources will be optimized for BATCH workloads, such
                as ML training.
             SERVING
                Reserved resources will be optimized for SERVING workloads,
                such as ML inference

     Manage the time specific properties for requesting future capacity

     This must be specified.

       --start-time=START_TIME
          Start time of the Future Reservation. The start time must be an
          RFC3339 valid string formatted by date, time, and timezone or
          "YYYY-MM-DDTHH:MM:SSZ"; where YYYY = year, MM = month, DD = day, HH =
          hours, MM = minutes, SS = seconds, and Z = timezone (i.e.
          2021-11-20T07:00:00Z).

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --duration=DURATION
            Alternate way of specifying time in the number of seconds to
            terminate capacity request relative to the start time of a request.

         --end-time=END_TIME
            End time of the Future Reservation. The end time must be an RFC3339
            valid string formatted by date, time, and timezone or
            "YYYY-MM-DDTHH:MM:SSZ"; where YYYY = year, MM = month, DD = day, HH
            = hours, MM = minutes, SS = seconds, and Z = timezone (i.e.
            2021-11-20T07:00:00Z).

OPTIONAL FLAGS
     --deployment-type=DEPLOYMENT_TYPE
        The deployment type for the reserved capacity. DEPLOYMENT_TYPE must be
        one of:

         DENSE
            DENSE mode is for densely deployed reservation blocks.
         FLEXIBLE
            FLEXIBLE mode is for highly flexible, logical reservation blocks.

     --description=DESCRIPTION
        An optional description of the future reservation to create.

     --name-prefix=NAME_PREFIX
        A name prefix for the auto-created reservations when capacity is
        delivered at the start time. Each auto-created reservation name starts
        with the name prefix.

     --planning-status=PLANNING_STATUS
        The planning status of the future reservation. The default value is
        DRAFT. While in DRAFT, any changes to the future reservation's
        properties will be allowed. If set to SUBMITTED, the future reservation
        will submit and its procurementStatus will change to PENDING_APPROVAL.
        Once the future reservation is pending approval, changes to the future
        reservation's properties will not be allowed. PLANNING_STATUS must be
        one of:

         DRAFT
            Default planning status value.
         SUBMITTED
            Planning status value to immediately submit the future reservation.

     --[no-]require-specific-reservation
        Indicate whether the auto-created reservations can be consumed by VMs
        with "any reservation" defined. If enabled, then only VMs that target
        the auto-created reservation by name using
        --reservation-affinity=specific can consume from this reservation.
        Auto-created reservations delivered with this flag enabled will inherit
        the name of the future reservation. Use --require-specific-reservation
        to enable and --no-require-specific-reservation to disable.

     --reservation-mode=RESERVATION_MODE
        The mode of the reservation. RESERVATION_MODE must be one of:

         CALENDAR
            This indicates to create a future reservation in calendar mode,
            which is ideal for reserving GPU VMs. The auto-created reservations
            for the future reservation are automatically deleted at the end of
            the reservation period.
         DEFAULT
            This indicates to create a standard future reservation. If you want
            to automatically delete the auto-created reservations, then you
            must use the --auto-delete-auto-created-reservations flag.

     --reservation-name=RESERVATION_NAME
        Name of reservations where the capacity is provisioned at the time of
        delivery of future reservations. If the reservation with the given name
        does not exist already, it is created automatically at the time of
        Approval with INACTIVE state till specified start-time. Either provide
        the reservation_name or a name_prefix.

     --resource-manager-tags=[KEY=VALUE,...]
        Resource manager tags to be bound to the future reservation.

     --scheduling-type=SCHEDULING_TYPE
        Maintenance for the reserved capacity. SCHEDULING_TYPE must be one of:

         GROUPED
            In GROUPED mode, maintenance on all reserved instances is
            synchronized.
         INDEPENDENT
            In INDEPENDENT mode, maintenance is not synchronized for this
            reservation, and each instance has its own maintenance window.

     --total-count=TOTAL_COUNT
        The total number of instances for which capacity assurance is requested
        at a future time period.

     --zone=ZONE
        Zone of the future reservation to create. If not specified and the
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

     Manage the auto-delete time properties.

     At most one of these can be specified:

       --auto-created-reservations-delete-time=AUTO_CREATED_RESERVATIONS_DELETE_TIME
          Automatically deletes an auto-created reservations at a specific
          time. The specified time must be an RFC3339 timestamp, which must be
          formatted as "YYYY-MM-DDTHH:MM:SSZ" where YYYY = year, MM = month, DD
          = day, HH = hours, MM = minutes, SS = seconds, and Z = time zone in
          Coordinated Universal Time (UTC). For example, specify
          2021-11-20T07:00:00Z.

       --auto-created-reservations-duration=AUTO_CREATED_RESERVATIONS_DURATION
          Automatically deletes an auto-created reservations after a specified
          number of days, hours, minutes, or seconds. For example, specify 30m
          for 30 minutes, or 1d2h3m4s for 1 day, 2 hours, 3 minutes, and 4
          seconds. For more information, see $ gcloud topic datetimes.

     Manage the commitment info properties

     --commitment-name=COMMITMENT_NAME
        Name of commitment covering the delivered reservation at the time of
        delivery of future reservations. If not specified, it takes the name of
        the future reservation.

     --commitment-plan=COMMITMENT_PLAN
        The plan for this commitment to be created, which determines duration
        and discount rate. The currently supported plans are TWELVE_MONTH (1
        year), and THIRTY_SIX_MONTH (3 years). COMMITMENT_PLAN must be one of:
        TWELVE_MONTH, THIRTY_SIX_MONTH.

     --previous-commitment-terms=PREVIOUS_COMMITMENT_TERMS
        Applicable only if future reservation will deliver to an existing
        reservation with a ramp plan. When set to EXTEND, all associated parent
        Committed Used Discount's end-date/term will be extended to the
        end-time of this future reservation. Default is to extend previous
        commitment's time to the end_time of the reservation.
        PREVIOUS_COMMITMENT_TERMS must be (only one value is supported):
        EXTEND.

     Manage the properties of a shared reservation.

     --share-setting=SHARE_SETTING
        Specify if this future reservation is shared, and if so, the type of
        sharing. If you omit this flag, this value is local by default.
        SHARE_SETTING must be one of: local, projects.

     --share-with=PROJECT,[PROJECT,...]
        If this future reservation is shared, provide a comma-separated list of
        projects that this future reservation is shared with. The list must
        contain project IDs or project numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute future-reservations create

        $ gcloud beta compute future-reservations create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute future-reservations create ai-training-reservation \
    --zone=us-central1-a --tpu-version=TPU_VERSION --chip-count=16 \
    --no-auto-delete-auto-created-reservations \
    --start-time=START_TIME --duration=DURATION --project=PROJECT_ID
```

### gcloud compute future-reservations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FUTURE_RESERVATION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute future-reservations delete - delete a Compute Engine future
        reservation

SYNOPSIS
    gcloud compute future-reservations delete
        (FUTURE_RESERVATION : --zone=ZONE) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Compute Engine future reservation.

EXAMPLES
    To delete a given Compute Engine future reservation, run:

        $ gcloud compute future-reservations delete FUTURE_RESERVATION_ID \
            --zone=ZONE \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Future reservation resource - The name of the future reservation to
     delete. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument future_reservation on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FUTURE_RESERVATION
          ID of the future reservation or fully qualified identifier for the
          future reservation.

          To set the future_reservation attribute:
          + provide the argument future_reservation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument future_reservation on the command line with
            a fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

FLAGS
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
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute future-reservations delete

        $ gcloud beta compute future-reservations delete
```

### gcloud compute future-reservations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FUTURE_RESERVATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute future-reservations describe - show details about a Compute
        Engine future reservation

SYNOPSIS
    gcloud compute future-reservations describe
        (FUTURE_RESERVATION : --zone=ZONE) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a Compute Engine future reservation.

EXAMPLES
    To describe a given Compute Engine future reservation, run:

        $ gcloud compute future-reservations describe FUTURE_RESERVATION_ID \
            --zone=ZONE \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Future reservation resource - The name of the future reservation to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument future_reservation on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FUTURE_RESERVATION
          ID of the future reservation or fully qualified identifier for the
          future reservation.

          To set the future_reservation attribute:
          + provide the argument future_reservation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument future_reservation on the command line with
            a fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute future-reservations describe

        $ gcloud beta compute future-reservations describe
```

### gcloud compute future-reservations list

```text
NAME
    gcloud compute future-reservations list - list Compute Engine future
        reservations

SYNOPSIS
    gcloud compute future-reservations list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Compute Engine future reservations.

EXAMPLES
    To list all Compute Engine future reservations, run:

        $ gcloud compute future-reservations list my-future-reservation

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

        $ gcloud alpha compute future-reservations list

        $ gcloud beta compute future-reservations list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute future-reservations list
```

### gcloud compute future-reservations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FUTURE_RESERVATION_ID`); the example in the `--clear-accelerator` description names the target project and the existing resource with placeholders (`PROJECT_ID`, `FUTURE_RESERVATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute future-reservations update - update Compute Engine future
        reservations

SYNOPSIS
    gcloud compute future-reservations update FUTURE_RESERVATION
        [--[no-]auto-delete-auto-created-reservations]
        [--deployment-type=DEPLOYMENT_TYPE] [--description=DESCRIPTION]
        [--[no-]enable-emergent-maintenance]
        [--planning-status=PLANNING_STATUS]
        [--[no-]require-specific-reservation]
        [--reservation-name=RESERVATION_NAME]
        [--scheduling-type=SCHEDULING_TYPE] [--total-count=TOTAL_COUNT]
        [--zone=ZONE]
        [--auto-created-reservations-delete-time=AUTO_CREATED_RESERVATIONS_DELETE_TIME | --auto-created-reservations-duration=AUTO_CREATED_RESERVATIONS_DURATION]
        [--clear-name-prefix | --name-prefix=NAME_PREFIX]
        [--clear-share-settings
          | --share-setting=SHARE_SETTING --share-with=PROJECT,[PROJECT,...]]
        [--commitment-name=COMMITMENT_NAME --commitment-plan=COMMITMENT_PLAN
          --previous-commitment-terms=PREVIOUS_COMMITMENT_TERMS]
        [--machine-type=MACHINE_TYPE --min-cpu-platform=MIN_CPU_PLATFORM
          --accelerator=[count=COUNT],[type=TYPE]
          | --clear-accelerator --clear-local-ssd
          | --local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]]
        [--start-time=START_TIME --duration=DURATION | --end-time=END_TIME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update Compute Engine future reservations.

EXAMPLES
    To update total count, start and end time of a Compute Engine future
    reservation in us-central1-a, run:

        $ gcloud compute future-reservations update FUTURE_RESERVATION_ID \
          --total-count=1000 --start-time=2021-11-10T07:00:00Z \
          --end-time=2021-12-10T07:00:00Z --zone=us-central1-a \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FUTURE_RESERVATION
        Name of the future reservation to update.

FLAGS
     --[no-]auto-delete-auto-created-reservations
        If specified, the auto-created reservations for a future reservation
        are deleted at the end time (default) or at a specified delete time.
        Use --auto-delete-auto-created-reservations to enable and
        --no-auto-delete-auto-created-reservations to disable.

     --deployment-type=DEPLOYMENT_TYPE
        The deployment type for the reserved capacity. DEPLOYMENT_TYPE must be
        one of:

         DENSE
            DENSE mode is for densely deployed reservation blocks.
         FLEXIBLE
            FLEXIBLE mode is for highly flexible, logical reservation blocks.

     --description=DESCRIPTION
        An optional description of the future reservation to create.

     --[no-]enable-emergent-maintenance
        Emergent maintenance flag for the reservation, which enrolls all the
        underlying vms, hosts and SB infrastructure to receive emergent
        maintenance notifications in advance. Use --enable-emergent-maintenance
        to enable and --no-enable-emergent-maintenance to disable.

     --planning-status=PLANNING_STATUS
        The planning status of the future reservation. The default value is
        DRAFT. While in DRAFT, any changes to the future reservation's
        properties will be allowed. If set to SUBMITTED, the future reservation
        will submit and its procurementStatus will change to PENDING_APPROVAL.
        Once the future reservation is pending approval, changes to the future
        reservation's properties will not be allowed. PLANNING_STATUS must be
        one of:

         DRAFT
            Default planning status value.
         SUBMITTED
            Planning status value to immediately submit the future reservation.

     --[no-]require-specific-reservation
        Indicate whether the auto-created reservations can be consumed by VMs
        with "any reservation" defined. If enabled, then only VMs that target
        the auto-created reservation by name using
        --reservation-affinity=specific can consume from this reservation.
        Auto-created reservations delivered with this flag enabled will inherit
        the name of the future reservation. Use --require-specific-reservation
        to enable and --no-require-specific-reservation to disable.

     --reservation-name=RESERVATION_NAME
        Name of reservations where the capacity is provisioned at the time of
        delivery of future reservations. If the reservation with the given name
        does not exist already, it is created automatically at the time of
        Approval with INACTIVE state till specified start-time. Either provide
        the reservation_name or a name_prefix.

     --scheduling-type=SCHEDULING_TYPE
        Maintenance for the reserved capacity. SCHEDULING_TYPE must be one of:

         GROUPED
            In GROUPED mode, maintenance on all reserved instances is
            synchronized.
         INDEPENDENT
            In INDEPENDENT mode, maintenance is not synchronized for this
            reservation, and each instance has its own maintenance window.

     --total-count=TOTAL_COUNT
        The total number of instances for which capacity assurance is requested
        at a future time period.

     --zone=ZONE
        Zone of the future reservation to update. If not specified and the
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

     Manage the auto-delete time properties.

     At most one of these can be specified:

       --auto-created-reservations-delete-time=AUTO_CREATED_RESERVATIONS_DELETE_TIME
          Automatically deletes an auto-created reservations at a specific
          time. The specified time must be an RFC3339 timestamp, which must be
          formatted as "YYYY-MM-DDTHH:MM:SSZ" where YYYY = year, MM = month, DD
          = day, HH = hours, MM = minutes, SS = seconds, and Z = time zone in
          Coordinated Universal Time (UTC). For example, specify
          2021-11-20T07:00:00Z.

       --auto-created-reservations-duration=AUTO_CREATED_RESERVATIONS_DURATION
          Automatically deletes an auto-created reservations after a specified
          number of days, hours, minutes, or seconds. For example, specify 30m
          for 30 minutes, or 1d2h3m4s for 1 day, 2 hours, 3 minutes, and 4
          seconds. For more information, see $ gcloud topic datetimes.

     Manage the name-prefix of a future reservation.

     At most one of these can be specified:

       --clear-name-prefix
          Clears the name prefix for the system generated reservations.

       --name-prefix=NAME_PREFIX
          A name prefix for the auto-created reservations when capacity is
          delivered at the start time. Each auto-created reservation name
          starts with the name prefix.

     Manage the properties of a shared future reservation.

     At most one of these can be specified:

       --clear-share-settings
          Clear share settings on future reservation. This will result in
          non-shared future reservation.

       Or at least one of these can be specified:

         Manage the share settings of a future reservation.

         --share-setting=SHARE_SETTING
            Specify if this future reservation is shared, and if so, the type
            of sharing. If you omit this flag, this value is local by default.
            SHARE_SETTING must be one of: local, projects.

         --share-with=PROJECT,[PROJECT,...]
            If this future reservation is shared, provide a comma-separated
            list of projects that this future reservation is shared with. The
            list must contain project IDs or project numbers.

     Manage the commitment info properties

     --commitment-name=COMMITMENT_NAME
        Name of commitment covering the delivered reservation at the time of
        delivery of future reservations. If not specified, it takes the name of
        the future reservation.

     --commitment-plan=COMMITMENT_PLAN
        The plan for this commitment to be created, which determines duration
        and discount rate. The currently supported plans are TWELVE_MONTH (1
        year), and THIRTY_SIX_MONTH (3 years). COMMITMENT_PLAN must be one of:
        TWELVE_MONTH, THIRTY_SIX_MONTH.

     --previous-commitment-terms=PREVIOUS_COMMITMENT_TERMS
        Applicable only if future reservation will deliver to an existing
        reservation with a ramp plan. When set to EXTEND, all associated parent
        Committed Used Discount's end-date/term will be extended to the
        end-time of this future reservation. Default is to extend previous
        commitment's time to the end_time of the reservation.
        PREVIOUS_COMMITMENT_TERMS must be (only one value is supported):
        EXTEND.

     Manage the specific SKU reservation properties.

     --machine-type=MACHINE_TYPE
        The predefined or custom machine type that you want to reserve. To
        supply a custom machine type, the string must be formatted precisely
        with the word custom, a hyphen, the integer number of vCPUs, a hyphen,
        and the integer amount of memory in megabytes. For example,
        custom-32-29440 configures 32 vCPUs and 29440 MB of memory. Only future
        reservations support custom machine types. Future reservations in
        calendar mode only support predefined machine types.

        Different reservation types restrict the available machine series. To
        review the machine series and types that each reservation type
        supports, see
        https://docs.cloud.google.com/compute/docs/instances/choose-reservation-type#comparison

     --min-cpu-platform=MIN_CPU_PLATFORM
        Optional minimum CPU platform of the reservation to create.

     Manage the accelerators of a future reservation.

     At most one of these can be specified:

       --accelerator=[count=COUNT],[type=TYPE]
          Manage the configuration of the type and number of accelerator cards
          attached.
           count
              The number of accelerators to attach to each instance in the
              reservation.
           type
              The specific type (e.g. nvidia-tesla-k80 for nVidia Tesla K80) of
              accelerator to attach to instances in the reservation. Use gcloud
              compute accelerator-types list to learn about all available
              accelerator types.

       --clear-accelerator
          Remove all hardware accelerators (such as GPUs) from the future
          reservation. This flag takes no values and permanently clears any
          previously configured accelerator specifications, ensuring that the
          reservation provisions only standard compute resources. It conflicts
          with and cannot be specified concurrently with the --accelerator
          flag.

          Example: $ gcloud compute future-reservations update
          FUTURE_RESERVATION --zone=us-central1-a --clear-accelerator
          --project=PROJECT_ID

     Manage the local ssd of a future reservation.

     At most one of these can be specified:

       --clear-local-ssd
          Remove all local ssd information on the future reservation.

       --local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]
          Manage the size and the interface of local SSD to use. See
          https://cloud.google.com/compute/docs/disks/local-ssd for more
          information.
           interface
              The kind of disk interface exposed to the VM for this SSD. Valid
              values are scsi and nvme. SCSI is the default and is supported by
              more guest operating systems. NVME may provide higher
              performance.
           size
              The size of the local SSD in base-2 GB.
           count
              The number of local SSD to use per VM. If you don't specify this
              argument, then the default value is 1.

     Manage the time specific properties for requesting future capacity

     --start-time=START_TIME
        Start time of the Future Reservation. The start time must be an RFC3339
        valid string formatted by date, time, and timezone or
        "YYYY-MM-DDTHH:MM:SSZ"; where YYYY = year, MM = month, DD = day, HH =
        hours, MM = minutes, SS = seconds, and Z = timezone (i.e.
        2021-11-20T07:00:00Z).

     At most one of these can be specified:

       --duration=DURATION
          Alternate way of specifying time in the number of seconds to
          terminate capacity request relative to the start time of a request.

       --end-time=END_TIME
          End time of the Future Reservation. The end time must be an RFC3339
          valid string formatted by date, time, and timezone or
          "YYYY-MM-DDTHH:MM:SSZ"; where YYYY = year, MM = month, DD = day, HH =
          hours, MM = minutes, SS = seconds, and Z = timezone (i.e.
          2021-11-20T07:00:00Z).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute future-reservations update

        $ gcloud beta compute future-reservations update
```

### gcloud beta compute future-reservations cancel

```text
NAME
    gcloud beta compute future-reservations cancel - cancel a Compute Engine
        future reservation

SYNOPSIS
    gcloud beta compute future-reservations cancel
        (FUTURE_RESERVATION : --zone=ZONE) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute future-reservations create

```text
NAME
    gcloud beta compute future-reservations create - create a Compute Engine
        future reservation

SYNOPSIS
    gcloud beta compute future-reservations create FUTURE_RESERVATION
        --[no-]auto-delete-auto-created-reservations
        (--source-instance-template=SOURCE_INSTANCE_TEMPLATE
          | [--machine-type=MACHINE_TYPE
          : --accelerator=[count=COUNT],[type=TYPE]
          --local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]
          --min-cpu-platform=MIN_CPU_PLATFORM] | [--tpu-version=TPU_VERSION
          : --chip-count=CHIP_COUNT --workload-type=WORKLOAD_TYPE])
        (--start-time=START_TIME (--duration=DURATION | --end-time=END_TIME))
        [--deployment-type=DEPLOYMENT_TYPE] [--description=DESCRIPTION]
        [--name-prefix=NAME_PREFIX] [--planning-status=PLANNING_STATUS]
        [--[no-]require-specific-reservation]
        [--reservation-mode=RESERVATION_MODE]
        [--reservation-name=RESERVATION_NAME]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--scheduling-type=SCHEDULING_TYPE] [--total-count=TOTAL_COUNT]
        [--zone=ZONE]
        [--auto-created-reservations-delete-time=AUTO_CREATED_RESERVATIONS_DELETE_TIME | --auto-created-reservations-duration=AUTO_CREATED_RESERVATIONS_DURATION]
        [--commitment-name=COMMITMENT_NAME --commitment-plan=COMMITMENT_PLAN
          --previous-commitment-terms=PREVIOUS_COMMITMENT_TERMS]
        [--share-setting=SHARE_SETTING --share-with=PROJECT,[PROJECT,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute future-reservations delete

```text
NAME
    gcloud beta compute future-reservations delete - delete a Compute Engine
        future reservation

SYNOPSIS
    gcloud beta compute future-reservations delete
        (FUTURE_RESERVATION : --zone=ZONE) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute future-reservations describe

```text
NAME
    gcloud beta compute future-reservations describe - show details about a
        Compute Engine future reservation

SYNOPSIS
    gcloud beta compute future-reservations describe
        (FUTURE_RESERVATION : --zone=ZONE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute future-reservations list

```text
NAME
    gcloud beta compute future-reservations list - list Compute Engine future
        reservations

SYNOPSIS
    gcloud beta compute future-reservations list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute future-reservations update

```text
NAME
    gcloud beta compute future-reservations update - update Compute Engine
        future reservations

SYNOPSIS
    gcloud beta compute future-reservations update FUTURE_RESERVATION
        [--[no-]auto-delete-auto-created-reservations]
        [--deployment-type=DEPLOYMENT_TYPE] [--description=DESCRIPTION]
        [--[no-]enable-emergent-maintenance]
        [--planning-status=PLANNING_STATUS]
        [--[no-]require-specific-reservation]
        [--reservation-name=RESERVATION_NAME]
        [--scheduling-type=SCHEDULING_TYPE] [--total-count=TOTAL_COUNT]
        [--zone=ZONE]
        [--auto-created-reservations-delete-time=AUTO_CREATED_RESERVATIONS_DELETE_TIME | --auto-created-reservations-duration=AUTO_CREATED_RESERVATIONS_DURATION]
        [--clear-name-prefix | --name-prefix=NAME_PREFIX]
        [--clear-share-settings
          | --share-setting=SHARE_SETTING --share-with=PROJECT,[PROJECT,...]]
        [--commitment-name=COMMITMENT_NAME --commitment-plan=COMMITMENT_PLAN
          --previous-commitment-terms=PREVIOUS_COMMITMENT_TERMS]
        [--machine-type=MACHINE_TYPE --min-cpu-platform=MIN_CPU_PLATFORM
          --accelerator=[count=COUNT],[type=TYPE]
          | --clear-accelerator --clear-local-ssd
          | --local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]]
        [--start-time=START_TIME --duration=DURATION | --end-time=END_TIME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute future-reservations cancel

```text
NAME
    gcloud alpha compute future-reservations cancel - cancel a Compute Engine
        future reservation

SYNOPSIS
    gcloud alpha compute future-reservations cancel
        (FUTURE_RESERVATION : --zone=ZONE) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute future-reservations create

```text
NAME
    gcloud alpha compute future-reservations create - create a Compute Engine
        future reservation

SYNOPSIS
    gcloud alpha compute future-reservations create FUTURE_RESERVATION
        --[no-]auto-delete-auto-created-reservations
        (--source-instance-template=SOURCE_INSTANCE_TEMPLATE
          | [--machine-type=MACHINE_TYPE
          : --accelerator=[count=COUNT],[type=TYPE]
          --local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]
          --maintenance-freeze-duration=MAINTENANCE_FREEZE_DURATION
          --maintenance-interval=MAINTENANCE_INTERVAL
          --min-cpu-platform=MIN_CPU_PLATFORM] | [--tpu-version=TPU_VERSION
          : --chip-count=CHIP_COUNT --workload-type=WORKLOAD_TYPE])
        (--start-time=START_TIME (--duration=DURATION | --end-time=END_TIME))
        [--deployment-type=DEPLOYMENT_TYPE] [--description=DESCRIPTION]
        [--name-prefix=NAME_PREFIX] [--planning-status=PLANNING_STATUS]
        [--[no-]require-specific-reservation]
        [--reservation-mode=RESERVATION_MODE]
        [--reservation-name=RESERVATION_NAME]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--scheduling-type=SCHEDULING_TYPE] [--total-count=TOTAL_COUNT]
        [--zone=ZONE]
        [--auto-created-reservations-delete-time=AUTO_CREATED_RESERVATIONS_DELETE_TIME | --auto-created-reservations-duration=AUTO_CREATED_RESERVATIONS_DURATION]
        [--commitment-name=COMMITMENT_NAME --commitment-plan=COMMITMENT_PLAN
          --previous-commitment-terms=PREVIOUS_COMMITMENT_TERMS]
        [--share-setting=SHARE_SETTING --share-with=PROJECT,[PROJECT,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute future-reservations delete

```text
NAME
    gcloud alpha compute future-reservations delete - delete a Compute Engine
        future reservation

SYNOPSIS
    gcloud alpha compute future-reservations delete
        (FUTURE_RESERVATION : --zone=ZONE) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute future-reservations describe

```text
NAME
    gcloud alpha compute future-reservations describe - show details about a
        Compute Engine future reservation

SYNOPSIS
    gcloud alpha compute future-reservations describe
        (FUTURE_RESERVATION : --zone=ZONE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute future-reservations list

```text
NAME
    gcloud alpha compute future-reservations list - list Compute Engine future
        reservations

SYNOPSIS
    gcloud alpha compute future-reservations list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute future-reservations update

```text
NAME
    gcloud alpha compute future-reservations update - update Compute Engine
        future reservations

SYNOPSIS
    gcloud alpha compute future-reservations update FUTURE_RESERVATION
        [--[no-]auto-delete-auto-created-reservations]
        [--deployment-type=DEPLOYMENT_TYPE] [--description=DESCRIPTION]
        [--[no-]enable-emergent-maintenance]
        [--planning-status=PLANNING_STATUS]
        [--[no-]require-specific-reservation]
        [--reservation-name=RESERVATION_NAME]
        [--scheduling-type=SCHEDULING_TYPE] [--total-count=TOTAL_COUNT]
        [--zone=ZONE]
        [--auto-created-reservations-delete-time=AUTO_CREATED_RESERVATIONS_DELETE_TIME | --auto-created-reservations-duration=AUTO_CREATED_RESERVATIONS_DURATION]
        [--clear-name-prefix | --name-prefix=NAME_PREFIX]
        [--clear-share-settings
          | --share-setting=SHARE_SETTING --share-with=PROJECT,[PROJECT,...]]
        [--commitment-name=COMMITMENT_NAME --commitment-plan=COMMITMENT_PLAN
          --previous-commitment-terms=PREVIOUS_COMMITMENT_TERMS]
        [--machine-type=MACHINE_TYPE
          --maintenance-interval=MAINTENANCE_INTERVAL
          --min-cpu-platform=MIN_CPU_PLATFORM
          --accelerator=[count=COUNT],[type=TYPE]
          | --clear-accelerator --clear-local-ssd
          | --local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]]
        [--start-time=START_TIME --duration=DURATION | --end-time=END_TIME]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute future-reservations cancel` | `FUTURE_RESERVATION` | POSITIONAL ARGUMENTS | ID of the future reservation or fully qualified identifier for the future reservation. |
| `gcloud compute future-reservations cancel` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute future-reservations cancel` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute future-reservations create` | `FUTURE_RESERVATION` | POSITIONAL ARGUMENTS | Name of the future reservation to create. |
| `gcloud compute future-reservations create` | `--[no-]auto-delete-auto-created-reservations` | REQUIRED FLAGS | If specified, the auto-created reservations for a future reservation are deleted at the end time (default) or at a specified delete time. |
| `gcloud compute future-reservations create` | `--source-instance-template=SOURCE_INSTANCE_TEMPLATE` | REQUIRED FLAGS | The url of the instance template that will be used to populate the fields of the reservation. |
| `gcloud compute future-reservations create` | `--machine-type=MACHINE_TYPE` | REQUIRED FLAGS | The predefined or custom machine type that you want to reserve. |
| `gcloud compute future-reservations create` | `--accelerator=[count=COUNT],[type=TYPE]` | REQUIRED FLAGS | Manage the configuration of the type and number of accelerator cards attached. count The number of accelerators to attach to each instance in the reservation. type The specific type (e.g. nvidia-tesla-k80 for nVidia Tesla K80) of accelerator to attach to instances in the reservation. |
| `gcloud compute future-reservations create` | `--local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]` | REQUIRED FLAGS | Manage the size and the interface of local SSD to use. |
| `gcloud compute future-reservations create` | `--min-cpu-platform=MIN_CPU_PLATFORM` | REQUIRED FLAGS | Optional minimum CPU platform of the reservation to create. |
| `gcloud compute future-reservations create` | `--tpu-version=TPU_VERSION` | REQUIRED FLAGS | The version of Cloud TPU to reserve. |
| `gcloud compute future-reservations create` | `--chip-count=CHIP_COUNT` | REQUIRED FLAGS | Exact number of accelerator chips (such as GPUs or TPUs) to allocate for the future reservation. |
| `gcloud compute future-reservations create` | `--workload-type=WORKLOAD_TYPE` | REQUIRED FLAGS | The workload type of the TPU reservation. |
| `gcloud compute future-reservations create` | `--start-time=START_TIME` | REQUIRED FLAGS | Start time of the Future Reservation. |
| `gcloud compute future-reservations create` | `--duration=DURATION` | REQUIRED FLAGS | Alternate way of specifying time in the number of seconds to terminate capacity request relative to the start time of a request. |
| `gcloud compute future-reservations create` | `--end-time=END_TIME` | REQUIRED FLAGS | End time of the Future Reservation. |
| `gcloud compute future-reservations create` | `--deployment-type=DEPLOYMENT_TYPE` | OPTIONAL FLAGS | The deployment type for the reserved capacity. |
| `gcloud compute future-reservations create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional description of the future reservation to create. |
| `gcloud compute future-reservations create` | `--name-prefix=NAME_PREFIX` | OPTIONAL FLAGS | A name prefix for the auto-created reservations when capacity is delivered at the start time. |
| `gcloud compute future-reservations create` | `--planning-status=PLANNING_STATUS` | OPTIONAL FLAGS | The planning status of the future reservation. |
| `gcloud compute future-reservations create` | `--[no-]require-specific-reservation` | OPTIONAL FLAGS | Indicate whether the auto-created reservations can be consumed by VMs with "any reservation" defined. |
| `gcloud compute future-reservations create` | `--reservation-mode=RESERVATION_MODE` | OPTIONAL FLAGS | The mode of the reservation. |
| `gcloud compute future-reservations create` | `--reservation-name=RESERVATION_NAME` | OPTIONAL FLAGS | Name of reservations where the capacity is provisioned at the time of delivery of future reservations. |
| `gcloud compute future-reservations create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | Resource manager tags to be bound to the future reservation. |
| `gcloud compute future-reservations create` | `--scheduling-type=SCHEDULING_TYPE` | OPTIONAL FLAGS | Maintenance for the reserved capacity. |
| `gcloud compute future-reservations create` | `--total-count=TOTAL_COUNT` | OPTIONAL FLAGS | The total number of instances for which capacity assurance is requested at a future time period. |
| `gcloud compute future-reservations create` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the future reservation to create. |
| `gcloud compute future-reservations create` | `--auto-created-reservations-delete-time=AUTO_CREATED_RESERVATIONS_DELETE_TIME` | OPTIONAL FLAGS | Automatically deletes an auto-created reservations at a specific time. |
| `gcloud compute future-reservations create` | `--auto-created-reservations-duration=AUTO_CREATED_RESERVATIONS_DURATION` | OPTIONAL FLAGS | Automatically deletes an auto-created reservations after a specified number of days, hours, minutes, or seconds. |
| `gcloud compute future-reservations create` | `--commitment-name=COMMITMENT_NAME` | OPTIONAL FLAGS | Name of commitment covering the delivered reservation at the time of delivery of future reservations. |
| `gcloud compute future-reservations create` | `--commitment-plan=COMMITMENT_PLAN` | OPTIONAL FLAGS | The plan for this commitment to be created, which determines duration and discount rate. |
| `gcloud compute future-reservations create` | `--previous-commitment-terms=PREVIOUS_COMMITMENT_TERMS` | OPTIONAL FLAGS | Applicable only if future reservation will deliver to an existing reservation with a ramp plan. |
| `gcloud compute future-reservations create` | `--share-setting=SHARE_SETTING` | OPTIONAL FLAGS | Specify if this future reservation is shared, and if so, the type of sharing. |
| `gcloud compute future-reservations create` | `--share-with=PROJECT,[PROJECT,...]` | OPTIONAL FLAGS | If this future reservation is shared, provide a comma-separated list of projects that this future reservation is shared with. |
| `gcloud compute future-reservations delete` | `FUTURE_RESERVATION` | POSITIONAL ARGUMENTS | ID of the future reservation or fully qualified identifier for the future reservation. |
| `gcloud compute future-reservations delete` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute future-reservations delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute future-reservations describe` | `FUTURE_RESERVATION` | POSITIONAL ARGUMENTS | ID of the future reservation or fully qualified identifier for the future reservation. |
| `gcloud compute future-reservations describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute future-reservations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute future-reservations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute future-reservations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute future-reservations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute future-reservations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute future-reservations update` | `FUTURE_RESERVATION` | POSITIONAL ARGUMENTS | Name of the future reservation to update. |
| `gcloud compute future-reservations update` | `--[no-]auto-delete-auto-created-reservations` | FLAGS | If specified, the auto-created reservations for a future reservation are deleted at the end time (default) or at a specified delete time. |
| `gcloud compute future-reservations update` | `--deployment-type=DEPLOYMENT_TYPE` | FLAGS | The deployment type for the reserved capacity. |
| `gcloud compute future-reservations update` | `--description=DESCRIPTION` | FLAGS | An optional description of the future reservation to create. |
| `gcloud compute future-reservations update` | `--[no-]enable-emergent-maintenance` | FLAGS | Emergent maintenance flag for the reservation, which enrolls all the underlying vms, hosts and SB infrastructure to receive emergent maintenance notifications in advance. |
| `gcloud compute future-reservations update` | `--planning-status=PLANNING_STATUS` | FLAGS | The planning status of the future reservation. |
| `gcloud compute future-reservations update` | `--[no-]require-specific-reservation` | FLAGS | Indicate whether the auto-created reservations can be consumed by VMs with "any reservation" defined. |
| `gcloud compute future-reservations update` | `--reservation-name=RESERVATION_NAME` | FLAGS | Name of reservations where the capacity is provisioned at the time of delivery of future reservations. |
| `gcloud compute future-reservations update` | `--scheduling-type=SCHEDULING_TYPE` | FLAGS | Maintenance for the reserved capacity. |
| `gcloud compute future-reservations update` | `--total-count=TOTAL_COUNT` | FLAGS | The total number of instances for which capacity assurance is requested at a future time period. |
| `gcloud compute future-reservations update` | `--zone=ZONE` | FLAGS | Zone of the future reservation to update. |
| `gcloud compute future-reservations update` | `--auto-created-reservations-delete-time=AUTO_CREATED_RESERVATIONS_DELETE_TIME` | FLAGS | Automatically deletes an auto-created reservations at a specific time. |
| `gcloud compute future-reservations update` | `--auto-created-reservations-duration=AUTO_CREATED_RESERVATIONS_DURATION` | FLAGS | Automatically deletes an auto-created reservations after a specified number of days, hours, minutes, or seconds. |
| `gcloud compute future-reservations update` | `--clear-name-prefix` | FLAGS | Clears the name prefix for the system generated reservations. |
| `gcloud compute future-reservations update` | `--name-prefix=NAME_PREFIX` | FLAGS | A name prefix for the auto-created reservations when capacity is delivered at the start time. |
| `gcloud compute future-reservations update` | `--clear-share-settings` | FLAGS | Clear share settings on future reservation. |
| `gcloud compute future-reservations update` | `--share-setting=SHARE_SETTING` | FLAGS | Specify if this future reservation is shared, and if so, the type of sharing. |
| `gcloud compute future-reservations update` | `--share-with=PROJECT,[PROJECT,...]` | FLAGS | If this future reservation is shared, provide a comma-separated list of projects that this future reservation is shared with. |
| `gcloud compute future-reservations update` | `--commitment-name=COMMITMENT_NAME` | FLAGS | Name of commitment covering the delivered reservation at the time of delivery of future reservations. |
| `gcloud compute future-reservations update` | `--commitment-plan=COMMITMENT_PLAN` | FLAGS | The plan for this commitment to be created, which determines duration and discount rate. |
| `gcloud compute future-reservations update` | `--previous-commitment-terms=PREVIOUS_COMMITMENT_TERMS` | FLAGS | Applicable only if future reservation will deliver to an existing reservation with a ramp plan. |
| `gcloud compute future-reservations update` | `--machine-type=MACHINE_TYPE` | FLAGS | The predefined or custom machine type that you want to reserve. |
| `gcloud compute future-reservations update` | `--min-cpu-platform=MIN_CPU_PLATFORM` | FLAGS | Optional minimum CPU platform of the reservation to create. |
| `gcloud compute future-reservations update` | `--accelerator=[count=COUNT],[type=TYPE]` | FLAGS | Manage the configuration of the type and number of accelerator cards attached. count The number of accelerators to attach to each instance in the reservation. type The specific type (e.g. nvidia-tesla-k80 for nVidia Tesla K80) of accelerator to attach to instances in the reservation. |
| `gcloud compute future-reservations update` | `--clear-accelerator` | FLAGS | Remove all hardware accelerators (such as GPUs) from the future reservation. |
| `gcloud compute future-reservations update` | `--clear-local-ssd` | FLAGS | Remove all local ssd information on the future reservation. |
| `gcloud compute future-reservations update` | `--local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]` | FLAGS | Manage the size and the interface of local SSD to use. |
| `gcloud compute future-reservations update` | `--start-time=START_TIME` | FLAGS | Start time of the Future Reservation. |
| `gcloud compute future-reservations update` | `--duration=DURATION` | FLAGS | Alternate way of specifying time in the number of seconds to terminate capacity request relative to the start time of a request. |
| `gcloud compute future-reservations update` | `--end-time=END_TIME` | FLAGS | End time of the Future Reservation. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`FUTURE_RESERVATION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `list` example ("To list all Compute Engine future reservations") passes the positional argument `my-future-reservation`, but the `list` SYNOPSIS takes no positional arguments; the runnable form drops it (use `--filter` to narrow the list).
- Adapted (not in the official docs): the example inside the `--clear-accelerator` description of `update` also uses `--project=PROJECT_ID`, and a placeholder for the existing resource (`FUTURE_RESERVATION`); replace them with your values.
- Note on the help text: the `--chip-count` description says "such as GPUs or TPUs", but the SYNOPSIS puts `--chip-count` in the `--tpu-version` group; GPUs are specified with `--accelerator`.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the example in the `--chip-count` description of `create` leaves out flags that the SYNOPSIS requires; the runnable form adds them (with placeholders) and `--project=PROJECT_ID`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/future-reservations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
