---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/queued-resources/create
---

# gcloud compute tpus queued-resources create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute tpus queued-resources create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the `--data-disk` example in its description names the project with the `PROJECT_ID` placeholder and is written on one line (the official text breaks the `source=...,mode=...` value across lines, which a shell reads as two arguments); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute tpus queued-resources create - create a Queued Resource

SYNOPSIS
    gcloud compute tpus queued-resources create (QUEUED_RESOURCE : --zone=ZONE)
        --runtime-version=RUNTIME_VERSION
        (--accelerator-type=ACCELERATOR_TYPE | --topology=TOPOLOGY --type=TYPE)
        (--node-id=NODE_ID
          | [--node-count=NODE_COUNT : --node-prefix=NODE_PREFIX]) [--async]
        [--boot-disk=[KEY=VALUE,...]] [--data-disk=[mode=MODE],[source=SOURCE]]
        [--description=DESCRIPTION] [--guaranteed] [--internal-ips]
        [--labels=[KEY=VALUE,...]] [--metadata=[KEY=VALUE,...]]
        [--metadata-from-file=[KEY=VALUE,...]]
        [--network=NETWORK; default="default"] [--range=RANGE] [--reserved]
        [--scopes=[SCOPES,...]] [--service-account=SERVICE_ACCOUNT]
        [--shielded-secure-boot] [--spot] [--subnetwork=SUBNETWORK]
        [--tags=[TAGS,...]] [--valid-after-duration=VALID_AFTER_DURATION]
        [--valid-after-time=VALID_AFTER_TIME]
        [--valid-until-duration=VALID_UNTIL_DURATION]
        [--valid-until-time=VALID_UNTIL_TIME]
        [--reservation-host-folder=RESERVATION_HOST_FOLDER
          --reservation-host-organization=RESERVATION_HOST_ORGANIZATION
          --reservation-host-project=RESERVATION_HOST_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Queued Resource with the specified attributes.

EXAMPLES
    To create a Queued Resource with ID my-queued-resource in zone
    us-central2-b and project PROJECT_ID, run:

        $ gcloud compute tpus queued-resources create my-queued-resource \
            --accelerator-type=v4-8 --runtime-version=v2-alpha-tpuv4 \
            --node-id=my-node-001 --zone=us-central2-b --project=PROJECT_ID

    To create a Queued Resource with multiple nodes, run:

        $ gcloud compute tpus queued-resources create my-queued-resource \
            --accelerator-type=v4-8 --runtime-version=v2-alpha-tpuv4 \
            --node-count=2 --zone=us-central2-b --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Queued resource resource - The Queued Resource you want to create. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument queued_resource on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       QUEUED_RESOURCE
          ID of the queued_resource or fully qualified identifier for the
          queued_resource.

          To set the queued_resource attribute:
          + provide the argument queued_resource on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The compute/zone of the Cloud TPU.

          If not specified, will use default compute/zone.

          To set the zone attribute:
          + provide the argument queued_resource on the command line with a
            fully specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

REQUIRED FLAGS
     --runtime-version=RUNTIME_VERSION
        Runtime version for the TPU, such as tpu-ubuntu2204-base.

     Specify a chip-based or core-based TPU node.

     Exactly one of these must be specified:

       Core-based TPU configuration

       --accelerator-type=ACCELERATOR_TYPE
          Hardware configuration and topology type for the Tensor Processing
          Unit (TPU), which determines the TPU version and the number of tensor
          cores or chips to allocate (for example, v2-8, v3-8, or v4-128).

       Chip-based TPU configuration

       --topology=TOPOLOGY
          Physical chip topology or grid dimensions for the TPU resource,
          specified as a 2D or 3D layout string depending on the TPU generation
          (for example, 2x4 or 2x2x4). Defines the hardware interconnect
          structure of the requested capacity and cannot be specified together
          with --accelerator-type.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --type=TYPE
          Type of TPU. TYPE must be one of: v2, v3, v4.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

     Specify TPU node(s) with either a single node id or a node count and an
     optional node prefix

     Exactly one of these must be specified:

       Single node creation

       --node-id=NODE_ID
          Unqualified node identifier used to identify the node in the project
          once provisioned.

          To request a resource with multiple nodes, in place of --node-id, use
          --node-count to specify the number of nodes and optionally use
          --node-prefix to specify the prefix for each node.

       Multinode creation

       --node-count=NODE_COUNT
          The number of nodes in a multislice provision, also used to generate
          the qualified name for nodes in the provision. Value must be greater
          than 1.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --node-prefix=NODE_PREFIX
          Node prefix used to generate the qualified name of each node the
          multislice node provision. If not supplied, the queued resource id
          will be used as the prefix.

          Must also specify --node-count.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --boot-disk=[KEY=VALUE,...]
        Specifies the boot disk configuration.

            $ gcloud compute tpus queued-resources create \
                  --boot-disk kms-key=<full_kms_key_name_here>

        The following keys are allowed:

         kms-key
            Specifies the fully qualified Cloud KMS cryptokey name which will
            be used to protect the disk. KMS cryptokey name format:
            projects/<kms-project>/locations/<kms-location>/keyRings/<kms-keyring>/cryptoKeys/<key-name>

     --data-disk=[mode=MODE],[source=SOURCE]
        Additional data disks for the TPU VM.

        This flag must be repeated to provide multiple data disks. For example:

            $ gcloud compute tpus queued-resources create \
                --data-disk \
                source=projects/PROJECT_ID/zones/us-central1-c/disks/my-disk,mode=read-only

        The following keys are allowed:

         source
            Specifies the full path to an existing disk. Required. The disk
            must be in the same zone.

         mode
            Specifies the mode in which to attach this disk. Valid options are
            'read-write', 'read-only'. If not specified, the default is
            'read-write'.

     --description=DESCRIPTION
        Text description of the TPU.

     --guaranteed
        If provided, the Node requested here will only be scheduled at the
        'guaranteed' tier.

     --internal-ips
        Indicates that the IP addresses for the node should be internal. The
        default is that external IP addresses will be associated with the TPU
        workers.

     --labels=[KEY=VALUE,...]
        Resource labels to represent user-provided metadata. See
        https://cloud.google.com/compute/docs/labeling-resources for details.

     --metadata=[KEY=VALUE,...]
        List of comma-separated metadata key-value pairs for the Cloud TPU VM
        node. Example: --metadata='key1=value1,key2=value2'

     --metadata-from-file=[KEY=VALUE,...]
        Same as --metadata except the value for the entry will be read from a
        local file. Example: --metadata-from-file='key1=value1.txt'

     --network=NETWORK; default="default"
        Network that this TPU will be a part of.

     --range=RANGE
        CIDR range for the TPU.

        The IP range that the TPU will select an IP address from. Must be in
        CIDR notation and a /29 range, for example 192.168.0.0/29. Errors will
        occur if the CIDR range has already been used for a currently existing
        TPU, the CIDR range conflicts with any networks in the user's provided
        network, or the provided network is peered with another network that is
        using that CIDR range.

     --reserved
        Specifies the request should be scheduled on reserved capacity.

        If --reservation-host-project, --reservation-host-folder, or
        --reservation-host-organization are present then this flag has no
        effect.

     --scopes=[SCOPES,...]
        List of comma-separated scopes to be made available for the service
        account.

     --service-account=SERVICE_ACCOUNT
        Email address of the service account. If empty, default Google Compute
        Engine service account will be used.

     --shielded-secure-boot
        Specifies that the TPU instances are created with secure boot enabled.
        This implicitly makes them Shielded VM instances.

     --spot
        If provided, the Node requested here will be created as Spot VMs.

     --subnetwork=SUBNETWORK
        Subnetwork that this TPU will be a part of.

     --tags=[TAGS,...]
        Tags to apply to the TPU Node. Tags are used to identify valid sources
        or targets for network firewalls. See
        https://cloud.google.com/vpc/docs/add-remove-network-tags for more
        details.

     --valid-after-duration=VALID_AFTER_DURATION
        A duration before which the TPU must not be provisioned, relative to
        the current time. See $ gcloud topic datetimes for information on
        duration formats.

     --valid-after-time=VALID_AFTER_TIME
        An absolute time before which the TPU must not be provisioned. See $
        gcloud topic datetimes for information on duration formats.

     --valid-until-duration=VALID_UNTIL_DURATION
        A duration after which the TPU must not be provisioned, relative to the
        current time. See $ gcloud topic datetimes for information on duration
        formats.

     --valid-until-time=VALID_UNTIL_TIME
        An absolute time after which resources must not be created. See $
        gcloud topic datetimes for information on duration formats.

     --reservation-host-folder=RESERVATION_HOST_FOLDER
        The folder hosting the reservation that the TPU should use. Only one
        reservation host entity may be specified.

     --reservation-host-organization=RESERVATION_HOST_ORGANIZATION
        The organization hosting the reservation that the TPU should use. Only
        one reservation host entity may be specified.

     --reservation-host-project=RESERVATION_HOST_PROJECT
        The project hosting the reservation that the TPU should use. Only one
        reservation host entity may be specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the tpu/v2 API. The full documentation for this API can
    be found at: https://cloud.google.com/tpu/

NOTES
    This variant is also available:

        $ gcloud alpha compute tpus queued-resources create
```

### gcloud alpha compute tpus queued-resources create

```text
NAME
    gcloud alpha compute tpus queued-resources create - create a Queued
        Resource

SYNOPSIS
    gcloud alpha compute tpus queued-resources create
        (QUEUED_RESOURCE : --zone=ZONE) --runtime-version=RUNTIME_VERSION
        (--accelerator-type=ACCELERATOR_TYPE | --topology=TOPOLOGY --type=TYPE)
        (--node-id=NODE_ID | [--node-count=NODE_COUNT
          : --node-prefix=NODE_PREFIX --workload-type=WORKLOAD_TYPE]) [--async]
        [--autocheckpoint-enabled] [--best-effort]
        [--boot-disk=[KEY=VALUE,...]] [--data-disk=[mode=MODE],[source=SOURCE]]
        [--description=DESCRIPTION] [--guaranteed] [--labels=[KEY=VALUE,...]]
        [--max-run-duration=MAX_RUN_DURATION] [--metadata=[KEY=VALUE,...]]
        [--metadata-from-file=[KEY=VALUE,...]]
        [--provisioning-model=PROVISIONING_MODEL] [--range=RANGE] [--reserved]
        [--scopes=[SCOPES,...]] [--service-account=SERVICE_ACCOUNT]
        [--shielded-secure-boot] [--spot] [--tags=[TAGS,...]]
        [--valid-after-duration=VALID_AFTER_DURATION]
        [--valid-after-time=VALID_AFTER_TIME]
        [--valid-until-duration=VALID_UNTIL_DURATION]
        [--valid-until-time=VALID_UNTIL_TIME]
        [--network-config=[external-ips=EXTERNAL-IPS],
          [network=NETWORK],[subnetwork=SUBNETWORK] | --internal-ips
          --network=NETWORK; default="default" --subnetwork=SUBNETWORK]
        [--reservation=RESERVATION
          | --reservation-host-folder=RESERVATION_HOST_FOLDER
          --reservation-host-organization=RESERVATION_HOST_ORGANIZATION
          --reservation-host-project=RESERVATION_HOST_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute tpus queued-resources create` | `QUEUED_RESOURCE` | POSITIONAL ARGUMENTS | ID of the queued\_resource or fully qualified identifier for the queued\_resource. |
| `gcloud compute tpus queued-resources create` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The compute/zone of the Cloud TPU. |
| `gcloud compute tpus queued-resources create` | `--runtime-version=RUNTIME_VERSION` | REQUIRED FLAGS | Runtime version for the TPU, such as tpu-ubuntu2204-base. |
| `gcloud compute tpus queued-resources create` | `--accelerator-type=ACCELERATOR_TYPE` | REQUIRED FLAGS | Hardware configuration and topology type for the Tensor Processing Unit (TPU), which determines the TPU version and the number of tensor cores or chips to allocate (for example, v2-8, v3-8, or v4-128). |
| `gcloud compute tpus queued-resources create` | `--topology=TOPOLOGY` | REQUIRED FLAGS | Physical chip topology or grid dimensions for the TPU resource, specified as a 2D or 3D layout string depending on the TPU generation (for example, 2x4 or 2x2x4). |
| `gcloud compute tpus queued-resources create` | `--type=TYPE` | REQUIRED FLAGS | Type of TPU. |
| `gcloud compute tpus queued-resources create` | `--node-id=NODE_ID` | REQUIRED FLAGS | Unqualified node identifier used to identify the node in the project once provisioned. |
| `gcloud compute tpus queued-resources create` | `--node-count=NODE_COUNT` | REQUIRED FLAGS | The number of nodes in a multislice provision, also used to generate the qualified name for nodes in the provision. |
| `gcloud compute tpus queued-resources create` | `--node-prefix=NODE_PREFIX` | REQUIRED FLAGS | Node prefix used to generate the qualified name of each node the multislice node provision. |
| `gcloud compute tpus queued-resources create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute tpus queued-resources create` | `--boot-disk=[KEY=VALUE,...]` | OPTIONAL FLAGS | Specifies the boot disk configuration. |
| `gcloud compute tpus queued-resources create` | `--data-disk=[mode=MODE],[source=SOURCE]` | OPTIONAL FLAGS | Additional data disks for the TPU VM. |
| `gcloud compute tpus queued-resources create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Text description of the TPU. |
| `gcloud compute tpus queued-resources create` | `--guaranteed` | OPTIONAL FLAGS | If provided, the Node requested here will only be scheduled at the 'guaranteed' tier. |
| `gcloud compute tpus queued-resources create` | `--internal-ips` | OPTIONAL FLAGS | Indicates that the IP addresses for the node should be internal. |
| `gcloud compute tpus queued-resources create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | Resource labels to represent user-provided metadata. |
| `gcloud compute tpus queued-resources create` | `--metadata=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of comma-separated metadata key-value pairs for the Cloud TPU VM node. |
| `gcloud compute tpus queued-resources create` | `--metadata-from-file=[KEY=VALUE,...]` | OPTIONAL FLAGS | Same as --metadata except the value for the entry will be read from a local file. |
| `gcloud compute tpus queued-resources create` | `--network=NETWORK` | OPTIONAL FLAGS | Network that this TPU will be a part of. Default: "default". |
| `gcloud compute tpus queued-resources create` | `--range=RANGE` | OPTIONAL FLAGS | CIDR range for the TPU. |
| `gcloud compute tpus queued-resources create` | `--reserved` | OPTIONAL FLAGS | Specifies the request should be scheduled on reserved capacity. |
| `gcloud compute tpus queued-resources create` | `--scopes=[SCOPES,...]` | OPTIONAL FLAGS | List of comma-separated scopes to be made available for the service account. |
| `gcloud compute tpus queued-resources create` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | Email address of the service account. |
| `gcloud compute tpus queued-resources create` | `--shielded-secure-boot` | OPTIONAL FLAGS | Specifies that the TPU instances are created with secure boot enabled. |
| `gcloud compute tpus queued-resources create` | `--spot` | OPTIONAL FLAGS | If provided, the Node requested here will be created as Spot VMs. |
| `gcloud compute tpus queued-resources create` | `--subnetwork=SUBNETWORK` | OPTIONAL FLAGS | Subnetwork that this TPU will be a part of. |
| `gcloud compute tpus queued-resources create` | `--tags=[TAGS,...]` | OPTIONAL FLAGS | Tags to apply to the TPU Node. |
| `gcloud compute tpus queued-resources create` | `--valid-after-duration=VALID_AFTER_DURATION` | OPTIONAL FLAGS | A duration before which the TPU must not be provisioned, relative to the current time. |
| `gcloud compute tpus queued-resources create` | `--valid-after-time=VALID_AFTER_TIME` | OPTIONAL FLAGS | An absolute time before which the TPU must not be provisioned. |
| `gcloud compute tpus queued-resources create` | `--valid-until-duration=VALID_UNTIL_DURATION` | OPTIONAL FLAGS | A duration after which the TPU must not be provisioned, relative to the current time. |
| `gcloud compute tpus queued-resources create` | `--valid-until-time=VALID_UNTIL_TIME` | OPTIONAL FLAGS | An absolute time after which resources must not be created. |
| `gcloud compute tpus queued-resources create` | `--reservation-host-folder=RESERVATION_HOST_FOLDER` | OPTIONAL FLAGS | The folder hosting the reservation that the TPU should use. |
| `gcloud compute tpus queued-resources create` | `--reservation-host-organization=RESERVATION_HOST_ORGANIZATION` | OPTIONAL FLAGS | The organization hosting the reservation that the TPU should use. |
| `gcloud compute tpus queued-resources create` | `--reservation-host-project=RESERVATION_HOST_PROJECT` | OPTIONAL FLAGS | The project hosting the reservation that the TPU should use. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the value example in the `--data-disk` flag description names a fixed project (such as `my-project`) in the full resource name; this page writes the placeholder `PROJECT_ID` there (Adapted). Replace it with your value.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/queued-resources/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
