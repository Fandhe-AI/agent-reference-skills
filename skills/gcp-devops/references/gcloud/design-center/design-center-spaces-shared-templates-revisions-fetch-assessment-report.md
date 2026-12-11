---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/shared-templates/revisions/fetch-assessment-report
---

# gcloud design-center spaces shared-templates revisions fetch-assessment-report

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha design-center spaces shared-templates revisions fetch-assessment-report

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha design-center spaces shared-templates revisions
        fetch-assessment-report - fetch the assessment report of a shared
        template revision

SYNOPSIS
    gcloud alpha design-center spaces shared-templates revisions
        fetch-assessment-report
        (REVISION : --location=LOCATION
          --shared-template=SHARED_TEMPLATE --space=SPACE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To fetch the assessment report of the shared template revision my-revision
    in shared template my-shared-template, space my-space, project my-project
    and location us-central1, run:

        $ gcloud alpha design-center spaces shared-templates revisions \
            fetch-assessment-report my-revision \
            --shared-template=my-shared-template --space=my-space \
            --project=my-project --location=us-central1

    Or run:

        $ gcloud alpha design-center spaces shared-templates revisions \
            fetch-assessment-report \
            projects/my-project/locations/us-central1/spaces/my-space/sharedTemplates/my-shared-template/revisions/my-revision
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha design-center spaces shared-templates revisions fetch-assessment-report` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud alpha design-center spaces shared-templates revisions fetch-assessment-report` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the revision. |
| `gcloud alpha design-center spaces shared-templates revisions fetch-assessment-report` | `--shared-template=SHARED_TEMPLATE` | POSITIONAL ARGUMENTS | The sharedTemplate id of the revision resource. |
| `gcloud alpha design-center spaces shared-templates revisions fetch-assessment-report` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the revision resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/shared-templates/revisions/fetch-assessment-report (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
