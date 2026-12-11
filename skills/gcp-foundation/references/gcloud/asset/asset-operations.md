---
source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/operations
---

# gcloud asset operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud asset operations describe

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset operations describe - describe a Cloud Asset Inventory
        operation

SYNOPSIS
    gcloud asset operations describe OPERATION_NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Cloud Asset Inventory operation.

EXAMPLES
    To describe the operation
    'projects/19306908007/operations/ExportAssets/RESOURCE/78689643348272423423',
    run:

        $ gcloud asset operations describe \
            projects/19306908007/operations/ExportAssets/RESOURCE/78689643348272423423

POSITIONAL ARGUMENTS
     OPERATION_NAME
        Name of the operation to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset operations describe

        $ gcloud beta asset operations describe
```

### gcloud beta asset operations describe

```text
NAME
    gcloud beta asset operations describe - describe a Cloud Asset Inventory
        operation

SYNOPSIS
    gcloud beta asset operations describe OPERATION_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset operations describe

```text
NAME
    gcloud alpha asset operations describe - describe a Cloud Asset Inventory
        operation

SYNOPSIS
    gcloud alpha asset operations describe OPERATION_NAME
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud asset operations describe` | `OPERATION_NAME` | POSITIONAL ARGUMENTS | Name of the operation to describe. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
