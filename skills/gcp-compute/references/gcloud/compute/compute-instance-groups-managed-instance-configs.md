---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/instance-configs
---

# gcloud compute instance-groups managed instance-configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed instance-configs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ADDRESS_ID`, `DEVICE_NAME`, `DISK_ID`, `NAME_ID`, `VALUE`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed instance-configs create - create a
        per-instance config for an instance in a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed instance-configs create NAME
        --instance=INSTANCE
        [--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION;
          default="none"]
        [--stateful-disk=[auto-delete=AUTO-DELETE],
          [device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]]
        [--stateful-external-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-internal-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]] [--no-update-instance]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed instance-configs create creates a
    per-instance config for an instance controlled by a Compute Engine managed
    instance group. An instance with a per-instance config preserves the
    specified metadata and/or disks during instance recreation and deletion.

    Once created, the config is applied immediately to the corresponding
    instance, by performing the necessary action (for example, REFRESH), unless
    overridden by providing the --no-update-instance flag.

EXAMPLES
    To create a per-instance config with a stateful disk DEVICE_NAME and to add
    stateful metadata my-key:VALUE, on instance my-instance, run:

        $ gcloud compute instance-groups managed instance-configs create \
            NAME_ID --region=europe-west4 --instance=my-instance \
            --stateful-disk=device-name=DEVICE_NAME,source=projects/PROJECT_ID/zones/us-central1-a/disks/DISK_ID \
            --stateful-metadata="my-key=VALUE" \
            --project=PROJECT_ID

    If DEVICE_NAME did not exist previously in the per-instance config, and if it
    does not exist in the group's instance template, then the command adds
    DEVICE_NAME to my-instance.

    To create a per-instance config with a stateful internal IP 192.168.0.10
    and a stateful external IP reserved in address ADDRESS_ID, on instance
    my-instance, run:

        $ gcloud compute instance-groups managed instance-configs create \
            NAME_ID --region=europe-west4 --instance=my-instance \
            --stateful-internal-ip=address=192.168.0.10,interface-name=nic0 \
            --stateful-external-ip=address=/projects/PROJECT_ID/regions/europe-west4/addresses/ADDRESS_ID,interface-name=nic0 \
            --project=PROJECT_ID

    If the provided IP address is not yet reserved, the MIG automatically
    creates a corresponding IP address reservation.

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to create a per-instance config for.

REQUIRED FLAGS
     --instance=INSTANCE
        URI/name of an existing instance in the managed instance group.

