---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app/migrate-to-run
---

# gcloud app migrate-to-run

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta app migrate-to-run

Adapted (not in the official docs): in the EXAMPLES, the command is `gcloud beta app migrate-to-run` (the help text writes `gcloud app migrate-to-run`, which has no GA version) and each example names the target project with `--project=PROJECT_ID`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app migrate-to-run - migrate a second-generation App Engine app
        to Cloud Run

SYNOPSIS
    gcloud beta app migrate-to-run [--appyaml=APPYAML] [--async]
        [--destination-repository=DESTINATION_REPOSITORY] [--dry-run]
        [--export-only=EXPORT_PATH] [--from-image] [--region=REGION]
        [--service=SERVICE] [--version=VERSION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To migrate an App Engine app to Cloud Run:

    through app.yaml

    gcloud beta app migrate-to-run --appyaml=path/to/app.yaml \
        --project=PROJECT_ID

    OR

    through service and version

    gcloud beta app migrate-to-run --service=default --version=v1 \
        --project=PROJECT_ID
```

### gcloud alpha app migrate-to-run

```text
NAME
    gcloud alpha app migrate-to-run - migrate a second-generation App Engine
        app to Cloud Run

SYNOPSIS
    gcloud alpha app migrate-to-run [--appyaml=APPYAML] [--async]
        [--destination-repository=DESTINATION_REPOSITORY] [--dry-run]
        [--export-only=EXPORT_PATH] [--from-image] [--region=REGION]
        [--service=SERVICE] [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta app migrate-to-run` | `--appyaml=APPYAML` | FLAGS | Path to the app.yaml file for the second generation App Engine version to be migrated. |
| `gcloud beta app migrate-to-run` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta app migrate-to-run` | `--destination-repository=DESTINATION_REPOSITORY` | FLAGS | The full resource name of the AR repository to export to in the format of projects/\*/locations/\*/repositories/\*. |
| `gcloud beta app migrate-to-run` | `--dry-run` | FLAGS | If set to true, only validates the configuration. |
| `gcloud beta app migrate-to-run` | `--export-only=EXPORT_PATH` | FLAGS | Export the generated Cloud Run service.yaml to the provided path. |
| `gcloud beta app migrate-to-run` | `--from-image` | FLAGS | Use image based migration. |
| `gcloud beta app migrate-to-run` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud beta app migrate-to-run` | `--service=SERVICE` | FLAGS | Name of the service that is deployed in App Engine. |
| `gcloud beta app migrate-to-run` | `--version=VERSION` | FLAGS | Name of the version that is deployed in App Engine. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected line below).
- Text taken verbatim (except the examples marked Adapted (see the Corrected line below)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Corrected from the official docs: the EXAMPLES of `gcloud beta app migrate-to-run --help` write `gcloud app migrate-to-run`, but the command exists only in the alpha and beta tracks (see the SYNOPSIS), so the examples use `gcloud beta app migrate-to-run` and `--project=PROJECT_ID`; replace the placeholder with your project ID.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected line below). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app/migrate-to-run (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
