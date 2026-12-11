---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/ack
---

# gcloud pubsub subscriptions ack

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pubsub subscriptions ack

```text
NAME
    gcloud pubsub subscriptions ack - acknowledges one or more messages on the
        specified subscription

SYNOPSIS
    gcloud pubsub subscriptions ack SUBSCRIPTION --ack-ids=[ACK_ID,...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Acknowledges one or more messages as having been successfully received. If
    a delivered message is not acknowledged within the Subscription's ack
    deadline, Cloud Pub/Sub will attempt to deliver it again.

    To automatically acknowledge messages when pulling from a Subscription, you
    can use the --auto-ack flag on gcloud pubsub subscriptions pull.

POSITIONAL ARGUMENTS
     Subscription resource - Name of the subscription to ACK messages on. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument subscription on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SUBSCRIPTION
          ID of the subscription or fully qualified identifier for the
          subscription.

          To set the subscription attribute:
          + provide the argument subscription on the command line.

REQUIRED FLAGS
     --ack-ids=[ACK_ID,...]
        One or more ACK_IDs to acknowledge. An ACK_ID is a string that is
        returned to subscribers
        (https://cloud.google.com/pubsub/docs/reference/rpc/google.pubsub.v1#google.pubsub.v1.ReceivedMessage).
        along with the message. The ACK_ID is different from the message ID
        (https://cloud.google.com/pubsub/docs/reference/rpc/google.pubsub.v1#google.pubsub.v1.PubsubMessage).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub subscriptions ack

        $ gcloud beta pubsub subscriptions ack
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud pubsub subscriptions ack SUBSCRIPTION_ID \
    --ack-ids=ACK_ID \
    --project=PROJECT_ID
```

### gcloud beta pubsub subscriptions ack

```text
NAME
    gcloud beta pubsub subscriptions ack - acknowledges one or more messages on
        the specified subscription

SYNOPSIS
    gcloud beta pubsub subscriptions ack SUBSCRIPTION
        ([ACK_ID ...] --ack-ids=[ACK_ID,...]) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub subscriptions ack

```text
NAME
    gcloud alpha pubsub subscriptions ack - acknowledges one or more messages
        on the specified subscription

SYNOPSIS
    gcloud alpha pubsub subscriptions ack SUBSCRIPTION
        ([ACK_ID ...] --ack-ids=[ACK_ID,...]) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pubsub subscriptions ack` | `SUBSCRIPTION` | POSITIONAL ARGUMENTS | ID of the subscription or fully qualified identifier for the subscription. |
| `gcloud pubsub subscriptions ack` | `--ack-ids=[ACK_ID,...]` | REQUIRED FLAGS | One or more ACK\_IDs to acknowledge. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud pubsub subscriptions ack` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud pubsub subscriptions ack`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/ack (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