OPTIONAL FLAGS
     --instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION; default="none"
        Perform at least this action on the instance while updating, if
        --update-instance is set to true. INSTANCE_UPDATE_MINIMAL_ACTION must
        be one of:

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
            Replace old VMs according to the --replacement-method flag.

     --stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]
        Disks considered stateful by the instance group. Managed instance
        groups preserve and reattach stateful disks on VM autohealing, update,
        and recreate events.

        You can also attach and preserve disks, not defined in the group's
        instance template, to a given instance.

        The same disk can be attached to more than one instance but only in
        read-only mode.

            Use this argument multiple times to attach and preserve multiple disks.

         device-name
            Name under which disk is or will be attached.

         source
            Optional argument used to specify the URI of an existing persistent
            disk to attach under specified device-name.

         mode
            Specifies the mode of the disk to attach. Supported options are ro
            for read-only and rw for read-write. If omitted when source is
            specified, rw is used as a default. mode can only be specified if
            source is given.

         auto-delete
            (Optional) Specifies the auto deletion policy of the stateful disk.
            The following options are available:
            + never: (Default) Never delete this disk. Instead, detach the
              disk when its instance is deleted.
            + on-permanent-instance-deletion: Delete the stateful disk when
              the instance that it's attached to is permanently deleted from
              the group; for example, when the instance is deleted manually or
              when the group size is decreased.

     --stateful-external-ip=[address=ADDRESS],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
        Managed instance groups preserve stateful IPs on VM autohealing,
        update, and recreate events.

        You can preserve the IP address that's specified in a network interface
        for a specific managed instance, even if that network interface is not
        defined in the group's instance template.

        Use this argument multiple times to attach and preserve multiple IPs.

         interface-name
            (Optional) Network interface name. If omitted, the default network
            interface named nic0 is assumed.

                *address*::: Static IP address to assign to the instance in one of
                the following formats:

            + Address: URL of a static IP address reservation. For example:
            projects/example-project/regions/us-east1/addresses/example-ip-name.

            + Literal: For example: 130.211.181.55.

            If the provided IP address is not yet reserved, the managed
            instance group automatically creates the corresponding IP address
            reservation. If the provided IP address is reserved, the group
            assigns the reservation to the instance.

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

     --stateful-internal-ip=[address=ADDRESS],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
        Managed instance groups preserve stateful IPs on VM autohealing,
        update, and recreate events.

        You can preserve the IP address that's specified in a network interface
        for a specific managed instance, even if that network interface is not
        defined in the group's instance template.

        Use this argument multiple times to attach and preserve multiple IPs.

         interface-name
            (Optional) Network interface name. If omitted, the default network
            interface named nic0 is assumed.

                *address*::: Static IP address to assign to the instance in one of
                the following formats:

            + Address: URL of a static IP address reservation. For example:
            projects/example-project/regions/us-east1/addresses/example-ip-name.

            + Literal: For example: 130.211.181.55.

            If the provided IP address is not yet reserved, the managed
            instance group automatically creates the corresponding IP address
            reservation. If the provided IP address is reserved, the group
            assigns the reservation to the instance.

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

     --stateful-metadata=KEY=VALUE,[KEY=VALUE,...]
        Additional metadata to be made available to the guest operating system
        in addition to the metadata defined in the instance template.

        Stateful metadata may be used to define a key/value pair specific for
        the one given instance to differentiate it from the other instances in
        the managed instance group.

        Stateful metadata key/value pairs are preserved on instance recreation,
        autohealing, updates, and any other lifecycle transitions of the
        instance.

        Stateful metadata have priority over the metadata defined in the
        instance template. This means that stateful metadata that is defined
        for a key that already exists in the instance template overrides the
        instance template value.

        Each metadata entry is a key/value pair separated by an equals sign.
        Metadata keys must be unique and less than 128 bytes in length.
        Multiple entries can be passed to this flag, e.g., --stateful-metadata
        key-1=value-1,key-2=value-2,key-3=value-3.

     --update-instance
        Apply the configuration changes immediately to the instance. If you
        disable this flag, the managed instance group will apply the
        configuration update when you next recreate or update the instance.

        Example: say you have an instance with a disk attached to it and you
        created a stateful configuration for the disk. If you decide to delete
        the stateful configuration for the disk and you provide this flag, the
        group immediately refreshes the instance and removes the stateful
        configuration for the disk. Similarly if you have attached a new disk
        or changed its definition, with this flag the group immediately
        refreshes the instance with the new configuration.

        Enabled by default, use --no-update-instance to disable.

     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to create a per-instance config
          for. If not specified, you might be prompted to select a region
          (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to create a per-instance config
          for. If not specified, you might be prompted to select a zone
          (interactive mode only).

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          Overrides the default compute/zone property value for this command
          invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instance-groups managed instance-configs \
            create

        $ gcloud beta compute instance-groups managed instance-configs create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud compute instance-groups managed instance-configs create NAME_ID \
    --region=europe-west4 \
    --instance=my-instance \
    --stateful-disk=device-name=DEVICE_NAME,source=projects/PROJECT_ID/zones/europe-west4-a/disks/DISK_ID \
    --stateful-metadata="my-key=VALUE" \
    --project=PROJECT_ID

gcloud compute instance-groups managed instance-configs create NAME_ID \
    --region=europe-west4 \
    --instance=my-instance \
    --stateful-internal-ip=address=192.168.0.10,interface-name=nic0 \
    --stateful-external-ip=address=/projects/PROJECT_ID/regions/europe-west4/addresses/ADDRESS_ID,interface-name=nic0 \
    --project=PROJECT_ID
```

### gcloud compute instance-groups managed instance-configs delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the `Example:` in the `--instances` flag description also uses `--project=PROJECT_ID` and placeholders for the existing resources; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed instance-configs delete - delete
        per-instance configs from a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed instance-configs delete NAME
        --instances=INSTANCE,[INSTANCE,...]
        [--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION;
          default="none"] [--no-update-instance]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed instance-configs delete deletes one
    or more per-instance configs from a Google Compute Engine managed instance
    group.

    Changes are applied immediately to the corresponding instances, by
    performing the necessary action (for example, REFRESH), unless overridden
    by providing the --no-update-instance flag.

EXAMPLES
    To delete the per-instance config from my-instance, run:

        $ gcloud compute instance-groups managed instance-configs delete \
            NAME_ID --region=europe-west4 --instances=my-instance \
            --project=PROJECT_ID

    This removes all metadata and detaches all disks that were defined in the
    per-instance config (except for disks that are also defined in the instance
    template, which remain attached).

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to delete.

REQUIRED FLAGS
     --instances=INSTANCE,[INSTANCE,...]
        Comma-separated list of instance names or URIs whose per-instance
        configurations should be deleted from the managed instance group.
        Deleting the instance configuration removes any per-instance overrides
        (such as custom metadata or stateful disks), reverting the instances to
        exactly match the group's defined instance template upon their next
        update or recreation. This operation only deletes the configuration
        overrides and does not delete the underlying compute instances.

        Example:

            $ gcloud compute instance-groups managed instance-configs delete \
                INSTANCE_GROUP --instances=INSTANCE_1,INSTANCE_2 \
                --zone=us-central1-a --project=PROJECT_ID

OPTIONAL FLAGS
     --instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION; default="none"
        Perform at least this action on the instance while updating, if
        --update-instance is set to true. INSTANCE_UPDATE_MINIMAL_ACTION must
        be one of:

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
            Replace old VMs according to the --replacement-method flag.

     --update-instance
        Apply the configuration changes immediately to the instance. If you
        disable this flag, the managed instance group will apply the
        configuration update when you next recreate or update the instance.

        Example: say you have an instance with a disk attached to it and you
        created a stateful configuration for the disk. If you decide to delete
        the stateful configuration for the disk and you provide this flag, the
        group immediately refreshes the instance and removes the stateful
        configuration for the disk. Similarly if you have attached a new disk
        or changed its definition, with this flag the group immediately
        refreshes the instance with the new configuration.

        Enabled by default, use --no-update-instance to disable.

     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to delete. If not specified, you
          might be prompted to select a region (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to delete. If not specified, you
          might be prompted to select a zone (interactive mode only).

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          Overrides the default compute/zone property value for this command
          invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instance-groups managed instance-configs \
            delete

        $ gcloud beta compute instance-groups managed instance-configs delete
```

### gcloud compute instance-groups managed instance-configs list

```text
NAME
    gcloud compute instance-groups managed instance-configs list - list
        per-instance configs of a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed instance-configs list NAME
        [--region=REGION | --zone=ZONE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed instance-configs list lists
    per-instance configs for each instance with preserved resources (like
    disks). The list is presented by default in the form of a tree (YAML) due
    to a potential for having multiple resources defined in a single
    per-instance config.

EXAMPLES
    To list all the per-instance configs for the managed instance group
    my-group, run:

        $ gcloud compute instance-groups managed instance-configs list \
            my-group --region=europe-west4

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to list instance configs for.

FLAGS
     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to list instance configs for. If
          not specified, you might be prompted to select a region (interactive
          mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to list instance configs for. If
          not specified, you might be prompted to select a zone (interactive
          mode only).

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          Overrides the default compute/zone property value for this command
          invocation.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instance-groups managed instance-configs list

        $ gcloud beta compute instance-groups managed instance-configs list
```

### gcloud compute instance-groups managed instance-configs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DEVICE_NAME`, `DISK_ID`, `NAME_ID`, `VALUE`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed instance-configs update - update
        per-instance config of a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed instance-configs update NAME
        --instance=INSTANCE
        [--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION;
          default="none"]
        [--remove-stateful-disks=DEVICE_NAME,[DEVICE_NAME,...]]
        [--remove-stateful-external-ips=KEY,[KEY,...]]
        [--remove-stateful-internal-ips=KEY,[KEY,...]]
        [--remove-stateful-metadata=KEY,[KEY,...]]
        [--stateful-disk=[auto-delete=AUTO-DELETE],
          [device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]]
        [--stateful-external-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-internal-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]] [--no-update-instance]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed instance-configs update updates the
    per-instance config of an instance controlled by a Compute Engine managed
    instance group. The command lets you change the list of instance-specific
    stateful resources, that is, the list of resources that are preserved
    during instance restarts and recreations.

    Changes are applied immediately to the corresponding instances, by
    performing the necessary action (for example, REFRESH), unless overridden
    by providing the --no-update-instance flag.

