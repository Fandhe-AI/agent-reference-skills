---
source: https://docs.cloud.google.com/sdk/gcloud/reference/monitoring/policies/update
---

# gcloud monitoring policies update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud monitoring policies update

```text
NAME
    gcloud monitoring policies update - updates an alerting policy

SYNOPSIS
    gcloud monitoring policies update ALERT_POLICY
        [--fields=[field,...] | --combiner=COMBINER --display-name=DISPLAY_NAME
          --[no-]enabled
          --add-notification-channels=[NOTIFICATION-CHANNELS,...]
          | --clear-notification-channels
          | --remove-notification-channels=[NOTIFICATION-CHANNELS,...]
          | --set-notification-channels=[NOTIFICATION-CHANNELS,...]
          --documentation-format=DOCUMENTATION_FORMAT
          --documentation=DOCUMENTATION
          | --documentation-from-file=PATH_TO_FILE
          --update-user-labels=[KEY=VALUE,...] --clear-user-labels
          | --remove-user-labels=[KEY,...]]
        [--policy=POLICY | --policy-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates an alerting policy.

    If --policy or --policy-from-file are specified:

      o If --fields is specified, the only the specified fields will be
        updated.
      o Else, the policy will be replaced with the provided policy. The
        policy can be modified further using the flags from the Policy Settings
        group below.

    Otherwise, the policy will be updated with the values specified in the
    flags from the Policy Settings group.

    For information about the JSON/YAML format of an alerting policy:
    https://cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.alertPolicies

POSITIONAL ARGUMENTS
     Alert Policy resource - Name of the Alert Policy to be updated. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument alert_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ALERT_POLICY
          ID of the Alert Policy or fully qualified identifier for the Alert
          Policy.

          To set the policy attribute:
          + provide the argument alert_policy on the command line.

FLAGS
     At most one of these can be specified:

       --fields=[field,...]
          The list of fields to update. Must specify --policy or
          --policy-from-file if using this flag. field must be one of:
          disabled, notificationChannels.

       Or at least one of these can be specified:

         Policy Settings. If any of these are specified, they will overwrite
         fields in the --policy or --policy-from-file flags if specified.

         --combiner=COMBINER
            The combiner for the Alert Policy. COMBINER must be one of:

             AND
                An incident is created only if all conditions are met
                simultaneously. This combiner is satisfied if all conditions
                are met, even if they are met on completely different
                resources.
             AND_WITH_MATCHING_RESOURCE
                Combine conditions using logical AND operator, but unlike the
                regular AND option, an incident is created only if all
                conditions are met simultaneously on at least one resource.
             COMBINE_UNSPECIFIED
                An unspecified combiner
             OR
                An incident is created if any of the listed conditions is met.

         --display-name=DISPLAY_NAME
            The display name for the Alert Policy.

         --[no-]enabled
            If the policy is enabled. Use --enabled to enable and --no-enabled
            to disable.

         These flags modify the member Notification Channels of this Alert
         Policy.

         At most one of these can be specified:

           --add-notification-channels=[NOTIFICATION-CHANNELS,...]
              Append the given values to the current Notification Channels.

           --clear-notification-channels
              Empty the current Notification Channels.

           --remove-notification-channels=[NOTIFICATION-CHANNELS,...]
              Remove the given values from the current Notification Channels.

           --set-notification-channels=[NOTIFICATION-CHANNELS,...]
              Completely replace the current Notification Channels with the
              given values.

         Documentation

         --documentation-format=DOCUMENTATION_FORMAT
            The MIME type that should be used with --documentation or
            --documentation-from-file. Currently, only "text/markdown" is
            supported.

         At most one of these can be specified:

           --documentation=DOCUMENTATION
              The documentation to be included with the policy.

           --documentation-from-file=PATH_TO_FILE
              The path to a file containing the documentation to be included
              with the policy. Use a full or relative path to a local file
              containing the value of documentation.

         User Labels

         --update-user-labels=[KEY=VALUE,...]
            List of label KEY=VALUE pairs to update. If a label exists, its
            value is modified. Otherwise, a new label is created.

            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers. Values
            must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

         At most one of these can be specified:

           --clear-user-labels
              Remove all labels. If --update-user-labels is also specified then
              --clear-user-labels is applied first.

              For example, to remove all labels:

                  $ gcloud monitoring policies update --clear-user-labels

              To remove all existing labels and create two new labels, foo and
              baz:

                  $ gcloud monitoring policies update --clear-user-labels \
                    --update-user-labels foo=bar,baz=qux

           --remove-user-labels=[KEY,...]
              List of label keys to remove. If a label does not exist it is
              silently ignored. If --update-user-labels is also specified then
              --update-user-labels is applied first.

     At most one of these can be specified:

       --policy=POLICY
          The policy as a string. In either JSON or YAML format.

       --policy-from-file=PATH_TO_FILE
          The path to a JSON or YAML file containing the policy. Use a full or
          relative path to a local file containing the value of policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha monitoring policies update

        $ gcloud beta monitoring policies update
```

