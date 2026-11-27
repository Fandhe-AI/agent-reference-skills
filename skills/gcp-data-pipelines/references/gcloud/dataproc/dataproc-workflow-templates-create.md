---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/workflow-templates/create
---

# gcloud dataproc workflow-templates create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc workflow-templates create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc workflow-templates create - create a workflow template

SYNOPSIS
    gcloud dataproc workflow-templates create (TEMPLATE : --region=REGION)
        [--dag-timeout=DAG_TIMEOUT] [--kms-key=KMS_KEY]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a workflow template.

EXAMPLES
    To create a workflow template named my-workflow-template in region
    us-central1 with label params 'key1'='value1' and 'key2'='value2', run:

        $ gcloud dataproc workflow-templates create my-workflow-template \
            --region=us-central1 --labels="key1=value1,key2=value2" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Template resource - The name of the workflow template to create. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument template on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the template. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument template on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

FLAGS
     --dag-timeout=DAG_TIMEOUT
        The duration for which a DAG of jobs can run before being
        auto-cancelled, such as "10m" or "16h". See $ gcloud topic datetimes
        for information on duration formats.

     --kms-key=KMS_KEY
        The KMS key used to encrypt sensitive data in the workflow template.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc workflow-templates create

        $ gcloud beta dataproc workflow-templates create
```

### gcloud beta dataproc workflow-templates create

```text
NAME
    gcloud beta dataproc workflow-templates create - create a workflow template

SYNOPSIS
    gcloud beta dataproc workflow-templates create (TEMPLATE : --region=REGION)
        [--dag-timeout=DAG_TIMEOUT] [--kms-key=KMS_KEY]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc workflow-templates create

```text
NAME
    gcloud alpha dataproc workflow-templates create - create a workflow
        template

SYNOPSIS
    gcloud alpha dataproc workflow-templates create
        (TEMPLATE : --region=REGION) [--dag-timeout=DAG_TIMEOUT]
        [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc workflow-templates create` | `TEMPLATE` | POSITIONAL ARGUMENTS | ID of the template or fully qualified identifier for the template. |
| `gcloud dataproc workflow-templates create` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the template. |
| `gcloud dataproc workflow-templates create` | `--dag-timeout=DAG_TIMEOUT` | FLAGS | The duration for which a DAG of jobs can run before being auto-cancelled, such as "10m" or "16h". |
| `gcloud dataproc workflow-templates create` | `--kms-key=KMS_KEY` | FLAGS | The KMS key used to encrypt sensitive data in the workflow template. |
| `gcloud dataproc workflow-templates create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/workflow-templates/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