EXAMPLES
    To updates the stateful disk DEVICE_NAME to the image provided by source, and
    clear my-disk1 and my-disk2 as stateful disks, and to add stateful metadata
    my-key: VALUE, on instance my-instance, run:

        $ gcloud compute instance-groups managed instance-configs update \
            NAME_ID --region=europe-west4 --instance=my-instance \
            --stateful-disk=device-name=DEVICE_NAME,source=projects/PROJECT_ID/zones/us-central1-a/disks/DISK_ID \
            --remove-stateful-disks=my-disk-1,my-disk-2 \
            --stateful-metadata='my-key=VALUE' \
            --project=PROJECT_ID

    If DEVICE_NAME did not exist previously in the per-instance config, and if it
    does not exist in the group's instance template, then the command adds
    DEVICE_NAME to my-instance. The command also removes stateful configuration
    for my-disk-1 and my-disk-2; if these disk are not defined in the group's
    instance template, then they are detached.

    To update a per-instance configuration with a stateful internal IP
    192.168.0.10, on instance my-instance, run:

        $ gcloud compute instance-groups managed instance-configs update \
            NAME_ID --region=europe-west4 --instance=my-instance \
            --stateful-internal-ip=address=192.168.0.10,interface-name=nic0 \
            --project=PROJECT_ID

    To update a per-instance configuration to remove a stateful external IP
    that's defined in network interface nic0, on instance my-instance, run:

        $ gcloud compute instance-groups managed instance-configs update \
            NAME_ID --region=europe-west4 --instance=my-instance \
            --remove-stateful-internal-ips=nic0 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to update per-instance config for.

