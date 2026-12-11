---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/instance-groups/managed/set-autohealing
---

# gcloud compute instance-groups managed set-autohealing

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute instance-groups managed set-autohealing

```text
NAME
    gcloud beta compute instance-groups managed set-autohealing - set
        autohealing policy for managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed set-autohealing NAME
        [--initial-delay=INITIAL_DELAY]
        [--health-check=HEALTH_CHECK | --http-health-check=HTTP_HEALTH_CHECK
          | --https-health-check=HTTPS_HEALTH_CHECK]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed set-autohealing

```text
NAME
    gcloud alpha compute instance-groups managed set-autohealing - set
        autohealing policy for managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed set-autohealing NAME
        [--initial-delay=INITIAL_DELAY]
        [--health-check=HEALTH_CHECK | --http-health-check=HTTP_HEALTH_CHECK
          | --https-health-check=HTTPS_HEALTH_CHECK]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute instance-groups managed set-autohealing` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud beta compute instance-groups managed set-autohealing` | `--initial-delay=INITIAL_DELAY` | FLAGS | Specifies the number of seconds that a new VM takes to initialize and run its startup script. |
| `gcloud beta compute instance-groups managed set-autohealing` | `--health-check=HEALTH_CHECK` | FLAGS | Name of the health check to operate on. |
| `gcloud beta compute instance-groups managed set-autohealing` | `--http-health-check=HTTP_HEALTH_CHECK` | FLAGS | (DEPRECATED) HTTP health check object used for autohealing instances in this group. |
| `gcloud beta compute instance-groups managed set-autohealing` | `--https-health-check=HTTPS_HEALTH_CHECK` | FLAGS | (DEPRECATED) HTTPS health check object used for autohealing instances in this group. |
| `gcloud beta compute instance-groups managed set-autohealing` | `--region=REGION` | FLAGS | Region of the managed instance group to operate on. |
| `gcloud beta compute instance-groups managed set-autohealing` | `--zone=ZONE` | FLAGS | Zone of the managed instance group to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta compute instance-groups managed set-autohealing`: "Set autohealing policy for managed instance group. This command is deprecated and will not be promoted to GA. Please use gcloud beta instance-groups managed update instead."; `gcloud alpha compute instance-groups managed set-autohealing`: "Set autohealing policy for managed instance group. This command is deprecated and will not be promoted to GA. Please use gcloud beta instance-groups managed update instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/instance-groups/managed/set-autohealing (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
