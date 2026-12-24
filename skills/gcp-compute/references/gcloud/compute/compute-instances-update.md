---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/update
---

# gcloud compute instances update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`INSTANCE_NAME --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances update - update a Compute Engine virtual machine

SYNOPSIS
    gcloud compute instances update INSTANCE_NAME [--[no-]deletion-protection]
        [--[no-]enable-display-device] [--[no-]expose-host-topology]
        [--[no-]graceful-shutdown]
        [--graceful-shutdown-max-duration=GRACEFUL_SHUTDOWN_MAX_DURATION]
        [--identity=IDENTITY] [--[no-]identity-certificate]
        [--identity-type=IDENTITY_TYPE] [--min-cpu-platform=PLATFORM]
        [--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION]
        [--[no-]shielded-integrity-monitoring]
        [--shielded-learn-integrity-policy] [--[no-]shielded-secure-boot]
        [--[no-]shielded-vtpm] [--update-labels=[KEY=VALUE,...]] [--zone=ZONE]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-node-affinities | --node=NODE
          | --node-affinity-file=PATH_TO_FILE | --node-group=NODE_GROUP]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances update updates labels and requested CPU Platform
    for a Compute Engine virtual machine.

EXAMPLES
    To modify the instance 'example-instance' in 'us-central1-a' by adding
    labels 'k0', with value 'value1' and label 'k1' with value 'value2' and
    removing labels with key 'k3', run:

        $ gcloud compute instances update example-instance \
            --zone=us-central1-a --update-labels=k0=value1,k1=value2 \
            --remove-labels=k3 \
            --project=PROJECT_ID

    Labels can be used to identify the instance. To list instances with the
    'k1:value2' label, run:

        $ gcloud compute instances list --filter='labels.k1:value2' \
            --project=PROJECT_ID

    To list only the labels when describing a resource, use --format to filter
    the result:

        $ gcloud compute instances describe example-instance \
            --format="default(labels)" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to update. For details on valid instance names,
        refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --[no-]deletion-protection
        Enables or disables deletion protection for the VM instance. When
        enabled, prevents the instance from being deleted without affecting
        stop, restart, or other update operations. Use --deletion-protection to
        enable and --no-deletion-protection to disable.

     --[no-]enable-display-device
        Enable a display device on VM instances. Use --enable-display-device to
        enable and --no-enable-display-device to disable.

     --[no-]expose-host-topology
        If true, exposes the hashed physical host ID in the VM's
        ResourceStatus. Use --expose-host-topology to enable and
        --no-expose-host-topology to disable.

     --[no-]graceful-shutdown
        Enables or disables graceful shutdown for the instance. Use
        --graceful-shutdown to enable and --no-graceful-shutdown to disable.

     --graceful-shutdown-max-duration=GRACEFUL_SHUTDOWN_MAX_DURATION
        Specifies the maximum time for the graceful shutdown. After this time,
        the instance is set to STOPPING even if tasks are still running.
        Specify the time as the number of hours, minutes, or seconds followed
        by h, m, and s respectively. For example, specify 30m for 30 minutes or
        20m10s for 20 minutes and 10 seconds. The value must be between 1
        second and 1 hour.

     --identity=IDENTITY
        The workload identity to use for the instance.

     --[no-]identity-certificate
        Enables or disables managed workload identity certificates on a VM. Use
        --identity-certificate to enable and --no-identity-certificate to
        disable.

     --identity-type=IDENTITY_TYPE
        Configures the identity type to use for the instance. IDENTITY_TYPE
        must be one of:

         AGENT_IDENTITY
            Use an agent identity.
         IDENTITY_TYPE_UNSPECIFIED
            Use an unspecified identity type.
         SERVICE_ACCOUNT
            Use a service account.

     --min-cpu-platform=PLATFORM
        When specified, the VM will be scheduled on host with specified CPU
        architecture or a newer one. To list available CPU platforms in given
        zone, run:

            $ gcloud compute zones describe ZONE \
              --format="value(availableCpuPlatforms)"

        Default setting is "AUTOMATIC".

        CPU platform selection is available only in selected zones.

        You can find more information on-line:
        https://cloud.google.com/compute/docs/instances/specify-min-cpu-platform

     --most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION
        If specified, Compute Engine returns an error if the update requires a
        higher action to be applied to the instance. If not specified, the
        default will be REFRESH. MOST_DISRUPTIVE_ALLOWED_ACTION must be one of:
        NO_EFFECT, REFRESH, RESTART.

     --[no-]shielded-integrity-monitoring
        Enables monitoring and attestation of the boot integrity of the
        instance. The attestation is performed against the integrity policy
        baseline. This baseline is initially derived from the implicitly
        trusted boot image when the instance is created. This baseline can be
        updated by using gcloud compute instances update
        --shielded-learn-integrity-policy. On Shielded VM instances, integrity
        monitoring is enabled by default. For information about how to modify
        Shielded VM options, see
        https://cloud.google.com/compute/docs/instances/modifying-shielded-vm.
        For information about monitoring integrity on Shielded VM instances,
        see
        https://cloud.google.com/compute/docs/instances/integrity-monitoring."
        Changes to this setting with the update command only take effect after
        stopping and starting the instance. Use --shielded-integrity-monitoring
        to enable and --no-shielded-integrity-monitoring to disable.

     --shielded-learn-integrity-policy
        Causes the instance to re-learn the integrity policy baseline using the
        current instance configuration. Use this flag after any planned
        boot-specific changes in the instance configuration, like kernel
        updates or kernel driver installation.

     --[no-]shielded-secure-boot
        The instance boots with secure boot enabled. On Shielded VM instances,
        Secure Boot is not enabled by default. For information about how to
        modify Shielded VM options, see
        https://cloud.google.com/compute/docs/instances/modifying-shielded-vm.
        Changes to this setting with the update command only take effect after
        stopping and starting the instance. Use --shielded-secure-boot to
        enable and --no-shielded-secure-boot to disable.

     --[no-]shielded-vtpm
        The instance boots with the TPM (Trusted Platform Module) enabled. A
        TPM is a hardware module that can be used for different security
        operations such as remote attestation, encryption, and sealing of keys.
        On Shielded VM instances, vTPM is enabled by default. For information
        about how to modify Shielded VM options, see
        https://cloud.google.com/compute/docs/instances/modifying-shielded-vm.
        Changes to this setting with the update command only take effect after
        stopping and starting the instance. Use --shielded-vtpm to enable and
        --no-shielded-vtpm to disable.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --zone=ZONE
        Zone of the instance to update. If not specified, you might be prompted
        to select a zone (interactive mode only). gcloud attempts to identify
        the appropriate zone by searching for resources in your currently
        active project. If the zone cannot be determined, gcloud prompts you
        for a selection with all available Google Cloud Platform zones.

        To avoid prompting when this flag is omitted, the user can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud compute instances update INSTANCE_NAME --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud compute instances update INSTANCE_NAME --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     Sole Tenancy.

     At most one of these can be specified:

       --clear-node-affinities
          Removes the node affinities field from the instance. If specified,
          the instance node settings will be cleared. The instance will not be
          scheduled onto a sole-tenant node.

       --node=NODE
          The name of the node to schedule this instance on.

       --node-affinity-file=PATH_TO_FILE
          The JSON/YAML file containing the configuration of desired nodes onto
          which this instance could be scheduled. These rules filter the nodes
          according to their node affinity labels. A node's affinity labels
          come from the node template of the group the node is in.

          The file should contain a list of a JSON/YAML objects. For an
          example, see
          https://cloud.google.com/compute/docs/nodes/provisioning-sole-tenant-vms#configure_node_affinity_labels.
          The following list describes the fields:

           key
              Corresponds to the node affinity label keys of the Node resource.
           operator
              Specifies the node selection type. Must be one of: IN: Requires
              Compute Engine to seek for matched nodes. NOT_IN: Requires
              Compute Engine to avoid certain nodes.
           values
              Optional. A list of values which correspond to the node affinity
              label values of the Node resource.

              Use a full or relative path to a local file containing the value
              of node_affinity_file.

       --node-group=NODE_GROUP
          The name of the node group to schedule this instance on.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instances update

        $ gcloud beta compute instances update
