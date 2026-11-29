---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/intents
---

# gcloud dialogflow intents

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha dialogflow intents create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow intents create - create a Dialogflow entity type
        for the agent of the current project

SYNOPSIS
    gcloud alpha dialogflow intents create --display-name=DISPLAY_NAME
        [--is-fallback] [--no-ml-enabled] [--other-properties=[KEY=VALUE,...]]
        [--priority=PRIORITY] [--responses=[RESPONSES,...]]
        [--training-phrases=[TRAINING_PHRASES,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an intent with a training phrase and a response:

        $ gcloud alpha dialogflow intents create \
            --display-name="test-intent" --priority=1 \
            --training-phrases="example query" \
            --responses="example response" \
            --project=PROJECT_ID
```

### gcloud alpha dialogflow intents delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow intents delete - delete a Dialogflow intent

SYNOPSIS
    gcloud alpha dialogflow intents delete INTENT [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an intent:

        $ gcloud alpha dialogflow intents delete \
            12345678-1234-1234-1234-1234567890ab \
            --project=PROJECT_ID
```

### gcloud alpha dialogflow intents describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow intents describe - describe a Dialogflow intent

SYNOPSIS
    gcloud alpha dialogflow intents describe INTENT [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an intent:

        $ gcloud alpha dialogflow intents describe \
            12345678-1234-1234-1234-1234567890ab \
            --project=PROJECT_ID
```

### gcloud alpha dialogflow intents list

```text
NAME
    gcloud alpha dialogflow intents list - list all Dialogflow intents for the
        agent of the current project

SYNOPSIS
    gcloud alpha dialogflow intents list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all intents for the current project:

        $ gcloud alpha dialogflow intents list
```

### gcloud alpha dialogflow intents update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow intents update - update a Dialogflow entity type
        for the agent of the current project

SYNOPSIS
    gcloud alpha dialogflow intents update INTENT [--is-fallback]
        [--no-ml-enabled] [--other-properties=[KEY=VALUE,...]]
        [--priority=PRIORITY] [--responses=[RESPONSES,...]]
        [--training-phrases=[TRAINING_PHRASES,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the training phrases of an intent:

        $ gcloud alpha dialogflow intents update \
            12345678-1234-1234-1234-1234567890ab \
            --training-phrases="example query" \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha dialogflow intents create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Human-readable name for the intent. |
| `gcloud alpha dialogflow intents create` | `--is-fallback` | OPTIONAL FLAGS | If true, set this intent as a fallback intent. |
| `gcloud alpha dialogflow intents create` | `--ml-enabled` | OPTIONAL FLAGS | If true, enable machine learning for the intent. |
| `gcloud alpha dialogflow intents create` | `--other-properties=[KEY=VALUE,...]` | OPTIONAL FLAGS | Map containing other properties to set on the intent. |
| `gcloud alpha dialogflow intents create` | `--priority=PRIORITY` | OPTIONAL FLAGS | Priority of the intent. |
| `gcloud alpha dialogflow intents create` | `--responses=[RESPONSES,...]` | OPTIONAL FLAGS | Comma separated list of simple text responses to send to the user. |
| `gcloud alpha dialogflow intents create` | `--training-phrases=[TRAINING_PHRASES,...]` | OPTIONAL FLAGS | List of examples or templates. |
| `gcloud alpha dialogflow intents delete` | `INTENT` | POSITIONAL ARGUMENTS | ID of the intent or fully qualified identifier for the intent. |
| `gcloud alpha dialogflow intents describe` | `INTENT` | POSITIONAL ARGUMENTS | ID of the intent or fully qualified identifier for the intent. |
| `gcloud alpha dialogflow intents list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha dialogflow intents list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha dialogflow intents list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha dialogflow intents list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha dialogflow intents list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha dialogflow intents update` | `INTENT` | POSITIONAL ARGUMENTS | ID of the intent or fully qualified identifier for the intent. |
| `gcloud alpha dialogflow intents update` | `--is-fallback` | FLAGS | If true, set this intent as a fallback intent. |
| `gcloud alpha dialogflow intents update` | `--ml-enabled` | FLAGS | If true, enable machine learning for the intent. |
| `gcloud alpha dialogflow intents update` | `--other-properties=[KEY=VALUE,...]` | FLAGS | Map containing other properties to set on the intent. |
| `gcloud alpha dialogflow intents update` | `--priority=PRIORITY` | FLAGS | Priority of the intent. |
| `gcloud alpha dialogflow intents update` | `--responses=[RESPONSES,...]` | FLAGS | Comma separated list of simple text responses to send to the user. |
| `gcloud alpha dialogflow intents update` | `--training-phrases=[TRAINING_PHRASES,...]` | FLAGS | List of examples or templates. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/intents (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
