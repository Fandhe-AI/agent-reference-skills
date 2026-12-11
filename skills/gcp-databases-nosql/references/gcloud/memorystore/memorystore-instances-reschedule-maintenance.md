---
source: https://docs.cloud.google.com/sdk/gcloud/reference/memorystore/instances/reschedule-maintenance
---

# gcloud memorystore instances reschedule-maintenance

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud memorystore instances reschedule-maintenance

```text
NAME
    gcloud memorystore instances reschedule-maintenance - reschedule
        maintenance window for an instance

SYNOPSIS
    gcloud memorystore instances reschedule-maintenance
        (INSTANCE : --location=LOCATION) --reschedule-type=RESCHEDULE_TYPE
        [--async] [--schedule-time=SCHEDULE_TIME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Reschedule maintenance window for an instance.

EXAMPLES
    To reschedule maintenance window for an instance with the name my-instance
    in region us-central-1 with immediate, run:

POSITIONAL ARGUMENTS
     Instance resource - Name of the instance to reschedule maintenance for:
     projects/{project}/locations/{location_id}/instances/{instance} The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the instance resource.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --reschedule-type=RESCHEDULE_TYPE
        If reschedule type is SPECIFIC_TIME, schedule_time must be set.
        RESCHEDULE_TYPE must be one of:

         immediate
            If the user wants to schedule the maintenance to happen now.
         specific-time
            If the user wants to reschedule the maintenance to a specific time.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --schedule-time=SCHEDULE_TIME
        Timestamp when the maintenance shall be rescheduled to if
        reschedule_type=SPECIFIC_TIME, in RFC 3339 format. Example:
        2012-11-15T16:19:00.094Z.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the memorystore/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memorystore instances reschedule-maintenance

        $ gcloud beta memorystore instances reschedule-maintenance
```

### gcloud beta memorystore instances reschedule-maintenance

```text
NAME
    gcloud beta memorystore instances reschedule-maintenance - reschedule
        maintenance window for an instance

SYNOPSIS
    gcloud beta memorystore instances reschedule-maintenance
        (INSTANCE : --location=LOCATION) --reschedule-type=RESCHEDULE_TYPE
        [--async] [--schedule-time=SCHEDULE_TIME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memorystore instances reschedule-maintenance

```text
NAME
    gcloud alpha memorystore instances reschedule-maintenance - reschedule
        maintenance window for an instance

SYNOPSIS
    gcloud alpha memorystore instances reschedule-maintenance
        (INSTANCE : --location=LOCATION) --reschedule-type=RESCHEDULE_TYPE
        [--async] [--schedule-time=SCHEDULE_TIME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud memorystore instances reschedule-maintenance` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud memorystore instances reschedule-maintenance` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the instance resource. |
| `gcloud memorystore instances reschedule-maintenance` | `--reschedule-type=RESCHEDULE_TYPE` | REQUIRED FLAGS | If reschedule type is SPECIFIC\_TIME, schedule\_time must be set. |
| `gcloud memorystore instances reschedule-maintenance` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud memorystore instances reschedule-maintenance` | `--schedule-time=SCHEDULE_TIME` | OPTIONAL FLAGS | Timestamp when the maintenance shall be rescheduled to if reschedule\_type=SPECIFIC\_TIME, in RFC 3339 format. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/memorystore/instances/reschedule-maintenance (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