```

### gcloud beta compute instances update

```text
NAME
    gcloud beta compute instances update - update a Compute Engine virtual
        machine

SYNOPSIS
    gcloud beta compute instances update INSTANCE_NAME
        [--[no-]deletion-protection] [--[no-]enable-display-device]
        [--[no-]expose-host-topology] [--[no-]graceful-shutdown]
        [--graceful-shutdown-max-duration=GRACEFUL_SHUTDOWN_MAX_DURATION]
        [--identity=IDENTITY] [--[no-]identity-certificate]
        [--identity-type=IDENTITY_TYPE] [--min-cpu-platform=PLATFORM]
        [--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION]
        [--partner-metadata=[NAMESPACE/KEY=VALUE,...]]
        [--partner-metadata-from-file=LOCAL_FILE_PATH]
        [--[no-]shielded-integrity-monitoring]
        [--shielded-learn-integrity-policy] [--[no-]shielded-secure-boot]
        [--[no-]shielded-vtpm] [--update-labels=[KEY=VALUE,...]] [--zone=ZONE]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-node-affinities | --node=NODE
          | --node-affinity-file=PATH_TO_FILE | --node-group=NODE_GROUP]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances update

```text
NAME
    gcloud alpha compute instances update - update a Compute Engine virtual
        machine

SYNOPSIS
    gcloud alpha compute instances update INSTANCE_NAME
        [--[no-]deletion-protection] [--[no-]enable-display-device]
        [--[no-]expose-host-topology] [--[no-]graceful-shutdown]
        [--graceful-shutdown-max-duration=GRACEFUL_SHUTDOWN_MAX_DURATION]
        [--identity=IDENTITY] [--[no-]identity-certificate]
        [--identity-type=IDENTITY_TYPE] [--min-cpu-platform=PLATFORM]
        [--minimal-action=MINIMAL_ACTION]
        [--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION]
        [--partner-metadata=[NAMESPACE/KEY=VALUE,...]]
        [--partner-metadata-from-file=LOCAL_FILE_PATH]
        [--[no-]shielded-integrity-monitoring]
        [--shielded-learn-integrity-policy] [--[no-]shielded-secure-boot]
        [--[no-]shielded-vtpm] [--update-labels=[KEY=VALUE,...]] [--zone=ZONE]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-management-interfaces
          | --management-interface=[ipv4-address=IPV4-ADDRESS],
          [ipv6-address=IPV6-ADDRESS],[key=KEY],[network=NETWORK],
          [subnetwork=SUBNETWORK],[trust-config=TRUST-CONFIG],[type=TYPE]]
        [--clear-node-affinities | --node=NODE
          | --node-affinity-file=PATH_TO_FILE | --node-group=NODE_GROUP]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances update` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to update. |
