---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workflows/run
---

# gcloud workflows run

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workflows run

Adapted (not in the official docs): in this help text, the `run` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workflows run - execute a workflow and wait for the execution to
        complete

SYNOPSIS
    gcloud workflows run (WORKFLOW : --location=LOCATION)
        [--call-log-level=CALL_LOG_LEVEL; default="none"] [--data=DATA]
        [--disable-concurrency-quota-overflow-buffering]
        [--execution-history-level=EXECUTION_HISTORY_LEVEL; default="none"]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Execute a workflow and wait for the execution to complete.

EXAMPLES
    To execute a workflow named WORKFLOW_ID with the data that will be passed
    to the workflow, run:

        $ gcloud workflows run WORKFLOW_ID `--data=my-data` \
            --project=PROJECT_ID \
            --location=LOCATION

    To add two labels {foo: bar, baz: qux} to the execution, run:

        $ gcloud workflows run WORKFLOW_ID `--data=my-data` \
            `--labels=foo=bar,baz=qux` \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Workflow resource - Name of the workflow to execute. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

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
          Cloud location for the workflow. Alternatively, set the property
          [workflows/location].

          To set the location attribute:
          + provide the argument workflow on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property workflows/location.

FLAGS
     --call-log-level=CALL_LOG_LEVEL; default="none"
        Level of call logging to apply during execution. CALL_LOG_LEVEL must be
        one of:

         log-all-calls
            Log all calls to subworkflows or library functions and their
            results.
         log-errors-only
            Log when a call is stopped due to an exception.
         log-none
            Perform no call logging.
         none
            No logging level specified.

     --data=DATA
        JSON string with data that will be passed to the workflow as an
        argument.

     --disable-concurrency-quota-overflow-buffering
        If set, the execution will not be backlogged when the concurrency quota
        is exhausted. Backlogged executions start when the concurrency quota
        becomes available.

     --execution-history-level=EXECUTION_HISTORY_LEVEL; default="none"
        Level of execution history to apply during execution.
        EXECUTION_HISTORY_LEVEL must be one of:

         execution-history-basic
            Enable execution history basic feature.
         execution-history-detailed
            Enable execution history detailed feature.
         none
            No execution history level specified.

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
    This variant is also available:

        $ gcloud beta workflows run
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud workflows run WORKFLOW_ID \
    --data='{"message":"my-data"}' \
    --project=PROJECT_ID \
    --location=LOCATION

gcloud workflows run WORKFLOW_ID \
    --data='{"message":"my-data"}' \
    --labels=foo=bar,baz=qux \
    --project=PROJECT_ID \
    --location=LOCATION
```

### gcloud beta workflows run

```text
NAME
    gcloud beta workflows run - execute a workflow and wait for the execution
        to complete

SYNOPSIS
    gcloud beta workflows run (WORKFLOW : --location=LOCATION)
        [--call-log-level=CALL_LOG_LEVEL; default="none"] [--data=DATA]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud workflows run` | `WORKFLOW` | POSITIONAL ARGUMENTS | ID of the workflow or fully qualified identifier for the workflow. |
| `gcloud workflows run` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud location for the workflow. |
| `gcloud workflows run` | `--call-log-level=CALL_LOG_LEVEL` | FLAGS | Level of call logging to apply during execution. Default: "none". |
| `gcloud workflows run` | `--data=DATA` | FLAGS | JSON string with data that will be passed to the workflow as an argument. |
| `gcloud workflows run` | `--disable-concurrency-quota-overflow-buffering` | FLAGS | If set, the execution will not be backlogged when the concurrency quota is exhausted. |
| `gcloud workflows run` | `--execution-history-level=EXECUTION_HISTORY_LEVEL` | FLAGS | Level of execution history to apply during execution. Default: "none". |
| `gcloud workflows run` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `run` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`WORKFLOW_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example passes `--data=my-data`, but the `--data` description says the value is a "JSON string with data that will be passed to the workflow as an argument", and `my-data` is not valid JSON; the runnable form passes a JSON object in single shell quotes (`--data='{"message":"my-data"}'`).
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example wraps the flag in backticks (for example `` `--revision-id=000001-dc1` ``), which a shell runs as command substitution; the runnable form passes the flag without backticks.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workflows/run (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
