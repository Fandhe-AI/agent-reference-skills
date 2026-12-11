---
source: https://docs.cloud.google.com/sdk/gcloud/reference/support/support-event-subscriptions
---

# gcloud support support-event-subscriptions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud support support-event-subscriptions create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`ORGANIZATION_ID`, `PROJECT_ID`, `TOPIC_ID`), also in its description, with no `--project`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud support support-event-subscriptions create - create a support event
        subscription

SYNOPSIS
    gcloud support support-event-subscriptions create
        --organization=ORGANIZATION --pub-sub-topic=PUB_SUB_TOPIC
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud support support-event-subscriptions create creates a support event
    subscription for an organization.

EXAMPLES
    To create a support event subscription for organization ORGANIZATION_ID:

        $ gcloud support support-event-subscriptions create \
            --organization=ORGANIZATION_ID \
            --pub-sub-topic=projects/PROJECT_ID/topics/TOPIC_ID

REQUIRED FLAGS
     --organization=ORGANIZATION
        Organization ID for the support event subscription.

     --pub-sub-topic=PUB_SUB_TOPIC
        The name of the Pub/Sub topic to publish notifications to. Format:
        projects/{project}/topics/{topic}

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta support support-event-subscriptions create
```

### gcloud support support-event-subscriptions delete

Adapted (not in the official docs): in this help text, the `gcloud support support-event-subscriptions delete` example adds the arguments that the SYNOPSIS requires (`SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud support support-event-subscriptions delete - delete
        supportEventSubscriptions

