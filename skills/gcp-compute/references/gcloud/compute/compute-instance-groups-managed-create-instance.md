---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/create-instance
---

# gcloud compute instance-groups managed create-instance

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed create-instance

Adapted (not in the official docs): in this help text, the `create-instance` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ADDRESS_ID`, `NAME_ID`, `VALUE`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the example in the `--instance` description names the target project and the existing resource with placeholders (`PROJECT_ID`, `INSTANCE_GROUP`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed create-instance - create a new
        virtual machine instance in a managed instance group with a defined
        name and optionally its stateful configuration

SYNOPSIS
    gcloud compute instance-groups managed create-instance NAME
        --instance=INSTANCE
        [--stateful-disk=[auto-delete=AUTO-DELETE],
          [device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]]
        [--stateful-external-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-internal-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed create-instance creates a virtual
    machine instance with a defined name and optionally its stateful
    configuration: stateful disk, stateful metadata key-values, and stateful IP
    addresses. Stateful configuration is stored in the corresponding newly
    created per-instance config. An instance with a per-instance config will
    preserve its given name, specified disks, specified metadata key-values,
    and specified internal and external IPs during instance recreation,
    auto-healing, updates, and any other lifecycle transitions of the instance.

    For regional managed instance groups, if only the name is provided, the
    instance will be created in the default zone (REGION-a) of the region. To
    specify a different zone, use the partial URI in the --instance flag (e.g.,
    'zones/ZONE/instances/INSTANCE_NAME').

EXAMPLES
    To create an instance instance-1 in NAME_ID (in region europe-west4) with
    metadata my-key: VALUE, a disk disk-1 attached to it as the device
    device-1, stateful internal IP 192.168.0.10 on the default interface
    (nic0), and existing address reservation ADDRESS_ID for stateful external
    IP on interface nic1, run:

        $ gcloud compute instance-groups managed create-instance NAME_ID \
          --region=europe-west4 --instance=instance-1 \
          --stateful-disk='device-name=foo,source=https://compute.googleapis.com/compute/alpha/projects/PROJECT_ID/zones/europe-west4/disks/disk-1,mode=rw,auto-delete=on-permanent-instance-deletion' \
            --stateful-metadata='my-key=VALUE' \
            --stateful-internal-ip=address=192.168.0.10,auto-delete=on-permanent-instance-deletion \
            --stateful-external-ip=address=/projects/PROJECT_ID/regions/europe-west4/addresses/ADDRESS_ID,interface-name=nic1 \
            --project=PROJECT_ID

    To create an instance instance-1 in NAME_ID (in region europe-west4) in a
    specific zone europe-west4-b, run:

        $ gcloud compute instance-groups managed create-instance NAME_ID \
          --region=europe-west4 \
          --instance=zones/europe-west4-b/instances/instance-1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to create instance in.

REQUIRED FLAGS
     --instance=INSTANCE
        Unique short name or partial URI of the new Compute Engine instance to
        create within the managed instance group.

        For regional managed instance groups, if only the name is provided, the
        instance will be created in the default zone (REGION-a) of the region.
        To specify a different zone, use the partial URI (e.g.,
        zones/ZONE/instances/INSTANCE_NAME).

        Example:

            $ gcloud compute instance-groups managed create-instance \
                INSTANCE_GROUP --instance=web-server-1 --zone=us-central1-a \
                --project=PROJECT_ID

OPTIONAL FLAGS
     --stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]
        Disks considered stateful by the instance group. Managed instance
        groups preserve and reattach stateful disks on VM autohealing, update,
        and recreate events.

        You can also attach and preserve disks, not defined in the group's
        instance template, to a given instance.

        The same disk can be attached to more than one instance but only in
        read-only mode.

     --stateful-external-ip=[address=ADDRESS],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]
        Managed instance groups preserve stateful IPs on VM autohealing,
        update, and recreate events.

        Use this argument multiple times to update more IPs.

        If a stateful external IP with the given interface name already exists
        in the current instance configuration, its properties are replaced by
        the newly provided ones. Otherwise, a new stateful external IP
        definition is added to the instance configuration.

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

        Use this argument multiple times to update more IPs.

        If a stateful internal IP with the given interface name already exists
        in the current instance configuration, its properties are replaced by
        the newly provided ones. Otherwise, a new stateful internal IP
        definition is added to the instance configuration.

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

     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to create instance in. If not
          specified, you might be prompted to select a region (interactive mode
          only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group. This flag is only applicable for
          zonal managed instance groups. If not specified, you might be
          prompted to select a zone (interactive mode only).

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

        $ gcloud alpha compute instance-groups managed create-instance

        $ gcloud beta compute instance-groups managed create-instance
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud compute instance-groups managed create-instance NAME_ID \
    --region=europe-west4 \
    --instance=instance-1 \
    --stateful-disk='device-name=foo,source=https://compute.googleapis.com/compute/alpha/projects/PROJECT_ID/zones/europe-west4-a/disks/disk-1,mode=rw,auto-delete=on-permanent-instance-deletion' \
    --stateful-metadata='my-key=VALUE' \
    --stateful-internal-ip=address=192.168.0.10,auto-delete=on-permanent-instance-deletion \
    --stateful-external-ip=address=/projects/PROJECT_ID/regions/europe-west4/addresses/ADDRESS_ID,interface-name=nic1 \
    --project=PROJECT_ID
```

