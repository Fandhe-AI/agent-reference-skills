---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/tasks/run
---

# gcloud dataplex tasks run

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex tasks run

Adapted (not in the official docs): in this help text, the `run` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex tasks run - trigger one-time run of a Dataplex task

SYNOPSIS
    gcloud dataplex tasks run (TASK : --lake=LAKE --location=LOCATION)
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
        [-- execution-spec-args ...]

DESCRIPTION
    Trigger one-time run of a Dataplex task.

EXAMPLES
    To trigger a one-time run of a Dataplex task test-task within lake
    test-lake in location us-central1, run:

        $ gcloud dataplex tasks run test-task --location=us-central1 \
             --lake=test-lake \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Tasks resource - Arguments and flags that define the Dataplex task you
     want to run. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument task on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TASK
          ID of the tasks or fully qualified identifier for the tasks.

          To set the task attribute:
          + provide the argument task on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --lake=LAKE
          The identifier of the Dataplex lake resource.

          To set the lake attribute:
          + provide the argument task on the command line with a fully
            specified name;
          + provide the argument --lake on the command line.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument task on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

     [-- execution-spec-args ...]
        Execution spec arguments to pass to the driver. Follows the format
        argKey=argValue.

        The '--' argument must be specified between gcloud specific args on the
        left and execution-spec-args on the right.

FLAGS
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

        $ gcloud alpha dataplex tasks run
```

### gcloud alpha dataplex tasks run

```text
NAME
    gcloud alpha dataplex tasks run - trigger one-time run of a Dataplex task

SYNOPSIS
    gcloud alpha dataplex tasks run (TASK : --lake=LAKE --location=LOCATION)
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
        [-- execution-spec-args ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex tasks run` | `TASK` | POSITIONAL ARGUMENTS | ID of the tasks or fully qualified identifier for the tasks. |
| `gcloud dataplex tasks run` | `--lake=LAKE` | POSITIONAL ARGUMENTS | The identifier of the Dataplex lake resource. |
| `gcloud dataplex tasks run` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex tasks run` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex tasks run` | `[-- execution-spec-args ...]` | POSITIONAL ARGUMENTS | Execution spec arguments to pass to the driver. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `run` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/tasks/run (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
