---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/instance-groups/managed/export-autoscaling
---

# gcloud compute instance-groups managed export-autoscaling

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute instance-groups managed export-autoscaling

```text
NAME
    gcloud beta compute instance-groups managed export-autoscaling - export
        autoscaling parameters of a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed export-autoscaling NAME
        --autoscaling-file=PATH [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta compute instance-groups managed export-autoscaling NAME_ID \
    --autoscaling-file=PATH
```

### gcloud alpha compute instance-groups managed export-autoscaling

```text
NAME
    gcloud alpha compute instance-groups managed export-autoscaling - export
        autoscaling parameters of a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed export-autoscaling NAME
        --autoscaling-file=PATH [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute instance-groups managed export-autoscaling` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud beta compute instance-groups managed export-autoscaling` | `--autoscaling-file=PATH` | REQUIRED FLAGS | Path of the file to which autoscaling configuration will be written. |
| `gcloud beta compute instance-groups managed export-autoscaling` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to operate on. |
| `gcloud beta compute instance-groups managed export-autoscaling` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta compute instance-groups managed export-autoscaling` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud beta compute instance-groups managed export-autoscaling`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/instance-groups/managed/export-autoscaling (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
