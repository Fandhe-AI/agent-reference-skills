---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/rolling-action
---

# gcloud compute instance-groups managed rolling-action

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed rolling-action replace

```text
NAME
    gcloud compute instance-groups managed rolling-action replace - replaces
        instances in a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed rolling-action replace NAME
        [--max-surge=MAX_SURGE] [--max-unavailable=MAX_UNAVAILABLE]
        [--replacement-method=REPLACEMENT_METHOD]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes the existing instance and creates a new instance from the target
    template. The Updater creates a brand new instance with all new instance
    properties, such as new internal and external IP addresses.

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

FLAGS
     --max-surge=MAX_SURGE
        Maximum additional number of instances that can be created during the
        update process. This can be a fixed number (e.g. 5) or a percentage of
        size to the managed instance group (e.g. 10%). Defaults to 0 if the
        managed instance group has stateful configuration, or to the number of
        zones in which it operates otherwise.

     --max-unavailable=MAX_UNAVAILABLE
        Maximum number of instances that can be unavailable during the update
        process. This can be a fixed number (e.g. 5) or a percentage of size to
        the managed instance group (e.g. 10%). Defaults to the number of zones
        in which the managed instance group operates.

     --replacement-method=REPLACEMENT_METHOD
        Type of replacement method. Specifies what action will be taken to
        update instances. Defaults to ``recreate`` if the managed instance
        group has stateful configuration, or to ``substitute`` otherwise.
        REPLACEMENT_METHOD must be one of:

         recreate
            Recreate instances and preserve the instance names. The instance
            IDs and creation timestamps might change.
         substitute
            Delete old instances and create instances with new names.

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

        $ gcloud alpha compute instance-groups managed rolling-action replace

        $ gcloud beta compute instance-groups managed rolling-action replace
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute instance-groups managed rolling-action replace NAME_ID
```

### gcloud compute instance-groups managed rolling-action restart

```text
NAME
    gcloud compute instance-groups managed rolling-action restart - restarts
        instances in a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed rolling-action restart NAME
        [--max-unavailable=MAX_UNAVAILABLE] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed rolling-action restart restarts
    instances in a managed instance group, effectively performing a stop and
    start request. Note, if your request requires that the instance be replaced
    to pick up changes, a forced replace will be performed instead.

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

FLAGS
     --max-unavailable=MAX_UNAVAILABLE
        Maximum number of instances that can be unavailable during the update
        process. This can be a fixed number (e.g. 5) or a percentage of size to
        the managed instance group (e.g. 10%). Defaults to the number of zones
        in which the managed instance group operates.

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

        $ gcloud alpha compute instance-groups managed rolling-action restart

        $ gcloud beta compute instance-groups managed rolling-action restart
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute instance-groups managed rolling-action restart NAME_ID
```

### gcloud compute instance-groups managed rolling-action start-update

