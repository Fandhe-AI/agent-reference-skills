---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/snapshot
---

# gcloud compute disks snapshot

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute disks snapshot

Adapted (not in the official docs): in this help text, the `snapshot` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute disks snapshot - create snapshots of Compute Engine
        persistent disks

SYNOPSIS
    gcloud compute disks snapshot DISK_NAME [DISK_NAME ...] [--async]
        [--chain-name=CHAIN_NAME] [--csek-key-file=FILE]
        [--description=DESCRIPTION] [--guest-flush] [--labels=[KEY=VALUE,...]]
        [--snapshot-names=SNAPSHOT_NAME,[...]] [--storage-location=LOCATION]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute disks snapshot creates snapshots of persistent disks.
    Snapshots are useful for backing up data, copying a persistent disk, and
    even, creating a custom image. Snapshots can be created from persistent
    disks even while they are attached to running instances. Once created,
    snapshots may be managed (listed, deleted, etc.) via gcloud compute
    snapshots.

    Refer to the Snapshot best practices guide.
    https://cloud.google.com/compute/docs/disks/snapshot-best-practices

    gcloud compute disks snapshot waits until the operation returns a status of
    READY or FAILED, or reaches the maximum timeout, and returns the last known
    details of the snapshot.

    Note: To create snapshots, the following IAM permissions are necessary
    compute.disks.createSnapshot, compute.snapshots.create,
    compute.snapshots.get, and compute.zoneOperations.get.

EXAMPLES
    To create a snapshot named snapshot-test of a persistent disk named test in
    zone us-central1-a, run:

        $ gcloud compute disks snapshot test --zone=us-central1-a \
            --snapshot-names=snapshot-test \
            --description="This is an example snapshot" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DISK_NAME [DISK_NAME ...]
        Names of the disks to operate on.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --chain-name=CHAIN_NAME
        Create the new snapshot in the snapshot chain labeled with the
        specified name. The chain name must be 1-63 characters long and comply
        with RFC1035. Use this flag only if you are an advanced service owner
        who needs to create separate snapshot chains, for example, for
        chargeback tracking. When you describe your snapshot resource, this
        field is visible only if it has a non-empty value.

     --csek-key-file=FILE
        (DEPRECATED) Path to a Customer-Supplied Encryption Key (CSEK) key file
        that maps Compute Engine resources to user managed keys to be used when
        creating, mounting, or taking snapshots of disks.

            If you pass `-` as value of the flag, the CSEK is read from stdin.
            See https://cloud.google.com/compute/docs/disks/customer-supplied-encryption for more details.

        The --csek-key-file flag is deprecated.

     --description=DESCRIPTION
        Text to describe the snapshots being created.

     --guest-flush
        Create an application-consistent snapshot by informing the OS to
        prepare for the snapshot process.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --snapshot-names=SNAPSHOT_NAME,[...]
        Names to assign to the created snapshots. Without this option, the name
        of each snapshot will be a random 12-character alphanumeric string that
        starts with a letter. The values of this option run parallel to the
        disks specified. For example,

            gcloud compute disks snapshot my-disk-1 my-disk-2 my-disk-3 --snapshot-names snapshot-1,snapshot-2,snapshot-3

        will result in my-disk-1 being snapshotted as snapshot-1, my-disk-2 as
        snapshot-2, and so on. The name must match the
        (?:[a-z](?:[-a-z0-9]{0,61}[a-z0-9])?) regular expression, which means
        it must start with an alphabetic character followed by one or more
        alphanumeric characters or dashes. The name must not exceed 63
        characters and must not contain special symbols. All characters must be
        lowercase.

     --storage-location=LOCATION
        Google Cloud Storage location, either regional or multi-regional, where
        snapshot content is to be stored. If absent, a nearby regional or
        multi-regional location is chosen automatically.

     At most one of these can be specified:

       --region=REGION
          Region of the disks to operate on. If not specified, you might be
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
          Zone of the disks to operate on. If not specified and the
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

        $ gcloud alpha compute disks snapshot

        $ gcloud beta compute disks snapshot
```

### gcloud beta compute disks snapshot

```text
NAME
    gcloud beta compute disks snapshot - create snapshots of Compute Engine
        persistent disks

SYNOPSIS
    gcloud beta compute disks snapshot DISK_NAME [DISK_NAME ...] [--async]
        [--chain-name=CHAIN_NAME] [--csek-key-file=FILE]
        [--description=DESCRIPTION] [--guest-flush] [--labels=[KEY=VALUE,...]]
        [--snapshot-names=SNAPSHOT_NAME,[...]] [--storage-location=LOCATION]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute disks snapshot

```text
NAME
    gcloud alpha compute disks snapshot - create snapshots of Compute Engine
        persistent disks

SYNOPSIS
    gcloud alpha compute disks snapshot DISK_NAME [DISK_NAME ...] [--async]
        [--chain-name=CHAIN_NAME] [--csek-key-file=FILE]
        [--description=DESCRIPTION] [--guest-flush] [--labels=[KEY=VALUE,...]]
        [--snapshot-names=SNAPSHOT_NAME,[...]] [--storage-location=LOCATION]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute disks snapshot` | `DISK_NAME [DISK_NAME ...]` | POSITIONAL ARGUMENTS | Names of the disks to operate on. |
| `gcloud compute disks snapshot` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute disks snapshot` | `--chain-name=CHAIN_NAME` | FLAGS | Create the new snapshot in the snapshot chain labeled with the specified name. |
| `gcloud compute disks snapshot` | `--csek-key-file=FILE` | FLAGS | (DEPRECATED) Path to a Customer-Supplied Encryption Key (CSEK) key file that maps Compute Engine resources to user managed keys to be used when creating, mounting, or taking snapshots of disks. |
| `gcloud compute disks snapshot` | `--description=DESCRIPTION` | FLAGS | Text to describe the snapshots being created. |
| `gcloud compute disks snapshot` | `--guest-flush` | FLAGS | Create an application-consistent snapshot by informing the OS to prepare for the snapshot process. |
| `gcloud compute disks snapshot` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud compute disks snapshot` | `--snapshot-names=SNAPSHOT_NAME,[...]` | FLAGS | Names to assign to the created snapshots. |
| `gcloud compute disks snapshot` | `--storage-location=LOCATION` | FLAGS | Google Cloud Storage location, either regional or multi-regional, where snapshot content is to be stored. |
| `gcloud compute disks snapshot` | `--region=REGION` | FLAGS | Region of the disks to operate on. |
| `gcloud compute disks snapshot` | `--zone=ZONE` | FLAGS | Zone of the disks to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `snapshot` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute disks snapshot --csek-key-file`: "The --csek-key-file flag is deprecated.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/snapshot (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
