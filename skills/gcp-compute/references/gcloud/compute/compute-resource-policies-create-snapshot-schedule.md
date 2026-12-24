---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/resource-policies/create-snapshot-schedule
---

# gcloud compute resource-policies create-snapshot-schedule

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute resource-policies create-snapshot-schedule

Adapted (not in the official docs): in this help text, the `create-snapshot-schedule` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute resource-policies create-snapshot-schedule - create a
        Compute Engine Snapshot Schedule Resource Policy

SYNOPSIS
    gcloud beta compute resource-policies create-snapshot-schedule NAME
        --max-retention-days=MAX_RETENTION_DAYS
        (--weekly-schedule-from-file=PATH_TO_FILE
          | --start-time=START_TIME (--daily-schedule | --hourly-schedule=HOURS
          | --weekly-schedule=WEEKLY_CYCLE)) [--description=DESCRIPTION]
        [--on-source-disk-delete=ON_SOURCE_DISK_DELETE] [--region=REGION]
        [--guest-flush
          --snapshot-labels=[KEY=VALUE,...] --snapshot-region=SNAPSHOT_REGION
          | --storage-location=LOCATION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates a Compute Engine Snapshot Schedule Resource
    Policy with a daily snapshot and a one day snapshot retention policy.

        $ gcloud beta compute resource-policies create-snapshot-schedule \
            NAME_ID --region=REGION --start-time=04:00Z \
            --daily-schedule --max-retention-days=1 \
            --project=PROJECT_ID
```

### gcloud alpha compute resource-policies create-snapshot-schedule

```text
NAME
    gcloud alpha compute resource-policies create-snapshot-schedule - create a
        Compute Engine Snapshot Schedule Resource Policy

SYNOPSIS
    gcloud alpha compute resource-policies create-snapshot-schedule NAME
        --max-retention-days=MAX_RETENTION_DAYS
        (--weekly-schedule-from-file=PATH_TO_FILE
          | --start-time=START_TIME (--daily-schedule | --hourly-schedule=HOURS
          | --weekly-schedule=WEEKLY_CYCLE)) [--description=DESCRIPTION]
        [--on-source-disk-delete=ON_SOURCE_DISK_DELETE] [--region=REGION]
        [--guest-flush
          --snapshot-labels=[KEY=VALUE,...] --snapshot-region=SNAPSHOT_REGION
          | --storage-location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `NAME` | POSITIONAL ARGUMENTS | Name of the resource policy to operate on. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--max-retention-days=MAX_RETENTION_DAYS` | REQUIRED FLAGS | Maximum number of days snapshot can be retained. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--weekly-schedule-from-file=PATH_TO_FILE` | REQUIRED FLAGS | A JSON/YAML file which specifies a weekly schedule. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--start-time=START_TIME` | REQUIRED FLAGS | Start time for the disk snapshot schedule. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--daily-schedule` | REQUIRED FLAGS | Start the snapshot schedule once every day at the UTC time specified by --start-time. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--hourly-schedule=HOURS` | REQUIRED FLAGS | Snapshot schedule occurs every n hours starting at START\_TIME. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--weekly-schedule=WEEKLY_CYCLE` | REQUIRED FLAGS | Snapshot schedule occurs weekly on WEEKLY\_SCHEDULE at START\_TIME. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the backend. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--on-source-disk-delete=ON_SOURCE_DISK_DELETE` | OPTIONAL FLAGS | Retention behavior of automatic snapshots in the event of source disk deletion. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--region=REGION` | OPTIONAL FLAGS | Region of the resource policy to operate on. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--guest-flush` | OPTIONAL FLAGS | Create an application consistent snapshot by informing the OS to prepare for the snapshot process. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--snapshot-labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--snapshot-region=SNAPSHOT_REGION` | OPTIONAL FLAGS | Region where the snapshot is scoped to. |
| `gcloud beta compute resource-policies create-snapshot-schedule` | `--storage-location=LOCATION` | OPTIONAL FLAGS | Google Cloud Storage location, either regional or multi-regional, where snapshot content is to be stored. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create-snapshot-schedule` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; the name that an example gives to the new resource is also written as a placeholder) are written as placeholders (`NAME_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Deprecated alpha / beta commands (the 596.0.1 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta compute resource-policies create-snapshot-schedule`: "create-snapshot-schedule is deprecated. Use compute resource-policies create snapshot-schedule instead."; `gcloud alpha compute resource-policies create-snapshot-schedule`: "create-snapshot-schedule is deprecated. Use compute resource-policies create snapshot-schedule instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/resource-policies/create-snapshot-schedule (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