REQUIRED FLAGS
     --instance=INSTANCE
        URI/name of an existing instance in the managed instance group.

OPTIONAL FLAGS
     --instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION; default="none"
        Perform at least this action on the instance while updating, if
        --update-instance is set to true. INSTANCE_UPDATE_MINIMAL_ACTION must
        be one of:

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
            Replace old VMs according to the --replacement-method flag.

     --remove-stateful-disks=DEVICE_NAME,[DEVICE_NAME,...]
        Remove stateful configuration for the specified disks from the
        instance's configuration.

     --remove-stateful-external-ips=KEY,[KEY,...]
        List of all stateful IP network interface names to remove from the
        instance's per-instance configuration.

     --remove-stateful-internal-ips=KEY,[KEY,...]
        List of all stateful IP network interface names to remove from the
        instance's per-instance configuration.

     --remove-stateful-metadata=KEY,[KEY,...]
        Remove stateful configuration for the specified metadata keys from the
        instance's configuration.

     --stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]
        Disks considered stateful by the instance group. Managed instance
        groups preserve and reattach stateful disks on VM autohealing, update,
        and recreate events.

        You can also attach and preserve disks, not defined in the group's
        instance template, to a given instance.

        The same disk can be attached to more than one instance but only in
        read-only mode.

        Use this argument multiple times to update multiple disks.

        If stateful disk with given device-name exists in current instance
        configuration, its properties will be replaced by the newly provided
        ones. In other case new stateful disk definition will be added to the
        instance configuration.

         device-name
            Name under which disk is or will be attached.

         source
            Optional argument used to specify the URI of an existing persistent
            disk to attach under specified device-name.

         mode
            Specifies the mode of the disk to attach. Supported options are ro
            for read-only and rw for read-write. If omitted when source is
            specified, rw is used as a default. mode can only be specified if
            source is given.

         auto-delete
            (Optional) Specifies the auto deletion policy of the stateful disk.
            The following options are available:
            + never: (Default) Never delete this disk. Instead, detach the
              disk when its instance is deleted.
            + on-permanent-instance-deletion: Delete the stateful disk when
              the instance that it's attached to is permanently deleted from
              the group; for example, when the instance is deleted manually or
              when the group size is decreased.

     --stateful-external-ip=[address=ADDRESS],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
        Managed instance groups preserve stateful IPs on VM autohealing,
        update, and recreate events.

        You can preserve the IP address that's specified in a network interface
        for a specific managed instance, even if that network interface is not
        defined in the group's instance template.

        Use this argument multiple times to update multiple IPs.

        If a stateful IP with the given network interface name exists in the
        current per-instance configuration, its properties are replaced by the
        newly provided ones. Otherwise, a new stateful IP definition is added
        to the per-instance configuration.

         interface-name
            (Optional) Network interface name. If omitted, the default network
            interface named nic0 is assumed.

         address
            (Optional) Static IP address to assign to the instance in one of
            the following formats:

            + Address: URL of a static IP address reservation. For example:
            projects/example-project/regions/us-east1/addresses/example-ip-name.

            + Literal: For example: 130.211.181.55.

            If the provided IP address is not yet reserved, the managed
            instance group automatically creates the corresponding IP address
            reservation. If the provided IP address is reserved, the group
            assigns the reservation to the instance.

            The address flag is optional if an address is already defined in
            the instance's per-instance configuration. Otherwise it is
            required.

            If omitted, the currently configured address remains unchanged.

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

     --stateful-internal-ip=[address=ADDRESS],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
        Managed instance groups preserve stateful IPs on VM autohealing,
        update, and recreate events.

        You can preserve the IP address that's specified in a network interface
        for a specific managed instance, even if that network interface is not
        defined in the group's instance template.

        Use this argument multiple times to update multiple IPs.

        If a stateful IP with the given network interface name exists in the
        current per-instance configuration, its properties are replaced by the
        newly provided ones. Otherwise, a new stateful IP definition is added
        to the per-instance configuration.

         interface-name
            (Optional) Network interface name. If omitted, the default network
            interface named nic0 is assumed.

         address
            (Optional) Static IP address to assign to the instance in one of
            the following formats:

            + Address: URL of a static IP address reservation. For example:
            projects/example-project/regions/us-east1/addresses/example-ip-name.

            + Literal: For example: 130.211.181.55.

            If the provided IP address is not yet reserved, the managed
            instance group automatically creates the corresponding IP address
            reservation. If the provided IP address is reserved, the group
            assigns the reservation to the instance.

            The address flag is optional if an address is already defined in
            the instance's per-instance configuration. Otherwise it is
            required.

            If omitted, the currently configured address remains unchanged.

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

     --stateful-metadata=KEY=VALUE,[KEY=VALUE,...]
        Additional metadata to be made available to the guest operating system
        in addition to the metadata defined in the instance template.

        Stateful metadata may be used to define a key/value pair specific for
        the one given instance to differentiate it from the other instances in
        the managed instance group.

        Stateful metadata key/value pairs are preserved on instance recreation,
        autohealing, updates, and any other lifecycle transitions of the
        instance.

        Stateful metadata have priority over the metadata defined in the
        instance template. This means that stateful metadata that is defined
        for a key that already exists in the instance template overrides the
        instance template value.

        Each metadata entry is a key/value pair separated by an equals sign.
        Metadata keys must be unique and less than 128 bytes in length.
        Multiple entries can be passed to this flag, e.g., --stateful-metadata
        key-1=value-1,key-2=value-2,key-3=value-3.

        If stateful metadata with the given key exists in current instance
        configuration, its value will be overridden with the newly provided
        one. If the key does not exist in the current instance configuration, a
        new key/value pair will be added.

     --update-instance
        Apply the configuration changes immediately to the instance. If you
        disable this flag, the managed instance group will apply the
        configuration update when you next recreate or update the instance.

        Example: say you have an instance with a disk attached to it and you
        created a stateful configuration for the disk. If you decide to delete
        the stateful configuration for the disk and you provide this flag, the
        group immediately refreshes the instance and removes the stateful
        configuration for the disk. Similarly if you have attached a new disk
        or changed its definition, with this flag the group immediately
        refreshes the instance with the new configuration.

        Enabled by default, use --no-update-instance to disable.

     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to update per-instance config
          for. If not specified, you might be prompted to select a region
          (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to update per-instance config for.
          If not specified, you might be prompted to select a zone (interactive
          mode only).

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          Overrides the default compute/zone property value for this command
          invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instance-groups managed instance-configs \
            update

        $ gcloud beta compute instance-groups managed instance-configs update
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud compute instance-groups managed instance-configs update NAME_ID \
    --region=europe-west4 \
    --instance=my-instance \
    --stateful-disk=device-name=DEVICE_NAME,source=projects/PROJECT_ID/zones/europe-west4-a/disks/DISK_ID \
    --remove-stateful-disks=my-disk-1,my-disk-2 \
    --stateful-metadata='my-key=VALUE' \
    --project=PROJECT_ID

gcloud compute instance-groups managed instance-configs update NAME_ID \
    --region=europe-west4 \
    --instance=my-instance \
    --remove-stateful-external-ips=nic0 \
    --project=PROJECT_ID
```

### gcloud beta compute instance-groups managed instance-configs create

```text
NAME
    gcloud beta compute instance-groups managed instance-configs create -
        create a per-instance config for an instance in a managed instance
        group

SYNOPSIS
    gcloud beta compute instance-groups managed instance-configs create NAME
        --instance=INSTANCE
        [--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION;
          default="none"]
        [--stateful-disk=[auto-delete=AUTO-DELETE],
          [device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]]
        [--stateful-external-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-internal-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]] [--no-update-instance]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-groups managed instance-configs delete

