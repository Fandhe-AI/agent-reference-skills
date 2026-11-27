---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/set-iam-policy
---

# gcloud pubsub subscriptions set-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pubsub subscriptions set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub subscriptions set-iam-policy - set IAM policy for a
        subscription

SYNOPSIS
    gcloud pubsub subscriptions set-iam-policy SUBSCRIPTION POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set the IAM policy for a Cloud Pub/Sub Subscription.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Subscription resource - Name of the subscription to set an IAM policy on.
     This represents a Cloud resource. (NOTE) Some attributes are not given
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

     POLICY_FILE
        JSON or YAML file with the IAM policy

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub subscriptions set-iam-policy

        $ gcloud beta pubsub subscriptions set-iam-policy
```

### gcloud beta pubsub subscriptions set-iam-policy

```text
NAME
    gcloud beta pubsub subscriptions set-iam-policy - set IAM policy for a
        subscription

SYNOPSIS
    gcloud beta pubsub subscriptions set-iam-policy SUBSCRIPTION POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub subscriptions set-iam-policy

```text
NAME
    gcloud alpha pubsub subscriptions set-iam-policy - set the IAM policy for a
        Cloud Pub/Sub Subscription

SYNOPSIS
    gcloud alpha pubsub subscriptions set-iam-policy SUBSCRIPTION POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To see the current policy, use the `get-iam-policy` command of the same group where it exists. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`.
- Text taken verbatim (except the examples marked Adapted (see the Removed line above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Removed line above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/set-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
