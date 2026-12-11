---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/update-kms-key
---

# gcloud compute disks update-kms-key

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute disks update-kms-key

Adapted (not in the official docs): in this help text, the `update-kms-key` example names the target project with the `PROJECT_ID` placeholder, and adds `--kms-project=KMS_PROJECT`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute disks update-kms-key - update the KMS key of a Hyperdisk or
        Persistent Disk

SYNOPSIS
    gcloud compute disks update-kms-key DISK_NAME
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute disks update-kms-key updates the KMS key of a Compute Engine
    Persistent or Hyperdisk Disk by rotating it to the primary version of the
    key or to the primary version of a new KMS key.

EXAMPLES
    To change the KMS key of a disk named example-disk-1 to the primary
    version, run:

        $ gcloud compute disks update-kms-key example-disk-1 \
            --zone=us-central1-a \
            --project=PROJECT_ID

    To change the KMS key of a disk named example-disk-2 to a new KMS key named
    example-key in a key ring named example-key-ring in the global scope, run:

        $ gcloud compute disks update-kms-key example-disk-2 \
            --zone=us-central1-a --kms-key=example-key \
            --kms-keyring=example-key-ring --kms-location=global \
            --project=PROJECT_ID \
            --kms-project=KMS_PROJECT

POSITIONAL ARGUMENTS
     DISK_NAME
        Name of the disk to operate on.

FLAGS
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

        $ gcloud alpha compute disks update-kms-key

        $ gcloud beta compute disks update-kms-key
```

### gcloud beta compute disks update-kms-key

```text
NAME
    gcloud beta compute disks update-kms-key - update the KMS key of a
        Hyperdisk or Persistent Disk

SYNOPSIS
    gcloud beta compute disks update-kms-key DISK_NAME
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute disks update-kms-key

```text
NAME
    gcloud alpha compute disks update-kms-key - update the KMS key of a
        Hyperdisk or Persistent Disk

SYNOPSIS
    gcloud alpha compute disks update-kms-key DISK_NAME
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute disks update-kms-key` | `DISK_NAME` | POSITIONAL ARGUMENTS | Name of the disk to operate on. |
| `gcloud compute disks update-kms-key` | `--kms-key=KMS_KEY` | FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud compute disks update-kms-key` | `--kms-keyring=KMS_KEYRING` | FLAGS | The KMS keyring of the key. |
| `gcloud compute disks update-kms-key` | `--kms-location=KMS_LOCATION` | FLAGS | The Google Cloud location for the key. |
| `gcloud compute disks update-kms-key` | `--kms-project=KMS_PROJECT` | FLAGS | The Google Cloud project for the key. |
| `gcloud compute disks update-kms-key` | `--region=REGION` | FLAGS | Region of the disk to operate on. |
| `gcloud compute disks update-kms-key` | `--zone=ZONE` | FLAGS | Zone of the disk to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update-kms-key` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--kms-project` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--kms-project=KMS_PROJECT`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/update-kms-key (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
