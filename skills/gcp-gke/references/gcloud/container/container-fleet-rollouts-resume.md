---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/rollouts/resume
---

# gcloud container fleet rollouts resume

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet rollouts resume

Adapted (not in the official docs): in this help text, the `resume` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet rollouts resume - resume a rollout resource

SYNOPSIS
    gcloud container fleet rollouts resume ROLLOUT [--async]
        [--schedule-offset=SCHEDULE_OFFSET] [--validate-only]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resume a rollout resource.

EXAMPLES
    To resume a rollout, run:

        $ gcloud container fleet rollouts resume ROLLOUT \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Rollout resource - The group of arguments defining a Fleet Rollout. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument rollout on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument rollout on the command line with a fully
        specified name;
      * global is the only supported location.

     This must be specified.

       ROLLOUT
          ID of the rollout or fully qualified identifier for the rollout.

          To set the rollout attribute:
          + provide the argument rollout on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --schedule-offset=SCHEDULE_OFFSET
        Offset to shift the schedule by when resuming a paused rollout, e.g.
        8h, 7d12h.

        See $ gcloud topic datetimes for information on duration formats.

     --validate-only
        Generate a new schedule without actually resuming the rollout.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet rollouts resume

        $ gcloud beta container fleet rollouts resume
```

### gcloud beta container fleet rollouts resume

```text
NAME
    gcloud beta container fleet rollouts resume - resume a rollout resource

SYNOPSIS
    gcloud beta container fleet rollouts resume ROLLOUT [--async]
        [--schedule-offset=SCHEDULE_OFFSET] [--validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet rollouts resume

```text
NAME
    gcloud alpha container fleet rollouts resume - resume a rollout resource

SYNOPSIS
    gcloud alpha container fleet rollouts resume ROLLOUT [--async]
        [--schedule-offset=SCHEDULE_OFFSET] [--validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet rollouts resume` | `ROLLOUT` | POSITIONAL ARGUMENTS | ID of the rollout or fully qualified identifier for the rollout. |
| `gcloud container fleet rollouts resume` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container fleet rollouts resume` | `--schedule-offset=SCHEDULE_OFFSET` | FLAGS | Offset to shift the schedule by when resuming a paused rollout, e.g. 8h, 7d12h. |
| `gcloud container fleet rollouts resume` | `--validate-only` | FLAGS | Generate a new schedule without actually resuming the rollout. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `resume` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/rollouts/resume (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
