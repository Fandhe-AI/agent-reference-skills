---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/error-reporting/events
---

# gcloud error-reporting events

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta error-reporting events delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta error-reporting events delete - deletes all error events of the
        project

SYNOPSIS
    gcloud beta error-reporting events delete [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete all errors, run:

        $ gcloud beta error-reporting events delete \
            --project=PROJECT_ID
```

### gcloud beta error-reporting events report

Adapted (not in the official docs): in this help text, the `report` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta error-reporting events report - report an error

SYNOPSIS
    gcloud beta error-reporting events report --service=SERVICE
        (--message=MESSAGE | --message-file=MESSAGE_FILE)
        [--service-version=SERVICE_VERSION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To report an error, run:

        $ gcloud beta error-reporting events report --service=SERVICE_NAME \
            --message="Error message" \
            --project=PROJECT_ID

    or:

        $ gcloud beta error-reporting events report --service=SERVICE_NAME \
            --message-file=ERROR_MESSAGE.EXT \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta error-reporting events report` | `--service=SERVICE` | REQUIRED FLAGS | The name of the service that generated the error |
| `gcloud beta error-reporting events report` | `--message=MESSAGE` | REQUIRED FLAGS | Inline details of the error |
| `gcloud beta error-reporting events report` | `--message-file=MESSAGE_FILE` | REQUIRED FLAGS | File containing details of the error |
| `gcloud beta error-reporting events report` | `--service-version=SERVICE_VERSION` | OPTIONAL FLAGS | The release version of the service |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `report` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/error-reporting/events (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
