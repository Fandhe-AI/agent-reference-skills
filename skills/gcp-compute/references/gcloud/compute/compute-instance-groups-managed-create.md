---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/create
---

# gcloud compute instance-groups managed create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the resource URL in the `--workload-policy` description names the project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed create - create a Compute Engine
        managed instance group

SYNOPSIS
    gcloud compute instance-groups managed create NAME --size=SIZE
        --template=TEMPLATE
        [--action-on-vm-failed-health-check=ACTION_ON_FAILED_HEALTH_CHECK]
        [--base-instance-name=BASE_INSTANCE_NAME]
        [--default-action-on-vm-failure=ACTION_ON_VM_FAILURE]
        [--description=DESCRIPTION] [--[no-]force-update-on-repair]
        [--initial-delay=INITIAL_DELAY] [--list-managed-instances-results=MODE]
        [--on-repair-allow-changing-zone=ON_REPAIR_ALLOW_CHANGING_ZONE]
        [--stopped-size=STOPPED_SIZE] [--suspended-size=SUSPENDED_SIZE]
        [--target-pool=[TARGET_POOL,...]]
        [--target-size-policy-mode=TARGET_SIZE_POLICY_MODE]
        [--workload-policy=WORKLOAD_POLICY] [--zones=ZONE,[ZONE,...]]
        [--health-check=HEALTH_CHECK | --http-health-check=HTTP_HEALTH_CHECK
          | --https-health-check=HTTPS_HEALTH_CHECK]
        [--instance-flexibility-policy=[INSTANCE_FLEXIBILITY_POLICY,...]
          | --instance-selection=name=NAME,machine-type=MACHINE_TYPE[,
          machine-type=MACHINE_TYPE...][,
          rank=RANK][,min-cpu-platform=MIN_CPU_PLATFORM]
          --instance-selection-machine-types=[MACHINE_TYPE,...]]
        [--instance-redistribution-type=TYPE --target-distribution-shape=SHAPE]
        [--region=REGION | --zone=ZONE]
        [--standby-policy-initial-delay=STANDBY_POLICY_INITIAL_DELAY
          --standby-policy-mode=STANDBY_POLICY_MODE]
        [--stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME]
          --stateful-external-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
          --stateful-internal-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--update-policy-max-surge=MAX_SURGE
          --update-policy-max-unavailable=MAX_UNAVAILABLE
          --update-policy-minimal-action=UPDATE_POLICY_MINIMAL_ACTION
          --update-policy-most-disruptive-action=UPDATE_POLICY_MOST_DISRUPTIVE_ACTION --update-policy-replacement-method=UPDATE_POLICY_REPLACEMENT_METHOD --update-policy-type=UPDATE_TYPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed create creates a Compute Engine
    managed instance group.

EXAMPLES
    Running:

        $ gcloud compute instance-groups managed create \
        example-managed-instance-group --zone=us-central1-a \
        --template=example-global-instance-template --size=1 \
        --project=PROJECT_ID

    will create a managed instance group called
    'example-managed-instance-group' in the us-central1-a zone with a global
    instance template resource 'example-global-instance-template'.

    To use a regional instance template, specify the full or partial URL of the
    template.

    Running:

        $ gcloud compute instance-groups managed create \
        example-managed-instance-group --zone=us-central1-a \
        --template=projects/PROJECT_ID/regions/us-central1/instanceTemplates/example-regional-instance-template --size=1 \
        --project=PROJECT_ID

    will create a managed instance group called
    'example-managed-instance-group' in the us-central1-a zone with a regional
    instance template resource 'example-regional-instance-template'.

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to create.

REQUIRED FLAGS
     --size=SIZE
        Initial number of instances you want in this group.

     --template=TEMPLATE
        Specifies the instance template to use when creating new instances. An
        instance template is either a global or regional resource.

