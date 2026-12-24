---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/service-extensions/producer-extensions
---

# gcloud service-extensions producer-extensions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta service-extensions producer-extensions create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ATTACHMENT_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions producer-extensions create - create a
        Producer Extension

SYNOPSIS
    gcloud beta service-extensions producer-extensions create
        (PRODUCER_EXTENSION : --location=LOCATION) --phase=PHASE
        (--extension-settings-service=EXTENSION_SETTINGS_SERVICE
          --extension-settings-supported-events=[EXTENSION_SETTINGS_SUPPORTED_EVENTS,
          ...] : --extension-settings-authority=EXTENSION_SETTINGS_AUTHORITY
          --extension-behavior-request-body-action=EXTENSION_BEHAVIOR_REQUEST_BODY_ACTION --extension-behavior-response-body-action=EXTENSION_BEHAVIOR_RESPONSE_BODY_ACTION)
        [--async] [--description=DESCRIPTION] [--etag=ETAG]
        [--labels=[LABELS,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a producer extension my-producer-extension in location
    us-central1, run:

        $ gcloud beta service-extensions producer-extensions create \
            my-producer-extension --location=us-central1 --phase=AUTHZ \
            --extension-settings-service="https://www.googleapis.com/compute/beta/projects/PROJECT_ID/regions/us-central1/serviceAttachments/SERVICE_ATTACHMENT_ID" --extension-settings-supported-events=REQUEST_HEADERS \
            --project=PROJECT_ID
```

### gcloud beta service-extensions producer-extensions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCER_EXTENSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions producer-extensions delete - delete a
        Producer Extension

SYNOPSIS
    gcloud beta service-extensions producer-extensions delete
        (PRODUCER_EXTENSION : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the producer extension PRODUCER_EXTENSION_ID in location
    us-central1, run:

        $ gcloud beta service-extensions producer-extensions delete \
            PRODUCER_EXTENSION_ID --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta service-extensions producer-extensions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCER_EXTENSION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions producer-extensions describe - get details
        of a Producer Extension

SYNOPSIS
    gcloud beta service-extensions producer-extensions describe
        (PRODUCER_EXTENSION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the producer extension PRODUCER_EXTENSION_ID in location
    us-central1, run:

        $ gcloud beta service-extensions producer-extensions describe \
            PRODUCER_EXTENSION_ID --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta service-extensions producer-extensions list

```text
NAME
    gcloud beta service-extensions producer-extensions list - list Producer
        Extensions

SYNOPSIS
    gcloud beta service-extensions producer-extensions list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all producer extensions in location us-central1, run:

        $ gcloud beta service-extensions producer-extensions list \
            --location=us-central1
```

### gcloud alpha service-extensions producer-extensions create

```text
NAME
    gcloud alpha service-extensions producer-extensions create - create a
        Producer Extension

SYNOPSIS
    gcloud alpha service-extensions producer-extensions create
        (PRODUCER_EXTENSION : --location=LOCATION) --phase=PHASE
        (--extension-settings-service=EXTENSION_SETTINGS_SERVICE
          --extension-settings-supported-events=[EXTENSION_SETTINGS_SUPPORTED_EVENTS,
          ...] : --extension-settings-authority=EXTENSION_SETTINGS_AUTHORITY
          --extension-behavior-request-body-action=EXTENSION_BEHAVIOR_REQUEST_BODY_ACTION --extension-behavior-response-body-action=EXTENSION_BEHAVIOR_RESPONSE_BODY_ACTION)
        [--async] [--description=DESCRIPTION] [--etag=ETAG]
        [--labels=[LABELS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions producer-extensions delete

```text
NAME
    gcloud alpha service-extensions producer-extensions delete - delete a
        Producer Extension

SYNOPSIS
    gcloud alpha service-extensions producer-extensions delete
        (PRODUCER_EXTENSION : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions producer-extensions describe

```text
NAME
    gcloud alpha service-extensions producer-extensions describe - get details
        of a Producer Extension

SYNOPSIS
    gcloud alpha service-extensions producer-extensions describe
        (PRODUCER_EXTENSION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions producer-extensions list

```text
NAME
    gcloud alpha service-extensions producer-extensions list - list Producer
        Extensions

SYNOPSIS
    gcloud alpha service-extensions producer-extensions list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta service-extensions producer-extensions create` | `PRODUCER_EXTENSION` | POSITIONAL ARGUMENTS | ID of the producerExtension or fully qualified identifier for the producerExtension. |
| `gcloud beta service-extensions producer-extensions create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the producerExtension resource. |
| `gcloud beta service-extensions producer-extensions create` | `--phase=PHASE` | REQUIRED FLAGS | The phase in which this ProducerExtension runs. |
| `gcloud beta service-extensions producer-extensions create` | `--extension-settings-service=EXTENSION_SETTINGS_SERVICE` | REQUIRED FLAGS | The URI of the Private Service Connect (PSC) attachment. |
| `gcloud beta service-extensions producer-extensions create` | `--extension-settings-supported-events=[EXTENSION_SETTINGS_SUPPORTED_EVENTS,...]` | REQUIRED FLAGS | The event types supported by the extension. |
| `gcloud beta service-extensions producer-extensions create` | `--extension-settings-authority=EXTENSION_SETTINGS_AUTHORITY` | REQUIRED FLAGS | The :authority header in the request sent to the extension service. |
| `gcloud beta service-extensions producer-extensions create` | `--extension-behavior-request-body-action=EXTENSION_BEHAVIOR_REQUEST_BODY_ACTION` | REQUIRED FLAGS | Specifies how the ProducerExtension acts on the request body event. |
| `gcloud beta service-extensions producer-extensions create` | `--extension-behavior-response-body-action=EXTENSION_BEHAVIOR_RESPONSE_BODY_ACTION` | REQUIRED FLAGS | Specifies how the ProducerExtension acts on the response body event. |
| `gcloud beta service-extensions producer-extensions create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta service-extensions producer-extensions create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A human-readable description of the resource. |
| `gcloud beta service-extensions producer-extensions create` | `--etag=ETAG` | OPTIONAL FLAGS | ETag of the resource. |
| `gcloud beta service-extensions producer-extensions create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Set of labels associated with the ProducerExtension resource. |
| `gcloud beta service-extensions producer-extensions delete` | `PRODUCER_EXTENSION` | POSITIONAL ARGUMENTS | ID of the producerExtension or fully qualified identifier for the producerExtension. |
| `gcloud beta service-extensions producer-extensions delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the producerExtension resource. |
| `gcloud beta service-extensions producer-extensions delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta service-extensions producer-extensions delete` | `--etag=ETAG` | FLAGS | The ETag of the ProducerExtension to delete. |
| `gcloud beta service-extensions producer-extensions describe` | `PRODUCER_EXTENSION` | POSITIONAL ARGUMENTS | ID of the producerExtension or fully qualified identifier for the producerExtension. |
| `gcloud beta service-extensions producer-extensions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the producerExtension resource. |
| `gcloud beta service-extensions producer-extensions list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta service-extensions producer-extensions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta service-extensions producer-extensions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta service-extensions producer-extensions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta service-extensions producer-extensions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta service-extensions producer-extensions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PRODUCER_EXTENSION_ID`, `PROJECT_ID`, `SERVICE_ATTACHMENT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/service-extensions/producer-extensions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
