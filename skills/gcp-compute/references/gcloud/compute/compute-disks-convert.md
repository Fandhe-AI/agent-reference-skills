---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/convert
---

# gcloud compute disks convert

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute disks convert

Adapted (not in the official docs): in this help text, the `convert` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DISK_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute disks convert - convert a Compute Engine Persistent Disk
        volume to a Hyperdisk volume

SYNOPSIS
    gcloud compute disks convert DISK_NAME --target-disk-type=TARGET_DISK_TYPE
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Convert Compute Engine Persistent Disk volumes to Hyperdisk volumes.

    gcloud compute disks convert converts a Compute Engine Persistent Disk
    volume to a Hyperdisk volume.

    This command performs a series of steps to convert the disk:

      o Creates a temporary snapshot of the original disk.
      o Creates a temporary disk of the target disk type from the snapshot.
      o Deletes the original disk.
      o Recreates the original disk with the target disk type using the
        temporary disk.
      o Deletes the temporary disk and the temporary snapshot.

    If the command fails or is interrupted during the conversion process, it
    will attempt to clean up any temporary resources it had created. If the
    command fails before the original disk is deleted (step 3), the original
    disk is not converted and remains unchanged. You can safely rerun the
    command. If the automatic cleanup fails, the command outputs instructions
    on how to manually clean up any temporary snapshot or disk. If the command
    fails after the original disk is deleted but before the original disk
    succeeds in recreation (step 4), the command outputs manual instructions on
    how to recreate the original disk from the temporary disk or snapshot. In
    this state, do not simply rerun the command; follow the provided manual
    steps.

    To monitor the progress of the underlying operations or check the status,
    you can use the gcloud compute operations list command.

EXAMPLES
    The following command converts a Persistent Disk volume to a Hyperdisk
    Balanced volume:

        $ gcloud compute disks convert DISK_NAME_ID --zone=ZONE \
        --target-disk-type=hyperdisk-balanced \
        --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DISK_NAME
        Name of the disk to operate on.

REQUIRED FLAGS
     --target-disk-type=TARGET_DISK_TYPE
        Specifies the type of Hyperdisk to convert to, for example, to convert
        a Hyperdisk Balanced volume, specify hyperdisk-balanced. To get a list
        of available disk types, run gcloud compute disk-types list.

OPTIONAL FLAGS
     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the disk. The 'Compute Engine Service Agent' service
     account must hold permission 'Cloud KMS CryptoKey Encrypter/Decrypter'.
     The arguments in this group can be used to specify the attributes of this
     resource.

     --kms-key=KMS_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --kms-key on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --kms-keyring=KMS_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-keyring on the command line.

     --kms-location=KMS_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-location on the command line;
        * provide the argument --region on the command line.

     --kms-project=KMS_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-project on the command line;
        * set the property core/project.

     At most one of these can be specified:

       --region=REGION
          Region of the disk to operate on. If not specified, you might be
          prompted to select a region (interactive mode only).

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
          Zone of the disk to operate on. If not specified and the compute/zone
          property isn't set, you might be prompted to select a zone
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute disks convert

        $ gcloud beta compute disks convert
```

### gcloud beta compute disks convert

```text
NAME
    gcloud beta compute disks convert - convert a Compute Engine Persistent
        Disk volume to a Hyperdisk volume

SYNOPSIS
    gcloud beta compute disks convert DISK_NAME
        --target-disk-type=TARGET_DISK_TYPE
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute disks convert

```text
NAME
    gcloud alpha compute disks convert - convert a Compute Engine Persistent
        Disk volume to a Hyperdisk volume

SYNOPSIS
    gcloud alpha compute disks convert DISK_NAME
        --target-disk-type=TARGET_DISK_TYPE
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute disks convert` | `DISK_NAME` | POSITIONAL ARGUMENTS | Name of the disk to operate on. |
| `gcloud compute disks convert` | `--target-disk-type=TARGET_DISK_TYPE` | REQUIRED FLAGS | Specifies the type of Hyperdisk to convert to, for example, to convert a Hyperdisk Balanced volume, specify hyperdisk-balanced. |
| `gcloud compute disks convert` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud compute disks convert` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud compute disks convert` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud compute disks convert` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud compute disks convert` | `--region=REGION` | OPTIONAL FLAGS | Region of the disk to operate on. |
| `gcloud compute disks convert` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the disk to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `convert` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DISK_NAME_ID`), also in their descriptions.
- The flag descriptions on this page are the `gcloud help` text of 596.0.1, whose wording differs in many places from the previous release, including what it says about required and mutually exclusive flags; example values in them such as `my-project` are the help's own, so replace them with yours.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/convert (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