OPTIONAL FLAGS
     --action-on-vm-failed-health-check=ACTION_ON_FAILED_HEALTH_CHECK
        Specifies the action that a MIG performs on an unhealthy VM. A VM is
        marked as unhealthy when the application running on that VM fails a
        health check. By default, the value of the flag is set to
        default-action. ACTION_ON_FAILED_HEALTH_CHECK must be one of:

         default-action
            (Default) MIG uses the same action configured for the
            defaultActionOnFailure field.
         do-nothing
            MIG does not repair an unhealthy VM.
         repair
            MIG automatically repairs an unhealthy VM by recreating it.

     --base-instance-name=BASE_INSTANCE_NAME
        Base name to use for the Compute Engine instances that will be created
        with the managed instance group. If not provided base instance name
        will be the prefix of instance group name.

     --default-action-on-vm-failure=ACTION_ON_VM_FAILURE
        Specifies the action that a MIG performs on a failed VM. If the value
        of the onFailedHealthCheck field is DEFAULT_ACTION, then the same
        action also applies to the VMs on which your application fails a health
        check. By default, the value of the flag is set to repair.
        ACTION_ON_VM_FAILURE must be one of:

         repair
            (Default) MIG automatically repairs a failed VM by recreating it.
         do-nothing
            MIG does not repair a failed VM.

     --description=DESCRIPTION
        An optional description for this group.

     --[no-]force-update-on-repair
        Specifies whether to apply the group's latest configuration when
        repairing a VM. If you updated the group's instance template or
        per-instance configurations after the VM was created, then these
        changes are applied when VM is repaired. If this flag is disabled with
        -no-force-update-on-repair, then updates are applied in accordance with
        the group's update policy type. By default, this flag is disabled. Use
        --force-update-on-repair to enable and --no-force-update-on-repair to
        disable.

     --initial-delay=INITIAL_DELAY
        Specifies the number of seconds that a new VM takes to initialize and
        run its startup script. During a VM's initial delay period, the MIG
        ignores unsuccessful health checks because the VM might be in the
        startup process. This prevents the MIG from prematurely recreating a
        VM. If the health check receives a healthy response during the initial
        delay, it indicates that the startup process is complete and the VM is
        ready. The value of initial delay must be between 0 and 3600 seconds.
        The default value is 0. See $ gcloud topic datetimes for information on
        duration formats.

     --list-managed-instances-results=MODE
        Pagination behavior for the managed instance group's
        listManagedInstances API method. This setting governs only the
        underlying API response and does not affect gcloud CLI or Google Cloud
        console instance listing behavior. Default is pageless. MODE must be
        one of:

         pageless
            Pagination is disabled for the group's listManagedInstances API
            method. maxResults and pageToken query parameters are ignored and
            all instances are returned in a single response.
         paginated
            Pagination is enabled for the group's listManagedInstances API
            method. maxResults and pageToken query parameters are respected.

     --on-repair-allow-changing-zone=ON_REPAIR_ALLOW_CHANGING_ZONE
        Specifies whether the MIG can change a VM's zone during a repair.
        ON_REPAIR_ALLOW_CHANGING_ZONE must be one of:

         no
            (Default) MIG cannot change a VM's zone during a repair.
         yes
            MIG can select a different zone for the VM during a repair.

     --stopped-size=STOPPED_SIZE
        Specifies the target size of stopped VMs in the group.

     --suspended-size=SUSPENDED_SIZE
        Specifies the target size of suspended VMs in the group.

     --target-pool=[TARGET_POOL,...]
        Specifies any target pools you want the instances of this managed
        instance group to be part of.

     --target-size-policy-mode=TARGET_SIZE_POLICY_MODE
        Specifies the mode in which the MIG creates VMs in the group.
        TARGET_SIZE_POLICY_MODE must be one of:

         bulk
            MIG creates VMs all at once. If the MIG cannot create any VM to
            meet the specified ``size``, then the MIG waits until the resources
            become available to create all VMs.
         individual
            (Default) MIG creates VMs individually. If the MIG cannot create
            all VMs to meet the specified ``size``, then it creates VMs for
            which resources are available and continues to attempt to create
            the remaining ones until the target size is met.

     --workload-policy=WORKLOAD_POLICY
        Full or partial URL of a resource policy containing the workload
        configuration for the managed instance group. This value must be
        provided as a string, formatted as either a complete API endpoint URI
        (for example,
        https://compute.googleapis.com/compute/v1/projects/PROJECT_ID/regions/us-central1/resourcePolicies/my-policy)
        or a relative resource path (for example,
        regions/us-central1/resourcePolicies/my-policy).

     --zones=ZONE,[ZONE,...]
        If this flag is specified a regional managed instance group will be
        created. The managed instance group will be in the same region as
        specified zones and will spread instances in it between specified
        zones.

        All zones must belong to the same region. You may specify --region flag
        but it must be the region to which zones belong. This flag is mutually
        exclusive with --zone flag.

     At most one of these can be specified:

       --health-check=HEALTH_CHECK
          Name of the health check to operate on.

       --http-health-check=HTTP_HEALTH_CHECK
          (DEPRECATED) HTTP health check object used for autohealing instances
          in this group.

          HttpHealthCheck is deprecated. Use --health-check instead.

       --https-health-check=HTTPS_HEALTH_CHECK
          (DEPRECATED) HTTPS health check object used for autohealing instances
          in this group.

          HttpsHealthCheck is deprecated. Use --health-check instead.

     At most one of these can be specified:

       --instance-flexibility-policy=[INSTANCE_FLEXIBILITY_POLICY,...]
          Instance flexibility configuration containing the named selections of
          machine types with optional ranks. This flag can contain multiple
          instance selections. Use this flag to specify additional instance
          overrides, such as minimum CPU platform and disks. For example,
          --instance-flexibility-policy={"instanceSelections":{"instance-selection-1":{"rank":1,"machineTypes":["e2-standard-8","n1-standard-1"],"minCpuPlatform":"MIN_CPU_PLATFORM"
          ,"disks":[{"deviceName":"disk-name","boot":true}]},{"instance-selection-2":{"rank":2,"machineTypes":["n1-standard-2"]}}}}

          Instead of --instance-flexibility-policy flag, you can also use one
          of the following flags to specify instance selections.

       Or at least one of these can be specified:

         --instance-selection=name=NAME,machine-type=MACHINE_TYPE[,machine-type=MACHINE_TYPE...][,rank=RANK][,min-cpu-platform=MIN_CPU_PLATFORM]
            Named selection of machine types with optional rank. Repeat this
            flag for each selection of instances. You can use this flag for
            overriding minimum CPU platform but not disks. For example,
            --instance-selection="name=instance-selection-1,machine-type=e2-standard-8,machine-type=t2d-standard-8,rank=0,min-cpu-platform=MIN_CPU_PLATFORM"

         --instance-selection-machine-types=[MACHINE_TYPE,...]
            A single selection of machine types. If not provided, the machine
            type specified in the instance template is used.

     Parameters for setting distribution policy.

     --instance-redistribution-type=TYPE
        Specifies the type of the instance redistribution policy. An instance
        redistribution type lets you enable or disable automatic instance
        redistribution across zones to meet the group's target distribution
        shape.

        An instance redistribution type can be specified only for a
        non-autoscaled regional managed instance group. By default it is set to
        proactive.

        TYPE must be one of:

         none
            The managed instance group does not redistribute instances across
            zones.
         proactive
            The managed instance group proactively redistributes instances to
            meet its target distribution.

     --target-distribution-shape=SHAPE
        Specifies how a regional managed instance group distributes its
        instances across zones within the region. The default shape is even.
        SHAPE must be one of:

         any
            The group picks zones for creating VM instances to fulfill the
            requested number of VMs within present resource constraints and to
            maximize utilization of unused zonal reservations. Recommended for
            batch workloads that do not require high availability.
         any-single-zone
            The group schedules all instances within a single zone. The zone is
            chosen based on hardware support, current resources availability,
            and matching reservations. The group might not be able to create
            the requested number of VMs in case of zonal resource availability
            constraints. Recommended for workloads requiring extensive
            communication between VMs.
         balanced
            The group prioritizes acquisition of resources, scheduling VMs in
            zones where resources are available while distributing VMs as
            evenly as possible across selected zones to minimize the impact of
            zonal failure. Recommended for highly available serving or batch
            workloads that do not require autoscaling.
         even
            The group schedules VM instance creation and deletion to achieve
            and maintain an even number of managed instances across the
            selected zones. The distribution is even when the number of managed
            instances does not differ by more than 1 between any two zones.
            Recommended for highly available serving workloads.

     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to create. If not specified, you
          might be prompted to select a region (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          If you specify --zones flag this flag must be unspecified or specify
          the region to which the zones you listed belong.

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to create. If not specified, you
          might be prompted to select a zone (interactive mode only).

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          Overrides the default compute/zone property value for this command
          invocation.

     Parameters for setting standby policy.

     --standby-policy-initial-delay=STANDBY_POLICY_INITIAL_DELAY
        Number of seconds that the managed instance group (MIG) waits before
        suspending or stopping a VM instance. This initial delay gives
        initialization scripts time to prepare the VM instance for a quick
        scale-out before transitioning into a standby state.

     --standby-policy-mode=STANDBY_POLICY_MODE
        Defines how a managed instance group (MIG) resumes or starts VM
        instances from a standby pool when the group scales out. Default is
        manual. STANDBY_POLICY_MODE must be one of:

         manual
            MIG does not automatically resume or start VMs in the standby pool
            when the group scales out.
         scale-out-pool
            MIG automatically resumes or starts VMs in the standby pool when
            the group scales out, and replenishes the standby pool afterwards.

     Stateful policy settings for the managed instance group.

     --stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME]
        Disks considered stateful by the instance group. Managed instance
        groups preserve and reattach stateful disks on VM autohealing, update,
        and recreate events.

        Use this argument multiple times to attach more disks.

         device-name
            (Required) Device name of the disk to mark stateful.

         auto-delete
            (Optional) Specifies the auto deletion policy of the stateful disk.
            The following options are available:
            + never: (Default) Never delete this disk. Instead, detach the
              disk when its instance is deleted.
            + on-permanent-instance-deletion: Delete the stateful disk when
              the instance that it's attached to is permanently deleted from
              the group; for example, when the instance is deleted manually or
              when the group size is decreased.

     --stateful-external-ip=[enabled],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
        External IPs considered stateful by the instance group. Managed
        instance groups preserve stateful IPs on VM autohealing, update, and
        recreate events.

        Use this argument multiple times to make more external IPs stateful.

        At least one of the following is required:

         enabled
            Marks the IP address as stateful. The network interface named nic0
            is assumed by default when interface-name is not specified. This
            flag can be omitted when interface-name is provided explicitly.

         interface-name
            Marks the IP address from this network interface as stateful. This
            flag can be omitted when enabled is provided.

            Additional arguments:

         auto-delete
            (Optional) Prescribes what should happen to an associated static
            Address resource when a VM instance is permanently deleted.
            Regardless of the value of the delete rule, stateful IP addresses
            are always preserved on instance autohealing, update, and
            recreation operations. The following options are available:
            + never: (Default) Never delete the static IP address. Instead,
              unassign the address when its instance is permanently deleted and
              keep the address reserved.
            + on-permanent-instance-deletion: Delete the static IP address
              reservation when the instance that it's assigned to is
              permanently deleted from the instance group; for example, when
              the instance is deleted manually or when the group size is
              decreased.

     --stateful-internal-ip=[enabled],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
        Internal IPs considered stateful by the instance group. Managed
        instance groups preserve stateful IPs on VM autohealing, update, and
        recreate events.

        Use this argument multiple times to make more internal IPs stateful.

        At least one of the following is required:

         enabled
            Marks the IP address as stateful. The network interface named nic0
            is assumed by default when interface-name is not specified. This
            flag can be omitted when interface-name is provided explicitly.

         interface-name
            Marks the IP address from this network interface as stateful. This
            flag can be omitted when enabled is provided.

            Additional arguments:

         auto-delete
            (Optional) Prescribes what should happen to an associated static
            Address resource when a VM instance is permanently deleted.
            Regardless of the value of the delete rule, stateful IP addresses
            are always preserved on instance autohealing, update, and
            recreation operations. The following options are available:
            + never: (Default) Never delete the static IP address. Instead,
              unassign the address when its instance is permanently deleted and
              keep the address reserved.
            + on-permanent-instance-deletion: Delete the static IP address
              reservation when the instance that it's assigned to is
              permanently deleted from the instance group; for example, when
              the instance is deleted manually or when the group size is
              decreased.

     Parameters for setting update policy for this managed instance group.

     --update-policy-max-surge=MAX_SURGE
        Maximum number of additional VM instances that can be temporarily
        created above the managed instance group's target size during an update
        process. This value can be specified either as a fixed integer
        representing an exact number of VM instances (for example, 5) or as a
        percentage string relative to the group's target size (for example,
        10%). When using a percentage, the % symbol must be explicitly
        included. Specifying this surge capacity ensures that the group
        maintains availability during a rolling update by spinning up new
        instances before terminating out-of-date ones.

     --update-policy-max-unavailable=MAX_UNAVAILABLE
        Maximum number of VM instances that can be unavailable during the
        update process. Express this value as either a fixed integer
        representing the exact count (for example, 5) or as a percentage string
        relative to the managed instance group's target size (for example,
        10%). This value defaults to the number of zones in which the managed
        instance group operates.

     --update-policy-minimal-action=UPDATE_POLICY_MINIMAL_ACTION
        Use this flag to minimize disruption as much as possible or to apply a
        more disruptive action than is strictly necessary. The MIG performs at
        least this action on each VM while updating. If the update requires a
        more disruptive action than the one specified here, then the more
        disruptive action is performed. UPDATE_POLICY_MINIMAL_ACTION must be
        one of:

         none
            No action
         refresh
            Apply the new configuration without stopping VMs, if possible. For
            example, use ``refresh`` to apply changes that only affect metadata
            or additional disks.
         restart
            Apply the new configuration without replacing VMs, if possible. For
            example, stopping VMs and starting them again is sufficient to
            apply changes to machine type.
         replace
            Replace old VMs according to the --update-policy-replacement-method
            flag.

     --update-policy-most-disruptive-action=UPDATE_POLICY_MOST_DISRUPTIVE_ACTION
        Use this flag to prevent an update if it requires more disruption than
        you can afford. At most, the MIG performs the specified action on each
        VM while updating. If the update requires a more disruptive action than
        the one specified here, then the update fails and no changes are made.
        UPDATE_POLICY_MOST_DISRUPTIVE_ACTION must be one of:

         none
            No action
         refresh
            Apply the new configuration without stopping VMs, if possible. For
            example, use ``refresh`` to apply changes that only affect metadata
            or additional disks.
         restart
            Apply the new configuration without replacing VMs, if possible. For
            example, stopping VMs and starting them again is sufficient to
            apply changes to machine type.
         replace
            Replace old VMs according to the --update-policy-replacement-method
            flag.

     --update-policy-replacement-method=UPDATE_POLICY_REPLACEMENT_METHOD
        Replacement method used to update VM instances during a managed
        instance group rolling update. UPDATE_POLICY_REPLACEMENT_METHOD must be
        one of:

         recreate
            Recreate VMs and preserve the VM names. The VM IDs and creation
            timestamps might change.
         substitute
            Delete old VMs and create VMs with new names.

     --update-policy-type=UPDATE_TYPE
        Specifies the type of update process. You can specify either
        ``proactive`` so that the managed instance group proactively executes
        actions in order to bring VMs to their target versions or
        ``opportunistic`` so that no action is proactively executed but the
        update will be performed as part of other actions. UPDATE_TYPE must be
        one of:

         opportunistic
            Do not proactively replace VMs. Create new VMs and delete old ones
            on resizes of the group and when you target specific VMs to be
            updated or recreated.
         proactive
            Replace VMs proactively.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instance-groups managed create

        $ gcloud beta compute instance-groups managed create
