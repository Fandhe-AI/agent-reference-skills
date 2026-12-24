---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/stop-instances
---

# gcloud compute instance-groups managed stop-instances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed stop-instances

Adapted (not in the official docs): in this help text, the `stop-instances` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed stop-instances - stop instances
        owned by a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed stop-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--force] [--no-graceful-shutdown]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed stop-instances stops one or more
    instances from a managed instance group

EXAMPLES
    To stop an instance from a managed instance group in the us-central1-a
    zone, run:

        $ gcloud compute instance-groups managed stop-instances \
        example-managed-instance-group --zone=us-central1-a \
        --instances=example-instance \
        --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

REQUIRED FLAGS
     --instances=INSTANCE,[INSTANCE,...]
        Comma-separated list of names or URIs of the VM instances to stop
        within the managed instance group. Targeted instances must currently
        belong to the specified managed instance group. Once stopped, the
        managed instance group preserves these instances in a stopped state
        without automatically recreating them. Under the default manual standby
        policy mode, they remain stopped until explicitly started or removed;
        when the group's standby policy mode is scale-out-pool, the group can
        automatically start stopped instances during scale-out.

OPTIONAL FLAGS
     --force
        Immediately stop the specified instances, skipping the initial delay,
        if one is specified in the standby policy.

     --no-graceful-shutdown
        End an ongoing graceful shutdown, or stop the specified instances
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

        $ gcloud alpha compute instance-groups managed stop-instances

        $ gcloud beta compute instance-groups managed stop-instances
```

### gcloud beta compute instance-groups managed stop-instances

```text
NAME
    gcloud beta compute instance-groups managed stop-instances - stop instances
        owned by a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed stop-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--force] [--no-graceful-shutdown]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed stop-instances

```text
NAME
    gcloud alpha compute instance-groups managed stop-instances - stop
        instances owned by a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed stop-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--force] [--no-graceful-shutdown]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed stop-instances` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed stop-instances` | `--instances=INSTANCE,[INSTANCE,...]` | REQUIRED FLAGS | Comma-separated list of names or URIs of the VM instances to stop within the managed instance group. |
| `gcloud compute instance-groups managed stop-instances` | `--force` | OPTIONAL FLAGS | Immediately stop the specified instances, skipping the initial delay, if one is specified in the standby policy. |
| `gcloud compute instance-groups managed stop-instances` | `--no-graceful-shutdown` | OPTIONAL FLAGS | End an ongoing graceful shutdown, or stop the specified instances without graceful shutdown. |
| `gcloud compute instance-groups managed stop-instances` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed stop-instances` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `stop-instances` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The flag descriptions on this page are the `gcloud help` text of 596.0.1, whose wording differs in many places from the previous release, including what it says about required and mutually exclusive flags; example values in them such as `my-project` are the help's own, so replace them with yours.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/stop-instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
