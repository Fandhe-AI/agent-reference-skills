---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/reschedule-maintenance
---

# gcloud sql reschedule-maintenance

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql reschedule-maintenance

Adapted (not in the official docs): in this help text, the `reschedule-maintenance` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql reschedule-maintenance - reschedule a Cloud SQL instance's
        maintenance

SYNOPSIS
    gcloud sql reschedule-maintenance INSTANCE
        --reschedule-type=RESCHEDULE_TYPE [--schedule-time=SCHEDULE_TIME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud sql reschedule-maintenance reschedules a Cloud SQL instance's
    maintenance.

EXAMPLES
    To run maintenance on instance INSTANCE_ID immediately, run:

        $ gcloud sql reschedule-maintenance INSTANCE_ID \
            --reschedule-type=IMMEDIATE \
            --project=PROJECT_ID

    To reschedule maintenance on instance INSTANCE_ID to the next available
    window, run:

        $ gcloud sql reschedule-maintenance INSTANCE_ID \
            --reschedule-type=NEXT_AVAILABLE_WINDOW \
            --project=PROJECT_ID

    To reschedule maintenance on instance INSTANCE_ID to 2019-11-07 at 4:00 am
    UTC, run:

        $ gcloud sql reschedule-maintenance INSTANCE_ID \
            --reschedule-type=SPECIFIC_TIME \
            --schedule-time=2019-11-07T04:00Z \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

REQUIRED FLAGS
     --reschedule-type=RESCHEDULE_TYPE
        The type of reschedule operation to perform. RESCHEDULE_TYPE must be
        one of: IMMEDIATE, NEXT_AVAILABLE_WINDOW, SPECIFIC_TIME.

OPTIONAL FLAGS
     --schedule-time=SCHEDULE_TIME
        When specifying SPECIFIC_TIME, the date and time at which to schedule
        the maintenance in ISO 8601 format.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql reschedule-maintenance

        $ gcloud beta sql reschedule-maintenance
```

### gcloud beta sql reschedule-maintenance

```text
NAME
    gcloud beta sql reschedule-maintenance - reschedule a Cloud SQL instance's
        maintenance

SYNOPSIS
    gcloud beta sql reschedule-maintenance INSTANCE
        --reschedule-type=RESCHEDULE_TYPE [--schedule-time=SCHEDULE_TIME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql reschedule-maintenance

```text
NAME
    gcloud alpha sql reschedule-maintenance - reschedule a Cloud SQL instance's
        maintenance

SYNOPSIS
    gcloud alpha sql reschedule-maintenance INSTANCE
        --reschedule-type=RESCHEDULE_TYPE [--schedule-time=SCHEDULE_TIME]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql reschedule-maintenance` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql reschedule-maintenance` | `--reschedule-type=RESCHEDULE_TYPE` | REQUIRED FLAGS | The type of reschedule operation to perform. |
| `gcloud sql reschedule-maintenance` | `--schedule-time=SCHEDULE_TIME` | OPTIONAL FLAGS | When specifying SPECIFIC\_TIME, the date and time at which to schedule the maintenance in ISO 8601 format. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `reschedule-maintenance` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/reschedule-maintenance (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
