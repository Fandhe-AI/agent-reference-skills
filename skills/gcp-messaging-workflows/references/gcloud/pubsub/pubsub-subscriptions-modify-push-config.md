---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/modify-push-config
---

# gcloud pubsub subscriptions modify-push-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pubsub subscriptions modify-push-config

```text
NAME
    gcloud pubsub subscriptions modify-push-config - modifies the push
        configuration of a Cloud Pub/Sub subscription

SYNOPSIS
    gcloud pubsub subscriptions modify-push-config SUBSCRIPTION
        --push-endpoint=PUSH_ENDPOINT
        [--push-auth-service-account=SERVICE_ACCOUNT_EMAIL]
        [--push-auth-token-audience=OPTIONAL_AUDIENCE_OVERRIDE]
        [--push-no-wrapper : --push-no-wrapper-write-metadata]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Modifies the push configuration of a Cloud Pub/Sub subscription.

POSITIONAL ARGUMENTS
     Subscription resource - Name of the subscription to modify. This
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
     --push-endpoint=PUSH_ENDPOINT
        A URL to use as the endpoint for this subscription. This will also
        automatically set the subscription type to PUSH.

OPTIONAL FLAGS
     --push-auth-service-account=SERVICE_ACCOUNT_EMAIL
        Service account email used as the identity for the generated Open ID
        Connect token for authenticated push.

     --push-auth-token-audience=OPTIONAL_AUDIENCE_OVERRIDE
        Audience used in the generated Open ID Connect token for authenticated
        push. If not specified, it will be set to the push-endpoint.

     NoWrapper Config Options.

     --push-no-wrapper
        When set, the message data is delivered directly as the HTTP body. Use
        --no-push-no-wrapper to disable this flag.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --push-no-wrapper-write-metadata
        When true, writes the Pub/Sub message metadata to
        x-goog-pubsub-<KEY>:<VAL> headers of the HTTP request. Writes the
        Pub/Sub message attributes to <KEY>:<VAL> headers of the HTTP request.
        Use --no-push-no-wrapper-write-metadata to disable this flag.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub subscriptions modify-push-config

        $ gcloud beta pubsub subscriptions modify-push-config
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud pubsub subscriptions modify-push-config SUBSCRIPTION_ID \
    --push-endpoint=PUSH_ENDPOINT \
    --project=PROJECT_ID
```

### gcloud beta pubsub subscriptions modify-push-config

```text
NAME
    gcloud beta pubsub subscriptions modify-push-config - modifies the push
        configuration of a Cloud Pub/Sub subscription

SYNOPSIS
    gcloud beta pubsub subscriptions modify-push-config SUBSCRIPTION
        --push-endpoint=PUSH_ENDPOINT
        [--push-auth-service-account=SERVICE_ACCOUNT_EMAIL]
        [--push-auth-token-audience=OPTIONAL_AUDIENCE_OVERRIDE]
        [--push-no-wrapper : --push-no-wrapper-write-metadata]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub subscriptions modify-push-config

```text
NAME
    gcloud alpha pubsub subscriptions modify-push-config - modifies the push
        configuration of a Cloud Pub/Sub subscription

SYNOPSIS
    gcloud alpha pubsub subscriptions modify-push-config SUBSCRIPTION
        --push-endpoint=PUSH_ENDPOINT
        [--push-auth-service-account=SERVICE_ACCOUNT_EMAIL]
        [--push-auth-token-audience=OPTIONAL_AUDIENCE_OVERRIDE]
        [--push-no-wrapper : --push-no-wrapper-write-metadata]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pubsub subscriptions modify-push-config` | `SUBSCRIPTION` | POSITIONAL ARGUMENTS | ID of the subscription or fully qualified identifier for the subscription. |
| `gcloud pubsub subscriptions modify-push-config` | `--push-endpoint=PUSH_ENDPOINT` | REQUIRED FLAGS | A URL to use as the endpoint for this subscription. |
| `gcloud pubsub subscriptions modify-push-config` | `--push-auth-service-account=SERVICE_ACCOUNT_EMAIL` | OPTIONAL FLAGS | Service account email used as the identity for the generated Open ID Connect token for authenticated push. |
| `gcloud pubsub subscriptions modify-push-config` | `--push-auth-token-audience=OPTIONAL_AUDIENCE_OVERRIDE` | OPTIONAL FLAGS | Audience used in the generated Open ID Connect token for authenticated push. |
| `gcloud pubsub subscriptions modify-push-config` | `--push-no-wrapper` | OPTIONAL FLAGS | When set, the message data is delivered directly as the HTTP body. |
| `gcloud pubsub subscriptions modify-push-config` | `--push-no-wrapper-write-metadata` | OPTIONAL FLAGS | When true, writes the Pub/Sub message metadata to x-goog-pubsub-\<KEY\>:\<VAL\> headers of the HTTP request. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud pubsub subscriptions modify-push-config` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud pubsub subscriptions modify-push-config`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/modify-push-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