```

### gcloud beta compute instance-groups managed create

```text
NAME
    gcloud beta compute instance-groups managed create - create a Compute
        Engine managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed create NAME --size=SIZE
        --template=TEMPLATE
        [--action-on-vm-failed-health-check=ACTION_ON_FAILED_HEALTH_CHECK]
        [--base-instance-name=BASE_INSTANCE_NAME]
        [--default-action-on-vm-failure=ACTION_ON_VM_FAILURE]
        [--description=DESCRIPTION] [--[no-]force-update-on-repair]
        [--initial-delay=INITIAL_DELAY] [--list-managed-instances-results=MODE]
        [--on-repair-allow-changing-zone=ON_REPAIR_ALLOW_CHANGING_ZONE]
        [--resource-manager-tags=[KEY=VALUE,...]] [--stopped-size=STOPPED_SIZE]
        [--suspended-size=SUSPENDED_SIZE] [--target-pool=[TARGET_POOL,...]]
        [--target-size-policy-mode=TARGET_SIZE_POLICY_MODE]
        [--workload-policy=WORKLOAD_POLICY] [--zones=ZONE,[ZONE,...]]
        [--health-check=HEALTH_CHECK | --http-health-check=HTTP_HEALTH_CHECK
          | --https-health-check=HTTPS_HEALTH_CHECK]
        [--instance-flexibility-policy=[INSTANCE_FLEXIBILITY_POLICY,...]
          | --instance-selection=name=NAME,machine-type=MACHINE_TYPE[,
          machine-type=MACHINE_TYPE...][,
          rank=RANK][,min-cpu-platform=MIN_CPU_PLATFORM]
          --instance-selection-machine-types=[MACHINE_TYPE,...]]
        [--instance-redistribution-type=TYPE --target-distribution-shape=SHAPE]
        [--region=REGION | --zone=ZONE]
        [--standby-policy-initial-delay=STANDBY_POLICY_INITIAL_DELAY
          --standby-policy-mode=STANDBY_POLICY_MODE]
        [--stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME]
          --stateful-external-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
          --stateful-internal-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--update-policy-max-surge=MAX_SURGE
          --update-policy-max-unavailable=MAX_UNAVAILABLE
          --update-policy-min-ready=MIN_READY
          --update-policy-replacement-method=UPDATE_POLICY_REPLACEMENT_METHOD
          --update-policy-type=UPDATE_TYPE
          --update-policy-allowed-actions=ACTION,[ACTION,...]
          | --update-policy-minimal-action=UPDATE_POLICY_MINIMAL_ACTION
          --update-policy-most-disruptive-action=UPDATE_POLICY_MOST_DISRUPTIVE_ACTION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed create

