---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/abandon-instances
---

# gcloud compute instance-groups managed abandon-instances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed abandon-instances

Adapted (not in the official docs): in this help text, the example in the `--instances` description names the target project and the existing resources with placeholders (`PROJECT_ID`, `INSTANCE_GROUP`, `INSTANCE_1`, `INSTANCE_2`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed abandon-instances - abandon
        instances owned by a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed abandon-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed abandon-instances abandons one or
    more instances from a managed instance group, thereby reducing the
    targetSize of the group. Once instances have been abandoned, the
    currentSize of the group is automatically reduced as well to reflect the
    change.

    Abandoning an instance does not reboot or delete the underlying virtual
    machine instances, but just removes the instances from the instance group.
    If you would like to delete the underlying instances, use the
    delete-instances command instead.

    The command returns the operation status per instance, which might be FAIL,
    SUCCESS, or MEMBER_NOT_FOUND. MEMBER_NOT_FOUND is returned only for
    regional groups when the gcloud command-line tool wasn't able to resolve
    the zone from the instance name.

    For a more detailed overview of how abandoning instances from a managed
    instance group works, see Abandoning instances from a MIG
    (https://cloud.google.com/compute/docs/instance-groups/add-remove-vms-in-mig#abandoning_instances).

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

REQUIRED FLAGS
     --instances=INSTANCE,[INSTANCE,...]
        Comma-separated list of instance names or URIs to abandon from the
        managed instance group. Abandoning an instance permanently removes it
        from the group's management--halting automatic repair, recreation, or
        autoscaling for that instance--but does not delete the underlying
        virtual machine. The specified instances must currently be members of
        the target managed instance group.

        Example:

            $ gcloud compute instance-groups managed abandon-instances \
                INSTANCE_GROUP --zone=us-central1-a \
                --instances=INSTANCE_1,INSTANCE_2 \
                --project=PROJECT_ID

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

        $ gcloud alpha compute instance-groups managed abandon-instances

        $ gcloud beta compute instance-groups managed abandon-instances
```

### gcloud beta compute instance-groups managed abandon-instances

```text
NAME
    gcloud beta compute instance-groups managed abandon-instances - abandon
        instances owned by a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed abandon-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed abandon-instances

```text
NAME
    gcloud alpha compute instance-groups managed abandon-instances - abandon
        instances owned by a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed abandon-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed abandon-instances` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed abandon-instances` | `--instances=INSTANCE,[INSTANCE,...]` | REQUIRED FLAGS | Comma-separated list of instance names or URIs to abandon from the managed instance group. |
| `gcloud compute instance-groups managed abandon-instances` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed abandon-instances` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted (not in the official docs): the examples inside the flag descriptions that change resources also use `--project=PROJECT_ID`, and placeholders for existing resources; replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Adapted lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Adapted lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/abandon-instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
