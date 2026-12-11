---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/report-host-as-faulty
---

# gcloud compute instances report-host-as-faulty

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances report-host-as-faulty

Adapted (not in the official docs): in this help text, the `report-host-as-faulty` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances report-host-as-faulty - report a host as faulty to
        start the repair process

SYNOPSIS
    gcloud compute instances report-host-as-faulty INSTANCE_NAME
        --disruption-schedule=DISRUPTION_SCHEDULE
        --fault-reasons=[behavior=BEHAVIOR],[description=DESCRIPTION] [--async]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances report-host-as-faulty is used to report a host as
    faulty to start the repair process.

EXAMPLES
    To report a host as faulty for an instance named test-instance, run:

        $ gcloud compute instances report-host-as-faulty test-instance \
            --fault-reasons=behavior=SILENT_DATA_CORRUPTION,description="affecting our ML job" --disruption-schedule=IMMEDIATE \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

REQUIRED FLAGS
     --disruption-schedule=DISRUPTION_SCHEDULE
        Specifies the timing for initiating the fault reporting process. The
        default value is IMMEDIATE which initiates the process right away.
        DISRUPTION_SCHEDULE must be one of: IMMEDIATE, FUTURE.

     --fault-reasons=[behavior=BEHAVIOR],[description=DESCRIPTION]
        Specified and can include one or more of the following types:
        ['BEHAVIOR_UNSPECIFIED', 'PERFORMANCE', 'SILENT_DATA_CORRUPTION',
        'UNRECOVERABLE_GPU_ERROR', 'CHIP_ERROR']. This helps categorize the
        nature of the fault being reported.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --zone=ZONE
        Zone of the instance to operate on. If not specified, you might be
        prompted to select a zone (interactive mode only). gcloud attempts to
        identify the appropriate zone by searching for resources in your
        currently active project. If the zone cannot be determined, gcloud
        prompts you for a selection with all available Google Cloud Platform
        zones.

        To avoid prompting when this flag is omitted, the user can set the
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

        $ gcloud alpha compute instances report-host-as-faulty

        $ gcloud beta compute instances report-host-as-faulty
```

### gcloud beta compute instances report-host-as-faulty

```text
NAME
    gcloud beta compute instances report-host-as-faulty - report a host as
        faulty to start the repair process

SYNOPSIS
    gcloud beta compute instances report-host-as-faulty INSTANCE_NAME
        --disruption-schedule=DISRUPTION_SCHEDULE
        --fault-reasons=[behavior=BEHAVIOR],[description=DESCRIPTION] [--async]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances report-host-as-faulty

```text
NAME
    gcloud alpha compute instances report-host-as-faulty - report a host as
        faulty to start the repair process

SYNOPSIS
    gcloud alpha compute instances report-host-as-faulty INSTANCE_NAME
        --disruption-schedule=DISRUPTION_SCHEDULE
        --fault-reasons=[behavior=BEHAVIOR],[description=DESCRIPTION] [--async]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances report-host-as-faulty` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud compute instances report-host-as-faulty` | `--disruption-schedule=DISRUPTION_SCHEDULE` | REQUIRED FLAGS | Specifies the timing for initiating the fault reporting process. |
| `gcloud compute instances report-host-as-faulty` | `--fault-reasons=[behavior=BEHAVIOR],[description=DESCRIPTION]` | REQUIRED FLAGS | Specified and can include one or more of the following types: \['BEHAVIOR\_UNSPECIFIED', 'PERFORMANCE', 'SILENT\_DATA\_CORRUPTION', 'UNRECOVERABLE\_GPU\_ERROR', 'CHIP\_ERROR'\]. |
| `gcloud compute instances report-host-as-faulty` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute instances report-host-as-faulty` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instance to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `report-host-as-faulty` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/report-host-as-faulty (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
