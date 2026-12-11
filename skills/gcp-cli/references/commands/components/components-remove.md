---
source: https://docs.cloud.google.com/sdk/gcloud/reference/components/remove
---

# gcloud components remove

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud components remove

```text
NAME
    gcloud components remove - remove one or more installed components

SYNOPSIS
    gcloud components remove COMPONENT_ID [COMPONENT_ID ...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Uninstall all listed components, as well as all components that directly or
    indirectly depend on them.

    The command lists all components it is about to remove, and asks for
    confirmation before proceeding.

EXAMPLES
    To remove COMPONENT-1, COMPONENT-2, and all components that directly or
    indirectly depend on COMPONENT-1 or COMPONENT-2, type the following:

        $ gcloud components remove COMPONENT-1 COMPONENT-2

POSITIONAL ARGUMENTS
     COMPONENT_ID [COMPONENT_ID ...]
        The IDs of the components to be removed.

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
| `gcloud components remove` | `COMPONENT_ID [COMPONENT_ID ...]` | POSITIONAL ARGUMENTS | The IDs of the components to be removed. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description, with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/components/remove (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
