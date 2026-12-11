---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/all-instances-config
---

# gcloud compute instance-groups managed all-instances-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed all-instances-config delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed all-instances-config delete - delete
        values defined in the all-instances configuration of a managed instance
        group

SYNOPSIS
    gcloud compute instance-groups managed all-instances-config delete NAME
        [--labels=KEY,[KEY,...]] [--metadata=KEY,[KEY,...]]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed all-instances-config delete deletes
    one or more values defined in the all-instances configuration of a managed
    instance group.

    To apply a revised all-instances configuration to existing instances in the
    group, use one of the following methods:

      o Update instances using the update-instances command.
      o Recreate instances using the recreate-instances command.
      o Use the rolling-action start-update command.
      o Use the API to set the group's updatePolicy.type to PROACTIVE.

EXAMPLES
    To delete the group's all-instances configuration in order to stop
    overriding the group's instance template for a label with the key label-key
    and metadata with the key metadata-key in group NAME_ID, run:

        $ gcloud compute instance-groups managed all-instances-config \
            delete NAME_ID --metadata=metadata-key --labels=label-key \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to delete the all instances
        configuration for.

FLAGS
     --labels=KEY,[KEY,...]
        Remove labels keys from the group's all instances configuration.

     --metadata=KEY,[KEY,...]
        Remove metadata keys from the group's all instances configuration.

     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to delete the all instances
          configuration for. If not specified, you might be prompted to select
          a region (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to delete the all instances
          configuration for. If not specified, you might be prompted to select
          a zone (interactive mode only).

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

        $ gcloud alpha compute instance-groups managed \
            all-instances-config delete

        $ gcloud beta compute instance-groups managed all-instances-config \
            delete
```

### gcloud compute instance-groups managed all-instances-config update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed all-instances-config update - update
        the all-instances configuration of a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed all-instances-config update NAME
        [--labels=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata=KEY=VALUE,[KEY=VALUE,...]] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed all-instances-config update updates
    the group's all-instances configuration and applies it only to new
    instances that are added to the group.

    To apply a revised all-instances configuration to existing instances in the
    group, use one of the following methods:

      o Update instances using the update-instances command.
      o Recreate instances using the recreate-instances command.
      o Use the rolling-action start-update command.
      o Use the API to set the group's updatePolicy.type to PROACTIVE.

EXAMPLES
    To update an all-instances configuration in order to override the group's
    instance template for a label with the key label-key and metadata with the
    key metadata-key in group NAME_ID, run:

        $ gcloud compute instance-groups managed all-instances-config \
            update NAME_ID \
            --metadata=metadata-key=metadata-override-value \
            --labels=qlabel-key=label-override-value \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to update the all instances
        configuration for.

FLAGS
     --labels=KEY=VALUE,[KEY=VALUE,...]
        Add labels to the group's all instances configuration.

     --metadata=KEY=VALUE,[KEY=VALUE,...]
        Add metadata to the group's all instances configuration.

     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to update the all instances
          configuration for. If not specified, you might be prompted to select
          a region (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to update the all instances
          configuration for. If not specified, you might be prompted to select
          a zone (interactive mode only).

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

        $ gcloud alpha compute instance-groups managed \
            all-instances-config update

        $ gcloud beta compute instance-groups managed all-instances-config \
            update
```

### gcloud beta compute instance-groups managed all-instances-config delete

```text
NAME
    gcloud beta compute instance-groups managed all-instances-config delete -
        delete values defined in the all-instances configuration of a managed
        instance group

SYNOPSIS
    gcloud beta compute instance-groups managed all-instances-config delete
        NAME [--labels=KEY,[KEY,...]] [--metadata=KEY,[KEY,...]]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute instance-groups managed all-instances-config update

```text
NAME
    gcloud beta compute instance-groups managed all-instances-config update -
        update the all-instances configuration of a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed all-instances-config update
        NAME [--labels=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata=KEY=VALUE,[KEY=VALUE,...]] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed all-instances-config delete

```text
NAME
    gcloud alpha compute instance-groups managed all-instances-config delete -
        delete values defined in the all-instances configuration of a managed
        instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed all-instances-config delete
        NAME [--labels=KEY,[KEY,...]] [--metadata=KEY,[KEY,...]]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed all-instances-config update

```text
NAME
    gcloud alpha compute instance-groups managed all-instances-config update -
        update the all-instances configuration of a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed all-instances-config update
        NAME [--labels=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata=KEY=VALUE,[KEY=VALUE,...]] [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed all-instances-config delete` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to delete the all instances configuration for. |
| `gcloud compute instance-groups managed all-instances-config delete` | `--labels=KEY,[KEY,...]` | FLAGS | Remove labels keys from the group's all instances configuration. |
| `gcloud compute instance-groups managed all-instances-config delete` | `--metadata=KEY,[KEY,...]` | FLAGS | Remove metadata keys from the group's all instances configuration. |
| `gcloud compute instance-groups managed all-instances-config delete` | `--region=REGION` | FLAGS | Region of the managed instance group to delete the all instances configuration for. |
| `gcloud compute instance-groups managed all-instances-config delete` | `--zone=ZONE` | FLAGS | Zone of the managed instance group to delete the all instances configuration for. |
| `gcloud compute instance-groups managed all-instances-config update` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to update the all instances configuration for. |
| `gcloud compute instance-groups managed all-instances-config update` | `--labels=KEY=VALUE,[KEY=VALUE,...]` | FLAGS | Add labels to the group's all instances configuration. |
| `gcloud compute instance-groups managed all-instances-config update` | `--metadata=KEY=VALUE,[KEY=VALUE,...]` | FLAGS | Add metadata to the group's all instances configuration. |
| `gcloud compute instance-groups managed all-instances-config update` | `--region=REGION` | FLAGS | Region of the managed instance group to update the all instances configuration for. |
| `gcloud compute instance-groups managed all-instances-config update` | `--zone=ZONE` | FLAGS | Zone of the managed instance group to update the all instances configuration for. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/all-instances-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
