---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/message-transforms
---

# gcloud pubsub message-transforms

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pubsub message-transforms test

```text
NAME
    gcloud pubsub message-transforms test - tests message transforms against a
        given message

SYNOPSIS
    gcloud pubsub message-transforms test
        (--attribute=[ATTRIBUTE,...] --message=MESSAGE)
        (--message-transforms-file=MESSAGE_TRANSFORMS_FILE
          | --subscription=SUBSCRIPTION
          | [--topic=TOPIC : --topic-project=TOPIC_PROJECT])
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Tests message transforms against a given message.

REQUIRED FLAGS
     Message to test the message transforms against.

     At least one of these must be specified:

       --attribute=[ATTRIBUTE,...]
          Comma-separated list of attributes to attach to the message. Each
          ATTRIBUTE has the form name="value". You can specify up to 100
          attributes.

       --message=MESSAGE
          Message body to test the message transforms against.

     Exactly one of these must be specified:

       --message-transforms-file=MESSAGE_TRANSFORMS_FILE
          Path to YAML or JSON file containing message transforms.

       Or at least one of these can be specified:

         Subscription resource - Name of the subscription from which the
         message transforms are taken to be applied to the message. This
         represents a Cloud resource. (NOTE) Some attributes are not given
         arguments in this group but can be set in other ways.

         To set the project attribute:
          - provide the argument --subscription on the command line with a
            fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         --subscription=SUBSCRIPTION
            ID of the subscription or fully qualified identifier for the
            subscription.

            To set the subscription attribute:
            - provide the argument --subscription on the command line.

       Or at least one of these can be specified:

         Topic resource - Name of the topic from which the message transforms
         are taken to be applied to the message. The arguments in this group
         can be used to specify the attributes of this resource.

         --topic=TOPIC
            ID of the topic or fully qualified identifier for the topic.

            To set the topic attribute:
            - provide the argument --topic on the command line.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --topic-project=TOPIC_PROJECT
            Project ID of the Google Cloud project for the topic.

            To set the project attribute:
            - provide the argument --topic on the command line with a fully
              specified name;
            - provide the argument --topic-project on the command line;
            - provide the argument --project on the command line;
            - set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub message-transforms test

        $ gcloud beta pubsub message-transforms test
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--message-transforms-file=MESSAGE_TRANSFORMS_FILE`); for each group of which at least one is required it uses the first flag (`--attribute=[ATTRIBUTE,...]`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud pubsub message-transforms test \
    --attribute=ATTRIBUTE \
    --message-transforms-file=MESSAGE_TRANSFORMS_FILE \
    --project=PROJECT_ID
```

### gcloud pubsub message-transforms validate

```text
NAME
    gcloud pubsub message-transforms validate - validates a message transform

SYNOPSIS
    gcloud pubsub message-transforms validate
        --message-transform-file=MESSAGE_TRANSFORM_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Validates a message transform.

REQUIRED FLAGS
     --message-transform-file=MESSAGE_TRANSFORM_FILE
        Path to YAML or JSON file containing a message transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub message-transforms validate

        $ gcloud beta pubsub message-transforms validate
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud pubsub message-transforms validate \
    --message-transform-file=MESSAGE_TRANSFORM_FILE \
    --project=PROJECT_ID
```

### gcloud beta pubsub message-transforms test

```text
NAME
    gcloud beta pubsub message-transforms test - tests message transforms
        against a given message

SYNOPSIS
    gcloud beta pubsub message-transforms test
        (--attribute=[ATTRIBUTE,...] --message=MESSAGE)
        (--message-transforms-file=MESSAGE_TRANSFORMS_FILE
          | --subscription=SUBSCRIPTION
          | [--topic=TOPIC : --topic-project=TOPIC_PROJECT])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub message-transforms validate

```text
NAME
    gcloud beta pubsub message-transforms validate - validates a message
        transform

SYNOPSIS
    gcloud beta pubsub message-transforms validate
        --message-transform-file=MESSAGE_TRANSFORM_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub message-transforms test

```text
NAME
    gcloud alpha pubsub message-transforms test - tests message transforms
        against a given message

SYNOPSIS
    gcloud alpha pubsub message-transforms test
        (--attribute=[ATTRIBUTE,...] --message=MESSAGE)
        (--message-transforms-file=MESSAGE_TRANSFORMS_FILE
          | --subscription=SUBSCRIPTION
          | [--topic=TOPIC : --topic-project=TOPIC_PROJECT])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub message-transforms validate

```text
NAME
    gcloud alpha pubsub message-transforms validate - validates a message
        transform

SYNOPSIS
    gcloud alpha pubsub message-transforms validate
        --message-transform-file=MESSAGE_TRANSFORM_FILE [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pubsub message-transforms test` | `--attribute=[ATTRIBUTE,...]` | REQUIRED FLAGS | Comma-separated list of attributes to attach to the message. |
| `gcloud pubsub message-transforms test` | `--message=MESSAGE` | REQUIRED FLAGS | Message body to test the message transforms against. |
| `gcloud pubsub message-transforms test` | `--message-transforms-file=MESSAGE_TRANSFORMS_FILE` | REQUIRED FLAGS | Path to YAML or JSON file containing message transforms. |
| `gcloud pubsub message-transforms test` | `--subscription=SUBSCRIPTION` | REQUIRED FLAGS | ID of the subscription or fully qualified identifier for the subscription. |
| `gcloud pubsub message-transforms test` | `--topic=TOPIC` | REQUIRED FLAGS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud pubsub message-transforms test` | `--topic-project=TOPIC_PROJECT` | REQUIRED FLAGS | Project ID of the Google Cloud project for the topic. |
| `gcloud pubsub message-transforms validate` | `--message-transform-file=MESSAGE_TRANSFORM_FILE` | REQUIRED FLAGS | Path to YAML or JSON file containing a message transform. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud pubsub message-transforms test` / `gcloud pubsub message-transforms validate` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud pubsub message-transforms test`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/message-transforms (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