SYNOPSIS
    gcloud support support-event-subscriptions delete
        (SUPPORT_EVENT_SUBSCRIPTION : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a supportEventSubscription

EXAMPLES
    To delete the supportEventSubscription, run:

        $ gcloud support support-event-subscriptions delete SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION

POSITIONAL ARGUMENTS
     SupportEventSubscription resource - The name of the support event
     subscription to delete. Format:
     organizations/{organization_id}/supportEventSubscriptions/{subscription_id}
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       SUPPORT_EVENT_SUBSCRIPTION
          ID of the supportEventSubscription or fully qualified identifier for
          the supportEventSubscription.

          To set the support_event_subscription attribute:
          + provide the argument support_event_subscription on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          The organization id of the supportEventSubscription resource.

          To set the organization attribute:
          + provide the argument support_event_subscription on the command
            line with a fully specified name;
          + provide the argument --organization on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudsupport/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/support/docs/apis

NOTES
    This variant is also available:

        $ gcloud beta support support-event-subscriptions delete
```

### gcloud support support-event-subscriptions describe

Adapted (not in the official docs): in this help text, the `gcloud support support-event-subscriptions describe` example adds the arguments that the SYNOPSIS requires (`SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud support support-event-subscriptions describe - describe
        supportEventSubscriptions

SYNOPSIS
    gcloud support support-event-subscriptions describe
        (SUPPORT_EVENT_SUBSCRIPTION : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a supportEventSubscription

EXAMPLES
    To describe the supportEventSubscription, run:

        $ gcloud support support-event-subscriptions describe SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION

POSITIONAL ARGUMENTS
     SupportEventSubscription resource - The name of the support event
     subscription to retrieve. Format:
     organizations/{organization_id}/supportEventSubscriptions/{subscription_id}
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       SUPPORT_EVENT_SUBSCRIPTION
          ID of the supportEventSubscription or fully qualified identifier for
          the supportEventSubscription.

          To set the support_event_subscription attribute:
          + provide the argument support_event_subscription on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          The organization id of the supportEventSubscription resource.

          To set the organization attribute:
          + provide the argument support_event_subscription on the command
            line with a fully specified name;
          + provide the argument --organization on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudsupport/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/support/docs/apis

NOTES
    This variant is also available:

        $ gcloud beta support support-event-subscriptions describe
```

### gcloud support support-event-subscriptions expunge

Adapted (not in the official docs): in this help text, the `gcloud support support-event-subscriptions expunge` example adds the arguments that the SYNOPSIS requires (`SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION`) and its description names the one subscription ("To expunge the supportEventSubscription, run:") instead of "all supportEventSubscriptions"; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud support support-event-subscriptions expunge - expunge
        supportEventSubscriptions

SYNOPSIS
    gcloud support support-event-subscriptions expunge
        (SUPPORT_EVENT_SUBSCRIPTION : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    expunge supportEventSubscriptions

EXAMPLES
    To expunge the supportEventSubscription, run:

        $ gcloud support support-event-subscriptions expunge SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION

POSITIONAL ARGUMENTS
     SupportEventSubscription resource - The name of the support event
     subscription to expunge. Format:
     organizations/{organization_id}/supportEventSubscriptions/{subscription_id}
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       SUPPORT_EVENT_SUBSCRIPTION
          ID of the supportEventSubscription or fully qualified identifier for
          the supportEventSubscription.

          To set the support_event_subscription attribute:
          + provide the argument support_event_subscription on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          The organization id of the supportEventSubscription resource.

          To set the organization attribute:
          + provide the argument support_event_subscription on the command
            line with a fully specified name;
          + provide the argument --organization on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudsupport/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/support/docs/apis

NOTES
    This variant is also available:

        $ gcloud beta support support-event-subscriptions expunge
```

### gcloud support support-event-subscriptions list

Adapted (not in the official docs): in this help text, the `gcloud support support-event-subscriptions list` example adds the arguments that the SYNOPSIS requires (`--organization=ORGANIZATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud support support-event-subscriptions list - list
        supportEventSubscriptions

SYNOPSIS
    gcloud support support-event-subscriptions list --organization=ORGANIZATION
        [--show-deleted] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List supportEventSubscriptions

EXAMPLES
    To list all supportEventSubscriptions, run:

        $ gcloud support support-event-subscriptions list --organization=ORGANIZATION

REQUIRED FLAGS
     Organization resource - The fully qualified name of the Cloud resource to
     list support event subscriptions under. Format:
     organizations/{organization_id} This represents a Cloud resource.

     This must be specified.

       --organization=ORGANIZATION
          ID of the organization or fully qualified identifier for the
          organization.

          To set the organization attribute:
          + provide the argument --organization on the command line.

FLAGS
     --show-deleted
        Whether to show deleted subscriptions. By default, deleted
        subscriptions are not returned.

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

API REFERENCE
    This command uses the cloudsupport/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/support/docs/apis

NOTES
    This variant is also available:

        $ gcloud beta support support-event-subscriptions list
```

### gcloud support support-event-subscriptions undelete

Adapted (not in the official docs): in this help text, the `gcloud support support-event-subscriptions undelete` example adds the arguments that the SYNOPSIS requires (`SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION`) and its description names the one subscription ("To undelete the supportEventSubscription, run:") instead of "all supportEventSubscriptions"; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud support support-event-subscriptions undelete - undelete
        supportEventSubscriptions

SYNOPSIS
    gcloud support support-event-subscriptions undelete
        (SUPPORT_EVENT_SUBSCRIPTION : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    undelete supportEventSubscriptions

EXAMPLES
    To undelete the supportEventSubscription, run:

        $ gcloud support support-event-subscriptions undelete SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION

POSITIONAL ARGUMENTS
     SupportEventSubscription resource - The name of the support event
     subscription to undelete. Format:
     organizations/{organization_id}/supportEventSubscriptions/{subscription_id}
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       SUPPORT_EVENT_SUBSCRIPTION
          ID of the supportEventSubscription or fully qualified identifier for
          the supportEventSubscription.

          To set the support_event_subscription attribute:
          + provide the argument support_event_subscription on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          The organization id of the supportEventSubscription resource.

          To set the organization attribute:
          + provide the argument support_event_subscription on the command
            line with a fully specified name;
          + provide the argument --organization on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudsupport/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/support/docs/apis

NOTES
    This variant is also available:

        $ gcloud beta support support-event-subscriptions undelete
```

### gcloud support support-event-subscriptions update

Adapted (not in the official docs): in this help text, the `gcloud support support-event-subscriptions update` example adds the arguments that the SYNOPSIS requires and a field to change (`SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION --pub-sub-topic=PUB_SUB_TOPIC`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud support support-event-subscriptions update - update
        supportEventSubscriptions

SYNOPSIS
    gcloud support support-event-subscriptions update
        (SUPPORT_EVENT_SUBSCRIPTION : --organization=ORGANIZATION)
        [--pub-sub-topic=PUB_SUB_TOPIC] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a supportEventSubscription

EXAMPLES
    To update the pub sub topic of the supportEventSubscription, run:

        $ gcloud support support-event-subscriptions update SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION --pub-sub-topic=PUB_SUB_TOPIC

POSITIONAL ARGUMENTS
     SupportEventSubscription resource - Identifier. The resource name of the
     support event subscription. The arguments in this group can be used to
     specify the attributes of this resource.

     This must be specified.

       SUPPORT_EVENT_SUBSCRIPTION
          ID of the supportEventSubscription or fully qualified identifier for
          the supportEventSubscription.

          To set the support_event_subscription attribute:
          + provide the argument support_event_subscription on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          The organization id of the supportEventSubscription resource.

          To set the organization attribute:
          + provide the argument support_event_subscription on the command
            line with a fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --pub-sub-topic=PUB_SUB_TOPIC
        The name of the Pub/Sub topic to publish notifications to. Format:
        projects/{project}/topics/{topic}

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudsupport/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/support/docs/apis

NOTES
    This variant is also available:

        $ gcloud beta support support-event-subscriptions update
```

### gcloud beta support support-event-subscriptions create

```text
NAME
    gcloud beta support support-event-subscriptions create - create a support
        event subscription

SYNOPSIS
    gcloud beta support support-event-subscriptions create
        --organization=ORGANIZATION --pub-sub-topic=PUB_SUB_TOPIC
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta support support-event-subscriptions delete

```text
NAME
    gcloud beta support support-event-subscriptions delete - delete
        supportEventSubscriptions

SYNOPSIS
    gcloud beta support support-event-subscriptions delete
        (SUPPORT_EVENT_SUBSCRIPTION : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta support support-event-subscriptions describe

```text
NAME
    gcloud beta support support-event-subscriptions describe - describe
        supportEventSubscriptions

SYNOPSIS
    gcloud beta support support-event-subscriptions describe
        (SUPPORT_EVENT_SUBSCRIPTION : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta support support-event-subscriptions expunge

```text
NAME
    gcloud beta support support-event-subscriptions expunge - expunge
        supportEventSubscriptions

SYNOPSIS
    gcloud beta support support-event-subscriptions expunge
        (SUPPORT_EVENT_SUBSCRIPTION : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta support support-event-subscriptions list

```text
NAME
    gcloud beta support support-event-subscriptions list - list
        supportEventSubscriptions

SYNOPSIS
    gcloud beta support support-event-subscriptions list
        --organization=ORGANIZATION [--show-deleted] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta support support-event-subscriptions undelete

```text
NAME
    gcloud beta support support-event-subscriptions undelete - undelete
        supportEventSubscriptions

SYNOPSIS
    gcloud beta support support-event-subscriptions undelete
        (SUPPORT_EVENT_SUBSCRIPTION : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta support support-event-subscriptions update

```text
NAME
    gcloud beta support support-event-subscriptions update - update
        supportEventSubscriptions

SYNOPSIS
    gcloud beta support support-event-subscriptions update
        (SUPPORT_EVENT_SUBSCRIPTION : --organization=ORGANIZATION)
        [--pub-sub-topic=PUB_SUB_TOPIC] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud support support-event-subscriptions create` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization ID for the support event subscription. |
| `gcloud support support-event-subscriptions create` | `--pub-sub-topic=PUB_SUB_TOPIC` | REQUIRED FLAGS | The name of the Pub/Sub topic to publish notifications to. |
| `gcloud support support-event-subscriptions delete` | `SUPPORT_EVENT_SUBSCRIPTION` | POSITIONAL ARGUMENTS | ID of the supportEventSubscription or fully qualified identifier for the supportEventSubscription. |
| `gcloud support support-event-subscriptions delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the supportEventSubscription resource. |
| `gcloud support support-event-subscriptions describe` | `SUPPORT_EVENT_SUBSCRIPTION` | POSITIONAL ARGUMENTS | ID of the supportEventSubscription or fully qualified identifier for the supportEventSubscription. |
| `gcloud support support-event-subscriptions describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the supportEventSubscription resource. |
| `gcloud support support-event-subscriptions expunge` | `SUPPORT_EVENT_SUBSCRIPTION` | POSITIONAL ARGUMENTS | ID of the supportEventSubscription or fully qualified identifier for the supportEventSubscription. |
| `gcloud support support-event-subscriptions expunge` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the supportEventSubscription resource. |
| `gcloud support support-event-subscriptions list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | ID of the organization or fully qualified identifier for the organization. |
| `gcloud support support-event-subscriptions list` | `--show-deleted` | FLAGS | Whether to show deleted subscriptions. |
| `gcloud support support-event-subscriptions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud support support-event-subscriptions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud support support-event-subscriptions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud support support-event-subscriptions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud support support-event-subscriptions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud support support-event-subscriptions undelete` | `SUPPORT_EVENT_SUBSCRIPTION` | POSITIONAL ARGUMENTS | ID of the supportEventSubscription or fully qualified identifier for the supportEventSubscription. |
| `gcloud support support-event-subscriptions undelete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the supportEventSubscription resource. |
| `gcloud support support-event-subscriptions update` | `SUPPORT_EVENT_SUBSCRIPTION` | POSITIONAL ARGUMENTS | ID of the supportEventSubscription or fully qualified identifier for the supportEventSubscription. |
| `gcloud support support-event-subscriptions update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the supportEventSubscription resource. |
| `gcloud support support-event-subscriptions update` | `--pub-sub-topic=PUB_SUB_TOPIC` | FLAGS | The name of the Pub/Sub topic to publish notifications to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID` (the `create` example names the project only inside the full resource names of its arguments, so `PROJECT_ID` replaces the project in each of those names, `projects/PROJECT_ID/...`, instead). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ORGANIZATION_ID`, `TOPIC_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud support support-event-subscriptions delete` (added: `SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION`); `gcloud support support-event-subscriptions describe` (added: `SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION`); `gcloud support support-event-subscriptions expunge` (added: `SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION`); `gcloud support support-event-subscriptions list` (added: `--organization=ORGANIZATION`); `gcloud support support-event-subscriptions undelete` (added: `SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION`); `gcloud support support-event-subscriptions update` (added: `SUPPORT_EVENT_SUBSCRIPTION --organization=ORGANIZATION --pub-sub-topic=PUB_SUB_TOPIC`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders. Replace them with your values.
- Corrected from the official docs (update example): the `gcloud support support-event-subscriptions update` example names no field to change; the example here adds `--pub-sub-topic=PUB_SUB_TOPIC`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud support support-event-subscriptions update` example in `gcloud help` ("To update the supportEventSubscription, run:") does not match the arguments that the example now passes; this page writes "To update the pub sub topic of the supportEventSubscription, run:" (Adapted).
- Corrected from the official docs (example descriptions): the descriptions of the `gcloud support support-event-subscriptions expunge` and `undelete` examples in `gcloud help` ("To expunge all supportEventSubscriptions, run:" / "To undelete all supportEventSubscriptions, run:") say all subscriptions, but the example passes one `SUPPORT_EVENT_SUBSCRIPTION`; this page writes "To expunge the supportEventSubscription, run:" / "To undelete the supportEventSubscription, run:" (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/support/support-event-subscriptions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
