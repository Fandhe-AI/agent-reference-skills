---
source: https://docs.cloud.google.com/sdk/gcloud/reference/source/project-configs
---

# gcloud source project-configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud source project-configs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source project-configs describe - show details about the
        configuration of a project

SYNOPSIS
    gcloud source project-configs describe [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about the configuration of a project.

EXAMPLES
    To show the current configuration of the current project run:

        $ gcloud source project-configs describe \
            --project=PROJECT_ID

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the sourcerepo/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/source-repositories/docs

NOTES
    These variants are also available:

        $ gcloud alpha source project-configs describe

        $ gcloud beta source project-configs describe
```

### gcloud source project-configs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source project-configs update - update the Cloud Source Repositories
        configuration of the current project

SYNOPSIS
    gcloud source project-configs update
        (--disable-pushblock | --enable-pushblock
          | --message-format=MESSAGE_FORMAT --service-account=SERVICE_ACCOUNT
          --topic-project=TOPIC_PROJECT --add-topic=ADD_TOPIC
          | --remove-topic=REMOVE_TOPIC | --update-topic=UPDATE_TOPIC)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To enable PushBlock for all repositories under current project, run:

        $ gcloud source project-configs update --enable-pushblock \
            --project=PROJECT_ID

    To associate a Cloud Pub/Sub topic to receive repository update
    notifications, run:

        $ gcloud source project-configs update --add-topic=TOPIC_NAME \
            --service-account=SERVICE_ACCOUNT_EMAIL --message-format=json \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --disable-pushblock
          Disable PushBlock for all repositories under current project.
          PushBlock allows repository owners to block git push transactions
          containing private key data.

       --enable-pushblock
          Enable PushBlock for all repositories under current project.
          PushBlock allows repository owners to block git push transactions
          containing private key data.

       Or at least one of these can be specified:

         Manage Cloud Pub/Sub topics associated with the Cloud project.

         --message-format=MESSAGE_FORMAT
            The format of the message to publish to the topic. MESSAGE_FORMAT
            must be one of: json, protobuf.

         --service-account=SERVICE_ACCOUNT
            Email address of the service account used for publishing Cloud
            Pub/Sub messages. This service account needs to be in the same
            project as the project. When added, the caller needs to have
            iam.serviceAccounts.actAs permission on this service account. If
            unspecified, it defaults to the Compute Engine default service
            account.

         --topic-project=TOPIC_PROJECT
            Cloud project for the topic. If not set, the currently set project
            will be used.

         At most one of these can be specified:

           Topic resource - The Cloud Pub/Sub topic to add to the project. This
           represents a Cloud resource. (NOTE) Some attributes are not given
           arguments in this group but can be set in other ways.

           To set the project attribute:
            o provide the argument --add-topic on the command line with a
              fully specified name;
            o provide the argument --topic-project on the command line;
            o set the property core/project.

           --add-topic=ADD_TOPIC
              ID of the topic or fully qualified identifier for the topic.

              To set the topic attribute:
              o provide the argument --add-topic on the command line.

           Topic resource - The Cloud Pub/Sub topic to remove from the project.
           This represents a Cloud resource. (NOTE) Some attributes are not
           given arguments in this group but can be set in other ways.

           To set the project attribute:
            o provide the argument --remove-topic on the command line with a
              fully specified name;
            o provide the argument --topic-project on the command line;
            o set the property core/project.

           --remove-topic=REMOVE_TOPIC
              ID of the topic or fully qualified identifier for the topic.

              To set the topic attribute:
              o provide the argument --remove-topic on the command line.

           Topic resource - The Cloud Pub/Sub topic to update in the project.
           This represents a Cloud resource. (NOTE) Some attributes are not
           given arguments in this group but can be set in other ways.

           To set the project attribute:
            o provide the argument --update-topic on the command line with a
              fully specified name;
            o provide the argument --topic-project on the command line;
            o set the property core/project.

           --update-topic=UPDATE_TOPIC
              ID of the topic or fully qualified identifier for the topic.

              To set the topic attribute:
              o provide the argument --update-topic on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha source project-configs update

        $ gcloud beta source project-configs update
```

### gcloud beta source project-configs describe

```text
NAME
    gcloud beta source project-configs describe - show details about the
        configuration of a project

SYNOPSIS
    gcloud beta source project-configs describe [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source project-configs update

```text
NAME
    gcloud beta source project-configs update - update the Cloud Source
        Repositories configuration of the current project

SYNOPSIS
    gcloud beta source project-configs update
        (--disable-pushblock | --enable-pushblock
          | --message-format=MESSAGE_FORMAT --service-account=SERVICE_ACCOUNT
          --topic-project=TOPIC_PROJECT --add-topic=ADD_TOPIC
          | --remove-topic=REMOVE_TOPIC | --update-topic=UPDATE_TOPIC)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source project-configs describe

```text
NAME
    gcloud alpha source project-configs describe - show details about the
        configuration of a project

SYNOPSIS
    gcloud alpha source project-configs describe [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source project-configs update

```text
NAME
    gcloud alpha source project-configs update - update the Cloud Source
        Repositories configuration of the current project

SYNOPSIS
    gcloud alpha source project-configs update
        (--disable-pushblock | --enable-pushblock
          | --message-format=MESSAGE_FORMAT --service-account=SERVICE_ACCOUNT
          --topic-project=TOPIC_PROJECT --add-topic=ADD_TOPIC
          | --remove-topic=REMOVE_TOPIC | --update-topic=UPDATE_TOPIC)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud source project-configs update` | `--disable-pushblock` | REQUIRED FLAGS | Disable PushBlock for all repositories under current project. |
| `gcloud source project-configs update` | `--enable-pushblock` | REQUIRED FLAGS | Enable PushBlock for all repositories under current project. |
| `gcloud source project-configs update` | `--message-format=MESSAGE_FORMAT` | REQUIRED FLAGS | The format of the message to publish to the topic. |
| `gcloud source project-configs update` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | Email address of the service account used for publishing Cloud Pub/Sub messages. |
| `gcloud source project-configs update` | `--topic-project=TOPIC_PROJECT` | REQUIRED FLAGS | Cloud project for the topic. |
| `gcloud source project-configs update` | `--add-topic=ADD_TOPIC` | REQUIRED FLAGS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud source project-configs update` | `--remove-topic=REMOVE_TOPIC` | REQUIRED FLAGS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud source project-configs update` | `--update-topic=UPDATE_TOPIC` | REQUIRED FLAGS | ID of the topic or fully qualified identifier for the topic. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (End of Sale): the Cloud Source Repositories documentation says "Effective June 17, 2024, Cloud Source Repositories isn't available to new customers. If your organization hasn't previously used Cloud Source Repositories, you can't enable the API or use Cloud Source Repositories." and "Cloud Source Repositories is End of Sale. In preparation for the deprecation of this service, this page outlines migration options for multiple use cases. A shutdown date will be communicated at least one year before the shutdown occurs to provide time for you to successfully migrate to an alternative product." (https://docs.cloud.google.com/source-repositories/docs/enable-disable-cloud-source-repositories, https://docs.cloud.google.com/source-repositories/docs/migration-guides, retrieved 2026-11-19). Migration to Secure Source Manager is covered in the `secure-source-manager` category.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/source/project-configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