```text
NAME
    gcloud beta compute instance-groups managed instance-configs delete -
        delete per-instance configs from a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed instance-configs delete NAME
        --instances=INSTANCE,[INSTANCE,...]
        [--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION;
          default="none"] [--no-update-instance]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-groups managed instance-configs list

```text
NAME
    gcloud beta compute instance-groups managed instance-configs list - list
        per-instance configs of a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed instance-configs list NAME
        [--region=REGION | --zone=ZONE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-groups managed instance-configs update

```text
NAME
    gcloud beta compute instance-groups managed instance-configs update -
        update per-instance config of a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed instance-configs update NAME
        --instance=INSTANCE
        [--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION;
          default="none"]
        [--remove-stateful-disks=DEVICE_NAME,[DEVICE_NAME,...]]
        [--remove-stateful-external-ips=KEY,[KEY,...]]
        [--remove-stateful-internal-ips=KEY,[KEY,...]]
        [--remove-stateful-metadata=KEY,[KEY,...]]
        [--stateful-disk=[auto-delete=AUTO-DELETE],
          [device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]]
        [--stateful-external-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-internal-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]] [--no-update-instance]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed instance-configs create

```text
NAME
    gcloud alpha compute instance-groups managed instance-configs create -
        create a per-instance config for an instance in a managed instance
        group

SYNOPSIS
    gcloud alpha compute instance-groups managed instance-configs create NAME
        --instance=INSTANCE
        [--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION;
          default="none"]
        [--stateful-disk=[auto-delete=AUTO-DELETE],
          [device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]]
        [--stateful-external-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-internal-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]] [--no-update-instance]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed instance-configs delete

