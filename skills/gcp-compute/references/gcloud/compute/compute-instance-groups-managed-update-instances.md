---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/update-instances
---

# gcloud compute instance-groups managed update-instances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed update-instances

Adapted (not in the official docs): in this help text, the `update-instances` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed update-instances - immediately
        update selected instances in a Compute Engine managed instance group

SYNOPSIS
    gcloud compute instance-groups managed update-instances NAME
        (--all-instances | --instances=INSTANCE,[INSTANCE,...])
        [--minimal-action=MINIMAL_ACTION; default="none"]
        [--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION;
          default="replace"] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    When using a managed instance group, it's possible that your intended
    specification for a VM is different from the current state of that VM. For
    example, this can happen due to changes to the group's target instance
    template. This command enables you to initiate the update process on the
    given set of instances instantly, thus when your Managed Instance Group is
    stable you can be sure that all the changes were applied.

    gcloud compute instance-groups managed update-instances allows you to
    specify the least and the most disruptive actions that can be performed
    while updating the instances. This way you can reduce the risk of rolling
    out too many changes at once. Possible actions are: none, refresh, restart
    and replace. The level of disruption to the instance is ordered as: none <
    refresh < restart < replace.

    The command returns the operation status per instance, which might be FAIL,
    SUCCESS, or MEMBER_NOT_FOUND. MEMBER_NOT_FOUND is returned only for
    regional groups when the gcloud command-line tool wasn't able to resolve
    the zone from the instance name.

EXAMPLES
    To update instances instance-1, instance-2 in NAME_ID, with
    minimal-action=none and most-disruptive-allowed-action=restart, run:

        $ gcloud compute instance-groups managed update-instances NAME_ID \
          --instances=instance-1,instance2 --minimal-action=none \
          --most-disruptive-allowed-action=restart \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --all-instances
          Immediately apply the configuration update to all instances in the
          managed instance group according to the command's action flags,
          rather than following the group's rolling update policy.

       --instances=INSTANCE,[INSTANCE,...]
          Comma-separated list of names or URIs of the VM instances to update
          within the specified managed instance group. The targeted instances
          must already exist as current members of the group. Specifying this
          flag restricts the update operation exclusively to the listed
          instances instead of applying changes to the entire managed instance
          group.

OPTIONAL FLAGS
     --minimal-action=MINIMAL_ACTION; default="none"
        Use this flag to minimize disruption as much as possible or to apply a
        more disruptive action than is strictly necessary. The MIG performs at
        least this action on each instance while updating. If the update
        requires a more disruptive action than the one specified here, then the
        more disruptive action is performed. If you omit this flag, the update
        uses the minimal-action value from the MIG's update policy, unless it
        is not set in which case the default is replace.

        MINIMAL_ACTION must be one of:

         none
            No action
         refresh
            Apply the new configuration without stopping VMs, if possible. For
            example, use ``refresh`` to apply changes that only affect metadata
            or additional disks.
         restart
            Apply the new configuration without replacing VMs, if possible. For
            example, stopping VMs and starting them again is sufficient to
            apply changes to machine type.
         replace
            Replace old VMs according to the --replacement-method flag.

     --most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION; default="replace"
        Use this flag to prevent an update if it requires more disruption than
        you can afford. At most, the MIG performs the specified action on each
        instance while updating. If the update requires a more disruptive
        action than the one specified here, then the update fails and no
        changes are made. If you omit this flag, the update uses the
        most-disruptive-allowed-action value from the MIG's update policy,
        unless it is not set in which case the default is replace.

        MOST_DISRUPTIVE_ALLOWED_ACTION must be one of:

         none
            No action
         refresh
            Apply the new configuration without stopping VMs, if possible. For
            example, use ``refresh`` to apply changes that only affect metadata
            or additional disks.
         restart
            Apply the new configuration without replacing VMs, if possible. For
            example, stopping VMs and starting them again is sufficient to
            apply changes to machine type.
         replace
            Replace old VMs according to the --replacement-method flag.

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

        $ gcloud alpha compute instance-groups managed update-instances

        $ gcloud beta compute instance-groups managed update-instances
```

### gcloud beta compute instance-groups managed update-instances

```text
NAME
    gcloud beta compute instance-groups managed update-instances - immediately
        update selected instances in a Compute Engine managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed update-instances NAME
        (--all-instances | --instances=INSTANCE,[INSTANCE,...])
        [--allowed-actions=ACTION,[ACTION,...]
          | --minimal-action=MINIMAL_ACTION; default="none"
          --most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION;
          default="replace"] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed update-instances

```text
NAME
    gcloud alpha compute instance-groups managed update-instances - immediately
        update selected instances in a Compute Engine managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed update-instances NAME
        (--all-instances | --instances=INSTANCE,[INSTANCE,...])
        [--allowed-actions=ACTION,[ACTION,...]
          | --minimal-action=MINIMAL_ACTION; default="none"
          --most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION;
          default="replace"] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed update-instances` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed update-instances` | `--all-instances` | REQUIRED FLAGS | Immediately apply the configuration update to all instances in the managed instance group according to the command's action flags, rather than following the group's rolling update policy. |
| `gcloud compute instance-groups managed update-instances` | `--instances=INSTANCE,[INSTANCE,...]` | REQUIRED FLAGS | Comma-separated list of names or URIs of the VM instances to update within the specified managed instance group. |
| `gcloud compute instance-groups managed update-instances` | `--minimal-action=MINIMAL_ACTION` | OPTIONAL FLAGS | Use this flag to minimize disruption as much as possible or to apply a more disruptive action than is strictly necessary. Default: "none". |
| `gcloud compute instance-groups managed update-instances` | `--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION` | OPTIONAL FLAGS | Use this flag to prevent an update if it requires more disruption than you can afford. Default: "replace". |
| `gcloud compute instance-groups managed update-instances` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed update-instances` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update-instances` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- The flag descriptions on this page are the `gcloud help` text of 596.0.1. Compared with 593.0.0, only the descriptions of `--all-instances` and `--instances` differ: they now say that `--all-instances` applies the update immediately according to the action flags of the command, not the rolling update policy of the group, and that `--instances` accepts names or URIs of existing members of the group and limits the update to them.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/update-instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
