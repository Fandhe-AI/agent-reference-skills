---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/speech/operations
---

# gcloud ml speech operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ml speech operations describe

```text
NAME
    gcloud ml speech operations describe - get description of a long-running
        speech recognition operation

SYNOPSIS
    gcloud ml speech operations describe OPERATION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get information about a long-running speech recognition operation.

EXAMPLES
    To fetch details for the operation '12345':

        $ gcloud ml speech operations describe 12345

POSITIONAL ARGUMENTS
     Operation resource - The ID of the operation to describe. This represents
     a Cloud resource.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the speech/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/speech-to-text/docs/quickstart-protocol

NOTES
    These variants are also available:

        $ gcloud alpha ml speech operations describe

        $ gcloud beta ml speech operations describe
```

### gcloud ml speech operations wait

```text
NAME
    gcloud ml speech operations wait - poll long-running speech recognition
        operation until it completes

SYNOPSIS
    gcloud ml speech operations wait OPERATION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Poll a long-running speech recognition operation until it completes. When
    the operation is complete, this command will display the results of the
    transcription.

EXAMPLES
    To wait for the result of operation '12345':

        $ gcloud ml speech operations wait 12345

POSITIONAL ARGUMENTS
     Operation resource - The ID of the operation to wait for. This represents
     a Cloud resource.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the speech/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/speech-to-text/docs/quickstart-protocol

NOTES
    These variants are also available:

        $ gcloud alpha ml speech operations wait

        $ gcloud beta ml speech operations wait
```

### gcloud beta ml speech operations describe

```text
NAME
    gcloud beta ml speech operations describe - get description of a
        long-running speech recognition operation

SYNOPSIS
    gcloud beta ml speech operations describe OPERATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ml speech operations wait

```text
NAME
    gcloud beta ml speech operations wait - poll long-running speech
        recognition operation until it completes

SYNOPSIS
    gcloud beta ml speech operations wait OPERATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml speech operations describe

```text
NAME
    gcloud alpha ml speech operations describe - get description of a
        long-running speech recognition operation

SYNOPSIS
    gcloud alpha ml speech operations describe OPERATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml speech operations wait

```text
NAME
    gcloud alpha ml speech operations wait - poll long-running speech
        recognition operation until it completes

SYNOPSIS
    gcloud alpha ml speech operations wait OPERATION [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ml speech operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud ml speech operations wait` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/speech/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
