---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/resource-policies/update
---

# gcloud compute resource-policies update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute resource-policies update instance-schedule

Adapted (not in the official docs): in this help text, the `instance-schedule` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute resource-policies update instance-schedule - update a
        Compute Engine Instance Schedule Resource Policy

SYNOPSIS
    gcloud compute resource-policies update instance-schedule NAME
        [--description=DESCRIPTION] [--end-date=END_DATE]
        [--initiation-date=INITIATION_DATE] [--region=REGION]
        [--timezone=TIMEZONE] [--vm-start-schedule=VM_START_SCHEDULE]
        [--vm-stop-schedule=VM_STOP_SCHEDULE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Compute Engine Instance Schedule Resource Policy.

EXAMPLES
    To update an instance schedule resource policy with specified parameters:

        $ gcloud compute resource-policies update instance-schedule NAME \
            --region=REGION --timezone=UTC --vm-start-schedule="0 7 * * *" \
            --vm-stop-schedule="0 17 * * *" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the resource policy to operate on.

FLAGS
     --description=DESCRIPTION
        An optional, textual description for the backend.

     --end-date=END_DATE
        The expiration time of the schedule policy. The timestamp must be an
        RFC3339 valid string.

     --initiation-date=INITIATION_DATE
        The start time of the schedule policy. The timestamp must be an RFC3339
        valid string.

     --region=REGION
        Region of the resource policy to operate on. If not specified, you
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

     --timezone=TIMEZONE
        Timezone used in interpreting schedule. The value of this field must be
        a time zone name from the tz database
        http://en.wikipedia.org/wiki/Tz_database

     --vm-start-schedule=VM_START_SCHEDULE
        Schedule for starting the instance, specified using standard CRON
        format.

     --vm-stop-schedule=VM_STOP_SCHEDULE
        Schedule for stopping the instance, specified using standard CRON
        format.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute resource-policies update instance-schedule

        $ gcloud beta compute resource-policies update instance-schedule
```

### gcloud compute resource-policies update snapshot-schedule

Adapted (not in the official docs): in this help text, the `snapshot-schedule` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute resource-policies update snapshot-schedule - update a
        Compute Engine Snapshot Schedule Resource Policy

SYNOPSIS
    gcloud compute resource-policies update snapshot-schedule NAME
        [--description=DESCRIPTION] [--max-retention-days=MAX_RETENTION_DAYS]
        [--on-source-disk-delete=ON_SOURCE_DISK_DELETE] [--region=REGION]
        [--snapshot-labels=[KEY=VALUE,...]]
        [--weekly-schedule-from-file=PATH_TO_FILE
          | --start-time=START_TIME (--daily-schedule | --hourly-schedule=HOURS
          | --weekly-schedule=WEEKLY_CYCLE)] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Compute Engine Snapshot Schedule Resource Policy.

EXAMPLES
    The following command updates a Compute Engine Snapshot Schedule Resource
    Policy to take a daily snapshot at 13:00 UTC

        $ gcloud compute resource-policies update snapshot-schedule \
            NAME_ID --region=REGION --start-time=13:00 \
            --daily-schedule \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the resource policy to operate on.

FLAGS
     --description=DESCRIPTION
        An optional, textual description for the backend.

     --max-retention-days=MAX_RETENTION_DAYS
        Maximum number of days snapshot can be retained.

     --on-source-disk-delete=ON_SOURCE_DISK_DELETE
        Retention behavior of automatic snapshots in the event of source disk
        deletion. ON_SOURCE_DISK_DELETE must be one of:

         apply-retention-policy
            Continue to apply the retention window to automatically-created
            snapshots when the source disk is deleted.
         keep-auto-snapshots
            Keep automatically-created snapshots when the source disk is
            deleted. This is the default behavior.

     --region=REGION
        Region of the resource policy to operate on. If not specified, you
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

     --snapshot-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

        The label is added to each snapshot created by the schedule.

     Cycle Frequency Group.

     At most one of these can be specified:

       Using a file:

       --weekly-schedule-from-file=PATH_TO_FILE
          A JSON/YAML file which specifies a weekly schedule. The file should
          contain the following fields:

          day: Day of the week with the same choices as --weekly-schedule.
          startTime: Start time of the snapshot schedule with the same format
          as --start-time.

          For more information about using a file, see
          https://cloud.google.com/compute/docs/disks/scheduled-snapshots#create_snapshot_schedule.

          Use a full or relative path to a local file containing the value of
          weekly_schedule.

       Using command flags:

       --start-time=START_TIME
          Start time for the disk snapshot schedule in UTC. For example,
          --start-time="15:00".

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --daily-schedule
            Start the snapshot schedule once every day at the UTC time
            specified by --start-time.

         --hourly-schedule=HOURS
            Snapshot schedule occurs every n hours starting at START_TIME.

         --weekly-schedule=WEEKLY_CYCLE
            Snapshot schedule occurs weekly on WEEKLY_SCHEDULE at START_TIME.
            WEEKLY_CYCLE must be one of: monday, tuesday, wednesday, thursday,
            friday, saturday, sunday.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute resource-policies update snapshot-schedule

        $ gcloud beta compute resource-policies update snapshot-schedule
```

### gcloud beta compute resource-policies update instance-schedule

```text
NAME
    gcloud beta compute resource-policies update instance-schedule - update a
        Compute Engine Instance Schedule Resource Policy

SYNOPSIS
    gcloud beta compute resource-policies update instance-schedule NAME
        [--description=DESCRIPTION] [--end-date=END_DATE]
        [--initiation-date=INITIATION_DATE] [--region=REGION]
        [--timezone=TIMEZONE] [--vm-start-schedule=VM_START_SCHEDULE]
        [--vm-stop-schedule=VM_STOP_SCHEDULE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute resource-policies update snapshot-schedule

```text
NAME
    gcloud beta compute resource-policies update snapshot-schedule - update a
        Compute Engine Snapshot Schedule Resource Policy

SYNOPSIS
    gcloud beta compute resource-policies update snapshot-schedule NAME
        [--description=DESCRIPTION] [--max-retention-days=MAX_RETENTION_DAYS]
        [--on-source-disk-delete=ON_SOURCE_DISK_DELETE] [--region=REGION]
        [--snapshot-labels=[KEY=VALUE,...]]
        [--weekly-schedule-from-file=PATH_TO_FILE
          | --start-time=START_TIME (--daily-schedule | --hourly-schedule=HOURS
          | --weekly-schedule=WEEKLY_CYCLE)] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute resource-policies update instance-schedule

```text
NAME
    gcloud alpha compute resource-policies update instance-schedule - update a
        Compute Engine Instance Schedule Resource Policy

SYNOPSIS
    gcloud alpha compute resource-policies update instance-schedule NAME
        [--description=DESCRIPTION] [--end-date=END_DATE]
        [--initiation-date=INITIATION_DATE] [--region=REGION]
        [--timezone=TIMEZONE] [--vm-start-schedule=VM_START_SCHEDULE]
        [--vm-stop-schedule=VM_STOP_SCHEDULE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute resource-policies update snapshot-schedule

```text
NAME
    gcloud alpha compute resource-policies update snapshot-schedule - update a
        Compute Engine Snapshot Schedule Resource Policy

SYNOPSIS
    gcloud alpha compute resource-policies update snapshot-schedule NAME
        [--description=DESCRIPTION] [--max-retention-days=MAX_RETENTION_DAYS]
        [--on-source-disk-delete=ON_SOURCE_DISK_DELETE] [--region=REGION]
        [--snapshot-labels=[KEY=VALUE,...]]
        [--weekly-schedule-from-file=PATH_TO_FILE
          | --start-time=START_TIME (--daily-schedule | --hourly-schedule=HOURS
          | --weekly-schedule=WEEKLY_CYCLE)] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute resource-policies update instance-schedule` | `NAME` | POSITIONAL ARGUMENTS | Name of the resource policy to operate on. |
| `gcloud compute resource-policies update instance-schedule` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the backend. |
| `gcloud compute resource-policies update instance-schedule` | `--end-date=END_DATE` | FLAGS | The expiration time of the schedule policy. |
| `gcloud compute resource-policies update instance-schedule` | `--initiation-date=INITIATION_DATE` | FLAGS | The start time of the schedule policy. |
| `gcloud compute resource-policies update instance-schedule` | `--region=REGION` | FLAGS | Region of the resource policy to operate on. |
| `gcloud compute resource-policies update instance-schedule` | `--timezone=TIMEZONE` | FLAGS | Timezone used in interpreting schedule. |
| `gcloud compute resource-policies update instance-schedule` | `--vm-start-schedule=VM_START_SCHEDULE` | FLAGS | Schedule for starting the instance, specified using standard CRON format. |
| `gcloud compute resource-policies update instance-schedule` | `--vm-stop-schedule=VM_STOP_SCHEDULE` | FLAGS | Schedule for stopping the instance, specified using standard CRON format. |
| `gcloud compute resource-policies update snapshot-schedule` | `NAME` | POSITIONAL ARGUMENTS | Name of the resource policy to operate on. |
| `gcloud compute resource-policies update snapshot-schedule` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the backend. |
| `gcloud compute resource-policies update snapshot-schedule` | `--max-retention-days=MAX_RETENTION_DAYS` | FLAGS | Maximum number of days snapshot can be retained. |
| `gcloud compute resource-policies update snapshot-schedule` | `--on-source-disk-delete=ON_SOURCE_DISK_DELETE` | FLAGS | Retention behavior of automatic snapshots in the event of source disk deletion. |
| `gcloud compute resource-policies update snapshot-schedule` | `--region=REGION` | FLAGS | Region of the resource policy to operate on. |
| `gcloud compute resource-policies update snapshot-schedule` | `--snapshot-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud compute resource-policies update snapshot-schedule` | `--weekly-schedule-from-file=PATH_TO_FILE` | FLAGS | A JSON/YAML file which specifies a weekly schedule. |
| `gcloud compute resource-policies update snapshot-schedule` | `--start-time=START_TIME` | FLAGS | Start time for the disk snapshot schedule in UTC. |
| `gcloud compute resource-policies update snapshot-schedule` | `--daily-schedule` | FLAGS | Start the snapshot schedule once every day at the UTC time specified by --start-time. |
| `gcloud compute resource-policies update snapshot-schedule` | `--hourly-schedule=HOURS` | FLAGS | Snapshot schedule occurs every n hours starting at START\_TIME. |
| `gcloud compute resource-policies update snapshot-schedule` | `--weekly-schedule=WEEKLY_CYCLE` | FLAGS | Snapshot schedule occurs weekly on WEEKLY\_SCHEDULE at START\_TIME. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `instance-schedule` / `snapshot-schedule` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/resource-policies/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
