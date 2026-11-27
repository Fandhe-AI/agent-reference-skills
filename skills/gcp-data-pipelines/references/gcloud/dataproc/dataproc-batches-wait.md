---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/batches/wait
---

# gcloud dataproc batches wait

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc batches wait

```text
NAME
    gcloud dataproc batches wait - view the output of a batch as it runs or
        after it completes

SYNOPSIS
    gcloud dataproc batches wait (BATCH : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    View the output of a batch as it runs or after it completes.

EXAMPLES
    To see a list of all batches, run:

        $ gcloud dataproc batches list

    To view the output of "my-batch-job" in "us-central1" as it runs, run:

        $ gcloud dataproc batches wait my-batch-job --region=us-central1

POSITIONAL ARGUMENTS
     Batch resource - ID of the batch job to wait. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument batch on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BATCH
          ID of the batch or fully qualified identifier for the batch.

          To set the batch attribute:
          + provide the argument batch on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the batch. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument batch on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataproc batches wait
```

### gcloud beta dataproc batches wait

```text
NAME
    gcloud beta dataproc batches wait - view the output of a batch as it runs
        or after it completes

SYNOPSIS
    gcloud beta dataproc batches wait (BATCH : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc batches wait` | `BATCH` | POSITIONAL ARGUMENTS | ID of the batch or fully qualified identifier for the batch. |
| `gcloud dataproc batches wait` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the batch. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/batches/wait (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
