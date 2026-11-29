---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/agent
---

# gcloud dialogflow agent

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha dialogflow agent describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow agent describe - describe the Dialogflow agent of
        the current project

SYNOPSIS
    gcloud alpha dialogflow agent describe [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the agent for the current project:

        $ gcloud alpha dialogflow agent describe \
            --project=PROJECT_ID

    To describe the agent for a given project:

        $ gcloud alpha dialogflow agent describe --project="my-project"
```

### gcloud alpha dialogflow agent export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow agent export - export the Dialogflow agent to a zip
        file

SYNOPSIS
    gcloud alpha dialogflow agent export --destination=DESTINATION [--async]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the agent of the current project to local file path/to/agent.zip:

        $ gcloud alpha dialogflow agent export \
            --destination="path/to/agent.zip" \
            --project=PROJECT_ID

    To export the agent of the current project to agent.zip in Google Storage
    Bucket mybucket:

        $ gcloud alpha dialogflow agent export \
            --destination="gs://mybucket/agent.zip" \
            --project=PROJECT_ID
```

### gcloud alpha dialogflow agent import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow agent import - import a Dialogflow agent from a zip
        file

SYNOPSIS
    gcloud alpha dialogflow agent import --source=SOURCE [--async]
        [--replace-all] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To import local file path/to/agent.zip to the agent of the current project:

        $ gcloud alpha dialogflow agent import --source="path/to/agent.zip" \
            --project=PROJECT_ID

    To import agent.zip in Google Storage Bucket mybucket to the agent of the
    current project:

        $ gcloud alpha dialogflow agent import \
            --source="gs://mybucket/agent.zip" \
            --project=PROJECT_ID

    To import local file path/to/agent.zip to the agent of the current project
    and replace all existing resources in the agent:

        $ gcloud alpha dialogflow agent import \
            --source="path/to/agent.zip" --replace-all \
            --project=PROJECT_ID
```

### gcloud alpha dialogflow agent query

```text
NAME
    gcloud alpha dialogflow agent query - send a text or audio conversational
        query to the agent of the current project

SYNOPSIS
    gcloud alpha dialogflow agent query
        (--query-text=QUERY_TEXT | --audio-encoding=AUDIO_ENCODING
          --query-audio-file=QUERY_AUDIO_FILE --sample-rate=SAMPLE_RATE)
        [--language=LANGUAGE; default="en"]
        [--session=SESSION; default="DEFAULT_SESSION"] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To query the agent of the current project with text:

        $ gcloud alpha dialogflow agent query --query-text="hi"

    To query the agent of the current project with text in session my-session:

        $ gcloud alpha dialogflow agent query --session="my-session" \
            --query-text="hi"

    To query the agent of the current project with audio:

        $ gcloud alpha dialogflow agent query \
            --query-audio-file="path/to/audio_file.wav" \
            --sample-rate="16000" \
            --audio-encoding="AUDIO_ENCODING_LINEAR_16"
```

### gcloud alpha dialogflow agent train

Adapted (not in the official docs): in this help text, the `train` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow agent train - train the Dialogflow agent of the
        current project

SYNOPSIS
    gcloud alpha dialogflow agent train [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To train the agent for the current project:

        $ gcloud alpha dialogflow agent train \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha dialogflow agent export` | `--destination=DESTINATION` | REQUIRED FLAGS | Path to a file or the URI to a Google Cloud Storage to save the agent to. |
| `gcloud alpha dialogflow agent export` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha dialogflow agent import` | `--source=SOURCE` | REQUIRED FLAGS | Path to a file or the URI to a Google Cloud Storage file containing the agent to import. |
| `gcloud alpha dialogflow agent import` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha dialogflow agent import` | `--replace-all` | OPTIONAL FLAGS | If true, replace the current agent version with a new one. |
| `gcloud alpha dialogflow agent query` | `--query-text=QUERY_TEXT` | REQUIRED FLAGS | Conversational query in the form of text. |
| `gcloud alpha dialogflow agent query` | `--audio-encoding=AUDIO_ENCODING` | REQUIRED FLAGS | Encoding of the audio file. |
| `gcloud alpha dialogflow agent query` | `--query-audio-file=QUERY_AUDIO_FILE` | REQUIRED FLAGS | Path to an audio file to use as a conversational query. |
| `gcloud alpha dialogflow agent query` | `--sample-rate=SAMPLE_RATE` | REQUIRED FLAGS | Sample rate of the audio file in Hertz. |
| `gcloud alpha dialogflow agent query` | `--language=LANGUAGE` | OPTIONAL FLAGS | The language code of the query. Default: "en". |
| `gcloud alpha dialogflow agent query` | `--session=SESSION` | OPTIONAL FLAGS | ID of the session to send the query to. Default: "DEFAULT\_SESSION". |
| `gcloud alpha dialogflow agent train` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` / `import` / `train` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/agent (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
