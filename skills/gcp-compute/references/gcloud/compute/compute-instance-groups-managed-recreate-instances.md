---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/recreate-instances
---

# gcloud compute instance-groups managed recreate-instances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed recreate-instances

Adapted (not in the official docs): in this help text, the `Example:` in the `--instances` flag description uses `--project=PROJECT_ID` and placeholders for the existing resources; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed recreate-instances - recreate
        instances managed by a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed recreate-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--no-graceful-shutdown]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed recreate-instances is used to
    recreate one or more instances in a managed instance group. The underlying
    virtual machine instances are deleted and recreated based on the latest
    instance template configured for the managed instance group.

    The command returns the operation status per instance, which might be FAIL,
    SUCCESS, or MEMBER_NOT_FOUND. MEMBER_NOT_FOUND is returned only for
    regional groups when the gcloud command-line tool wasn't able to resolve
    the zone from the instance name.

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

REQUIRED FLAGS
     --instances=INSTANCE,[INSTANCE,...]
        Comma-separated list of instance names to recreate within the target
        managed instance group. The specified instances must currently exist in
        the group. Recreating instances deletes the existing underlying virtual
        machines and provisions new ones based on the current instance template
        applied to the managed instance group.

        Example:

            $ gcloud compute instance-groups managed recreate-instances \
                INSTANCE_GROUP --zone=us-central1-a --instances=INSTANCE_1,INSTANCE_2 \
                --project=PROJECT_ID

OPTIONAL FLAGS
     --no-graceful-shutdown
        End an ongoing graceful shutdown, or recreate the specified instances
        without graceful shutdown.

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

        $ gcloud alpha compute instance-groups managed recreate-instances

        $ gcloud beta compute instance-groups managed recreate-instances
```

### gcloud beta compute instance-groups managed recreate-instances

```text
NAME
    gcloud beta compute instance-groups managed recreate-instances - recreate
        instances managed by a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed recreate-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--no-graceful-shutdown]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed recreate-instances

```text
NAME
    gcloud alpha compute instance-groups managed recreate-instances - recreate
        instances managed by a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed recreate-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--no-graceful-shutdown]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed recreate-instances` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed recreate-instances` | `--instances=INSTANCE,[INSTANCE,...]` | REQUIRED FLAGS | Comma-separated list of instance names to recreate within the target managed instance group. |
| `gcloud compute instance-groups managed recreate-instances` | `--no-graceful-shutdown` | OPTIONAL FLAGS | End an ongoing graceful shutdown, or recreate the specified instances without graceful shutdown. |
| `gcloud compute instance-groups managed recreate-instances` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed recreate-instances` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to operate on. |

## Notes

- Adapted: the `Example:` commands inside the flag descriptions are part of the official `gcloud help` text; in those that change resources, only `--project=PROJECT_ID` and the placeholders for existing resources are added here (not in the official docs), so replace them with your values.
- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The flag descriptions on this page are the `gcloud help` text of 596.0.1. Compared with 593.0.0, only the description of `--instances` differs: it now says that the instances must currently exist in the group and that recreating deletes the existing virtual machines and provisions new ones. It also adds an example.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Adapted line above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/recreate-instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
