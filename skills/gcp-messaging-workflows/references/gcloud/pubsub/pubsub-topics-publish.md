---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/topics/publish
---

# gcloud pubsub topics publish

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pubsub topics publish

Adapted (not in the official docs): in this help text, the `publish` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub topics publish - publishes a message to the specified topic

SYNOPSIS
    gcloud pubsub topics publish TOPIC [--attribute=[ATTRIBUTE,...]]
        [--message=MESSAGE] [--ordering-key=ORDERING_KEY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Publishes a message to the specified topic name for testing and
    troubleshooting. Use with caution: all associated subscribers must be able
    to consume and acknowledge any message you publish, otherwise the system
    will continuously re-attempt delivery of the bad message for 7 days.

EXAMPLES
    To publish messages in a batch to a specific Cloud Pub/Sub topic, run:

        $ gcloud pubsub topics publish mytopic --message="Hello World!" \
            --attribute=KEY1=VAL1,KEY2=VAL2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Topic resource - Name of the topic to publish messages to. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument topic on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TOPIC
          ID of the topic or fully qualified identifier for the topic.

          To set the topic attribute:
          + provide the argument topic on the command line.

FLAGS
     --attribute=[ATTRIBUTE,...]
        Comma-separated list of attributes. Each ATTRIBUTE has the form
        name="value". You can specify up to 100 attributes.

     --message=MESSAGE
        The body of the message to publish to the given topic name. Information
        on message formatting and size limits can be found at:
        https://cloud.google.com/pubsub/docs/publisher#publish

     --ordering-key=ORDERING_KEY
        The key for ordering delivery to subscribers. All messages with the
        same ordering key are sent to subscribers in the order that Pub/Sub
        receives them.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub topics publish

        $ gcloud beta pubsub topics publish
```

### gcloud beta pubsub topics publish

```text
NAME
    gcloud beta pubsub topics publish - publishes a message to the specified
        topic

SYNOPSIS
    gcloud beta pubsub topics publish TOPIC [MESSAGE_BODY]
        [--attribute=[ATTRIBUTE,...]] [--message=MESSAGE]
        [--ordering-key=ORDERING_KEY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub topics publish

```text
NAME
    gcloud alpha pubsub topics publish - publishes a message to the specified
        topic

SYNOPSIS
    gcloud alpha pubsub topics publish TOPIC [MESSAGE_BODY]
        [--attribute=[ATTRIBUTE,...]] [--message=MESSAGE]
        [--ordering-key=ORDERING_KEY] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pubsub topics publish` | `TOPIC` | POSITIONAL ARGUMENTS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud pubsub topics publish` | `--attribute=[ATTRIBUTE,...]` | FLAGS | Comma-separated list of attributes. |
| `gcloud pubsub topics publish` | `--message=MESSAGE` | FLAGS | The body of the message to publish to the given topic name. |
| `gcloud pubsub topics publish` | `--ordering-key=ORDERING_KEY` | FLAGS | The key for ordering delivery to subscribers. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `publish` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/topics/publish (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
