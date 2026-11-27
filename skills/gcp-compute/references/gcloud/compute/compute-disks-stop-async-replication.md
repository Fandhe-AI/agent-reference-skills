---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/stop-async-replication
---

# gcloud compute disks stop-async-replication

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute disks stop-async-replication

Adapted (not in the official docs): in this help text, the `stop-async-replication` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DISK_NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute disks stop-async-replication - stop async replication on a
        Compute Engine persistent disk

SYNOPSIS
    gcloud compute disks stop-async-replication DISK_NAME
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute disks stop-async-replication stops async replication on a
    Compute Engine persistent disk. This command can be invoked either on the
    primary or on the secondary disk.

EXAMPLES
    Stop replication on the primary disk 'DISK_NAME_ID' in zone us-east1-a:

        $ gcloud compute disks stop-async-replication DISK_NAME_ID \
            --zone=us-east1-a \
            --project=PROJECT_ID

    Stop replication on the secondary disk 'DISK_NAME_ID' in zone us-west1-a:

        $ gcloud compute disks stop-async-replication DISK_NAME_ID \
            --zone=us-west1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DISK_NAME
        Name of the disk to stop async replication.

FLAGS
     At most one of these can be specified:

       --region=REGION
          Region of the disk to stop async replication. If not specified, you
          might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

       --zone=ZONE
          Zone of the disk to stop async replication. If not specified and the
          compute/zone property isn't set, you might be prompted to select a
          zone (interactive mode only).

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

        $ gcloud alpha compute disks stop-async-replication

        $ gcloud beta compute disks stop-async-replication
```

### gcloud beta compute disks stop-async-replication

```text
NAME
    gcloud beta compute disks stop-async-replication - stop async replication
        on a Compute Engine persistent disk

SYNOPSIS
    gcloud beta compute disks stop-async-replication DISK_NAME
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute disks stop-async-replication

```text
NAME
    gcloud alpha compute disks stop-async-replication - stop async replication
        on a Compute Engine persistent disk

SYNOPSIS
    gcloud alpha compute disks stop-async-replication DISK_NAME
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `stop-async-replication` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DISK_NAME_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/stop-async-replication (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
