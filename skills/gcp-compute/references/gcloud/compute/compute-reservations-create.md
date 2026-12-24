---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/create
---

# gcloud compute reservations create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute reservations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute reservations create - create a Compute Engine reservation

SYNOPSIS
    gcloud compute reservations create RESERVATION
        (--vm-count=VM_COUNT
          (--source-instance-template=SOURCE_INSTANCE_TEMPLATE
          | [--machine-type=MACHINE_TYPE
          : --accelerator=[count=COUNT],[type=TYPE]
          --local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]
          --min-cpu-platform=MIN_CPU_PLATFORM])
          : --require-specific-reservation --resource-policies=[KEY=VALUE,...])
        [--description=DESCRIPTION]
        [--reservation-sharing-policy=RESERVATION_SHARING_POLICY]
        [--resource-manager-tags=[KEY=VALUE,...]] [--zone=ZONE]
        [--share-setting=SHARE_SETTING
          --share-with=SHARE_WITH,[SHARE_WITH,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Compute Engine reservation.

EXAMPLES
    To create a Compute Engine reservation by specifying VM properties using an
    instance template, run:

        $ gcloud compute reservations create my-reservation --vm-count=1 \
          --source-instance-template=example-instance-template \
          --zone=fake-zone \
          --project=PROJECT_ID

    To create a Compute Engine reservation by directly specifying VM
    properties, run:

        $ gcloud compute reservations create my-reservation --vm-count=1 \
          --machine-type=custom-8-10240 \
          --min-cpu-platform="Intel Haswell" \
          --accelerator=count=2,type=nvidia-tesla-v100 \
          --local-ssd=size=375,interface=scsi --zone=fake-zone \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESERVATION
        Name of the Compute Engine reservation to create. The name must be
        unique within the specified project and zone, be 1 to 63 characters
        long, start with a lowercase letter, end with a lowercase letter or
        number, and contain only lowercase letters, numbers, and hyphens.

REQUIRED FLAGS
     Manage the SpecificSKU reservation properties.

     This must be specified.

       --vm-count=VM_COUNT
          The number of VM instances that are allocated to this reservation.
          The value of this field must be an int in the range [1, 1000].

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --require-specific-reservation
          Indicates whether the reservation can be consumed by VMs with "any
          reservation" defined. If enabled, then only VMs that target this
          reservation by name using --reservation-affinity=specific can consume
          from this reservation.

       --resource-policies=[KEY=VALUE,...]
          The resource policies to include in this reservation. If you omit
          this flag, no resource policies are added. You can specify any string
          as the key, and specify the name of a resource policy as the value.

       Manage the instance properties for the SpecificSKU reservation.

       Exactly one of these must be specified:

         --source-instance-template=SOURCE_INSTANCE_TEMPLATE
            The url of the instance template that will be used to populate the
            fields of the reservation. Instance properties can not be defined
            in addition to source instance template.

         Or at least one of these can be specified:

           Define the individual instance properties for the SpecificSKU
           reservation.

           --machine-type=MACHINE_TYPE
              Name of the predefined or custom machine type to reserve (for
              example, n2-standard-4). To specify a custom machine type, format
              the string as custom-VCPUS-MEMORY, where VCPUS is the integer
              number of vCPUs and MEMORY is the integer amount of memory in MB.
              For example, custom-32-29440 configures 32 vCPUs and 29440 MB of
              memory.

              Different reservation types restrict the available machine
              series. To review the machine series and types that each
              reservation type supports, see
              https://docs.cloud.google.com/compute/docs/instances/choose-reservation-type#comparison.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --accelerator=[count=COUNT],[type=TYPE]
              Manage the configuration of the type and number of accelerator
              cards attached.
               count
                  The number of accelerators to attach to each instance in the
                  reservation.
               type
                  The specific type (e.g. nvidia-tesla-k80 for nVidia Tesla
                  K80) of accelerator to attach to instances in the
                  reservation. Use gcloud compute accelerator-types list to
                  learn about all available accelerator types.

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

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional description of the reservation to create.

     --reservation-sharing-policy=RESERVATION_SHARING_POLICY
        Reservation sharing policy that specifies whether the reservation
        capacity can be shared with Google Cloud services.
        RESERVATION_SHARING_POLICY must be one of:

         ALLOW_ALL
            Reservation can be shared with Google Cloud services.
         DISALLOW_ALL
            Reservation cannot be shared with Google Cloud services. If you
            omit this flag during creation, then the default value is
            DISALLOW_ALL.

     --resource-manager-tags=[KEY=VALUE,...]
        Resource manager tags to be bound to the reservation.

     --zone=ZONE
        Zone of the reservation to create. If not specified and the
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

     Manage the properties of a shared reservation.

     --share-setting=SHARE_SETTING
        The projects that can use the reservation. SHARE_SETTING must be one
        of:

         local
            Only your project can use the reservation. This is the default
            value.
         projects
            Your project and up to 100 other projects within your project's
            organization can use the reservation. If you specify this value,
            then you must also include the --share-with flag in the command.

     --share-with=SHARE_WITH,[SHARE_WITH,...]
        If this reservation is shared (--share-setting=projects), then specify
        a comma-separated list of projects to share the reservation with. List
        projects using project IDs or project numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute reservations create

        $ gcloud beta compute reservations create
```

### gcloud beta compute reservations create

```text
NAME
    gcloud beta compute reservations create - create a Compute Engine
        reservation

SYNOPSIS
    gcloud beta compute reservations create RESERVATION
        (--vm-count=VM_COUNT
          (--source-instance-template=SOURCE_INSTANCE_TEMPLATE
          | [--machine-type=MACHINE_TYPE
          : --accelerator=[count=COUNT],[type=TYPE]
          --local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]
          --min-cpu-platform=MIN_CPU_PLATFORM])
          : --require-specific-reservation --resource-policies=[KEY=VALUE,...])
        [--description=DESCRIPTION]
        [--reservation-sharing-policy=RESERVATION_SHARING_POLICY]
        [--resource-manager-tags=[KEY=VALUE,...]] [--zone=ZONE]
        [--delete-after-duration=DELETE_AFTER_DURATION
          | --delete-at-time=DELETE_AT_TIME]
        [--share-setting=SHARE_SETTING
          --share-with=SHARE_WITH,[SHARE_WITH,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations create

```text
NAME
    gcloud alpha compute reservations create - create a Compute Engine
        reservation

SYNOPSIS
    gcloud alpha compute reservations create RESERVATION
        (--vm-count=VM_COUNT
          (--source-instance-template=SOURCE_INSTANCE_TEMPLATE
          | [--machine-type=MACHINE_TYPE
          : --accelerator=[count=COUNT],[type=TYPE]
          --local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]
          --maintenance-freeze-duration=MAINTENANCE_FREEZE_DURATION
          --maintenance-interval=MAINTENANCE_INTERVAL
          --min-cpu-platform=MIN_CPU_PLATFORM])
          : --require-specific-reservation --resource-policies=[KEY=VALUE,...])
        [--description=DESCRIPTION]
        [--reservation-sharing-policy=RESERVATION_SHARING_POLICY]
        [--resource-manager-tags=[KEY=VALUE,...]] [--zone=ZONE]
        [--delete-after-duration=DELETE_AFTER_DURATION
          | --delete-at-time=DELETE_AT_TIME]
        [--share-setting=SHARE_SETTING
          --share-with=SHARE_WITH,[SHARE_WITH,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute reservations create` | `RESERVATION` | POSITIONAL ARGUMENTS | Name of the Compute Engine reservation to create. |
| `gcloud compute reservations create` | `--vm-count=VM_COUNT` | REQUIRED FLAGS | The number of VM instances that are allocated to this reservation. |
| `gcloud compute reservations create` | `--require-specific-reservation` | REQUIRED FLAGS | Indicates whether the reservation can be consumed by VMs with "any reservation" defined. |
| `gcloud compute reservations create` | `--resource-policies=[KEY=VALUE,...]` | REQUIRED FLAGS | The resource policies to include in this reservation. |
| `gcloud compute reservations create` | `--source-instance-template=SOURCE_INSTANCE_TEMPLATE` | REQUIRED FLAGS | The url of the instance template that will be used to populate the fields of the reservation. |
| `gcloud compute reservations create` | `--machine-type=MACHINE_TYPE` | REQUIRED FLAGS | Name of the predefined or custom machine type to reserve (for example, n2-standard-4). |
| `gcloud compute reservations create` | `--accelerator=[count=COUNT],[type=TYPE]` | REQUIRED FLAGS | Manage the configuration of the type and number of accelerator cards attached. count The number of accelerators to attach to each instance in the reservation. type The specific type (e.g. nvidia-tesla-k80 for nVidia Tesla K80) of accelerator to attach to instances in the reservation. |
| `gcloud compute reservations create` | `--local-ssd=[count=COUNT],[interface=INTERFACE],[size=SIZE]` | REQUIRED FLAGS | Manage the size and the interface of local SSD to use. |
| `gcloud compute reservations create` | `--min-cpu-platform=MIN_CPU_PLATFORM` | REQUIRED FLAGS | Optional minimum CPU platform of the reservation to create. |
| `gcloud compute reservations create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional description of the reservation to create. |
| `gcloud compute reservations create` | `--reservation-sharing-policy=RESERVATION_SHARING_POLICY` | OPTIONAL FLAGS | Reservation sharing policy that specifies whether the reservation capacity can be shared with Google Cloud services. |
| `gcloud compute reservations create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | Resource manager tags to be bound to the reservation. |
| `gcloud compute reservations create` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the reservation to create. |
| `gcloud compute reservations create` | `--share-setting=SHARE_SETTING` | OPTIONAL FLAGS | The projects that can use the reservation. |
| `gcloud compute reservations create` | `--share-with=SHARE_WITH,[SHARE_WITH,...]` | OPTIONAL FLAGS | If this reservation is shared (--share-setting=projects), then specify a comma-separated list of projects to share the reservation with. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
