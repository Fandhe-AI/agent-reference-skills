---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app/browse
---

# gcloud app browse

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app browse

Adapted (not in the official docs): in this help text, the `browse` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app browse - open the current app in a web browser

SYNOPSIS
    gcloud app browse [--no-launch-browser] [--service=SERVICE, -s SERVICE]
        [--version=VERSION, -v VERSION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Open the current app in a web browser.

EXAMPLES
    To open the default service, run:

        $ gcloud app browse \
            --project=PROJECT_ID

    To open a specific service, run:

        $ gcloud app browse --service="myService" \
            --project=PROJECT_ID

    To open a specific version, run:

        $ gcloud app browse --service="myService" --version="v1" \
            --project=PROJECT_ID

FLAGS
     --launch-browser
        Launch a browser if possible. When disabled, only displays the URL.
        Enabled by default, use --no-launch-browser to disable.

     --service=SERVICE, -s SERVICE
        The service that should be opened. If not specified, use the default
        service. May be used in conjunction with --version.

     --version=VERSION, -v VERSION
        The version of the app that should be opened. If not specified, choose
        a version based on the service's traffic split.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app browse
```

### gcloud beta app browse

```text
NAME
    gcloud beta app browse - open the current app in a web browser

SYNOPSIS
    gcloud beta app browse [--no-launch-browser]
        [--service=SERVICE, -s SERVICE] [--version=VERSION, -v VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app browse` | `--launch-browser` | FLAGS | Launch a browser if possible. |
| `gcloud app browse` | `--service=SERVICE, -s SERVICE` | FLAGS | The service that should be opened. |
| `gcloud app browse` | `--version=VERSION, -v VERSION` | FLAGS | The version of the app that should be opened. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `browse` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app/browse (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