```text
NAME
    gcloud compute instance-groups managed rolling-action start-update -
        updates instances in a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed rolling-action start-update NAME
        --version=[template=TEMPLATE,[name=NAME],...]
        [--canary-version=[template=TEMPLATE,
          target-size=FIXED_OR_PERCENT,[name=NAME],...]]
        [--type=TYPE; default="proactive"] [--force] [--max-surge=MAX_SURGE]
        [--max-unavailable=MAX_UNAVAILABLE] [--minimal-action=MINIMAL_ACTION]
        [--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION]
        [--replacement-method=REPLACEMENT_METHOD]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed rolling-action start-update updates
    instances in a managed instance group, according to the given versions and
    the given update policy.

    An instance template version can be either a global or regional resource.

EXAMPLES
    Running:

        gcloud compute instance-groups managed rolling-action start-update example-managed-instance-group \
        --version='template=example-global-instance-template'

    Sets the group's instance template version to a global instance template
    resource 'example-global-instance-template'.

    To use a regional instance template, specify the full or partial URL of the
    template.

    Running:

        gcloud compute instance-groups managed rolling-action start-update example-managed-instance-group \
        --version='template=projects/example-project/regions/us-central1/instanceTemplates/example-regional-instance-template'

    Sets the group's instance template version to a regional instance template
    resource 'example-regional-instance-template'.

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

REQUIRED FLAGS
     --version=[template=TEMPLATE,[name=NAME],...]
        Original instance template resource to be used. Each version has the
        following format: template=TEMPLATE,[name=NAME]

COMMONLY USED FLAGS
     --canary-version=[template=TEMPLATE,target-size=FIXED_OR_PERCENT,[name=NAME],...]
        New instance template resource to be used. Each version has the
        following format:
        template=TEMPLATE,target-size=FIXED_OR_PERCENT,[name=NAME]

     --type=TYPE; default="proactive"
        Desired update type. TYPE must be one of:

         opportunistic
            Do not proactively replace VMs. Create new VMs and delete old ones
            on resizes of the group and when you target specific VMs to be
            updated or recreated.
         proactive
            Replace instances proactively.

OTHER FLAGS
     --force
        If set, accepts any original or new version configurations without
        validation.

     --max-surge=MAX_SURGE
        Maximum additional number of instances that can be created during the
        update process. This can be a fixed number (e.g. 5) or a percentage of
        size to the managed instance group (e.g. 10%). Defaults to 0 if the
        managed instance group has stateful configuration, or to the number of
        zones in which it operates otherwise.

     --max-unavailable=MAX_UNAVAILABLE
        Maximum number of instances that can be unavailable during the update
        process. This can be a fixed number (e.g. 5) or a percentage of size to
        the managed instance group (e.g. 10%). Defaults to the number of zones
        in which the managed instance group operates.

     --minimal-action=MINIMAL_ACTION
        Use this flag to minimize disruption as much as possible or to apply a
        more disruptive action than is strictly necessary. The MIG performs at
        least this action on each instance while updating. If the update
        requires a more disruptive action than the one specified here, then the
        more disruptive action is performed. If you omit this flag, the update
        uses the minimal-action value from the MIG's update policy, unless it
        is not set in which case the default is replace.

        MINIMAL_ACTION must be one of:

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

     --most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION
        Use this flag to prevent an update if it requires more disruption than
        you can afford. At most, the MIG performs the specified action on each
        instance while updating. If the update requires a more disruptive
        action than the one specified here, then the update fails and no
        changes are made. If you omit this flag, the update uses the
        most-disruptive-allowed-action value from the MIG's update policy,
        unless it is not set in which case the default is replace.

        MOST_DISRUPTIVE_ALLOWED_ACTION must be one of:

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

     --replacement-method=REPLACEMENT_METHOD
        Type of replacement method. Specifies what action will be taken to
        update instances. Defaults to ``recreate`` if the managed instance
        group has stateful configuration, or to ``substitute`` otherwise.
        REPLACEMENT_METHOD must be one of:

         recreate
            Recreate instances and preserve the instance names. The instance
            IDs and creation timestamps might change.
         substitute
            Delete old instances and create instances with new names.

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

        $ gcloud alpha compute instance-groups managed rolling-action \
            start-update

        $ gcloud beta compute instance-groups managed rolling-action \
            start-update
```

### gcloud compute instance-groups managed rolling-action stop-proactive-update

```text
NAME
    gcloud compute instance-groups managed rolling-action stop-proactive-update
        - stop the proactive update process of managed instance group

SYNOPSIS
    gcloud compute instance-groups managed rolling-action stop-proactive-update
        NAME [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command changes the update type of the managed instance group to
    opportunistic.

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

FLAGS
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

        $ gcloud alpha compute instance-groups managed rolling-action \
            stop-proactive-update

        $ gcloud beta compute instance-groups managed rolling-action \
            stop-proactive-update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute instance-groups managed rolling-action stop-proactive-update NAME_ID
```

### gcloud beta compute instance-groups managed rolling-action replace

```text
NAME
    gcloud beta compute instance-groups managed rolling-action replace -
        replaces instances in a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed rolling-action replace NAME
        [--max-surge=MAX_SURGE] [--max-unavailable=MAX_UNAVAILABLE]
        [--min-ready=MIN_READY] [--replacement-method=REPLACEMENT_METHOD]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-groups managed rolling-action restart

```text
NAME
    gcloud beta compute instance-groups managed rolling-action restart -
        restarts instances in a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed rolling-action restart NAME
        [--max-unavailable=MAX_UNAVAILABLE] [--min-ready=MIN_READY]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-groups managed rolling-action start-update

```text
NAME
    gcloud beta compute instance-groups managed rolling-action start-update -
        updates instances in a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed rolling-action start-update
        NAME --version=[template=TEMPLATE,[name=NAME],...]
        [--canary-version=[template=TEMPLATE,
          target-size=FIXED_OR_PERCENT,[name=NAME],...]]
        [--type=TYPE; default="proactive"] [--force] [--max-surge=MAX_SURGE]
        [--max-unavailable=MAX_UNAVAILABLE] [--min-ready=MIN_READY]
        [--minimal-action=MINIMAL_ACTION]
        [--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION]
        [--replacement-method=REPLACEMENT_METHOD]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-groups managed rolling-action stop-proactive-update

```text
NAME
    gcloud beta compute instance-groups managed rolling-action
        stop-proactive-update - stop the proactive update process of managed
        instance group

