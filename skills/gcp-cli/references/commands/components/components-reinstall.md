---
source: https://docs.cloud.google.com/sdk/gcloud/reference/components/reinstall
---

# gcloud components reinstall

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud components reinstall

Adapted (not in the official docs): in this help text, the `reinstall` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud components reinstall - reinstall the Google Cloud CLI with the same
        components you have now

SYNOPSIS
    gcloud components reinstall [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If your Google Cloud CLI installation becomes corrupt, this command
    attempts to fix it by downloading the latest version of the Google Cloud
    CLI and reinstalling it. This will replace your existing installation with
    a fresh one. The command is the equivalent of deleting your current
    installation, downloading a fresh copy of the gcloud CLI, and installing in
    the same location.

EXAMPLES
    To reinstall all components you have installed, run:

        $ gcloud components reinstall \
            --project=PROJECT_ID

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `reinstall` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/components/reinstall (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