```text
NAME
    gcloud alpha compute instance-groups managed create - create a Compute
        Engine managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed create NAME --size=SIZE
        --template=TEMPLATE
        [--action-on-vm-failed-health-check=ACTION_ON_FAILED_HEALTH_CHECK]
        [--base-instance-name=BASE_INSTANCE_NAME]
        [--default-action-on-vm-failure=ACTION_ON_VM_FAILURE]
        [--description=DESCRIPTION] [--[no-]force-update-on-repair]
        [--initial-delay=INITIAL_DELAY] [--list-managed-instances-results=MODE]
        [--on-repair-allow-changing-zone=ON_REPAIR_ALLOW_CHANGING_ZONE]
        [--resource-manager-tags=[KEY=VALUE,...]] [--stopped-size=STOPPED_SIZE]
        [--suspended-size=SUSPENDED_SIZE] [--target-pool=[TARGET_POOL,...]]
        [--target-size-policy-mode=TARGET_SIZE_POLICY_MODE]
        [--workload-policy=WORKLOAD_POLICY] [--zones=ZONE,[ZONE,...]]
        [--health-check=HEALTH_CHECK | --http-health-check=HTTP_HEALTH_CHECK
          | --https-health-check=HTTPS_HEALTH_CHECK]
        [--instance-flexibility-policy=[INSTANCE_FLEXIBILITY_POLICY,...]
          | --instance-selection=name=NAME,machine-type=MACHINE_TYPE[,
          machine-type=MACHINE_TYPE...][,
          rank=RANK][,min-cpu-platform=MIN_CPU_PLATFORM]
          --instance-selection-machine-types=[MACHINE_TYPE,...]]
        [--instance-redistribution-type=TYPE --target-distribution-shape=SHAPE]
        [--region=REGION | --zone=ZONE]
        [--standby-policy-initial-delay=STANDBY_POLICY_INITIAL_DELAY
          --standby-policy-mode=STANDBY_POLICY_MODE]
        [--stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME]
          --stateful-external-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
          --stateful-internal-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--update-policy-max-surge=MAX_SURGE
          --update-policy-max-unavailable=MAX_UNAVAILABLE
          --update-policy-min-ready=MIN_READY
          --update-policy-replacement-method=UPDATE_POLICY_REPLACEMENT_METHOD
          --update-policy-type=UPDATE_TYPE
          --update-policy-allowed-actions=ACTION,[ACTION,...]
          | --update-policy-minimal-action=UPDATE_POLICY_MINIMAL_ACTION
          --update-policy-most-disruptive-action=UPDATE_POLICY_MOST_DISRUPTIVE_ACTION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed create` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to create. |