### gcloud beta compute instance-groups managed create-instance

```text
NAME
    gcloud beta compute instance-groups managed create-instance - create a new
        virtual machine instance in a managed instance group with a defined
        name and optionally its stateful configuration

SYNOPSIS
    gcloud beta compute instance-groups managed create-instance NAME
        --instance=INSTANCE
        [--stateful-disk=[auto-delete=AUTO-DELETE],
          [device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]]
        [--stateful-external-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-internal-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed create-instance

```text
NAME
    gcloud alpha compute instance-groups managed create-instance - create a new
        virtual machine instance in a managed instance group with a defined
        name and optionally its stateful configuration

SYNOPSIS
    gcloud alpha compute instance-groups managed create-instance NAME
        --instance=INSTANCE
        [--stateful-disk=[auto-delete=AUTO-DELETE],
          [device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]]
        [--stateful-external-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-internal-ip=[address=ADDRESS],
          [auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]]
        [--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed create-instance` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to create instance in. |
| `gcloud compute instance-groups managed create-instance` | `--instance=INSTANCE` | REQUIRED FLAGS | Unique short name or partial URI of the new Compute Engine instance to create within the managed instance group. |
| `gcloud compute instance-groups managed create-instance` | `--stateful-disk=[auto-delete=AUTO-DELETE],[device-name=DEVICE-NAME],[mode=MODE],[source=SOURCE]` | OPTIONAL FLAGS | Disks considered stateful by the instance group. |
| `gcloud compute instance-groups managed create-instance` | `--stateful-external-ip=[address=ADDRESS],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]` | OPTIONAL FLAGS | Managed instance groups preserve stateful IPs on VM autohealing, update, and recreate events. |
| `gcloud compute instance-groups managed create-instance` | `--stateful-internal-ip=[address=ADDRESS],[auto-delete=AUTO-DELETE],[interface-name=INTERFACE-NAME]` | OPTIONAL FLAGS | Managed instance groups preserve stateful IPs on VM autohealing, update, and recreate events. |
| `gcloud compute instance-groups managed create-instance` | `--stateful-metadata=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | Additional metadata to be made available to the guest operating system in addition to the metadata defined in the instance template. |
| `gcloud compute instance-groups managed create-instance` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to create instance in. |
| `gcloud compute instance-groups managed create-instance` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create-instance` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--stateful-metadata=key=value,...` are written as placeholders (`ADDRESS_ID`, `NAME_ID`, `PROJECT_ID`, `VALUE`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the disk URL in `--stateful-disk` uses `zones/europe-west4`, which is a region, not a zone; the runnable form uses `zones/europe-west4-a` (use the zone of the disk, which must be in the group's region `europe-west4`).
- Adapted (not in the official docs): the examples inside the flag descriptions that change resources also use `--project=PROJECT_ID`, and placeholders for existing resources; replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/create-instance (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
