---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/seek
---

# gcloud pubsub subscriptions seek

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pubsub subscriptions seek

```text
NAME
    gcloud pubsub subscriptions seek - resets a subscription's backlog to a
        point in time or to a given snapshot

SYNOPSIS
    gcloud pubsub subscriptions seek SUBSCRIPTION
        (--snapshot=SNAPSHOT | --time=TIME)
        [--snapshot-project=SNAPSHOT_PROJECT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resets a subscription's backlog to a point in time or to a given snapshot.

POSITIONAL ARGUMENTS
     Subscription resource - Name of the subscription to affect. This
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
     Exactly one of these must be specified:

       --snapshot=SNAPSHOT
          The name of the snapshot. The snapshot's topic must be the same as
          that of the subscription.

       --time=TIME
          The time to seek to. Messages in the subscription that were published
          before this time are marked as acknowledged, and messages retained in
          the subscription that were published after this time are marked as
          unacknowledged. See $ gcloud topic datetimes for information on time
          formats.

OPTIONAL FLAGS
     --snapshot-project=SNAPSHOT_PROJECT
        The name of the project the snapshot belongs to (if seeking to a
        snapshot). If not set, it defaults to the currently selected cloud
        project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub subscriptions seek

        $ gcloud beta pubsub subscriptions seek
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--snapshot=SNAPSHOT`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud pubsub subscriptions seek SUBSCRIPTION_ID \
    --snapshot=SNAPSHOT \
    --project=PROJECT_ID
```

### gcloud beta pubsub subscriptions seek

```text
NAME
    gcloud beta pubsub subscriptions seek - resets a subscription's backlog to
        a point in time or to a given snapshot

SYNOPSIS
    gcloud beta pubsub subscriptions seek SUBSCRIPTION
        (--snapshot=SNAPSHOT | --time=TIME)
        [--snapshot-project=SNAPSHOT_PROJECT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub subscriptions seek

```text
NAME
    gcloud alpha pubsub subscriptions seek - resets a subscription's backlog to
        a point in time or to a given snapshot

SYNOPSIS
    gcloud alpha pubsub subscriptions seek SUBSCRIPTION
        (--snapshot=SNAPSHOT | --time=TIME)
        [--snapshot-project=SNAPSHOT_PROJECT] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pubsub subscriptions seek` | `SUBSCRIPTION` | POSITIONAL ARGUMENTS | ID of the subscription or fully qualified identifier for the subscription. |
| `gcloud pubsub subscriptions seek` | `--snapshot=SNAPSHOT` | REQUIRED FLAGS | The name of the snapshot. |
| `gcloud pubsub subscriptions seek` | `--time=TIME` | REQUIRED FLAGS | The time to seek to. |
| `gcloud pubsub subscriptions seek` | `--snapshot-project=SNAPSHOT_PROJECT` | OPTIONAL FLAGS | The name of the project the snapshot belongs to (if seeking to a snapshot). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud pubsub subscriptions seek` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud pubsub subscriptions seek`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/seek (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