| `gcloud compute instance-groups managed create` | `--size=SIZE` | REQUIRED FLAGS | Initial number of instances you want in this group. |
| `gcloud compute instance-groups managed create` | `--template=TEMPLATE` | REQUIRED FLAGS | Specifies the instance template to use when creating new instances. |
| `gcloud compute instance-groups managed create` | `--action-on-vm-failed-health-check=ACTION_ON_FAILED_HEALTH_CHECK` | OPTIONAL FLAGS | Specifies the action that a MIG performs on an unhealthy VM. |
| `gcloud compute instance-groups managed create` | `--base-instance-name=BASE_INSTANCE_NAME` | OPTIONAL FLAGS | Base name to use for the Compute Engine instances that will be created with the managed instance group. |
| `gcloud compute instance-groups managed create` | `--default-action-on-vm-failure=ACTION_ON_VM_FAILURE` | OPTIONAL FLAGS | Specifies the action that a MIG performs on a failed VM. |
| `gcloud compute instance-groups managed create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional description for this group. |
| `gcloud compute instance-groups managed create` | `--[no-]force-update-on-repair` | OPTIONAL FLAGS | Specifies whether to apply the group's latest configuration when repairing a VM. |
| `gcloud compute instance-groups managed create` | `--initial-delay=INITIAL_DELAY` | OPTIONAL FLAGS | Specifies the number of seconds that a new VM takes to initialize and run its startup script. |
| `gcloud compute instance-groups managed create` | `--list-managed-instances-results=MODE` | OPTIONAL FLAGS | Pagination behavior for the managed instance group's listManagedInstances API method. |
| `gcloud compute instance-groups managed create` | `--on-repair-allow-changing-zone=ON_REPAIR_ALLOW_CHANGING_ZONE` | OPTIONAL FLAGS | Specifies whether the MIG can change a VM's zone during a repair. |
| `gcloud compute instance-groups managed create` | `--stopped-size=STOPPED_SIZE` | OPTIONAL FLAGS | Specifies the target size of stopped VMs in the group. |
| `gcloud compute instance-groups managed create` | `--suspended-size=SUSPENDED_SIZE` | OPTIONAL FLAGS | Specifies the target size of suspended VMs in the group. |
| `gcloud compute instance-groups managed create` | `--target-pool=[TARGET_POOL,...]` | OPTIONAL FLAGS | Specifies any target pools you want the instances of this managed instance group to be part of. |
| `gcloud compute instance-groups managed create` | `--target-size-policy-mode=TARGET_SIZE_POLICY_MODE` | OPTIONAL FLAGS | Specifies the mode in which the MIG creates VMs in the group. |
| `gcloud compute instance-groups managed create` | `--workload-policy=WORKLOAD_POLICY` | OPTIONAL FLAGS | Full or partial URL of a resource policy containing the workload configuration for the managed instance group. |
| `gcloud compute instance-groups managed create` | `--zones=ZONE,[ZONE,...]` | OPTIONAL FLAGS | If this flag is specified a regional managed instance group will be created. |
| `gcloud compute instance-groups managed create` | `--health-check=HEALTH_CHECK` | OPTIONAL FLAGS | Name of the health check to operate on. |
| `gcloud compute instance-groups managed create` | `--http-health-check=HTTP_HEALTH_CHECK` | OPTIONAL FLAGS | (DEPRECATED) HTTP health check object used for autohealing instances in this group. |
| `gcloud compute instance-groups managed create` | `--https-health-check=HTTPS_HEALTH_CHECK` | OPTIONAL FLAGS | (DEPRECATED) HTTPS health check object used for autohealing instances in this group. |
| `gcloud compute instance-groups managed create` | `--instance-flexibility-policy=[INSTANCE_FLEXIBILITY_POLICY,...]` | OPTIONAL FLAGS | Instance flexibility configuration containing the named selections of machine types with optional ranks. |
| `gcloud compute instance-groups managed create` | `--instance-selection=name=NAME,machine-type=MACHINE_TYPE[,machine-type=MACHINE_TYPE...][,rank=RANK][,min-cpu-platform=MIN_CPU_PLATFORM]` | OPTIONAL FLAGS | Named selection of machine types with optional rank. |
| `gcloud compute instance-groups managed create` | `--instance-selection-machine-types=[MACHINE_TYPE,...]` | OPTIONAL FLAGS | A single selection of machine types. |
| `gcloud compute instance-groups managed create` | `--instance-redistribution-type=TYPE` | OPTIONAL FLAGS | Specifies the type of the instance redistribution policy. |
| `gcloud compute instance-groups managed create` | `--target-distribution-shape=SHAPE` | OPTIONAL FLAGS | Specifies how a regional managed instance group distributes its instances across zones within the region. |
| `gcloud compute instance-groups managed create` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to create. |
| `gcloud compute instance-groups managed create` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to create. |
| `gcloud compute instance-groups managed create` | `--standby-policy-initial-delay=STANDBY_POLICY_INITIAL_DELAY` | OPTIONAL FLAGS | Number of seconds that the managed instance group (MIG) waits before suspending or stopping a VM instance. |
| `gcloud compute instance-groups managed create` | `--standby-policy-mode=STANDBY_POLICY_MODE` | OPTIONAL FLAGS | Defines how a managed instance group (MIG) resumes or starts VM instances from a standby pool when the group scales out. |
| `gcloud compute instance-groups managed create` | `--stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME]` | OPTIONAL FLAGS | Disks considered stateful by the instance group. |
| `gcloud compute instance-groups managed create` | `--stateful-external-ip=[enabled],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]` | OPTIONAL FLAGS | External IPs considered stateful by the instance group. |
| `gcloud compute instance-groups managed create` | `--stateful-internal-ip=[enabled],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]` | OPTIONAL FLAGS | Internal IPs considered stateful by the instance group. |
| `gcloud compute instance-groups managed create` | `--update-policy-max-surge=MAX_SURGE` | OPTIONAL FLAGS | Maximum number of additional VM instances that can be temporarily created above the managed instance group's target size during an update process. |
| `gcloud compute instance-groups managed create` | `--update-policy-max-unavailable=MAX_UNAVAILABLE` | OPTIONAL FLAGS | Maximum number of VM instances that can be unavailable during the update process. |
| `gcloud compute instance-groups managed create` | `--update-policy-minimal-action=UPDATE_POLICY_MINIMAL_ACTION` | OPTIONAL FLAGS | Use this flag to minimize disruption as much as possible or to apply a more disruptive action than is strictly necessary. |
| `gcloud compute instance-groups managed create` | `--update-policy-most-disruptive-action=UPDATE_POLICY_MOST_DISRUPTIVE_ACTION` | OPTIONAL FLAGS | Use this flag to prevent an update if it requires more disruption than you can afford. |
| `gcloud compute instance-groups managed create` | `--update-policy-replacement-method=UPDATE_POLICY_REPLACEMENT_METHOD` | OPTIONAL FLAGS | Replacement method used to update VM instances during a managed instance group rolling update. |
| `gcloud compute instance-groups managed create` | `--update-policy-type=UPDATE_TYPE` | OPTIONAL FLAGS | Specifies the type of update process. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Corrected from the official docs: resource paths in the flag descriptions name the project `my-project`; this page writes `PROJECT_ID` there (Adapted). Replace it with your project ID.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute instance-groups managed create --http-health-check`: "HttpHealthCheck is deprecated. Use --health-check instead."; `gcloud compute instance-groups managed create --https-health-check`: "HttpsHealthCheck is deprecated. Use --health-check instead.".
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
