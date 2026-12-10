---
source: https://docs.cloud.google.com/sdk/gcloud/reference/monitoring/policies/create
---

# gcloud monitoring policies create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud monitoring policies create

```text
NAME
    gcloud monitoring policies create - create a new alerting policy

SYNOPSIS
    gcloud monitoring policies create
        [--notification-channels=[NOTIFICATION_CHANNELS,...]]
        [--aggregation=AGGREGATION
          --condition-display-name=CONDITION_DISPLAY_NAME
          --condition-filter=CONDITION_FILTER
          --duration=DURATION --if=IF_VALUE --trigger-count=TRIGGER_COUNT
          | --trigger-percent=TRIGGER_PERCENT]
        [--combiner=COMBINER --display-name=DISPLAY_NAME --no-enabled
          --user-labels=[KEY=VALUE,...]
          --documentation-format=DOCUMENTATION_FORMAT;
          default="text/markdown" --documentation=DOCUMENTATION
          | --documentation-from-file=PATH_TO_FILE]
        [--policy=POLICY | --policy-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a new alerting policy. An alert policy can be specified as a
    JSON/YAML value passed in as a string through the --policy flag or as a
    file through the --policy-from-file flag. A basic policy can also be
    specified through command line flags. If a policy is specified through
    --policy or --policy-from-file, and additional flags are supplied, the
    flags will override the policy's settings and a specified condition will be
    appended to the list of conditions.

    For information about the JSON/YAML format of an alerting policy:
    https://cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.alertPolicies

FLAGS
     Notification Channel resource - Names of one or more Notification Channels
     to be added to the policy. These should be the resource names (not the
     display name) of the channels. Acceptable formats are:

      * Channel Name: my-channel
        + The project specified through --project or the default project
          defined by the core/project property will be used, in that order.
      * Channel Relative Name:
        projects/my-project/notificationChannels/channel-id0
      * Channel URI:
        https://monitoring.googleapis.com/v3/projects/my-project/notificationChannels/channel-id0
        This represents a Cloud resource. (NOTE) Some attributes are not given
        arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --notification-channels on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --notification-channels=[NOTIFICATION_CHANNELS,...]
        IDs of the Notification Channels or fully qualified identifiers for the
        Notification Channels.

        To set the notification_channels attribute:
        * provide the argument --notification-channels on the command line.

     Condition Settings. This will add a condition to the created policy. If
     any conditions are already specified, this condition will be appended.

     --aggregation=AGGREGATION
        Specifies an Aggregation message as a JSON/YAML value to be applied to
        the condition. For more information about the format:
        https://cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.alertPolicies

     --condition-display-name=CONDITION_DISPLAY_NAME
        The display name for the condition.

     --condition-filter=CONDITION_FILTER
        Specifies the "filter" in a metric absence or metric threshold
        condition.

     --duration=DURATION
        The duration (e.g. "60s", "2min", etc.) that the condition must hold in
        order to trigger as true.

     --if=IF_VALUE
        One of "absent", "< THRESHOLD", "> THRESHOLD" where "THRESHOLD" is an
        integer or float.

     At most one of these can be specified:

       --trigger-count=TRIGGER_COUNT
          The absolute number of time series that must fail the predicate for
          the condition to be triggered.

       --trigger-percent=TRIGGER_PERCENT
          The percentage of time series that must fail the predicate for the
          condition to be triggered.

     Policy Settings. If any of these are specified, they will overwrite fields
     in the --policy or --policy-from-file flags if specified.

     --combiner=COMBINER
        The combiner for the Alert Policy. COMBINER must be one of:

         AND
            An incident is created only if all conditions are met
            simultaneously. This combiner is satisfied if all conditions are
            met, even if they are met on completely different resources.
         AND_WITH_MATCHING_RESOURCE
            Combine conditions using logical AND operator, but unlike the
            regular AND option, an incident is created only if all conditions
            are met simultaneously on at least one resource.
         COMBINE_UNSPECIFIED
            An unspecified combiner
         OR
            An incident is created if any of the listed conditions is met.

     --display-name=DISPLAY_NAME
        The display name for the Alert Policy.

     --enabled
        If the policy is enabled. Enabled by default, use --no-enabled to
        disable.

     --user-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

        If the policy was given as a JSON/YAML object from a string or file,
        this flag will replace the labels value in the given policy.

     Documentation

     --documentation-format=DOCUMENTATION_FORMAT; default="text/markdown"
        The MIME type that should be used with --documentation or
        --documentation-from-file. Currently, only "text/markdown" is
        supported.

     At most one of these can be specified:

       --documentation=DOCUMENTATION
          The documentation to be included with the policy.

       --documentation-from-file=PATH_TO_FILE
          The path to a file containing the documentation to be included with
          the policy. Use a full or relative path to a local file containing
          the value of documentation.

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

        $ gcloud alpha monitoring policies create

        $ gcloud beta monitoring policies create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes the arguments that the SYNOPSIS requires, with placeholders, `--project=PROJECT_ID`, and `--policy-from-file`, one of the two flags that give the policy; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud monitoring policies create \
    --policy-from-file=PATH_TO_FILE \
    --project=PROJECT_ID
```

