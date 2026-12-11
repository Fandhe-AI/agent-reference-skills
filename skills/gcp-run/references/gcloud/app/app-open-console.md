---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app/open-console
---

# gcloud app open-console

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app open-console

Adapted (not in the official docs): in this help text, the `open-console` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app open-console - open the App Engine dashboard, or log viewer, in
        a web browser

SYNOPSIS
    gcloud app open-console [--logs, -l] [--service=SERVICE, -s SERVICE]
        [--version=VERSION, -v VERSION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Open the App Engine dashboard, or log viewer, in a web browser.

EXAMPLES
    Open the App Engine dashboard for the default service:

        $ gcloud app open-console \
            --project=PROJECT_ID

    Open the service specific dashboard view:

        $ gcloud app open-console --service="myService" \
            --project=PROJECT_ID

    Open the version specific dashboard view:

        $ gcloud app open-console --service="myService" --version="v1" \
            --project=PROJECT_ID

    Open the log viewer for the default service:

        $ gcloud app open-console --logs \
            --project=PROJECT_ID

FLAGS
     --logs, -l
        Open the log viewer instead of the App Engine dashboard.

     --service=SERVICE, -s SERVICE
        The service to consider. If not specified, use the default service.

     --version=VERSION, -v VERSION
        The version to consider. If not specified, all versions for the given
        service are considered.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app open-console
```

### gcloud beta app open-console

```text
NAME
    gcloud beta app open-console - open the App Engine dashboard, or log
        viewer, in a web browser

SYNOPSIS
    gcloud beta app open-console [--logs, -l] [--service=SERVICE, -s SERVICE]
        [--version=VERSION, -v VERSION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app open-console` | `--logs, -l` | FLAGS | Open the log viewer instead of the App Engine dashboard. |
| `gcloud app open-console` | `--service=SERVICE, -s SERVICE` | FLAGS | The service to consider. |
| `gcloud app open-console` | `--version=VERSION, -v VERSION` | FLAGS | The version to consider. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `open-console` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app/open-console (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