```text
NAME
    gcloud alpha compute instance-groups managed instance-configs delete -
        delete per-instance configs from a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed instance-configs delete NAME
        --instances=INSTANCE,[INSTANCE,...]
        [--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION;
          default="none"] [--no-update-instance]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed instance-configs list

```text
NAME
    gcloud alpha compute instance-groups managed instance-configs list - list
        per-instance configs of a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed instance-configs list NAME
        [--region=REGION | --zone=ZONE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed instance-configs update

```text
NAME
    gcloud alpha compute instance-groups managed instance-configs update -
        update per-instance config of a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed instance-configs update NAME
        --instance=INSTANCE
        [--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION;
          default="none"]
        [--remove-stateful-disks=DEVICE_NAME,[DEVICE_NAME,...]]
        [--remove-stateful-external-ips=KEY,[KEY,...]]
        [--remove-stateful-internal-ips=KEY,[KEY,...]]
        [--remove-stateful-metadata=KEY,[KEY,...]]
        [--stateful-disk=[auto-delete=AUTO-DELETE],
          [device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]]
        [--stateful-external-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-internal-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]] [--no-update-instance]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed instance-configs create` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to create a per-instance config for. |
| `gcloud compute instance-groups managed instance-configs create` | `--instance=INSTANCE` | REQUIRED FLAGS | URI/name of an existing instance in the managed instance group. |
| `gcloud compute instance-groups managed instance-configs create` | `--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION` | OPTIONAL FLAGS | Perform at least this action on the instance while updating, if --update-instance is set to true. Default: "none". |
| `gcloud compute instance-groups managed instance-configs create` | `--stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]` | OPTIONAL FLAGS | Disks considered stateful by the instance group. |
| `gcloud compute instance-groups managed instance-configs create` | `--stateful-external-ip=[address=ADDRESS],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]` | OPTIONAL FLAGS | Managed instance groups preserve stateful IPs on VM autohealing, update, and recreate events. |
| `gcloud compute instance-groups managed instance-configs create` | `--stateful-internal-ip=[address=ADDRESS],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]` | OPTIONAL FLAGS | Managed instance groups preserve stateful IPs on VM autohealing, update, and recreate events. |
| `gcloud compute instance-groups managed instance-configs create` | `--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | Additional metadata to be made available to the guest operating system in addition to the metadata defined in the instance template. |
| `gcloud compute instance-groups managed instance-configs create` | `--update-instance` | OPTIONAL FLAGS | Apply the configuration changes immediately to the instance. |
| `gcloud compute instance-groups managed instance-configs create` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to create a per-instance config for. |
| `gcloud compute instance-groups managed instance-configs create` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to create a per-instance config for. |
| `gcloud compute instance-groups managed instance-configs delete` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to delete. |
| `gcloud compute instance-groups managed instance-configs delete` | `--instances=INSTANCE,[INSTANCE,...]` | REQUIRED FLAGS | Comma-separated list of instance names or URIs whose per-instance configurations should be deleted from the managed instance group. |
| `gcloud compute instance-groups managed instance-configs delete` | `--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION` | OPTIONAL FLAGS | Perform at least this action on the instance while updating, if --update-instance is set to true. Default: "none". |
| `gcloud compute instance-groups managed instance-configs delete` | `--update-instance` | OPTIONAL FLAGS | Apply the configuration changes immediately to the instance. |
| `gcloud compute instance-groups managed instance-configs delete` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to delete. |
| `gcloud compute instance-groups managed instance-configs delete` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to delete. |
| `gcloud compute instance-groups managed instance-configs list` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to list instance configs for. |
| `gcloud compute instance-groups managed instance-configs list` | `--region=REGION` | FLAGS | Region of the managed instance group to list instance configs for. |
| `gcloud compute instance-groups managed instance-configs list` | `--zone=ZONE` | FLAGS | Zone of the managed instance group to list instance configs for. |
| `gcloud compute instance-groups managed instance-configs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute instance-groups managed instance-configs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute instance-groups managed instance-configs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute instance-groups managed instance-configs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute instance-groups managed instance-configs update` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to update per-instance config for. |
| `gcloud compute instance-groups managed instance-configs update` | `--instance=INSTANCE` | REQUIRED FLAGS | URI/name of an existing instance in the managed instance group. |
| `gcloud compute instance-groups managed instance-configs update` | `--instance-update-minimal-action=INSTANCE_UPDATE_MINIMAL_ACTION` | OPTIONAL FLAGS | Perform at least this action on the instance while updating, if --update-instance is set to true. Default: "none". |
| `gcloud compute instance-groups managed instance-configs update` | `--remove-stateful-disks=DEVICE_NAME,[DEVICE_NAME,...]` | OPTIONAL FLAGS | Remove stateful configuration for the specified disks from the instance's configuration. |
| `gcloud compute instance-groups managed instance-configs update` | `--remove-stateful-external-ips=KEY,[KEY,...]` | OPTIONAL FLAGS | List of all stateful IP network interface names to remove from the instance's per-instance configuration. |
| `gcloud compute instance-groups managed instance-configs update` | `--remove-stateful-internal-ips=KEY,[KEY,...]` | OPTIONAL FLAGS | List of all stateful IP network interface names to remove from the instance's per-instance configuration. |
| `gcloud compute instance-groups managed instance-configs update` | `--remove-stateful-metadata=KEY,[KEY,...]` | OPTIONAL FLAGS | Remove stateful configuration for the specified metadata keys from the instance's configuration. |
| `gcloud compute instance-groups managed instance-configs update` | `--stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]` | OPTIONAL FLAGS | Disks considered stateful by the instance group. |
| `gcloud compute instance-groups managed instance-configs update` | `--stateful-external-ip=[address=ADDRESS],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]` | OPTIONAL FLAGS | Managed instance groups preserve stateful IPs on VM autohealing, update, and recreate events. |
| `gcloud compute instance-groups managed instance-configs update` | `--stateful-internal-ip=[address=ADDRESS],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]` | OPTIONAL FLAGS | Managed instance groups preserve stateful IPs on VM autohealing, update, and recreate events. |
| `gcloud compute instance-groups managed instance-configs update` | `--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | Additional metadata to be made available to the guest operating system in addition to the metadata defined in the instance template. |
| `gcloud compute instance-groups managed instance-configs update` | `--update-instance` | OPTIONAL FLAGS | Apply the configuration changes immediately to the instance. |
| `gcloud compute instance-groups managed instance-configs update` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to update per-instance config for. |
| `gcloud compute instance-groups managed instance-configs update` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to update per-instance config for. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--stateful-disk=key=value,...` / `--stateful-metadata=key=value,...` are written as placeholders (`ADDRESS_ID`, `DEVICE_NAME`, `DISK_ID`, `NAME_ID`, `VALUE`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` and `update` stateful-disk examples target a group in `--region=europe-west4` but attach a disk from `zones/us-central1-a`; a zonal disk can only be attached to a VM in its own zone, so the runnable form uses `zones/europe-west4-a` (use the zone of the instance).
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `update` example described as removing "a stateful external IP that's defined in network interface nic0" passes `--remove-stateful-internal-ips=nic0`, which removes the stateful internal IP instead; the runnable form uses `--remove-stateful-external-ips=nic0`.
- Adapted: the `Example:` commands inside the flag descriptions are part of the official `gcloud help` text; in those that change resources, only `--project=PROJECT_ID` and the placeholders for existing resources are added here (not in the official docs), so replace them with your values.
- The flag descriptions on this page are the `gcloud help` text of 596.0.1. Compared with 593.0.0, only the description of `--instances` in `delete` differs: it now says that the command deletes the per-instance overrides and not the underlying instances. It also adds an example. Example values in the flag descriptions, such as `example-project`, are the help's own, so replace them with yours.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/instance-configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
