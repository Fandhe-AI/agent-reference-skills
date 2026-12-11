---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app-lifecycle-manager/flags/attributes
---

# gcloud app-lifecycle-manager flags attributes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta app-lifecycle-manager flags attributes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app-lifecycle-manager flags attributes create - create a Flag
        Attribute

SYNOPSIS
    gcloud beta app-lifecycle-manager flags attributes create
        (FLAG_ATTRIBUTE : --location=LOCATION)
        --attribute-value-type=ATTRIBUTE_VALUE_TYPE --key=KEY
        [--annotations=[ANNOTATIONS,...]] [--labels=[LABELS,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a string attribute for user IDs in the global location, run:

        $ gcloud beta app-lifecycle-manager flags attributes create \
          user-id-attr --key=userID --attribute-value-type=string \
          --location=global \
          --project=PROJECT_ID
```

### gcloud beta app-lifecycle-manager flags attributes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app-lifecycle-manager flags attributes delete - delete Flag
        Attribute

SYNOPSIS
    gcloud beta app-lifecycle-manager flags attributes delete
        (FLAG_ATTRIBUTE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a Flag Attribute named user-id-attr in the global location, run:

        $ gcloud beta app-lifecycle-manager flags attributes delete \
          user-id-attr --location=global \
          --project=PROJECT_ID

    To delete a Flag Attribute using a fully qualified resource name (useful
    for automation), run:

        $ gcloud beta app-lifecycle-manager flags attributes delete \
          projects/PROJECT_ID/locations/global/flagAttributes/user-id-attr
```

### gcloud beta app-lifecycle-manager flags attributes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app-lifecycle-manager flags attributes describe - describe Flag
        Attribute

SYNOPSIS
    gcloud beta app-lifecycle-manager flags attributes describe
        (FLAG_ATTRIBUTE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Flag Attribute named user-id-attr in the global location,
    run:

        $ gcloud beta app-lifecycle-manager flags attributes describe \
          user-id-attr --location=global \
          --project=PROJECT_ID

    To describe a Flag Attribute using its fully qualified resource name, run:

        $ gcloud beta app-lifecycle-manager flags attributes describe \
          projects/PROJECT_ID/locations/global/flagAttributes/user-id-attr

    To inspect the attribute configuration in JSON format for automated
    auditing, run:

        $ gcloud beta app-lifecycle-manager flags attributes describe \
          user-id-attr --location=global --format=json \
          --project=PROJECT_ID
```

### gcloud beta app-lifecycle-manager flags attributes list

```text
NAME
    gcloud beta app-lifecycle-manager flags attributes list - list Flags
        Attributes

SYNOPSIS
    gcloud beta app-lifecycle-manager flags attributes list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all Flag Attributes across all locations in the current project,
    run:

        $ gcloud beta app-lifecycle-manager flags attributes list

    To list Flag Attributes for a specific location (e.g., global), run:

        $ gcloud beta app-lifecycle-manager flags attributes list \
          --location=global

    To find a specific attribute by its key (e.g., userID), run:

        $ gcloud beta app-lifecycle-manager flags attributes list \
          --filter="key:userID"

    To get the full resource URIs for use in a flag's evaluation-spec JSON,
    run:

        $ gcloud beta app-lifecycle-manager flags attributes list \
          --location=global --uri

    To list attributes and output in JSON format for automation/scripting, run:

        $ gcloud beta app-lifecycle-manager flags attributes list \
          --format=json
```

### gcloud beta app-lifecycle-manager flags attributes update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FLAG_ATTRIBUTE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app-lifecycle-manager flags attributes update - update Flag
        Attribute

SYNOPSIS
    gcloud beta app-lifecycle-manager flags attributes update
        (FLAG_ATTRIBUTE : --location=LOCATION)
        [--annotations=[ANNOTATIONS,...]
          | --update-annotations=[UPDATE_ANNOTATIONS,...] --clear-annotations
          | --remove-annotations=REMOVE_ANNOTATIONS]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update labels and annotations for a flag attribute, run:

        $ gcloud beta app-lifecycle-manager flags attributes update \
          FLAG_ATTRIBUTE_ID --location=global --labels=env=prod \
          --annotations=ticket=123 \
          --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta app-lifecycle-manager flags attributes create` | `FLAG_ATTRIBUTE` | POSITIONAL ARGUMENTS | ID of the flagAttribute or fully qualified identifier for the flagAttribute. |
| `gcloud beta app-lifecycle-manager flags attributes create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud beta app-lifecycle-manager flags attributes create` | `--attribute-value-type=ATTRIBUTE_VALUE_TYPE` | REQUIRED FLAGS | The type of the flag attribute's value, e.g. STRING (required). |
| `gcloud beta app-lifecycle-manager flags attributes create` | `--key=KEY` | REQUIRED FLAGS | The key of the flag attribute used in the evaluation context. |
| `gcloud beta app-lifecycle-manager flags attributes create` | `--annotations=[ANNOTATIONS,...]` | OPTIONAL FLAGS | Unstructured key-value map stored with a resource that may be set by external tools to store and retrieve arbitrary metadata. |
| `gcloud beta app-lifecycle-manager flags attributes create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | The labels on the resource, which can be used for categorization. |
| `gcloud beta app-lifecycle-manager flags attributes delete` | `FLAG_ATTRIBUTE` | POSITIONAL ARGUMENTS | ID of the flagAttribute or fully qualified identifier for the flagAttribute. |
| `gcloud beta app-lifecycle-manager flags attributes delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud beta app-lifecycle-manager flags attributes describe` | `FLAG_ATTRIBUTE` | POSITIONAL ARGUMENTS | ID of the flagAttribute or fully qualified identifier for the flagAttribute. |
| `gcloud beta app-lifecycle-manager flags attributes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud beta app-lifecycle-manager flags attributes list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta app-lifecycle-manager flags attributes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta app-lifecycle-manager flags attributes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta app-lifecycle-manager flags attributes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta app-lifecycle-manager flags attributes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta app-lifecycle-manager flags attributes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta app-lifecycle-manager flags attributes update` | `FLAG_ATTRIBUTE` | POSITIONAL ARGUMENTS | ID of the flagAttribute or fully qualified identifier for the flagAttribute. |
| `gcloud beta app-lifecycle-manager flags attributes update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud beta app-lifecycle-manager flags attributes update` | `--annotations=[ANNOTATIONS,...]` | FLAGS | Set annotations to new value. |
| `gcloud beta app-lifecycle-manager flags attributes update` | `--update-annotations=[UPDATE_ANNOTATIONS,...]` | FLAGS | Update annotations value or add key value pair. |
| `gcloud beta app-lifecycle-manager flags attributes update` | `--clear-annotations` | FLAGS | Clear annotations value and set to empty map. |
| `gcloud beta app-lifecycle-manager flags attributes update` | `--remove-annotations=REMOVE_ANNOTATIONS` | FLAGS | Remove existing value from map annotations. |
| `gcloud beta app-lifecycle-manager flags attributes update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud beta app-lifecycle-manager flags attributes update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud beta app-lifecycle-manager flags attributes update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud beta app-lifecycle-manager flags attributes update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`FLAG_ATTRIBUTE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app-lifecycle-manager/flags/attributes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
