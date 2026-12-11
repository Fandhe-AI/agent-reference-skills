---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/pubsub/subscriptions/modify-ack-deadline
---

# gcloud pubsub subscriptions modify-ack-deadline

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta pubsub subscriptions modify-ack-deadline

```text
NAME
    gcloud beta pubsub subscriptions modify-ack-deadline - modifies the ACK
        deadline for a specific Cloud Pub/Sub message

SYNOPSIS
    gcloud beta pubsub subscriptions modify-ack-deadline SUBSCRIPTION
        ([ACK_ID ...] --ack-ids=[ACK_ID,...]) --ack-deadline=ACK_DEADLINE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub subscriptions modify-ack-deadline

```text
NAME
    gcloud alpha pubsub subscriptions modify-ack-deadline - modifies the ACK
        deadline for a specific Cloud Pub/Sub message

SYNOPSIS
    gcloud alpha pubsub subscriptions modify-ack-deadline SUBSCRIPTION
        ([ACK_ID ...] --ack-ids=[ACK_ID,...]) --ack-deadline=ACK_DEADLINE
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta pubsub subscriptions modify-ack-deadline` | `SUBSCRIPTION` | POSITIONAL ARGUMENTS | ID of the subscription or fully qualified identifier for the subscription. |
| `gcloud beta pubsub subscriptions modify-ack-deadline` | `[ACK_ID ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) One or more ACK\_IDs to modify the deadline for. |
| `gcloud beta pubsub subscriptions modify-ack-deadline` | `--ack-ids=[ACK_ID,...]` | POSITIONAL ARGUMENTS | One or more ACK\_IDs to modify the deadline for. |
| `gcloud beta pubsub subscriptions modify-ack-deadline` | `--ack-deadline=ACK_DEADLINE` | REQUIRED FLAGS | The number of seconds the system will wait for a subscriber to acknowledge receiving a message before re-attempting delivery. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta pubsub subscriptions modify-ack-deadline`: "Modifies the ACK deadline for a specific Cloud Pub/Sub message."; `gcloud alpha pubsub subscriptions modify-ack-deadline`: "Modifies the ACK deadline for a specific Cloud Pub/Sub message.". Do not start new work with them; the quotes name no replacement; the GA command `gcloud pubsub subscriptions modify-message-ack-deadline` (page `pubsub-subscriptions-modify-message-ack-deadline.md` in this category, which takes `--ack-ids` and `--ack-deadline`) does the same job.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/pubsub/subscriptions/modify-ack-deadline (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
