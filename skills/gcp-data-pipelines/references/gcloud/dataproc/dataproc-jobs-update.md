---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/jobs/update
---

# gcloud dataproc jobs update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc jobs update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`JOB_ID --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc jobs update - update the labels for a job

SYNOPSIS
    gcloud dataproc jobs update (JOB : --region=REGION)
        (--update-labels=[KEY=VALUE,...] --clear-labels
          | --remove-labels=[KEY,...]) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the labels for a job.

EXAMPLES
    To add the label 'customer=acme' to a job , run:

        $ gcloud dataproc jobs update job_id --update-labels=customer=acme \
            --project=PROJECT_ID \
            --region=REGION

    To update the label 'customer=ackme' to 'customer=acme', run:

        $ gcloud dataproc jobs update job_id --update-labels=customer=acme \
            --project=PROJECT_ID \
            --region=REGION

    To remove the label whose key is 'customer', run:

        $ gcloud dataproc jobs update job_id --remove-labels=customer \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Job resource - The ID of the job to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument job on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       JOB
          ID of the job or fully qualified identifier for the job.

          To set the job attribute:
          + provide the argument job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the job. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument job on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

REQUIRED FLAGS
     At least one of these must be specified:

       --update-labels=[KEY=VALUE,...]
          List of label KEY=VALUE pairs to update. If a label exists, its value
          is modified. Otherwise, a new label is created.

          Keys must start with a lowercase character and contain only hyphens
          (-), underscores (_), lowercase characters, and numbers. Values must
          contain only hyphens (-), underscores (_), lowercase characters, and
          numbers.

       At most one of these can be specified:

         --clear-labels
            Remove all labels. If --update-labels is also specified then
            --clear-labels is applied first.

            For example, to remove all labels:

                $ gcloud dataproc jobs update JOB_ID --region=REGION --project=PROJECT_ID --clear-labels

            To remove all existing labels and create two new labels, foo and
            baz:

                $ gcloud dataproc jobs update JOB_ID --region=REGION --project=PROJECT_ID --clear-labels \
                  --update-labels foo=bar,baz=qux

         --remove-labels=[KEY,...]
            List of label keys to remove. If a label does not exist it is
            silently ignored. If --update-labels is also specified then
            --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc jobs update

        $ gcloud beta dataproc jobs update
```

### gcloud beta dataproc jobs update

```text
NAME
    gcloud beta dataproc jobs update - update the labels for a job

SYNOPSIS
    gcloud beta dataproc jobs update (JOB : --region=REGION)
        (--update-labels=[KEY=VALUE,...] --clear-labels
          | --remove-labels=[KEY,...]) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc jobs update

```text
NAME
    gcloud alpha dataproc jobs update - update the labels for a job

SYNOPSIS
    gcloud alpha dataproc jobs update (JOB : --region=REGION)
        (--update-labels=[KEY=VALUE,...] --clear-labels
          | --remove-labels=[KEY,...]) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc jobs update` | `JOB` | POSITIONAL ARGUMENTS | ID of the job or fully qualified identifier for the job. |
| `gcloud dataproc jobs update` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the job. |
| `gcloud dataproc jobs update` | `--update-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud dataproc jobs update` | `--clear-labels` | REQUIRED FLAGS | Remove all labels. |
| `gcloud dataproc jobs update` | `--remove-labels=[KEY,...]` | REQUIRED FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud dataproc jobs update` (added: `JOB_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/jobs/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
