---
source: https://docs.cloud.google.com/sdk/gcloud/reference/info
---

# gcloud info

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud info

Adapted (not in the official docs): in this help text, the `info` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud info - display information about the current gcloud environment

SYNOPSIS
    gcloud info [--anonymize]
        [--show-log | [--run-diagnostics : --check-certs=HOSTNAME]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display information about the current gcloud environment.

EXAMPLES
    To display information about the current gcloud environment including the
    Google Cloud account, project and directory paths for logs, run:

        $ gcloud info \
            --project=PROJECT_ID

    To check network connectivity and hidden properties, run:

        $ gcloud info --run-diagnostics \
            --project=PROJECT_ID

    To troubleshoot certificate verification failures for a given host e.g.
    compute.googleapis.com when using a proxy and custom CA certs, run:

        $ gcloud info --run-diagnostics --check-certs=compute.googleapis.com \
            --project=PROJECT_ID

    To print the contents of the most recent log file, run:

        $ gcloud info --show-log \
            --project=PROJECT_ID

FLAGS
     --anonymize
        Minimize any personal identifiable information. Use it when sharing
        output with others.

     At most one of these can be specified:

       --show-log
          Print the contents of the last log file.

       Or at least one of these can be specified:

         --run-diagnostics
            Run diagnostics on your installation of the Google Cloud CLI.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --check-certs=HOSTNAME
            Run diagnostics on the certificate chain for a given host.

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
| `gcloud info` | `--anonymize` | FLAGS | Minimize any personal identifiable information. |
| `gcloud info` | `--show-log` | FLAGS | Print the contents of the last log file. |
| `gcloud info` | `--run-diagnostics` | FLAGS | Run diagnostics on your installation of the Google Cloud CLI. |
| `gcloud info` | `--check-certs=HOSTNAME` | FLAGS | Run diagnostics on the certificate chain for a given host. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `info` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/info (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
