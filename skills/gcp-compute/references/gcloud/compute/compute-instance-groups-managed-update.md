---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/update
---

# gcloud compute instance-groups managed update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed update

```text
NAME
    gcloud compute instance-groups managed update - update a Compute Engine
        managed instance group

SYNOPSIS
    gcloud compute instance-groups managed update NAME
        [--action-on-vm-failed-health-check=ACTION_ON_FAILED_HEALTH_CHECK]
        [--default-action-on-vm-failure=ACTION_ON_VM_FAILURE]
        [--description=DESCRIPTION] [--[no-]force-update-on-repair]
        [--list-managed-instances-results=MODE]
        [--on-repair-allow-changing-zone=ON_REPAIR_ALLOW_CHANGING_ZONE]
        [--size=SIZE] [--stopped-size=STOPPED_SIZE]
        [--suspended-size=SUSPENDED_SIZE] [--template=TEMPLATE]
        [--clear-autohealing
          | --initial-delay=INITIAL_DELAY --health-check=HEALTH_CHECK
          | --http-health-check=HTTP_HEALTH_CHECK
          | --https-health-check=HTTPS_HEALTH_CHECK]
        [--instance-flexibility-policy=[INSTANCE_FLEXIBILITY_POLICY,...]
          | --instance-selection=name=NAME,machine-type=MACHINE_TYPE[,
          machine-type=MACHINE_TYPE...][,
          rank=RANK][,min-cpu-platform=MIN_CPU_PLATFORM]
          --instance-selection-machine-types=[MACHINE_TYPE,...]
          --remove-instance-selections=[INSTANCE_SELECTION_NAME,...]
          --remove-instance-selections-all]
        [--instance-redistribution-type=TYPE --target-distribution-shape=SHAPE]
        [--region=REGION | --zone=ZONE]
        [--remove-stateful-disks=DEVICE_NAME,[DEVICE_NAME,...]
          --remove-stateful-external-ips=INTERFACE_NAME,[...]
          --remove-stateful-internal-ips=INTERFACE_NAME,[...]
          --stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME]
          --stateful-external-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
          --stateful-internal-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--remove-workload-policy | --workload-policy=WORKLOAD_POLICY]
        [--standby-policy-initial-delay=STANDBY_POLICY_INITIAL_DELAY
          --standby-policy-mode=STANDBY_POLICY_MODE]
        [--update-policy-max-surge=MAX_SURGE
          --update-policy-max-unavailable=MAX_UNAVAILABLE
          --update-policy-minimal-action=UPDATE_POLICY_MINIMAL_ACTION
          --update-policy-most-disruptive-action=UPDATE_POLICY_MOST_DISRUPTIVE_ACTION --update-policy-replacement-method=UPDATE_POLICY_REPLACEMENT_METHOD --update-policy-type=UPDATE_TYPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Compute Engine managed instance group.

    gcloud compute instance-groups managed update allows you to specify or
    modify the description and group policies for an existing managed instance
    group, including the group's update policy and optional autohealing and
    stateful policies

    The group's update policy defines how an updated VM configuration is
    applied to existing VMs in the group. For more information, see [Applying
    new configurations]
    (https://cloud.google.com/compute/docs/instance-groups/updating-migs) to
    VMs in a MIG.

    A stateful policy defines which resources should be preserved across the
    group. When instances in the group are recreated, stateful resources are
    preserved. This command allows you to update stateful resources,
    specifically to add or remove stateful disks.

    When updating the autohealing policy, you can specify the health check,
    initial delay, or both. If either field is unspecified, its value won't be
    modified. If --health-check is specified, the health check monitors the
    health of your application. Whenever the health check signal for an
    instance becomes UNHEALTHY, the autohealer recreates the instance.

    If no health check exists, instance autohealing is triggered only by
    instance status: if an instance is not RUNNING, the group recreates it.

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to update.

FLAGS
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
        An optional description for this group. To clear the description, set
        the value to an empty string.

     --[no-]force-update-on-repair
        Specifies whether to apply the group's latest configuration when
        repairing a VM. If you updated the group's instance template or
        per-instance configurations after the VM was created, then these
        changes are applied when VM is repaired. If this flag is disabled with
        -no-force-update-on-repair, then updates are applied in accordance with
        the group's update policy type. By default, this flag is disabled. Use
        --force-update-on-repair to enable and --no-force-update-on-repair to
        disable.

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

     --size=SIZE
        Target number of running instances in managed instance group.

     --stopped-size=STOPPED_SIZE
        Specifies the target size of stopped VMs in the group.

     --suspended-size=SUSPENDED_SIZE
        Specifies the target size of suspended VMs in the group.

     --template=TEMPLATE
        Specifies the instance template that will replace the existing template
        used by the MIG. The MIG then uses this new template to create
        instances. Specifying the new template overrides any template versions
        that you've set for the MIG. Specify either a global or a regional
        instance template.

     At most one of these can be specified:

       --clear-autohealing
          Clears all autohealing policy fields for the managed instance group.

       Or at least one of these can be specified:

         --initial-delay=INITIAL_DELAY
            Specifies the number of seconds that a new VM takes to initialize
            and run its startup script. During a VM's initial delay period, the
            MIG ignores unsuccessful health checks because the VM might be in
            the startup process. This prevents the MIG from prematurely
            recreating a VM. If the health check receives a healthy response
            during the initial delay, it indicates that the startup process is
            complete and the VM is ready. The value of initial delay must be
            between 0 and 3600 seconds. The default value is 0. See $ gcloud
            topic datetimes for information on duration formats.

         At most one of these can be specified:

           --health-check=HEALTH_CHECK
              Name of the health check to operate on.

           --http-health-check=HTTP_HEALTH_CHECK
              (DEPRECATED) HTTP health check object used for autohealing
              instances in this group.

              HttpHealthCheck is deprecated. Use --health-check instead.

           --https-health-check=HTTPS_HEALTH_CHECK
              (DEPRECATED) HTTPS health check object used for autohealing
              instances in this group.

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

         --remove-instance-selections=[INSTANCE_SELECTION_NAME,...]
            Remove specific instance selections from the instance flexibility
            policy.

         --remove-instance-selections-all
            Remove all instance selections from the instance flexibility
            policy.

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
          Region of the managed instance group to update. If not specified, you
          might be prompted to select a region (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to update. If not specified, you
          might be prompted to select a zone (interactive mode only).

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          Overrides the default compute/zone property value for this command
          invocation.

     Stateful policy settings for the managed instance group.

     --remove-stateful-disks=DEVICE_NAME,[DEVICE_NAME,...]
        Device names of the disks whose stateful configuration should be
        removed from the managed instance group's stateful policy, provided as
        a comma-separated list. When statefulness is removed for a disk, its
        data is no longer preserved during instance recreations, auto-healing,
        or updates. This flag only modifies the group's stateful policy and
        does not immediately detach or delete the underlying disks from
        currently running instances.

     --remove-stateful-external-ips=INTERFACE_NAME,[...]
        Remove stateful configuration for the specified interfaces for external
        IPs.

     --remove-stateful-internal-ips=INTERFACE_NAME,[...]
        Remove stateful configuration for the specified interfaces for internal
        IPs.

     --stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME]
        Disks considered stateful by the instance group. Managed instance
        groups preserve and reattach stateful disks on VM autohealing, update,
        and recreate events.

        Use this argument multiple times to update more disks.

        If a stateful disk with the given device name already exists in the
        current instance configuration, its properties will be replaced by the
        newly provided ones. Otherwise, a new stateful disk definition will be
        added to the instance configuration.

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
        Managed instance groups preserve stateful IPs on VM autohealing,
        update, and recreate events.

        Use this argument multiple times to update more IPs.

        If a stateful external IP with the given interface name already exists
        in the current instance configuration, its properties are replaced by
        the newly provided ones. Otherwise, a new stateful external IP
        definition is added to the instance configuration.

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
        Managed instance groups preserve stateful IPs on VM autohealing,
        update, and recreate events.

        Use this argument multiple times to update more IPs.

        If a stateful internal IP with the given interface name already exists
        in the current instance configuration, its properties are replaced by
        the newly provided ones. Otherwise, a new stateful internal IP
        definition is added to the instance configuration.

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

     At most one of these can be specified:

       --remove-workload-policy
          Detach the currently assigned workload policy from the managed
          instance group.

       --workload-policy=WORKLOAD_POLICY
          Full or partial URL of a resource policy containing the workload
          configuration for the managed instance group. This value must be
          provided as a string, formatted as either a complete API endpoint URI
          (for example,
          https://compute.googleapis.com/compute/v1/projects/my-project/regions/us-central1/resourcePolicies/my-policy)
          or a relative resource path (for example,
          regions/us-central1/resourcePolicies/my-policy).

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

        $ gcloud alpha compute instance-groups managed update

        $ gcloud beta compute instance-groups managed update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute instance-groups managed update NAME_ID
```

