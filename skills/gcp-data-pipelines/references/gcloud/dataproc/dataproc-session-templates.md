---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/dataproc/session-templates
---

# gcloud dataproc session-templates

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta dataproc session-templates delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dataproc session-templates delete - delete a session template

SYNOPSIS
    gcloud beta dataproc session-templates delete
        (SESSION_TEMPLATE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command deletes the session template
    example-session-template:

        $ gcloud beta dataproc session-templates delete \
            example-session-template \
            --project=PROJECT_ID \
            --location=LOCATION
```

### gcloud beta dataproc session-templates describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dataproc session-templates describe - describe a session
        template

SYNOPSIS
    gcloud beta dataproc session-templates describe
        (SESSION_TEMPLATE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command prints out the session template
    example-session-template:

        $ gcloud beta dataproc session-templates describe \
            example-session-template \
            --project=PROJECT_ID \
            --location=LOCATION
```

### gcloud beta dataproc session-templates export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dataproc session-templates export - export a session template

SYNOPSIS
    gcloud beta dataproc session-templates export
        (SESSION_TEMPLATE : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command saves the contents of session template
    example-session-template to a file so that it can be imported later:

        $ gcloud beta dataproc session-templates export \
            example-session-template --destination=saved-template.yaml \
            --project=PROJECT_ID \
            --location=LOCATION
```

### gcloud beta dataproc session-templates import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dataproc session-templates import - import a session template

SYNOPSIS
    gcloud beta dataproc session-templates import
        (SESSION_TEMPLATE : --location=LOCATION) [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates or updates the contents of session template
    example-session-template based on a yaml file:

        $ gcloud beta dataproc session-templates import \
            example-session-template --source=saved-template.yaml \
            --project=PROJECT_ID \
            --location=LOCATION
```

### gcloud beta dataproc session-templates list

```text
NAME
    gcloud beta dataproc session-templates list - list session templates

SYNOPSIS
    gcloud beta dataproc session-templates list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command lists all session templates in Dataproc's
    'us-central1' region:

        $ gcloud beta dataproc session-templates list --location=us-central1
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta dataproc session-templates delete` | `SESSION_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the session template or fully qualified identifier for the session template. |
| `gcloud beta dataproc session-templates delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Dataproc location for the session template. |
| `gcloud beta dataproc session-templates describe` | `SESSION_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the session template or fully qualified identifier for the session template. |
| `gcloud beta dataproc session-templates describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Dataproc location for the session template. |
| `gcloud beta dataproc session-templates export` | `SESSION_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the session template or fully qualified identifier for the session template. |
| `gcloud beta dataproc session-templates export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Dataproc location for the session template. |
| `gcloud beta dataproc session-templates export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud beta dataproc session-templates import` | `SESSION_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the session template or fully qualified identifier for the session template. |
| `gcloud beta dataproc session-templates import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Dataproc location for the session template. |
| `gcloud beta dataproc session-templates import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing configuration export data. |
| `gcloud beta dataproc session-templates list` | `--location=LOCATION` | FLAGS | Dataproc location to use. |
| `gcloud beta dataproc session-templates list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta dataproc session-templates list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta dataproc session-templates list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 100. |
| `gcloud beta dataproc session-templates list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta dataproc session-templates list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` / `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/dataproc/session-templates (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
