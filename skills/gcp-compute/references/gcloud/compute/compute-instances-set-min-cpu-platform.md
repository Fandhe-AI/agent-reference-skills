---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/instances/set-min-cpu-platform
---

# gcloud compute instances set-min-cpu-platform

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute instances set-min-cpu-platform

```text
NAME
    gcloud alpha compute instances set-min-cpu-platform - set minimum CPU
        platform for Compute Engine virtual machines

SYNOPSIS
    gcloud alpha compute instances set-min-cpu-platform INSTANCE_NAME
        --min-cpu-platform=PLATFORM [--async] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute instances set-min-cpu-platform` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud alpha compute instances set-min-cpu-platform` | `--min-cpu-platform=PLATFORM` | REQUIRED FLAGS | When specified, the VM will be scheduled on host with specified CPU architecture or a newer one. |
| `gcloud alpha compute instances set-min-cpu-platform` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha compute instances set-min-cpu-platform` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instance to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud alpha compute instances set-min-cpu-platform`: "This command is deprecated. Use $ gcloud alpha compute instances update --set-min-cpu-platform instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Source inconsistency: the 593.0.0 help quoted above says to use `gcloud alpha compute instances update --set-min-cpu-platform`, but no `--set-min-cpu-platform` flag exists; the SYNOPSIS of `gcloud compute instances update` (alpha and GA, retrieved 2026-11-14) lists `--min-cpu-platform=PLATFORM`. Use `gcloud compute instances update INSTANCE_NAME --min-cpu-platform=PLATFORM`, which also covers the flag shown in this page's SYNOPSIS.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/instances/set-min-cpu-platform (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
