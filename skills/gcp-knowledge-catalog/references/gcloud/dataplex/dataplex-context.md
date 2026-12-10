---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/context
---

# gcloud dataplex context

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex context lookup

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex context lookup - looks up metadata that can be used as
        context by agents

SYNOPSIS
    gcloud dataplex context lookup --resources=[RESOURCES,...]
        [--all-schema-fields] [--context-format=CONTEXT_FORMAT; default="yaml"]
        [--location=LOCATION] [--options=OPTIONS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Looks up metadata that can be used as context by agents.

    Fetches detailed contextual metadata for the specified data assets. Data
    assets can be identified by their Dataplex entry name. The returned context
    can include schema, descriptions, business annotations, data quality
    insights, and relationships, structured for application use. This output is
    particularly useful for providing grounding to Large Language Models
    (LLMs), enabling more accurate and context-aware interactions with your
    data.

EXAMPLES
    To look up Dataplex Context for BigQuery tables 'table1' and 'table2' in
    dataset 'my-dataset' within project 'test-dataplex' in location
    'us-central1', run:

        $ gcloud dataplex context lookup --location=us-central1 \
          --project=test-dataplex --resources=resource1,resource2

    To look up context using Dataplex entry names:

        $ gcloud dataplex context lookup --location=us-central1 \
          --project=test-dataplex \
          --resources=projects/test-dataplex/locations/us-central1/entryGroups/my-group/entries/my-entry

    To look up context using the default project and location from your gcloud
    configuration:

        $ gcloud dataplex context lookup --resources=resource1,resource2

REQUIRED FLAGS
     --resources=[RESOURCES,...]
        The identifier describing the resource, for example:
        projects/{project}/locations/{location}/entryGroups/{entry_group}/entries/{entry}

OPTIONAL FLAGS
     --all-schema-fields
        Includes all schema fields in the context.

     --context-format=CONTEXT_FORMAT; default="yaml"
        The output format of the command. CONTEXT_FORMAT must be one of: json,
        xml, yaml.

     Location resource - The Dataplex location for the context lookup. If not
     specified, the location will be taken from the dataplex/location property
     in your gcloud configuration. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property dataplex/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property dataplex/location.

     --options=OPTIONS
        Additional options for the command. This can be provided as a JSON
        string. Example: --options='{"key": "value"}'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex context lookup
```

### gcloud alpha dataplex context lookup

```text
NAME
    gcloud alpha dataplex context lookup - looks up metadata that can be used
        as context by agents

SYNOPSIS
    gcloud alpha dataplex context lookup --resources=[RESOURCES,...]
        [--all-schema-fields] [--context-format=CONTEXT_FORMAT; default="yaml"]
        [--location=LOCATION] [--options=OPTIONS] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex context lookup` | `--resources=[RESOURCES,...]` | REQUIRED FLAGS | The identifier describing the resource, for example: projects/{project}/locations/{location}/entryGroups/{entry\_group}/entries/{entry} |
| `gcloud dataplex context lookup` | `--all-schema-fields` | OPTIONAL FLAGS | Includes all schema fields in the context. |
| `gcloud dataplex context lookup` | `--context-format=CONTEXT_FORMAT` | OPTIONAL FLAGS | The output format of the command. Default: "yaml". |
| `gcloud dataplex context lookup` | `--location=LOCATION` | OPTIONAL FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud dataplex context lookup` | `--options=OPTIONS` | OPTIONAL FLAGS | Additional options for the command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/context (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
