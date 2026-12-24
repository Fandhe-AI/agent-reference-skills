---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-pools/set-backup
---

# gcloud compute target-pools set-backup

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-pools set-backup

Adapted (not in the official docs): in this help text, the `set-backup` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-pools set-backup - set a backup pool for a target
        pool

SYNOPSIS
    gcloud compute target-pools set-backup NAME
        (--backup-pool=BACKUP_POOL | --no-backup-pool)
        [--failover-ratio=FAILOVER_RATIO] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-pools set-backup is used to set a backup target pool
    for a primary target pool, which defines the fallback behavior of the
    primary pool. If the ratio of the healthy instances in the primary pool is
    at or below the specified --failover-ratio value, then traffic arriving at
    the load-balanced IP address will be directed to the backup pool.

EXAMPLES
    To cause TARGET-POOL (in region us-central1) to fail over to BACKUP-POOL
    when more than half of the TARGET-POOL instances are unhealthy, run:

        $ gcloud compute target-pools set-backup TARGET-POOL \
            --backup-pool=BACKUP-POOL --failover-ratio=0.5 \
            --region=us-central1 \
            --project=PROJECT_ID

    To remove BACKUP-POOL as a backup to TARGET-POOL, run:

        $ gcloud compute target-pools set-backup TARGET-POOL \
            --backup-pool='' --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the target pool for which to set the backup pool.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --backup-pool=BACKUP_POOL
          Name of the target pool that will serve as backup.

       --no-backup-pool
          If set, removes the currently configured backup target pool and
          disables failover routing so traffic is no longer rerouted to a
          secondary pool when instances in the primary pool become unhealthy.
          Cannot be specified together with --backup-pool.

OPTIONAL FLAGS
     --failover-ratio=FAILOVER_RATIO
        The new failover ratio value for the target pool. This must be a float
        in the range of [0, 1].

     --region=REGION
        Region of the target pool to set a backup pool for. If not specified,
        you might be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-pools set-backup

        $ gcloud beta compute target-pools set-backup
```

### gcloud beta compute target-pools set-backup

```text
NAME
    gcloud beta compute target-pools set-backup - set a backup pool for a
        target pool

SYNOPSIS
    gcloud beta compute target-pools set-backup NAME
        (--backup-pool=BACKUP_POOL | --no-backup-pool)
        [--failover-ratio=FAILOVER_RATIO] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-pools set-backup

```text
NAME
    gcloud alpha compute target-pools set-backup - set a backup pool for a
        target pool

SYNOPSIS
    gcloud alpha compute target-pools set-backup NAME
        (--backup-pool=BACKUP_POOL | --no-backup-pool)
        [--failover-ratio=FAILOVER_RATIO] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-pools set-backup` | `NAME` | POSITIONAL ARGUMENTS | The name of the target pool for which to set the backup pool. |
| `gcloud compute target-pools set-backup` | `--backup-pool=BACKUP_POOL` | REQUIRED FLAGS | Name of the target pool that will serve as backup. |
| `gcloud compute target-pools set-backup` | `--no-backup-pool` | REQUIRED FLAGS | If set, removes the currently configured backup target pool and disables failover routing so traffic is no longer rerouted to a secondary pool when instances in the primary pool become unhealthy. |
| `gcloud compute target-pools set-backup` | `--failover-ratio=FAILOVER_RATIO` | OPTIONAL FLAGS | The new failover ratio value for the target pool. |
| `gcloud compute target-pools set-backup` | `--region=REGION` | OPTIONAL FLAGS | Region of the target pool to set a backup pool for. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `set-backup` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-pools/set-backup (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
