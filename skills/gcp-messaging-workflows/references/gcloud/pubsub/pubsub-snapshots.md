---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/snapshots
---

# gcloud pubsub snapshots

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pubsub snapshots create

```text
NAME
    gcloud pubsub snapshots create - creates one or more Cloud Pub/Sub
        snapshots

SYNOPSIS
    gcloud pubsub snapshots create SNAPSHOT [SNAPSHOT ...]
        --subscription=SUBSCRIPTION [--labels=[KEY=VALUE,...]]
        [--subscription-project=SUBSCRIPTION_PROJECT] [--tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates one or more Cloud Pub/Sub snapshots.

POSITIONAL ARGUMENTS
     SNAPSHOT [SNAPSHOT ...]
        One or more snapshot names to create.

REQUIRED FLAGS
     --subscription=SUBSCRIPTION
        The subscription whose backlog the snapshot retains. Specifically, the
        created snapshot is guaranteed to retain a) The existing backlog on the
        subscription, i.e., the set of messages in the subscription that are
        unacknowledged upon the successful completion of the create snapshot
        request, b) Any messages published to the subscription's topic
        following the successful creation of the snapshot.

OPTIONAL FLAGS
     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --subscription-project=SUBSCRIPTION_PROJECT
        The name of the project the provided subscription belongs to. If not
        set, it defaults to the currently selected cloud project.

     --tags=[KEY=VALUE,...]
        List of tags KEY=VALUE pairs to bind. Each item must be expressed as
        <tag-key-namespaced-name>=<tag-value-short-name>. Example:
        123/environment=production,123/costCenter=marketing

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub snapshots create

        $ gcloud beta pubsub snapshots create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud pubsub snapshots create SNAPSHOT_ID \
    --subscription=SUBSCRIPTION \
    --project=PROJECT_ID
```

### gcloud pubsub snapshots delete

```text
NAME
    gcloud pubsub snapshots delete - deletes one or more Cloud Pub/Sub
        snapshots

SYNOPSIS
    gcloud pubsub snapshots delete SNAPSHOT [SNAPSHOT ...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes one or more Cloud Pub/Sub snapshots.

POSITIONAL ARGUMENTS
     SNAPSHOT [SNAPSHOT ...]
        One or more snapshot names to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub snapshots delete

        $ gcloud beta pubsub snapshots delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud pubsub snapshots delete SNAPSHOT_ID \
    --project=PROJECT_ID
```

### gcloud pubsub snapshots describe

```text
NAME
    gcloud pubsub snapshots describe - describes a Cloud Pub/Sub snapshot

SYNOPSIS
    gcloud pubsub snapshots describe SNAPSHOT [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a Cloud Pub/Sub snapshot.

POSITIONAL ARGUMENTS
     SNAPSHOT
        snapshot to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub snapshots describe

        $ gcloud beta pubsub snapshots describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud pubsub snapshots describe SNAPSHOT_ID \
    --project=PROJECT_ID
```

### gcloud pubsub snapshots list

```text
NAME
    gcloud pubsub snapshots list - lists all the snapshots in a given project

SYNOPSIS
    gcloud pubsub snapshots list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all the snapshots in a given project.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub snapshots list

        $ gcloud beta pubsub snapshots list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud pubsub snapshots list \
    --project=PROJECT_ID
```

### gcloud beta pubsub snapshots create

```text
NAME
    gcloud beta pubsub snapshots create - creates one or more Cloud Pub/Sub
        snapshots

SYNOPSIS
    gcloud beta pubsub snapshots create SNAPSHOT [SNAPSHOT ...]
        --subscription=SUBSCRIPTION [--labels=[KEY=VALUE,...]]
        [--subscription-project=SUBSCRIPTION_PROJECT] [--tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub snapshots delete

```text
NAME
    gcloud beta pubsub snapshots delete - deletes one or more Cloud Pub/Sub
        snapshots

SYNOPSIS
    gcloud beta pubsub snapshots delete SNAPSHOT [SNAPSHOT ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub snapshots describe

```text
NAME
    gcloud beta pubsub snapshots describe - describes a Cloud Pub/Sub snapshot

SYNOPSIS
    gcloud beta pubsub snapshots describe SNAPSHOT [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub snapshots list

```text
NAME
    gcloud beta pubsub snapshots list - lists all the snapshots in a given
        project

SYNOPSIS
    gcloud beta pubsub snapshots list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub snapshots create

```text
NAME
    gcloud alpha pubsub snapshots create - creates one or more Cloud Pub/Sub
        snapshots

SYNOPSIS
    gcloud alpha pubsub snapshots create SNAPSHOT [SNAPSHOT ...]
        --subscription=SUBSCRIPTION [--labels=[KEY=VALUE,...]]
        [--subscription-project=SUBSCRIPTION_PROJECT] [--tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub snapshots delete

```text
NAME
    gcloud alpha pubsub snapshots delete - deletes one or more Cloud Pub/Sub
        snapshots

SYNOPSIS
    gcloud alpha pubsub snapshots delete SNAPSHOT [SNAPSHOT ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub snapshots describe

```text
NAME
    gcloud alpha pubsub snapshots describe - describes a Cloud Pub/Sub snapshot

SYNOPSIS
    gcloud alpha pubsub snapshots describe SNAPSHOT [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub snapshots list

```text
NAME
    gcloud alpha pubsub snapshots list - lists all the snapshots in a given
        project

SYNOPSIS
    gcloud alpha pubsub snapshots list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pubsub snapshots create` | `SNAPSHOT [SNAPSHOT ...]` | POSITIONAL ARGUMENTS | One or more snapshot names to create. |
| `gcloud pubsub snapshots create` | `--subscription=SUBSCRIPTION` | REQUIRED FLAGS | The subscription whose backlog the snapshot retains. |
| `gcloud pubsub snapshots create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud pubsub snapshots create` | `--subscription-project=SUBSCRIPTION_PROJECT` | OPTIONAL FLAGS | The name of the project the provided subscription belongs to. |
| `gcloud pubsub snapshots create` | `--tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of tags KEY=VALUE pairs to bind. |
| `gcloud pubsub snapshots delete` | `SNAPSHOT [SNAPSHOT ...]` | POSITIONAL ARGUMENTS | One or more snapshot names to delete. |
| `gcloud pubsub snapshots describe` | `SNAPSHOT` | POSITIONAL ARGUMENTS | snapshot to describe. |
| `gcloud pubsub snapshots list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud pubsub snapshots list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud pubsub snapshots list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud pubsub snapshots list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud pubsub snapshots list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud pubsub snapshots create` / `gcloud pubsub snapshots delete` / `gcloud pubsub snapshots describe` / `gcloud pubsub snapshots list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud pubsub snapshots create` / `gcloud pubsub snapshots delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/snapshots (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
