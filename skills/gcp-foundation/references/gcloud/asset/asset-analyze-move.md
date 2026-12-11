---
source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/analyze-move
---

# gcloud asset analyze-move

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud asset analyze-move

```text
NAME
    gcloud asset analyze-move - analyzes resource move

SYNOPSIS
    gcloud asset analyze-move --project=PROJECT_ID
        (--destination-folder=FOLDER_ID
          | --destination-organization=ORGANIZATION_ID)
        [--blockers-only=BLOCKERS_ONLY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Analyze resource migration from its current resource hierarchy.

EXAMPLES
    To analyze the impacts of moving a project to a different organization,
    run:

        $ gcloud asset analyze-move --project=YOUR_PROJECT_ID \
          --destination-organization=ORGANIZATION_ID

    To analyze the impacts of moving a project to a different folder, run:

        $ gcloud asset analyze-move --project=YOUR_PROJECT_ID \
          --destination-folder=FOLDER_ID

    To analyze only the blockers of moving a project to a different folder,
    run:

        $ gcloud asset analyze-move --project=YOUR_PROJECT_ID \
          --destination-folder=FOLDER_ID --blockers-only=true

REQUIRED FLAGS
     --project=PROJECT_ID
        The project ID or number to perform the analysis.

     Exactly one of these must be specified:

       --destination-folder=FOLDER_ID
          The destination folder ID to perform the analysis.

       --destination-organization=ORGANIZATION_ID
          The destination organization ID to perform the analysis.

OPTIONAL FLAGS
     --blockers-only=BLOCKERS_ONLY
        Determines whether to perform analysis against blockers only. Leaving
        it empty means the full analysis will be performed including warnings
        and blockers for the specified resource move.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud asset analyze-move` | `--project=PROJECT_ID` | REQUIRED FLAGS | The project ID or number to perform the analysis. |
| `gcloud asset analyze-move` | `--destination-folder=FOLDER_ID` | REQUIRED FLAGS | The destination folder ID to perform the analysis. |
| `gcloud asset analyze-move` | `--destination-organization=ORGANIZATION_ID` | REQUIRED FLAGS | The destination organization ID to perform the analysis. |
| `gcloud asset analyze-move` | `--blockers-only=BLOCKERS_ONLY` | OPTIONAL FLAGS | Determines whether to perform analysis against blockers only. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/analyze-move (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
