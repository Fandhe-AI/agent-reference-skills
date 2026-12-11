---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/set-target-pools
---

# gcloud compute instance-groups managed set-target-pools

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed set-target-pools

```text
NAME
    gcloud compute instance-groups managed set-target-pools - set target pools
        of managed instance group

SYNOPSIS
    gcloud compute instance-groups managed set-target-pools NAME
        --target-pools=[TARGET_POOL,...] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed set-target-pools sets the target
    pools for an existing managed instance group. Instances that are part of
    the managed instance group will be added to the target pool automatically.

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

REQUIRED FLAGS
     --target-pools=[TARGET_POOL,...]
        Compute Engine Target Pools to add the instances to. Target Pools must
        be specified by name or by URL. Example:
        --target-pools=target-pool-1,target-pool-2. To clear the set of Target
        Pools pass in an empty list. Example: --target-pools=""

OPTIONAL FLAGS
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

        $ gcloud alpha compute instance-groups managed set-target-pools

        $ gcloud beta compute instance-groups managed set-target-pools
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute instance-groups managed set-target-pools NAME_ID \
    --target-pools=TARGET_POOL
```

### gcloud beta compute instance-groups managed set-target-pools

```text
NAME
    gcloud beta compute instance-groups managed set-target-pools - set target
        pools of managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed set-target-pools NAME
        --target-pools=[TARGET_POOL,...] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed set-target-pools

```text
NAME
    gcloud alpha compute instance-groups managed set-target-pools - set target
        pools of managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed set-target-pools NAME
        --target-pools=[TARGET_POOL,...] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed set-target-pools` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed set-target-pools` | `--target-pools=[TARGET_POOL,...]` | REQUIRED FLAGS | Compute Engine Target Pools to add the instances to. |
| `gcloud compute instance-groups managed set-target-pools` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed set-target-pools` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute instance-groups managed set-target-pools` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute instance-groups managed set-target-pools`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/set-target-pools (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
