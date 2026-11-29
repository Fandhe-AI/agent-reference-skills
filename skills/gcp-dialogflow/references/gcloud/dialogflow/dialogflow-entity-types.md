---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/entity-types
---

# gcloud dialogflow entity-types

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha dialogflow entity-types create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow entity-types create - create a Dialogflow entity
        type for the agent of the current project

SYNOPSIS
    gcloud alpha dialogflow entity-types create --display-name=DISPLAY_NAME
        [--auto-expand] [--entities=ENTITIES] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an entity type with a display name and entities:

        $ gcloud alpha dialogflow entity-types create \
            --display-name="color" --entities=red,blue \
            --project=PROJECT_ID
```

### gcloud alpha dialogflow entity-types delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow entity-types delete - delete a Dialogflow entity
        type

SYNOPSIS
    gcloud alpha dialogflow entity-types delete ENTITY_TYPE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an entity type:

        $ gcloud alpha dialogflow entity-types delete \
            12345678-1234-1234-1234-1234567890ab \
            --project=PROJECT_ID
```

### gcloud alpha dialogflow entity-types describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow entity-types describe - describe a Dialogflow
        entity type

SYNOPSIS
    gcloud alpha dialogflow entity-types describe ENTITY_TYPE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an entity type:

        $ gcloud alpha dialogflow entity-types describe \
            12345678-1234-1234-1234-1234567890ab \
            --project=PROJECT_ID
```

### gcloud alpha dialogflow entity-types list

```text
NAME
    gcloud alpha dialogflow entity-types list - list all Dialogflow entity
        types for the agent of the current project

SYNOPSIS
    gcloud alpha dialogflow entity-types list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all intents for the current project:

        $ gcloud alpha dialogflow entity-types list
```

### gcloud alpha dialogflow entity-types update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the `update` example passes the required `ENTITY_TYPE` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dialogflow entity-types update - update a Dialogflow entity
        type

SYNOPSIS
    gcloud alpha dialogflow entity-types update ENTITY_TYPE [--auto-expand]
        [--display-name=DISPLAY_NAME]
        [--add-entities=ADD_ENTITIES --clear-entities
          | --remove-entities=[REMOVE_ENTITIES,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the display name of an entity type:

        $ gcloud alpha dialogflow entity-types update ENTITY_TYPE --display-name="color" \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha dialogflow entity-types create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | A human readable name for the entity type. |
| `gcloud alpha dialogflow entity-types create` | `--auto-expand` | OPTIONAL FLAGS | Whether or not the entity type can be automatically expanded to idenitify entities not explicitly included. |
| `gcloud alpha dialogflow entity-types create` | `--entities=ENTITIES` | OPTIONAL FLAGS | Comma separated list of entities, or a map of entities to synonyms. |
| `gcloud alpha dialogflow entity-types delete` | `ENTITY_TYPE` | POSITIONAL ARGUMENTS | ID of the entityType or fully qualified identifier for the entityType. |
| `gcloud alpha dialogflow entity-types describe` | `ENTITY_TYPE` | POSITIONAL ARGUMENTS | ID of the entityType or fully qualified identifier for the entityType. |
| `gcloud alpha dialogflow entity-types list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha dialogflow entity-types list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha dialogflow entity-types list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha dialogflow entity-types list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha dialogflow entity-types list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha dialogflow entity-types update` | `ENTITY_TYPE` | POSITIONAL ARGUMENTS | ID of the entityType or fully qualified identifier for the entityType. |
| `gcloud alpha dialogflow entity-types update` | `--auto-expand` | FLAGS | Whether or not the entity type can be automatically expanded to idenitify entities not explicitly included. |
| `gcloud alpha dialogflow entity-types update` | `--display-name=DISPLAY_NAME` | FLAGS | A human readable name for the entity type. |
| `gcloud alpha dialogflow entity-types update` | `--add-entities=ADD_ENTITIES` | FLAGS | Comma separated list of entities, or a map of entities to synonyms, to be added to existing list of entities. |
| `gcloud alpha dialogflow entity-types update` | `--clear-entities` | FLAGS | If true, remove all existing entities. |
| `gcloud alpha dialogflow entity-types update` | `--remove-entities=[REMOVE_ENTITIES,...]` | FLAGS | A comma separated list of entities to be removed. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the example of `gcloud alpha dialogflow entity-types update` in `gcloud help` is `gcloud alpha dialogflow entity-types update --display-name="color"`, but the SYNOPSIS requires the positional `ENTITY_TYPE` ("This must be specified."), and gcloud 593.0.0 rejects the example ("argument ENTITY_TYPE: Must be specified."). This page adds the `ENTITY_TYPE` placeholder (Adapted; replace it with the ID of the entity type).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/entity-types (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
