---
source: https://docs.cloud.google.com/sdk/gcloud/reference/components/update
---

# gcloud components update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud components update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the `update` example adds a field to change (`--version=VERSION`) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud components update - update all of your installed components to the
        latest version

SYNOPSIS
    gcloud components update [--version=VERSION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Ensure that the latest version of all installed components is installed on
    the local workstation.

    The command lists all components it is about to update, and asks for
    confirmation before proceeding.

    By default, this command will update all components to their latest
    version. This can be configured by using the --version flag to choose a
    specific version to update to. This version may also be a version older
    than the one that is currently installed, thus allowing you to downgrade
    your Google Cloud CLI installation.

    You can see your current Google Cloud CLI version by running:

        $ gcloud version

    To see the latest version of the Google Cloud CLI, run:

        $ gcloud components list

    If you run this command without the --version flag and you already have the
    latest version installed, no update will be performed.

EXAMPLES
    To update all installed components to the latest version:

        $ gcloud components update \
            --project=PROJECT_ID --version=VERSION

    To update all installed components to a fixed Google Cloud CLI version
    1.2.3:

        $ gcloud components update --version=1.2.3 \
            --project=PROJECT_ID

FLAGS
     --version=VERSION
        An optional Google Cloud CLI version to update your components to. By
        default, components are updated to the latest available version. By
        selecting an older version you can downgrade your Google Cloud CLI
        installation.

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
| `gcloud components update` | `--version=VERSION` | FLAGS | An optional Google Cloud CLI version to update your components to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (update example): the `gcloud components update` example in `gcloud help` names no field to change (it passes only the resource to change and its location); the example here adds `--version=VERSION`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/components/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
