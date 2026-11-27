---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/delete
---

# gcloud compute instances delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances delete - delete Compute Engine virtual machine
        instances

SYNOPSIS
    gcloud compute instances delete INSTANCE_NAMES [INSTANCE_NAMES ...]
        [--no-graceful-shutdown] [--zone=ZONE]
        [--delete-disks=DISK_TYPE | --keep-disks=DISK_TYPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances delete deletes one or more Compute Engine virtual
    machine instances.

EXAMPLES
    To delete an instance called 'instance-1' in the zone 'us-central-2-a',
    run:

        $ gcloud compute instances delete instance-1 --zone=us-central2-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAMES [INSTANCE_NAMES ...]
        Names of the instances to delete. For details on valid instance names,
        refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --no-graceful-shutdown
        Deletes the instance immediately without gracefully shutting it down.
        If a graceful shutdown is in progress, then the instance is forcefully
        stopped and deleted.

     --zone=ZONE
        Zone of the instances to delete. If not specified, you might be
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

     At most one of these can be specified:

       --delete-disks=DISK_TYPE
          The types of disks to delete with instance deletion regardless of the
          disks' auto-delete configuration. When this flag is provided, the
          auto-delete bits on the attached disks are modified accordingly
          before the instance deletion requests are issued. For more
          information on disk auto-deletion, see Set the auto-delete state of a
          zonal persistent disk
          (https://cloud.google.com/compute/docs/disks/modify-persistent-disk#updateautodelete).
          DISK_TYPE must be one of:

           all
              All disk types.
           boot
              The first partition is reserved for the root filesystem.
           data
              A non-boot disk.

       --keep-disks=DISK_TYPE
          The types of disks to not delete with instance deletion regardless of
          the disks' auto-delete configuration. When this flag is provided, the
          auto-delete bits on the attached disks are modified accordingly
          before the instance deletion requests are issued. For more
          information on disk auto-deletion, see Set the auto-delete state of a
          zonal persistent disk
          (https://cloud.google.com/compute/docs/disks/modify-persistent-disk#updateautodelete).
          DISK_TYPE must be one of:

           all
              All disk types.
           boot
              The first partition is reserved for the root filesystem.
           data
              A non-boot disk.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instances delete

        $ gcloud beta compute instances delete
```

### gcloud beta compute instances delete

```text
NAME
    gcloud beta compute instances delete - delete Compute Engine virtual
        machine instances

SYNOPSIS
    gcloud beta compute instances delete INSTANCE_NAMES [INSTANCE_NAMES ...]
        [--no-graceful-shutdown] [--zone=ZONE]
        [--delete-disks=DISK_TYPE | --keep-disks=DISK_TYPE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances delete

```text
NAME
    gcloud alpha compute instances delete - delete Compute Engine virtual
        machine instances

SYNOPSIS
    gcloud alpha compute instances delete INSTANCE_NAMES [INSTANCE_NAMES ...]
        [--no-graceful-shutdown] [--zone=ZONE]
        [--delete-disks=DISK_TYPE | --keep-disks=DISK_TYPE]
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
