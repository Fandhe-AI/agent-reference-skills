---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/os-config/os-upgrade
---

# gcloud compute os-config os-upgrade

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute os-config os-upgrade

Adapted (not in the official docs): in this help text, the `os-upgrade` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute os-config os-upgrade - upgrade the instances OS version

SYNOPSIS
    gcloud beta compute os-config os-upgrade INSTANCE_NAME
        --source-os=SOURCE_OS --target-os=TARGET_OS [--async] [--auto-rollback]
        [--no-create-machine-backup] [--log-location=LOG_LOCATION]
        [--timeout=TIMEOUT; default="2h"] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To upgrade a instance named INSTANCE_NAME_ID from windows-2008r2 to
    windows-2012r2, run:

        $ gcloud beta compute os-config os-upgrade INSTANCE_NAME_ID \
            --source-os=windows-2008r2 --target-os=windows-2012r2 \
            --project=PROJECT_ID
```

### gcloud alpha compute os-config os-upgrade

```text
NAME
    gcloud alpha compute os-config os-upgrade - upgrade the instances OS
        version

SYNOPSIS
    gcloud alpha compute os-config os-upgrade INSTANCE_NAME
        --source-os=SOURCE_OS --target-os=TARGET_OS [--async] [--auto-rollback]
        [--no-create-machine-backup] [--log-location=LOG_LOCATION]
        [--timeout=TIMEOUT; default="2h"] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute os-config os-upgrade` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to os-upgrade. |
| `gcloud beta compute os-config os-upgrade` | `--source-os=SOURCE_OS` | REQUIRED FLAGS | OS version of the source instance to upgrade. |
| `gcloud beta compute os-config os-upgrade` | `--target-os=TARGET_OS` | REQUIRED FLAGS | Version of the OS after upgrade. |
| `gcloud beta compute os-config os-upgrade` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta compute os-config os-upgrade` | `--auto-rollback` | OPTIONAL FLAGS | When auto rollback is enabled, the instance and its resources are restored to their original state. |
| `gcloud beta compute os-config os-upgrade` | `--create-machine-backup` | OPTIONAL FLAGS | When enabled, a machine image is created that backs up the original state of your instance. |
| `gcloud beta compute os-config os-upgrade` | `--log-location=LOG_LOCATION` | OPTIONAL FLAGS | Directory in Cloud Storage to hold build logs. |
| `gcloud beta compute os-config os-upgrade` | `--timeout=TIMEOUT` | OPTIONAL FLAGS | Maximum time an upgrade can last before it fails as "TIMEOUT". Default: "2h". |
| `gcloud beta compute os-config os-upgrade` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instance to os-upgrade. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `os-upgrade` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_NAME_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/os-config/os-upgrade (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