### gcloud beta compute instance-groups managed update

```text
NAME
    gcloud beta compute instance-groups managed update - update a Compute
        Engine managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed update NAME
        [--action-on-vm-failed-health-check=ACTION_ON_FAILED_HEALTH_CHECK]
        [--default-action-on-vm-failure=ACTION_ON_VM_FAILURE]
        [--description=DESCRIPTION] [--[no-]force-update-on-repair]
        [--list-managed-instances-results=MODE]
        [--on-repair-allow-changing-zone=ON_REPAIR_ALLOW_CHANGING_ZONE]
        [--size=SIZE] [--stopped-size=STOPPED_SIZE]
        [--suspended-size=SUSPENDED_SIZE] [--template=TEMPLATE]
        [--clear-autohealing
          | --initial-delay=INITIAL_DELAY --health-check=HEALTH_CHECK
          | --http-health-check=HTTP_HEALTH_CHECK
          | --https-health-check=HTTPS_HEALTH_CHECK]
        [--instance-flexibility-policy=[INSTANCE_FLEXIBILITY_POLICY,...]
          | --instance-selection=name=NAME,machine-type=MACHINE_TYPE[,
          machine-type=MACHINE_TYPE...][,
          rank=RANK][,min-cpu-platform=MIN_CPU_PLATFORM]
          --instance-selection-machine-types=[MACHINE_TYPE,...]
          --remove-instance-selections=[INSTANCE_SELECTION_NAME,...]
          --remove-instance-selections-all]
        [--instance-redistribution-type=TYPE --target-distribution-shape=SHAPE]
        [--region=REGION | --zone=ZONE]
        [--remove-stateful-disks=DEVICE_NAME,[DEVICE_NAME,...]
          --remove-stateful-external-ips=INTERFACE_NAME,[...]
          --remove-stateful-internal-ips=INTERFACE_NAME,[...]
          --stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME]
          --stateful-external-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
          --stateful-internal-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--remove-workload-policy | --workload-policy=WORKLOAD_POLICY]
        [--standby-policy-initial-delay=STANDBY_POLICY_INITIAL_DELAY
          --standby-policy-mode=STANDBY_POLICY_MODE]
        [--update-policy-max-surge=MAX_SURGE
          --update-policy-max-unavailable=MAX_UNAVAILABLE
          --update-policy-min-ready=MIN_READY
          --update-policy-replacement-method=UPDATE_POLICY_REPLACEMENT_METHOD
          --update-policy-type=UPDATE_TYPE
          --update-policy-allowed-actions=[ACTION,...]
          | --update-policy-minimal-action=UPDATE_POLICY_MINIMAL_ACTION
          --update-policy-most-disruptive-action=UPDATE_POLICY_MOST_DISRUPTIVE_ACTION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed update

```text
NAME
    gcloud alpha compute instance-groups managed update - update a Compute
        Engine managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed update NAME
        [--action-on-vm-failed-health-check=ACTION_ON_FAILED_HEALTH_CHECK]
        [--default-action-on-vm-failure=ACTION_ON_VM_FAILURE]
        [--description=DESCRIPTION] [--[no-]force-update-on-repair]
        [--list-managed-instances-results=MODE]
        [--on-repair-allow-changing-zone=ON_REPAIR_ALLOW_CHANGING_ZONE]
        [--size=SIZE] [--stopped-size=STOPPED_SIZE]
        [--suspended-size=SUSPENDED_SIZE] [--template=TEMPLATE]
        [--clear-autohealing
          | --initial-delay=INITIAL_DELAY --health-check=HEALTH_CHECK
          | --http-health-check=HTTP_HEALTH_CHECK
          | --https-health-check=HTTPS_HEALTH_CHECK]
        [--instance-flexibility-policy=[INSTANCE_FLEXIBILITY_POLICY,...]
          | --instance-selection=name=NAME,machine-type=MACHINE_TYPE[,
          machine-type=MACHINE_TYPE...][,
          rank=RANK][,min-cpu-platform=MIN_CPU_PLATFORM]
          --instance-selection-machine-types=[MACHINE_TYPE,...]
          --remove-instance-selections=[INSTANCE_SELECTION_NAME,...]
          --remove-instance-selections-all]
        [--instance-redistribution-type=TYPE --target-distribution-shape=SHAPE]
        [--region=REGION | --zone=ZONE]
        [--remove-stateful-disks=DEVICE_NAME,[DEVICE_NAME,...]
          --remove-stateful-external-ips=INTERFACE_NAME,[...]
          --remove-stateful-internal-ips=INTERFACE_NAME,[...]
          --stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME]
          --stateful-external-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
          --stateful-internal-ip=[enabled],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--remove-workload-policy | --workload-policy=WORKLOAD_POLICY]
        [--standby-policy-initial-delay=STANDBY_POLICY_INITIAL_DELAY
          --standby-policy-mode=STANDBY_POLICY_MODE]
        [--update-policy-max-surge=MAX_SURGE
          --update-policy-max-unavailable=MAX_UNAVAILABLE
          --update-policy-min-ready=MIN_READY
          --update-policy-replacement-method=UPDATE_POLICY_REPLACEMENT_METHOD
          --update-policy-type=UPDATE_TYPE
          --update-policy-allowed-actions=[ACTION,...]
          | --update-policy-minimal-action=UPDATE_POLICY_MINIMAL_ACTION
          --update-policy-most-disruptive-action=UPDATE_POLICY_MOST_DISRUPTIVE_ACTION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed update` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to update. |
| `gcloud compute instance-groups managed update` | `--action-on-vm-failed-health-check=ACTION_ON_FAILED_HEALTH_CHECK` | FLAGS | Specifies the action that a MIG performs on an unhealthy VM. |
| `gcloud compute instance-groups managed update` | `--default-action-on-vm-failure=ACTION_ON_VM_FAILURE` | FLAGS | Specifies the action that a MIG performs on a failed VM. |
| `gcloud compute instance-groups managed update` | `--description=DESCRIPTION` | FLAGS | An optional description for this group. |
| `gcloud compute instance-groups managed update` | `--[no-]force-update-on-repair` | FLAGS | Specifies whether to apply the group's latest configuration when repairing a VM. |
| `gcloud compute instance-groups managed update` | `--list-managed-instances-results=MODE` | FLAGS | Pagination behavior for the managed instance group's listManagedInstances API method. |
| `gcloud compute instance-groups managed update` | `--on-repair-allow-changing-zone=ON_REPAIR_ALLOW_CHANGING_ZONE` | FLAGS | Specifies whether the MIG can change a VM's zone during a repair. |
| `gcloud compute instance-groups managed update` | `--size=SIZE` | FLAGS | Target number of running instances in managed instance group. |
| `gcloud compute instance-groups managed update` | `--stopped-size=STOPPED_SIZE` | FLAGS | Specifies the target size of stopped VMs in the group. |
| `gcloud compute instance-groups managed update` | `--suspended-size=SUSPENDED_SIZE` | FLAGS | Specifies the target size of suspended VMs in the group. |
| `gcloud compute instance-groups managed update` | `--template=TEMPLATE` | FLAGS | Specifies the instance template that will replace the existing template used by the MIG. |
| `gcloud compute instance-groups managed update` | `--clear-autohealing` | FLAGS | Clears all autohealing policy fields for the managed instance group. |
| `gcloud compute instance-groups managed update` | `--initial-delay=INITIAL_DELAY` | FLAGS | Specifies the number of seconds that a new VM takes to initialize and run its startup script. |
| `gcloud compute instance-groups managed update` | `--health-check=HEALTH_CHECK` | FLAGS | Name of the health check to operate on. |
| `gcloud compute instance-groups managed update` | `--http-health-check=HTTP_HEALTH_CHECK` | FLAGS | (DEPRECATED) HTTP health check object used for autohealing instances in this group. |
| `gcloud compute instance-groups managed update` | `--https-health-check=HTTPS_HEALTH_CHECK` | FLAGS | (DEPRECATED) HTTPS health check object used for autohealing instances in this group. |
| `gcloud compute instance-groups managed update` | `--instance-flexibility-policy=[INSTANCE_FLEXIBILITY_POLICY,...]` | FLAGS | Instance flexibility configuration containing the named selections of machine types with optional ranks. |
| `gcloud compute instance-groups managed update` | `--instance-selection=name=NAME,machine-type=MACHINE_TYPE[,machine-type=MACHINE_TYPE...][,rank=RANK][,min-cpu-platform=MIN_CPU_PLATFORM]` | FLAGS | Named selection of machine types with optional rank. |
| `gcloud compute instance-groups managed update` | `--instance-selection-machine-types=[MACHINE_TYPE,...]` | FLAGS | A single selection of machine types. |
| `gcloud compute instance-groups managed update` | `--remove-instance-selections=[INSTANCE_SELECTION_NAME,...]` | FLAGS | Remove specific instance selections from the instance flexibility policy. |
| `gcloud compute instance-groups managed update` | `--remove-instance-selections-all` | FLAGS | Remove all instance selections from the instance flexibility policy. |
| `gcloud compute instance-groups managed update` | `--instance-redistribution-type=TYPE` | FLAGS | Specifies the type of the instance redistribution policy. |
| `gcloud compute instance-groups managed update` | `--target-distribution-shape=SHAPE` | FLAGS | Specifies how a regional managed instance group distributes its instances across zones within the region. |
| `gcloud compute instance-groups managed update` | `--region=REGION` | FLAGS | Region of the managed instance group to update. |
| `gcloud compute instance-groups managed update` | `--zone=ZONE` | FLAGS | Zone of the managed instance group to update. |
| `gcloud compute instance-groups managed update` | `--remove-stateful-disks=DEVICE_NAME,[DEVICE_NAME,...]` | FLAGS | Device names of the disks whose stateful configuration should be removed from the managed instance group's stateful policy, provided as a comma-separated list. |
| `gcloud compute instance-groups managed update` | `--remove-stateful-external-ips=INTERFACE_NAME,[...]` | FLAGS | Remove stateful configuration for the specified interfaces for external IPs. |
| `gcloud compute instance-groups managed update` | `--remove-stateful-internal-ips=INTERFACE_NAME,[...]` | FLAGS | Remove stateful configuration for the specified interfaces for internal IPs. |
| `gcloud compute instance-groups managed update` | `--stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME]` | FLAGS | Disks considered stateful by the instance group. |
| `gcloud compute instance-groups managed update` | `--stateful-external-ip=[enabled],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]` | FLAGS | Managed instance groups preserve stateful IPs on VM autohealing, update, and recreate events. |
| `gcloud compute instance-groups managed update` | `--stateful-internal-ip=[enabled],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]` | FLAGS | Managed instance groups preserve stateful IPs on VM autohealing, update, and recreate events. |
| `gcloud compute instance-groups managed update` | `--remove-workload-policy` | FLAGS | Detach the currently assigned workload policy from the managed instance group. |
| `gcloud compute instance-groups managed update` | `--workload-policy=WORKLOAD_POLICY` | FLAGS | Full or partial URL of a resource policy containing the workload configuration for the managed instance group. |
| `gcloud compute instance-groups managed update` | `--standby-policy-initial-delay=STANDBY_POLICY_INITIAL_DELAY` | FLAGS | Number of seconds that the managed instance group (MIG) waits before suspending or stopping a VM instance. |
| `gcloud compute instance-groups managed update` | `--standby-policy-mode=STANDBY_POLICY_MODE` | FLAGS | Defines how a managed instance group (MIG) resumes or starts VM instances from a standby pool when the group scales out. |
| `gcloud compute instance-groups managed update` | `--update-policy-max-surge=MAX_SURGE` | FLAGS | Maximum number of additional VM instances that can be temporarily created above the managed instance group's target size during an update process. |
| `gcloud compute instance-groups managed update` | `--update-policy-max-unavailable=MAX_UNAVAILABLE` | FLAGS | Maximum number of VM instances that can be unavailable during the update process. |
| `gcloud compute instance-groups managed update` | `--update-policy-minimal-action=UPDATE_POLICY_MINIMAL_ACTION` | FLAGS | Use this flag to minimize disruption as much as possible or to apply a more disruptive action than is strictly necessary. |
| `gcloud compute instance-groups managed update` | `--update-policy-most-disruptive-action=UPDATE_POLICY_MOST_DISRUPTIVE_ACTION` | FLAGS | Use this flag to prevent an update if it requires more disruption than you can afford. |
| `gcloud compute instance-groups managed update` | `--update-policy-replacement-method=UPDATE_POLICY_REPLACEMENT_METHOD` | FLAGS | Replacement method used to update VM instances during a managed instance group rolling update. |
| `gcloud compute instance-groups managed update` | `--update-policy-type=UPDATE_TYPE` | FLAGS | Specifies the type of update process. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute instance-groups managed update` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute instance-groups managed update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Add the update flags on this page for the fields you change.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute instance-groups managed update --http-health-check`: "HttpHealthCheck is deprecated. Use --health-check instead."; `gcloud compute instance-groups managed update --https-health-check`: "HttpsHealthCheck is deprecated. Use --health-check instead.".
- The flag descriptions on this page are the `gcloud help` text of 596.0.1. Compared with 593.0.0, the descriptions of `--list-managed-instances-results`, `--remove-stateful-disks`, `--remove-workload-policy`, `--workload-policy`, `--standby-policy-initial-delay`, `--standby-policy-mode`, `--update-policy-max-surge`, `--update-policy-max-unavailable` and `--update-policy-replacement-method` differ. The new text adds the accepted formats of `--workload-policy`, and says that `--remove-stateful-disks` does not immediately detach or delete the disks of running instances. Example values in the flag descriptions, such as `my-project`, are the help's own, so replace them with yours.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