### gcloud beta monitoring policies create

```text
NAME
    gcloud beta monitoring policies create - create a new alerting policy

SYNOPSIS
    gcloud beta monitoring policies create
        [--notification-channels=[NOTIFICATION_CHANNELS,...]]
        [--aggregation=AGGREGATION
          --condition-display-name=CONDITION_DISPLAY_NAME
          --condition-filter=CONDITION_FILTER
          --duration=DURATION --if=IF_VALUE --trigger-count=TRIGGER_COUNT
          | --trigger-percent=TRIGGER_PERCENT]
        [--combiner=COMBINER --display-name=DISPLAY_NAME --no-enabled
          --user-labels=[KEY=VALUE,...]
          --documentation-format=DOCUMENTATION_FORMAT;
          default="text/markdown" --documentation=DOCUMENTATION
          | --documentation-from-file=PATH_TO_FILE]
        [--policy=POLICY | --policy-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha monitoring policies create

```text
NAME
    gcloud alpha monitoring policies create - create a new alerting policy

SYNOPSIS
    gcloud alpha monitoring policies create
        [--notification-channels=[NOTIFICATION_CHANNELS,...]]
        [--aggregation=AGGREGATION
          --condition-display-name=CONDITION_DISPLAY_NAME
          --condition-filter=CONDITION_FILTER
          --duration=DURATION --if=IF_VALUE --trigger-count=TRIGGER_COUNT
          | --trigger-percent=TRIGGER_PERCENT]
        [--combiner=COMBINER --display-name=DISPLAY_NAME --no-enabled
          --user-labels=[KEY=VALUE,...]
          --documentation-format=DOCUMENTATION_FORMAT;
          default="text/markdown" --documentation=DOCUMENTATION
          | --documentation-from-file=PATH_TO_FILE]
        [--policy=POLICY | --policy-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud monitoring policies create` | `--notification-channels=[NOTIFICATION_CHANNELS,...]` | FLAGS | IDs of the Notification Channels or fully qualified identifiers for the Notification Channels. |
| `gcloud monitoring policies create` | `--aggregation=AGGREGATION` | FLAGS | Specifies an Aggregation message as a JSON/YAML value to be applied to the condition. |
| `gcloud monitoring policies create` | `--condition-display-name=CONDITION_DISPLAY_NAME` | FLAGS | The display name for the condition. |
| `gcloud monitoring policies create` | `--condition-filter=CONDITION_FILTER` | FLAGS | Specifies the "filter" in a metric absence or metric threshold condition. |
| `gcloud monitoring policies create` | `--duration=DURATION` | FLAGS | The duration (e.g. "60s", "2min", etc.) that the condition must hold in order to trigger as true. |
| `gcloud monitoring policies create` | `--if=IF_VALUE` | FLAGS | One of "absent", "\< THRESHOLD", "\> THRESHOLD" where "THRESHOLD" is an integer or float. |
| `gcloud monitoring policies create` | `--trigger-count=TRIGGER_COUNT` | FLAGS | The absolute number of time series that must fail the predicate for the condition to be triggered. |
| `gcloud monitoring policies create` | `--trigger-percent=TRIGGER_PERCENT` | FLAGS | The percentage of time series that must fail the predicate for the condition to be triggered. |
| `gcloud monitoring policies create` | `--combiner=COMBINER` | FLAGS | The combiner for the Alert Policy. |
| `gcloud monitoring policies create` | `--display-name=DISPLAY_NAME` | FLAGS | The display name for the Alert Policy. |
| `gcloud monitoring policies create` | `--enabled` | FLAGS | If the policy is enabled. |
| `gcloud monitoring policies create` | `--user-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud monitoring policies create` | `--documentation-format=DOCUMENTATION_FORMAT` | FLAGS | The MIME type that should be used with --documentation or --documentation-from-file. Default: "text/markdown". |
| `gcloud monitoring policies create` | `--documentation=DOCUMENTATION` | FLAGS | The documentation to be included with the policy. |
| `gcloud monitoring policies create` | `--documentation-from-file=PATH_TO_FILE` | FLAGS | The path to a file containing the documentation to be included with the policy. |
| `gcloud monitoring policies create` | `--policy=POLICY` | FLAGS | The policy as a string. |
| `gcloud monitoring policies create` | `--policy-from-file=PATH_TO_FILE` | FLAGS | The path to a JSON or YAML file containing the policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud monitoring policies create` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out, except that the example also passes `--policy-from-file=PATH_TO_FILE`, an optional flag in the SYNOPSIS, so that the command has the payload it acts on. Before running `gcloud monitoring policies create`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/monitoring/policies/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