| `gcloud compute instances update` | `--[no-]deletion-protection` | FLAGS | Enables or disables deletion protection for the VM instance. |
| `gcloud compute instances update` | `--[no-]enable-display-device` | FLAGS | Enable a display device on VM instances. |
| `gcloud compute instances update` | `--[no-]expose-host-topology` | FLAGS | If true, exposes the hashed physical host ID in the VM's ResourceStatus. |
| `gcloud compute instances update` | `--[no-]graceful-shutdown` | FLAGS | Enables or disables graceful shutdown for the instance. |
| `gcloud compute instances update` | `--graceful-shutdown-max-duration=GRACEFUL_SHUTDOWN_MAX_DURATION` | FLAGS | Specifies the maximum time for the graceful shutdown. |
| `gcloud compute instances update` | `--identity=IDENTITY` | FLAGS | The workload identity to use for the instance. |
| `gcloud compute instances update` | `--[no-]identity-certificate` | FLAGS | Enables or disables managed workload identity certificates on a VM. |
| `gcloud compute instances update` | `--identity-type=IDENTITY_TYPE` | FLAGS | Configures the identity type to use for the instance. |
| `gcloud compute instances update` | `--min-cpu-platform=PLATFORM` | FLAGS | When specified, the VM will be scheduled on host with specified CPU architecture or a newer one. |
| `gcloud compute instances update` | `--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION` | FLAGS | If specified, Compute Engine returns an error if the update requires a higher action to be applied to the instance. |
| `gcloud compute instances update` | `--[no-]shielded-integrity-monitoring` | FLAGS | Enables monitoring and attestation of the boot integrity of the instance. |
| `gcloud compute instances update` | `--shielded-learn-integrity-policy` | FLAGS | Causes the instance to re-learn the integrity policy baseline using the current instance configuration. |
| `gcloud compute instances update` | `--[no-]shielded-secure-boot` | FLAGS | The instance boots with secure boot enabled. |
| `gcloud compute instances update` | `--[no-]shielded-vtpm` | FLAGS | The instance boots with the TPM (Trusted Platform Module) enabled. |
| `gcloud compute instances update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud compute instances update` | `--zone=ZONE` | FLAGS | Zone of the instance to update. |
| `gcloud compute instances update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud compute instances update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud compute instances update` | `--clear-node-affinities` | FLAGS | Removes the node affinities field from the instance. |
| `gcloud compute instances update` | `--node=NODE` | FLAGS | The name of the node to schedule this instance on. |
| `gcloud compute instances update` | `--node-affinity-file=PATH_TO_FILE` | FLAGS | The JSON/YAML file containing the configuration of desired nodes onto which this instance could be scheduled. |
| `gcloud compute instances update` | `--node-group=NODE_GROUP` | FLAGS | The name of the node group to schedule this instance on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud compute instances update` (added: `INSTANCE_NAME --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
