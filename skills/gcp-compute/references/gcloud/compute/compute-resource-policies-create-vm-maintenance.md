---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/resource-policies/create-vm-maintenance
---

# gcloud compute resource-policies create-vm-maintenance

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute resource-policies create-vm-maintenance

Adapted (not in the official docs): in this help text, the `create-vm-maintenance` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute resource-policies create-vm-maintenance - create a
        Compute Engine VM Maintenance Resource Policy

SYNOPSIS
    gcloud alpha compute resource-policies create-vm-maintenance NAME
        (--daily-window --start-time=START_TIME) [--description=DESCRIPTION]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates a Compute Engine VM Maintenance Resource
    Policy with a daily maintenance activity window that starts at 04:00Z.

        $ gcloud alpha compute resource-policies create-vm-maintenance \
            NAME_ID --region=REGION --start-time=04:00Z \
            --daily-window \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute resource-policies create-vm-maintenance` | `NAME` | POSITIONAL ARGUMENTS | Name of the resource policy to operate on. |
| `gcloud alpha compute resource-policies create-vm-maintenance` | `--daily-window` | REQUIRED FLAGS | Start the maintenance activity window once every day at the UTC time specified by --start-time. |
| `gcloud alpha compute resource-policies create-vm-maintenance` | `--start-time=START_TIME` | REQUIRED FLAGS | Start time of a four-hour window in which maintenance should start in daily cadence. |
| `gcloud alpha compute resource-policies create-vm-maintenance` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the backend. |
| `gcloud alpha compute resource-policies create-vm-maintenance` | `--region=REGION` | OPTIONAL FLAGS | Region of the resource policy to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create-vm-maintenance` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; the name that an example gives to the new resource is also written as a placeholder) are written as placeholders (`NAME_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Deprecated alpha / beta commands (the 596.0.1 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud alpha compute resource-policies create-vm-maintenance`: "create-vm-maintenance is deprecated. Use compute resource-policies create vm-maintenance instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/resource-policies/create-vm-maintenance (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
