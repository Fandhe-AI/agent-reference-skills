---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/iam/service-accounts/config
---

# gcloud iam service-accounts config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha iam service-accounts config export

Adapted (not in the official docs): in this help text, the `export` examples add the `--project=PROJECT_ID` placeholder (for a single service account it does not select the target; with `--all` it selects the project; see Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha iam service-accounts config export - export the configuration
        for a Iam service account

SYNOPSIS
    gcloud alpha iam service-accounts config export ([SERVICE_ACCOUNT]] --all)
        [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a service account, run:

        $ gcloud alpha iam service-accounts config export my-service-account \
            --project=PROJECT_ID

    To export the configuration for a service account to a file, run:

        $ gcloud alpha iam service-accounts config export \
            my-service-account --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for a service account in Terraform HCL format,
    run:

        $ gcloud alpha iam service-accounts config export \
            my-service-account --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all service accounts within a project,
    run:

        $ gcloud alpha iam service-accounts config export --all \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha iam service-accounts config export` | `SERVICE_ACCOUNT` | POSITIONAL ARGUMENTS | ID of the serviceAccount or fully qualified identifier for the serviceAccount. |
| `gcloud alpha iam service-accounts config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha iam service-accounts config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha iam service-accounts config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID`. For a single account, `SERVICE_ACCOUNT` has no project attribute in the POSITIONAL ARGUMENTS of `gcloud alpha iam service-accounts config export --help` (that section is not reproduced on this page; the `## Options / Props` table lists the arguments), so `--project` does not select it; with `--all`, which retrieves all resources within the project, `--project=PROJECT_ID` is the project whose service accounts are exported. Replace the values in the example with your own, and check the account itself (for example with `describe`) before changing it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/iam/service-accounts/config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