SYNOPSIS
    gcloud beta compute instance-groups managed rolling-action
        stop-proactive-update NAME [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed rolling-action replace

```text
NAME
    gcloud alpha compute instance-groups managed rolling-action replace -
        replaces instances in a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed rolling-action replace NAME
        [--max-surge=MAX_SURGE] [--max-unavailable=MAX_UNAVAILABLE]
        [--min-ready=MIN_READY] [--replacement-method=REPLACEMENT_METHOD]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed rolling-action restart

```text
NAME
    gcloud alpha compute instance-groups managed rolling-action restart -
        restarts instances in a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed rolling-action restart NAME
        [--max-unavailable=MAX_UNAVAILABLE] [--min-ready=MIN_READY]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed rolling-action start-update

```text
NAME
    gcloud alpha compute instance-groups managed rolling-action start-update -
        updates instances in a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed rolling-action start-update
        NAME --version=[template=TEMPLATE,[name=NAME],...]
        [--canary-version=[template=TEMPLATE,
          target-size=FIXED_OR_PERCENT,[name=NAME],...]]
        [--type=TYPE; default="proactive"] [--force] [--max-surge=MAX_SURGE]
        [--max-unavailable=MAX_UNAVAILABLE] [--min-ready=MIN_READY]
        [--minimal-action=MINIMAL_ACTION]
        [--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION]
        [--replacement-method=REPLACEMENT_METHOD]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed rolling-action stop-proactive-update

```text
NAME
    gcloud alpha compute instance-groups managed rolling-action
        stop-proactive-update - stop the proactive update process of managed
        instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed rolling-action
        stop-proactive-update NAME [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed rolling-action replace` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed rolling-action replace` | `--max-surge=MAX_SURGE` | FLAGS | Maximum additional number of instances that can be created during the update process. |
| `gcloud compute instance-groups managed rolling-action replace` | `--max-unavailable=MAX_UNAVAILABLE` | FLAGS | Maximum number of instances that can be unavailable during the update process. |
| `gcloud compute instance-groups managed rolling-action replace` | `--replacement-method=REPLACEMENT_METHOD` | FLAGS | Type of replacement method. |
| `gcloud compute instance-groups managed rolling-action replace` | `--region=REGION` | FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed rolling-action replace` | `--zone=ZONE` | FLAGS | Zone of the managed instance group to operate on. |
| `gcloud compute instance-groups managed rolling-action restart` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed rolling-action restart` | `--max-unavailable=MAX_UNAVAILABLE` | FLAGS | Maximum number of instances that can be unavailable during the update process. |
| `gcloud compute instance-groups managed rolling-action restart` | `--region=REGION` | FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed rolling-action restart` | `--zone=ZONE` | FLAGS | Zone of the managed instance group to operate on. |
| `gcloud compute instance-groups managed rolling-action start-update` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed rolling-action start-update` | `--version=[template=TEMPLATE,[name=NAME],...]` | REQUIRED FLAGS | Original instance template resource to be used. |
| `gcloud compute instance-groups managed rolling-action start-update` | `--canary-version=[template=TEMPLATE,target-size=FIXED_OR_PERCENT,[name=NAME],...]` | COMMONLY USED FLAGS | New instance template resource to be used. |
| `gcloud compute instance-groups managed rolling-action start-update` | `--type=TYPE` | COMMONLY USED FLAGS | Desired update type. Default: "proactive". |
| `gcloud compute instance-groups managed rolling-action start-update` | `--force` | OTHER FLAGS | If set, accepts any original or new version configurations without validation. |
| `gcloud compute instance-groups managed rolling-action start-update` | `--max-surge=MAX_SURGE` | OTHER FLAGS | Maximum additional number of instances that can be created during the update process. |
| `gcloud compute instance-groups managed rolling-action start-update` | `--max-unavailable=MAX_UNAVAILABLE` | OTHER FLAGS | Maximum number of instances that can be unavailable during the update process. |
| `gcloud compute instance-groups managed rolling-action start-update` | `--minimal-action=MINIMAL_ACTION` | OTHER FLAGS | Use this flag to minimize disruption as much as possible or to apply a more disruptive action than is strictly necessary. |
| `gcloud compute instance-groups managed rolling-action start-update` | `--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION` | OTHER FLAGS | Use this flag to prevent an update if it requires more disruption than you can afford. |
| `gcloud compute instance-groups managed rolling-action start-update` | `--replacement-method=REPLACEMENT_METHOD` | OTHER FLAGS | Type of replacement method. |
| `gcloud compute instance-groups managed rolling-action start-update` | `--region=REGION` | OTHER FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed rolling-action start-update` | `--zone=ZONE` | OTHER FLAGS | Zone of the managed instance group to operate on. |
| `gcloud compute instance-groups managed rolling-action stop-proactive-update` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to operate on. |
| `gcloud compute instance-groups managed rolling-action stop-proactive-update` | `--region=REGION` | FLAGS | Region of the managed instance group to operate on. |
| `gcloud compute instance-groups managed rolling-action stop-proactive-update` | `--zone=ZONE` | FLAGS | Zone of the managed instance group to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute instance-groups managed rolling-action replace` / `gcloud compute instance-groups managed rolling-action restart` / `gcloud compute instance-groups managed rolling-action stop-proactive-update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute instance-groups managed rolling-action replace` / `gcloud compute instance-groups managed rolling-action restart` / `gcloud compute instance-groups managed rolling-action stop-proactive-update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/rolling-action (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
