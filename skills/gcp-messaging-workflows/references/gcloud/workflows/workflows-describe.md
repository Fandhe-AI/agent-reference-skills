---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workflows/describe
---

# gcloud workflows describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workflows describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workflows describe - show metadata for a workflow

SYNOPSIS
    gcloud workflows describe (WORKFLOW : --location=LOCATION)
        [--revision-id=REVISION_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display all metadata associated with a workflow of given name and
    revisionID. If revisionID is not provided, the metadata for the latest
    revision is retrieved.

EXAMPLES
    To describe the workflow 'WORKFLOW_ID' at revision '000001-dc1', run:

        $ gcloud workflows describe WORKFLOW_ID `--revision-id=000001-dc1` \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Workflow resource - The name of the workflow to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument workflow on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WORKFLOW
          ID of the workflow or fully qualified identifier for the workflow.

          To set the workflow attribute:
          + provide the argument workflow on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the workflow. Alternatively, set the property
          [workflows/location].

          To set the location attribute:
          + provide the argument workflow on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property workflows/location.

FLAGS
     --revision-id=REVISION_ID
        The revision ID of the workflow to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the workflows/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/workflows

NOTES
    This variant is also available:

        $ gcloud beta workflows describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud workflows describe WORKFLOW_ID \
    --revision-id=000001-dc1 \
    --project=PROJECT_ID \
    --location=LOCATION
```

### gcloud beta workflows describe

```text
NAME
    gcloud beta workflows describe - show metadata for a workflow

SYNOPSIS
    gcloud beta workflows describe (WORKFLOW : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud workflows describe` | `WORKFLOW` | POSITIONAL ARGUMENTS | ID of the workflow or fully qualified identifier for the workflow. |
| `gcloud workflows describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the workflow. |
| `gcloud workflows describe` | `--revision-id=REVISION_ID` | FLAGS | The revision ID of the workflow to describe. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example wraps the flag in backticks (for example `` `--revision-id=000001-dc1` ``), which a shell runs as command substitution; the runnable form passes the flag without backticks.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workflows/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
