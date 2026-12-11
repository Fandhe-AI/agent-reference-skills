---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/attach-disk
---

# gcloud compute instances attach-disk

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances attach-disk

Adapted (not in the official docs): in this help text, the `attach-disk` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances attach-disk - attach a disk to an instance

SYNOPSIS
    gcloud compute instances attach-disk INSTANCE_NAME --disk=DISK [--boot]
        [--csek-key-file=FILE] [--device-name=DEVICE_NAME]
        [--disk-scope=DISK_SCOPE; default="zonal"] [--force-attach]
        [--interface=INTERFACE] [--mode=MODE; default="rw"] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances attach-disk is used to attach a disk to an
    instance. For example,

        $ gcloud compute instances attach-disk example-instance \
            --disk DISK --zone us-central1-a

    attaches the disk named 'DISK' to the instance named 'example-instance' in
    zone us-central1-a.

    After you create and attach a new disk to an instance, you must format and
    mount
    (https://cloud.google.com/compute/docs/disks/add-persistent-disk#formatting)
    the disk so that the operating system can use the available storage space.
    You can attach an existing non-boot disk to more than one instance. For
    more information, see Share a disk between VMs.

EXAMPLES
    To attach a disk named 'my-disk' as a boot disk to an instance named
    'INSTANCE_NAME_ID', run:

        $ gcloud compute instances attach-disk INSTANCE_NAME_ID --disk=my-disk \
            --boot \
            --project=PROJECT_ID

    To attach a device named 'my-device' for read-only access to an instance
    named 'INSTANCE_NAME_ID', run:

        $ gcloud compute instances attach-disk INSTANCE_NAME_ID \
            --device-name=my-device --mode=ro \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

REQUIRED FLAGS
     --disk=DISK
        The name of the disk to attach to the instance.

OPTIONAL FLAGS
     --boot
        Attach the disk to the instance as a boot disk.

     --csek-key-file=FILE
        (DEPRECATED) Path to a Customer-Supplied Encryption Key (CSEK) key file
        that maps Compute Engine resources to user managed keys to be used when
        creating, mounting, or taking snapshots of disks.

            If you pass `-` as value of the flag, the CSEK is read from stdin.
            See https://cloud.google.com/compute/docs/disks/customer-supplied-encryption for more details.

        The --csek-key-file flag is deprecated.

     --device-name=DEVICE_NAME
        An optional name that indicates the disk name the guest operating
        system will see. (Note: Device name does not correspond to mounted
        volume name). Must match the disk name if the disk is going to be
        mounted to a container with --container-mount-disk (alpha feature).

     --disk-scope=DISK_SCOPE; default="zonal"
        The scope of the disk. DISK_SCOPE must be one of:

         regional
            The disk specified in --disk is interpreted as a regional disk in
            the same region as the instance. Ignored if a full URI is provided
            to the --disk flag.
         zonal
            The disk specified in --disk is interpreted as a zonal disk in the
            same zone as the instance. Ignored if a full URI is provided to the
            --disk flag.

     --force-attach
        Attach the disk to the instance even if it is currently attached to
        another instance. The attachment will succeed even if detaching from
        the previous instance fails at first. The server will continue trying
        to detach the disk from the previous instance in the background.

     --interface=INTERFACE
        The interface of the disk. INTERFACE must be one of:

         NVME
            NVME
         SCSI
            SCSI

     --mode=MODE; default="rw"
        Specifies the mode of the disk. MODE must be one of:

         ro
            Read-only.
         rw
            Read-write.

     --zone=ZONE
        Zone of the instance to operate on. If not specified, you might be
        prompted to select a zone (interactive mode only). gcloud attempts to
        identify the appropriate zone by searching for resources in your
        currently active project. If the zone cannot be determined, gcloud
        prompts you for a selection with all available Google Cloud Platform
        zones.

        To avoid prompting when this flag is omitted, the user can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instances attach-disk

        $ gcloud beta compute instances attach-disk
```

### gcloud beta compute instances attach-disk

```text
NAME
    gcloud beta compute instances attach-disk - attach a disk to an instance

SYNOPSIS
    gcloud beta compute instances attach-disk INSTANCE_NAME --disk=DISK
        [--boot] [--csek-key-file=FILE] [--device-name=DEVICE_NAME]
        [--disk-scope=DISK_SCOPE; default="zonal"] [--force-attach]
        [--interface=INTERFACE] [--mode=MODE; default="rw"] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances attach-disk

```text
NAME
    gcloud alpha compute instances attach-disk - attach a disk to an instance

SYNOPSIS
    gcloud alpha compute instances attach-disk INSTANCE_NAME --disk=DISK
        [--boot] [--csek-key-file=FILE] [--device-name=DEVICE_NAME]
        [--disk-scope=DISK_SCOPE; default="zonal"] [--force-attach]
        [--interface=INTERFACE] [--mode=MODE; default="rw"] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances attach-disk` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud compute instances attach-disk` | `--disk=DISK` | REQUIRED FLAGS | The name of the disk to attach to the instance. |
| `gcloud compute instances attach-disk` | `--boot` | OPTIONAL FLAGS | Attach the disk to the instance as a boot disk. |
| `gcloud compute instances attach-disk` | `--csek-key-file=FILE` | OPTIONAL FLAGS | (DEPRECATED) Path to a Customer-Supplied Encryption Key (CSEK) key file that maps Compute Engine resources to user managed keys to be used when creating, mounting, or taking snapshots of disks. |
| `gcloud compute instances attach-disk` | `--device-name=DEVICE_NAME` | OPTIONAL FLAGS | An optional name that indicates the disk name the guest operating system will see. |
| `gcloud compute instances attach-disk` | `--disk-scope=DISK_SCOPE` | OPTIONAL FLAGS | The scope of the disk. Default: "zonal". |
| `gcloud compute instances attach-disk` | `--force-attach` | OPTIONAL FLAGS | Attach the disk to the instance even if it is currently attached to another instance. |
| `gcloud compute instances attach-disk` | `--interface=INTERFACE` | OPTIONAL FLAGS | The interface of the disk. |
| `gcloud compute instances attach-disk` | `--mode=MODE` | OPTIONAL FLAGS | Specifies the mode of the disk. Default: "rw". |
| `gcloud compute instances attach-disk` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instance to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `attach-disk` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_NAME_ID`), also in their descriptions.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute instances attach-disk --csek-key-file`: "The --csek-key-file flag is deprecated.".
- Incomplete example: the `gcloud compute instances attach-disk` example omits `--disk`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --disk: Must be specified."). Add the required flag (see FLAGS on this page).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/attach-disk (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