### gcloud beta monitoring policies update

```text
NAME
    gcloud beta monitoring policies update - updates an alerting policy

SYNOPSIS
    gcloud beta monitoring policies update ALERT_POLICY
        [--fields=[field,...] | --combiner=COMBINER --display-name=DISPLAY_NAME
          --[no-]enabled
          --add-notification-channels=[NOTIFICATION-CHANNELS,...]
          | --clear-notification-channels
          | --remove-notification-channels=[NOTIFICATION-CHANNELS,...]
          | --set-notification-channels=[NOTIFICATION-CHANNELS,...]
          --documentation-format=DOCUMENTATION_FORMAT
          --documentation=DOCUMENTATION
          | --documentation-from-file=PATH_TO_FILE
          --update-user-labels=[KEY=VALUE,...] --clear-user-labels
          | --remove-user-labels=[KEY,...]]
        [--policy=POLICY | --policy-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha monitoring policies update

```text
NAME
    gcloud alpha monitoring policies update - updates an alerting policy

SYNOPSIS
    gcloud alpha monitoring policies update ALERT_POLICY
        [--fields=[field,...] | --combiner=COMBINER --display-name=DISPLAY_NAME
          --[no-]enabled
          --add-notification-channels=[NOTIFICATION-CHANNELS,...]
          | --clear-notification-channels
          | --remove-notification-channels=[NOTIFICATION-CHANNELS,...]
          | --set-notification-channels=[NOTIFICATION-CHANNELS,...]
          --documentation-format=DOCUMENTATION_FORMAT
          --documentation=DOCUMENTATION
          | --documentation-from-file=PATH_TO_FILE
          --update-user-labels=[KEY=VALUE,...] --clear-user-labels
          | --remove-user-labels=[KEY,...]]
        [--policy=POLICY | --policy-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud monitoring policies update` | `ALERT_POLICY` | POSITIONAL ARGUMENTS | ID of the Alert Policy or fully qualified identifier for the Alert Policy. |
| `gcloud monitoring policies update` | `--fields=[field,...]` | FLAGS | The list of fields to update. |
| `gcloud monitoring policies update` | `--combiner=COMBINER` | FLAGS | The combiner for the Alert Policy. |
| `gcloud monitoring policies update` | `--display-name=DISPLAY_NAME` | FLAGS | The display name for the Alert Policy. |
| `gcloud monitoring policies update` | `--[no-]enabled` | FLAGS | If the policy is enabled. |
| `gcloud monitoring policies update` | `--add-notification-channels=[NOTIFICATION-CHANNELS,...]` | FLAGS | Append the given values to the current Notification Channels. |
| `gcloud monitoring policies update` | `--clear-notification-channels` | FLAGS | Empty the current Notification Channels. |
| `gcloud monitoring policies update` | `--remove-notification-channels=[NOTIFICATION-CHANNELS,...]` | FLAGS | Remove the given values from the current Notification Channels. |
| `gcloud monitoring policies update` | `--set-notification-channels=[NOTIFICATION-CHANNELS,...]` | FLAGS | Completely replace the current Notification Channels with the given values. |
| `gcloud monitoring policies update` | `--documentation-format=DOCUMENTATION_FORMAT` | FLAGS | The MIME type that should be used with --documentation or --documentation-from-file. |
| `gcloud monitoring policies update` | `--documentation=DOCUMENTATION` | FLAGS | The documentation to be included with the policy. |
| `gcloud monitoring policies update` | `--documentation-from-file=PATH_TO_FILE` | FLAGS | The path to a file containing the documentation to be included with the policy. |
| `gcloud monitoring policies update` | `--update-user-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud monitoring policies update` | `--clear-user-labels` | FLAGS | Remove all labels. |
| `gcloud monitoring policies update` | `--remove-user-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud monitoring policies update` | `--policy=POLICY` | FLAGS | The policy as a string. |
| `gcloud monitoring policies update` | `--policy-from-file=PATH_TO_FILE` | FLAGS | The path to a JSON or YAML file containing the policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- No example (not in the official docs): the help of `gcloud monitoring policies update` has no EXAMPLES in any release track on this page, and every flag in its SYNOPSIS is optional and sits in a group with alternatives (for example `--display-name=DISPLAY_NAME` and `--combiner=COMBINER` are optional flags of the `--fields` alternative), so no combination is required and this page adds no minimal example for it; see the SYNOPSIS and the flag descriptions above.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/monitoring/policies/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
