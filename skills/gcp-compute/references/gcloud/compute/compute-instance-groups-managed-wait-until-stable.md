---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/wait-until-stable
---

# gcloud compute instance-groups managed wait-until-stable

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed wait-until-stable

```text
NAME
    gcloud compute instance-groups managed wait-until-stable - waits until
        state of managed instance group is stable

SYNOPSIS
    gcloud compute instance-groups managed wait-until-stable NAME
        [--timeout=TIMEOUT] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) Waits until state of managed instance group is stable.

    gcloud compute instance-groups managed wait-until-stable is deprecated.
    Please use gcloud compute instance-groups managed wait-until --stable
    instead.

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

FLAGS
     --timeout=TIMEOUT
        Timeout in seconds for waiting for group becoming stable.

     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to operate on. If not specified,
          you might be prompted to select a region (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to operate on. If not specified,
          you might be prompted to select a zone (interactive mode only).

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          Overrides the default compute/zone property value for this command
          invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instance-groups managed wait-until-stable

        $ gcloud beta compute instance-groups managed wait-until-stable
```

### gcloud beta compute instance-groups managed wait-until-stable

```text
NAME
    gcloud beta compute instance-groups managed wait-until-stable - waits until
        state of managed instance group is stable

SYNOPSIS
    gcloud beta compute instance-groups managed wait-until-stable NAME
        [--timeout=TIMEOUT] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed wait-until-stable

```text
NAME
    gcloud alpha compute instance-groups managed wait-until-stable - waits
        until state of managed instance group is stable

SYNOPSIS
    gcloud alpha compute instance-groups managed wait-until-stable NAME
        [--timeout=TIMEOUT] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed wait-until-stable` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed wait-until-stable` | `--timeout=TIMEOUT` | FLAGS | Timeout in seconds for waiting for group becoming stable. |
| `gcloud compute instance-groups managed wait-until-stable` | `--region=REGION` | FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed wait-until-stable` | `--zone=ZONE` | FLAGS | Zone of the managed instance group to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute instance-groups managed wait-until-stable`: "Waits until state of managed instance group is stable. gcloud compute instance-groups managed wait-until-stable is deprecated. Please use gcloud compute instance-groups managed wait-until --stable instead.".
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta compute instance-groups managed wait-until-stable`: "Waits until state of managed instance group is stable. gcloud compute instance-groups managed wait-until-stable is deprecated. Please use gcloud compute instance-groups managed wait-until --stable instead."; `gcloud alpha compute instance-groups managed wait-until-stable`: "Waits until state of managed instance group is stable. gcloud compute instance-groups managed wait-until-stable is deprecated. Please use gcloud compute instance-groups managed wait-until --stable instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/wait-until-stable (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
