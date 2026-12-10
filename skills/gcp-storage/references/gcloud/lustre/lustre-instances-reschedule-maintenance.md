---
source: https://docs.cloud.google.com/sdk/gcloud/reference/lustre/instances/reschedule-maintenance
---

# gcloud lustre instances reschedule-maintenance

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud lustre instances reschedule-maintenance

Adapted (not in the official docs): in this help text, the `reschedule-maintenance` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud lustre instances reschedule-maintenance - reschedules a planned
        maintenance window for a Managed Lustre instance

SYNOPSIS
    gcloud lustre instances reschedule-maintenance
        (INSTANCE : --location=LOCATION) --reschedule-type=RESCHEDULE_TYPE
        [--async] [--request-id=REQUEST_ID]
        [--reschedule-schedule-time=RESCHEDULE_SCHEDULE_TIME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Reschedules a planned maintenance window for a Managed Lustre instance.

EXAMPLES
    To reschedule maintenance immediately for an instance INSTANCE_ID in
    location us-central1-a, run:

        $ gcloud lustre instances reschedule-maintenance INSTANCE_ID \
            --location=us-central1-a --reschedule-type=immediate \
            --project=PROJECT_ID

    To reschedule maintenance to the next available window for an instance
    INSTANCE_ID in location us-central1-a, run:

        $ gcloud lustre instances reschedule-maintenance INSTANCE_ID \
            --location=us-central1-a --reschedule-type=next-available-window \
            --project=PROJECT_ID

    To reschedule maintenance to a specific time for an instance INSTANCE_ID in
    location us-central1-a, run:

        $ gcloud lustre instances reschedule-maintenance INSTANCE_ID \
            --location=us-central1-a --reschedule-type=by-time \
            --reschedule-schedule-time="2026-09-01T10:00:00Z" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - Format:
     projects/{project}/locations/{location}/instances/{instance} The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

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
        The type of rescheduling. RESCHEDULE_TYPE must be one of:

         by-time
            Reschedule to a specific time.
         immediate
            Apply update immediately.
         next-available-window
            Reschedule to the next available window.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        A unique identifier for this request. A random UUID is recommended.
        This request is only idempotent if a request_id is provided.

     --reschedule-schedule-time=RESCHEDULE_SCHEDULE_TIME
        Required if reschedule_type is BY_TIME. Timestamp when the maintenance
        shall be rescheduled to. This time must be within 28 days of the
        original scheduled maintenance start time.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the lustre/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/managed-lustre/docs

NOTES
    This variant is also available:

        $ gcloud alpha lustre instances reschedule-maintenance
```

### gcloud alpha lustre instances reschedule-maintenance

```text
NAME
    gcloud alpha lustre instances reschedule-maintenance - reschedules a
        planned maintenance window for a Managed Lustre instance

SYNOPSIS
    gcloud alpha lustre instances reschedule-maintenance
        (INSTANCE : --location=LOCATION) --reschedule-type=RESCHEDULE_TYPE
        [--async] [--request-id=REQUEST_ID]
        [--reschedule-schedule-time=RESCHEDULE_SCHEDULE_TIME]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud lustre instances reschedule-maintenance` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud lustre instances reschedule-maintenance` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the instance resource. |
| `gcloud lustre instances reschedule-maintenance` | `--reschedule-type=RESCHEDULE_TYPE` | REQUIRED FLAGS | The type of rescheduling. |
| `gcloud lustre instances reschedule-maintenance` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud lustre instances reschedule-maintenance` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | A unique identifier for this request. |
| `gcloud lustre instances reschedule-maintenance` | `--reschedule-schedule-time=RESCHEDULE_SCHEDULE_TIME` | OPTIONAL FLAGS | Required if reschedule\_type is BY\_TIME. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `reschedule-maintenance` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/lustre/instances/reschedule-maintenance (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
