---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/move
---

# gcloud compute disks move

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute disks move

Adapted (not in the official docs): in this help text, the `move` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute disks move - move a disk between zones

SYNOPSIS
    gcloud compute disks move DISK_NAME --destination-zone=DESTINATION_ZONE
        [--async] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute disks move facilitates moving a Compute Engine disk volume
    from one zone to another. You cannot move a disk if it is attached to a
    running or stopped instance; use the gcloud compute instances move command
    instead.

    The gcloud compute disks move command does not support regional persistent
    disks. See
    https://cloud.google.com/compute/docs/disks/regional-persistent-disk for
    more details.

EXAMPLES
    To move the disk called example-disk-1 from us-central1-b to us-central1-f,
    run:

        $ gcloud compute disks move example-disk-1 --zone=us-central1-b \
            --destination-zone=us-central1-f \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DISK_NAME
        Name of the disk to operate on.

REQUIRED FLAGS
     --destination-zone=DESTINATION_ZONE
        Target Google Cloud zone where the compute disk will be relocated to,
        formatted as a standard zone identifier (for example, us-central1-b).
        This destination must be a valid, operational Google Cloud zone with
        available capacity and which supports the existing disk type.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --zone=ZONE
        Zone of the disk to operate on. If not specified and the compute/zone
        property isn't set, you might be prompted to select a zone (interactive
        mode only).

        To avoid prompting when this flag is omitted, you can set the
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

        $ gcloud alpha compute disks move

        $ gcloud beta compute disks move
```

### gcloud beta compute disks move

```text
NAME
    gcloud beta compute disks move - move a disk between zones

SYNOPSIS
    gcloud beta compute disks move DISK_NAME
        --destination-zone=DESTINATION_ZONE [--async] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute disks move

```text
NAME
    gcloud alpha compute disks move - move a disk between zones

SYNOPSIS
    gcloud alpha compute disks move DISK_NAME
        --destination-zone=DESTINATION_ZONE [--async] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute disks move` | `DISK_NAME` | POSITIONAL ARGUMENTS | Name of the disk to operate on. |
| `gcloud compute disks move` | `--destination-zone=DESTINATION_ZONE` | REQUIRED FLAGS | Target Google Cloud zone where the compute disk will be relocated to, formatted as a standard zone identifier (for example, us-central1-b). |
| `gcloud compute disks move` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute disks move` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the disk to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `move` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples in the `EXAMPLES` sections and the `bash` blocks here (not the value examples inside flag descriptions) use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/move (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
