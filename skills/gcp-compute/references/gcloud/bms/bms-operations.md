---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bms/operations
---

# gcloud bms operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bms operations describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--region=REGION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms operations describe - show metadata for a Bare Metal Solution
        operation

SYNOPSIS
    gcloud bms operations describe (OPERATION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display all metadata associated with a Bare Metal Solution operation given
    a valid operation name.

EXAMPLES
    To display the metadata for an operation named my-operation, run:

        $ gcloud bms operations describe my-operation \
            --region=REGION

POSITIONAL ARGUMENTS
     Operation resource - Arguments and flags that specify the Bare Metal
     Solution operation you want to describe. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Region of the resource.

          To set the region attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + global is the only supported location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the baremetalsolution/v2 API. The full documentation for
    this API can be found at: https://cloud.google.com/bare-metal
```

### gcloud bms operations wait

Adapted (not in the official docs): in this help text, the `wait` example adds `--region=REGION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms operations wait - poll a long-running Bare Metal Solution
        operation until it completes

SYNOPSIS
    gcloud bms operations wait (OPERATION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Poll a long-running Bare Metal Solution operation until it completes. When
    the operation is complete, this command will display the results of the
    operation.

EXAMPLES
    To poll a long-running Bare Metal Solution operation named 'my-operation'
    until it completes, run the following:

        $ gcloud bms operations wait my-operation \
            --region=REGION

POSITIONAL ARGUMENTS
     Operation resource - Arguments and flags that specify the Bare Metal
     Solution operation you want to wait for. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Region of the resource.

          To set the region attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + global is the only supported location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the baremetalsolution/v2 API. The full documentation for
    this API can be found at: https://cloud.google.com/bare-metal
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bms operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud bms operations describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Region of the resource. |
| `gcloud bms operations wait` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud bms operations wait` | `--region=REGION` | POSITIONAL ARGUMENTS | Region of the resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--region`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--region=REGION` and leave the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bms/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
