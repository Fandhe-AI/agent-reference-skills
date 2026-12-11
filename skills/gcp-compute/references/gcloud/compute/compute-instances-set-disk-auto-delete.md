---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/set-disk-auto-delete
---

# gcloud compute instances set-disk-auto-delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances set-disk-auto-delete

Adapted (not in the official docs): in this help text, the `set-disk-auto-delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances set-disk-auto-delete - set auto-delete behavior
        for disks

SYNOPSIS
    gcloud compute instances set-disk-auto-delete INSTANCE_NAME
        (--device-name=DEVICE_NAME | --disk=DISK) [--no-auto-delete]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    $gcloud compute instances set-disk-auto-delete is used to configure the
    auto-delete behavior for disks attached to Compute Engine virtual machines.
    When auto-delete is on, the persistent disk is deleted when the instance it
    is attached to is deleted.

EXAMPLES
    To enable auto-delete for a disk named 'my-disk' on an instance named
    'INSTANCE_NAME_ID', run:

        $ gcloud compute instances set-disk-auto-delete INSTANCE_NAME_ID \
            --auto-delete --disk=my-disk \
            --project=PROJECT_ID

    To enable auto-delete for a device named 'my-device' on an instance named
    'INSTANCE_NAME_ID', run:

        $ gcloud compute instances set-disk-auto-delete INSTANCE_NAME_ID \
            --auto-delete --device-name=my-device \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

REQUIRED FLAGS
     Exactly one of these must be specified:

       --device-name=DEVICE_NAME
          Specifies a disk to set auto-delete for by its device name, which is
          the name that the guest operating system sees. The device name is set
          at the time that the disk is attached to the instance, and need not
          be the same as the persistent disk name. If the disk's device name is
          specified, then its persistent disk name must not be specified using
          the --disk flag.

       --disk=DISK
          Specifies a disk to set auto-delete for by its resource name. If you
          specify a disk to set auto-delete for by persistent disk name, then
          you must not specify its device name using the --device-name flag.

OPTIONAL FLAGS
     --auto-delete
        Enables auto-delete for the given disk. Enabled by default, use
        --no-auto-delete to disable.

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

        $ gcloud alpha compute instances set-disk-auto-delete

        $ gcloud beta compute instances set-disk-auto-delete
```

### gcloud beta compute instances set-disk-auto-delete

```text
NAME
    gcloud beta compute instances set-disk-auto-delete - set auto-delete
        behavior for disks

SYNOPSIS
    gcloud beta compute instances set-disk-auto-delete INSTANCE_NAME
        (--device-name=DEVICE_NAME | --disk=DISK) [--no-auto-delete]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances set-disk-auto-delete

```text
NAME
    gcloud alpha compute instances set-disk-auto-delete - set auto-delete
        behavior for disks

SYNOPSIS
    gcloud alpha compute instances set-disk-auto-delete INSTANCE_NAME
        (--device-name=DEVICE_NAME | --disk=DISK) [--no-auto-delete]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances set-disk-auto-delete` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud compute instances set-disk-auto-delete` | `--device-name=DEVICE_NAME` | REQUIRED FLAGS | Specifies a disk to set auto-delete for by its device name, which is the name that the guest operating system sees. |
| `gcloud compute instances set-disk-auto-delete` | `--disk=DISK` | REQUIRED FLAGS | Specifies a disk to set auto-delete for by its resource name. |
| `gcloud compute instances set-disk-auto-delete` | `--auto-delete` | OPTIONAL FLAGS | Enables auto-delete for the given disk. |
| `gcloud compute instances set-disk-auto-delete` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instance to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `set-disk-auto-delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_NAME_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/set-disk-auto-delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
