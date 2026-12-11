---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/os-config/instance-os-policies-compliances
---

# gcloud compute os-config instance-os-policies-compliances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute os-config instance-os-policies-compliances describe

```text
NAME
    gcloud alpha compute os-config instance-os-policies-compliances describe -
        describe the compliance states for OS policies that are applied to a VM

SYNOPSIS
    gcloud alpha compute os-config instance-os-policies-compliances describe
        (INSTANCE : --location=LOCATION) [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To report the compliance state of an instance my-instance that has the
    instance ID 5678 in the current project and location us-central1-a, run:

    $ gcloud alpha compute os-config instance-os-policies-compliances \
        describe 5678 --location=us-central1-a
```

### gcloud alpha compute os-config instance-os-policies-compliances list

```text
NAME
    gcloud alpha compute os-config instance-os-policies-compliances list - list
        compliance states for OS policies that are applied to VMs

SYNOPSIS
    gcloud alpha compute os-config instance-os-policies-compliances list
        [--endpoint-mode=ENDPOINT_MODE] [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list compliance states for OS policies that are applied to VMs in
    my-project and location us-central1-a, run:

        $ gcloud alpha compute os-config instance-os-policies-compliances \
            list --project=my-project --location=us-central1-a
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute os-config instance-os-policies-compliances describe` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the Compute Engine VM instance or fully qualified identifier for the Compute Engine VM instance. |
| `gcloud alpha compute os-config instance-os-policies-compliances describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Compute Engine VM instance. |
| `gcloud alpha compute os-config instance-os-policies-compliances describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha compute os-config instance-os-policies-compliances list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha compute os-config instance-os-policies-compliances list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha compute os-config instance-os-policies-compliances list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha compute os-config instance-os-policies-compliances list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha compute os-config instance-os-policies-compliances list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha compute os-config instance-os-policies-compliances list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha compute os-config instance-os-policies-compliances list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/os-config/instance-os-policies-compliances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
