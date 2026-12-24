---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/tpu-vm/create
---

# gcloud compute tpus tpu-vm create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute tpus tpu-vm create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TPU_ID`), and adds `--zone=ZONE`, which the SYNOPSIS requires, also in its description; the `--data-disk` example in its description names the project with the `PROJECT_ID` placeholder and is written on one line (the official text breaks the `source=...,mode=...` value across lines, which a shell reads as two arguments); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute tpus tpu-vm create - create a new Cloud TPU VM node

SYNOPSIS
    gcloud compute tpus tpu-vm create (TPU : --zone=ZONE) --version=VERSION
        [--async] [--boot-disk=[KEY=VALUE,...]]
        [--data-disk=[mode=MODE],[source=SOURCE]] [--description=DESCRIPTION]
        [--internal-ips] [--labels=[KEY=VALUE,...]]
        [--metadata=[KEY=VALUE,...]] [--metadata-from-file=[KEY=VALUE,...]]
        [--network=NETWORK; default="default"] [--preemptible]
        [--queue-count=QUEUE_COUNT] [--range=RANGE] [--reserved]
        [--scopes=[SCOPES,...]] [--service-account=SERVICE_ACCOUNT]
        [--shielded-secure-boot] [--spot] [--subnetwork=SUBNETWORK]
        [--tags=[TAGS,...]]
        [--accelerator-type=ACCELERATOR_TYPE; default="v2-8"
          | --topology=TOPOLOGY --type=TYPE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Cloud TPU VM node.

EXAMPLES
    To create a TPU VM node with ID TPU_ID in the default user project, network
    and compute/zone (with other defaults supplied by API), run:

        $ gcloud compute tpus tpu-vm create TPU_ID \
            --project=PROJECT_ID \
            --zone=ZONE

    To create a TPU VM node in a specific network, run:

        $ gcloud compute tpus tpu-vm create TPU_ID --zone=us-central1-a \
            --network=my-tf-network --description='My TPU VM' \
            --version='v2-alpha' \
            --project=PROJECT_ID

    To create a small TPU VM v2 pod, run:

        $ gcloud compute tpus tpu-vm create TPU_ID --zone=us-central1-a \
            --accelerator-type='v2-32' --description='My TPU VM' \
            --version='v2-alpha' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Tpu resource - Name of the Cloud TPU VM node to create. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument tpu on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TPU
          ID of the tpu or fully qualified identifier for the tpu.

          To set the tpu attribute:
          + provide the argument tpu on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          Zone of the Cloud TPU.

          If not specified, will use default compute/zone.

          To set the zone attribute:
          + provide the argument tpu on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

REQUIRED FLAGS
     --version=VERSION
        Runtime version for the TPU, such as 2.3.

        For a list of available versions run:

        gcloud compute tpus tpu-vm versions list

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --boot-disk=[KEY=VALUE,...]
        Specifies the boot disk configuration.

            $ gcloud compute tpus tpu-vm create \
                  --boot-disk kms-key=<full_kms_key_name_here>

        The following keys are allowed:

         kms-key
            Specifies the fully qualified Cloud KMS cryptokey name which will
            be used to protect the disk. KMS cryptokey name format:
            projects/<kms-project>/locations/<kms-location>/keyRings/<kms-keyring>/cryptoKeys/<key-name>

     --data-disk=[mode=MODE],[source=SOURCE]
        Additional data disks for the TPU VM.

        This flag must be repeated to provide multiple data disks. For example:

            $ gcloud compute tpus tpu-vm create \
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

     --internal-ips
        Indicate that the IP addresses for the node should be internal. The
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

     --preemptible
        If provided, the TPU will be preemptible and time-limited. It may be
        preempted to free up resources for standard TPUs, and will only be able
        to run for a limited amount of time.

        Preemptible TPUs cannot be restarted.

     --queue-count=QUEUE_COUNT
        Specifies the networking queue count for TPU VM instances. Both Rx and
        Tx queues will be set to this number. If it's not specified, a default
        queue count will be assigned. For Virtio-net, each interface will get
        min(floor(#vCPU / #vNIC), 32) queues. For gVNIC, each interface will
        get min(floor(#vCPU / #vNIC / 2), 16) queues.

     --range=RANGE
        CIDR Range for the TPU.

        The IP range that the TPU will select an IP address from. Must be in
        CIDR notation and a /29 range, for example 192.168.0.0/29. Errors will
        occur if the CIDR range has already been used for a currently existing
        TPU, the CIDR range conflicts with any networks in the user's provided
        network, or the provided network is peered with another network that is
        using that CIDR range.

     --reserved
        When specified, will attempt to create the TPU node under reservations
        made in the current project. The reservations can be made separately
        but used in aggregated form. i.e., the user can make a reservation of
        128 V2 TPUs and later on make another reservation of 128 V2 TPUs then
        creates a v2-256 TPU instance. If there exists no reservation or not
        sufficient amount of reserved cores under the project, the request will
        fail due to lack of capacity.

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
        If specified, create this VM as a spot VM. Spot VMs make unused
        capacity available at highly discounted rates. Spot VMs may be
        preempted at any time if the capacity is needed, but unless preempted
        there is no limit on runtime duration. Spot VM TPUs cannot be
        restarted, and must be recreated again.

     --subnetwork=SUBNETWORK
        Subnetwork that this TPU will be a part of.

     --tags=[TAGS,...]
        Tags to apply to the TPU Node. Tags are used to identify valid sources
        or targets for network firewalls. See
        https://cloud.google.com/vpc/docs/add-remove-network-tags for more
        details.

     Specify a TPU node in either chips or cores

     At most one of these can be specified:

       Core based TPU configuration

       --accelerator-type=ACCELERATOR_TYPE; default="v2-8"
          TPU accelerator type for the TPU. If not specified, this defaults to
          v2-8.

          For a list of available accelerator types run:

          gcloud compute tpus tpu-vm accelerator-types list

       Chip based TPU configuration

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

        $ gcloud alpha compute tpus tpu-vm create
```

### gcloud alpha compute tpus tpu-vm create

```text
NAME
    gcloud alpha compute tpus tpu-vm create - create a new Cloud TPU VM node

SYNOPSIS
    gcloud alpha compute tpus tpu-vm create (TPU : --zone=ZONE)
        --version=VERSION [--async] [--autocheckpoint-enabled]
        [--boot-disk=[KEY=VALUE,...]] [--data-disk=[mode=MODE],[source=SOURCE]]
        [--description=DESCRIPTION] [--image=IMAGE] [--internal-ips]
        [--labels=[KEY=VALUE,...]] [--metadata=[KEY=VALUE,...]]
        [--metadata-from-file=[KEY=VALUE,...]]
        [--network=NETWORK; default="default"] [--preemptible]
        [--provisioning-model=PROVISIONING_MODEL] [--queue-count=QUEUE_COUNT]
        [--range=RANGE] [--reservation=RESERVATION] [--reserved]
        [--scopes=[SCOPES,...]] [--service-account=SERVICE_ACCOUNT]
        [--shielded-secure-boot] [--spot] [--subnetwork=SUBNETWORK]
        [--tags=[TAGS,...]]
        [--accelerator-type=ACCELERATOR_TYPE; default="v2-8"
          | --topology=TOPOLOGY --type=TYPE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute tpus tpu-vm create` | `TPU` | POSITIONAL ARGUMENTS | ID of the tpu or fully qualified identifier for the tpu. |
| `gcloud compute tpus tpu-vm create` | `--zone=ZONE` | POSITIONAL ARGUMENTS | Zone of the Cloud TPU. |
| `gcloud compute tpus tpu-vm create` | `--version=VERSION` | REQUIRED FLAGS | Runtime version for the TPU, such as 2.3. |
| `gcloud compute tpus tpu-vm create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute tpus tpu-vm create` | `--boot-disk=[KEY=VALUE,...]` | OPTIONAL FLAGS | Specifies the boot disk configuration. |
| `gcloud compute tpus tpu-vm create` | `--data-disk=[mode=MODE],[source=SOURCE]` | OPTIONAL FLAGS | Additional data disks for the TPU VM. |
| `gcloud compute tpus tpu-vm create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Text description of the TPU. |
| `gcloud compute tpus tpu-vm create` | `--internal-ips` | OPTIONAL FLAGS | Indicate that the IP addresses for the node should be internal. |
| `gcloud compute tpus tpu-vm create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | Resource labels to represent user-provided metadata. |
| `gcloud compute tpus tpu-vm create` | `--metadata=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of comma-separated metadata key-value pairs for the Cloud TPU VM node. |
| `gcloud compute tpus tpu-vm create` | `--metadata-from-file=[KEY=VALUE,...]` | OPTIONAL FLAGS | Same as --metadata except the value for the entry will be read from a local file. |
| `gcloud compute tpus tpu-vm create` | `--network=NETWORK` | OPTIONAL FLAGS | Network that this TPU will be a part of. Default: "default". |
| `gcloud compute tpus tpu-vm create` | `--preemptible` | OPTIONAL FLAGS | If provided, the TPU will be preemptible and time-limited. |
| `gcloud compute tpus tpu-vm create` | `--queue-count=QUEUE_COUNT` | OPTIONAL FLAGS | Specifies the networking queue count for TPU VM instances. |
| `gcloud compute tpus tpu-vm create` | `--range=RANGE` | OPTIONAL FLAGS | CIDR Range for the TPU. |
| `gcloud compute tpus tpu-vm create` | `--reserved` | OPTIONAL FLAGS | When specified, will attempt to create the TPU node under reservations made in the current project. |
| `gcloud compute tpus tpu-vm create` | `--scopes=[SCOPES,...]` | OPTIONAL FLAGS | List of comma-separated scopes to be made available for the service account. |
| `gcloud compute tpus tpu-vm create` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | Email address of the service account. |
| `gcloud compute tpus tpu-vm create` | `--shielded-secure-boot` | OPTIONAL FLAGS | Specifies that the TPU instances are created with secure boot enabled. |
| `gcloud compute tpus tpu-vm create` | `--spot` | OPTIONAL FLAGS | If specified, create this VM as a spot VM. |
| `gcloud compute tpus tpu-vm create` | `--subnetwork=SUBNETWORK` | OPTIONAL FLAGS | Subnetwork that this TPU will be a part of. |
| `gcloud compute tpus tpu-vm create` | `--tags=[TAGS,...]` | OPTIONAL FLAGS | Tags to apply to the TPU Node. |
| `gcloud compute tpus tpu-vm create` | `--accelerator-type=ACCELERATOR_TYPE` | OPTIONAL FLAGS | TPU accelerator type for the TPU. Default: "v2-8". |
| `gcloud compute tpus tpu-vm create` | `--topology=TOPOLOGY` | OPTIONAL FLAGS | Physical chip topology or grid dimensions for the TPU resource, specified as a 2D or 3D layout string depending on the TPU generation (for example, 2x4 or 2x2x4). |
| `gcloud compute tpus tpu-vm create` | `--type=TYPE` | OPTIONAL FLAGS | Type of TPU. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; the name that an example gives to the new resource is also written as a placeholder) are written as placeholders (`TPU_ID`), also in their descriptions. Examples that omit the `--zone` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--zone=ZONE`.
- Incomplete example: the `gcloud compute tpus tpu-vm create` example omits `--version`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --version: Must be specified."). Add the required flag (see FLAGS on this page).
- Corrected from the official docs: the value example in the `--data-disk` flag description names a fixed project (such as `my-project`) in the full resource name; this page writes the placeholder `PROJECT_ID` there (Adapted). Replace it with your value.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/tpu-vm/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
