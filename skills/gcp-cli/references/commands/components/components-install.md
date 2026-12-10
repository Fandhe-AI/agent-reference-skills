---
source: https://docs.cloud.google.com/sdk/gcloud/reference/components/install
---

# gcloud components install

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud components install

Adapted (not in the official docs): in this help text, the `install` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud components install - install one or more Google Cloud CLI components

SYNOPSIS
    gcloud components install COMPONENT-IDS [COMPONENT-IDS ...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Ensure that each of the specified components (as well as any dependent
    components) is installed on the local workstation. Components are installed
    without performing any upgrades to your existing CLI installation. All
    components are installed at the current version of your CLI.

    Components that are available for installation can be viewed by running:

        $ gcloud components list

    Installing a given component will also install all components on which it
    depends. The command lists all components it is about to install, and asks
    for confirmation before proceeding.

    gcloud components install installs components from the version of the
    Google Cloud CLI you currently have installed. You can see your current
    version by running:

        $ gcloud version

    If you want to update your Google Cloud CLI installation to the latest
    available version, use:

        $ gcloud components update

EXAMPLES
    The following command installs COMPONENT-1, COMPONENT-2, and all components
    that they depend on:

        $ gcloud components install COMPONENT-1 COMPONENT-2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     COMPONENT-IDS [COMPONENT-IDS ...]
        The IDs of the components to be installed.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `install` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/components/install (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
