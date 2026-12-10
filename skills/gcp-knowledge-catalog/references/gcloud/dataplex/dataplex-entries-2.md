---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/entries
---

# gcloud dataplex entries (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex entries update-aspects

Adapted (not in the official docs): in this help text, the `update-aspects` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex entries update-aspects - add or update aspects for a
        Dataplex Entry

SYNOPSIS
    gcloud dataplex entries update-aspects
        (ENTRY : --entry-group=ENTRY_GROUP --location=LOCATION)
        --aspects=YAML_OR_JSON_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add or update aspects for a Dataplex Entry.

EXAMPLES
    To add or update aspects for the Dataplex entry entry1 within the entry
    group entry-group1 in location us-central1 from the YAML/JSON file, run:

        $ gcloud dataplex entries update-aspects entry1 \
            --project=PROJECT_ID --location=us-central1 \
            --entry-group entry-group1 \
            --aspects=path-to-a-file-with-aspects.json

POSITIONAL ARGUMENTS
     Entry resource - Arguments and flags that define the Dataplex Entry you
     want to reference. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument entry on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY
          ID of the entry or fully qualified identifier for the entry.

          To set the entry attribute:
          + provide the argument entry on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --entry-group=ENTRY_GROUP
          Entry group containing Dataplex Entries.

          To set the entry-group attribute:
          + provide the argument entry on the command line with a fully
            specified name;
          + provide the argument --entry-group on the command line.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument entry on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

REQUIRED FLAGS
     --aspects=YAML_OR_JSON_FILE
        Path to a YAML or JSON file containing Aspects to add or update.

        When this flag is specified, only Aspects referenced in the file are
        going to be added or updated. Specifying this flag does not remove any
        Aspects from the entry. In other words, specifying this flag will not
        lead to a full replacement of Aspects with a contents of the provided
        file.

        Content of the file contains a map, where keys are in the format
        ASPECT_TYPE@PATH, or just ASPECT_TYPE, if the Aspect is attached to an
        entry itself rather than to a specific column defined in the schema.

        Values in the map represent Aspect's content, which must conform to a
        template defined for a given ASPECT_TYPE. Each Aspect will be replaced
        fully by the provided content. That means data in the Aspect will be
        replaced and not merged with existing contents of that Aspect in the
        Entry.

        ASPECT_TYPE is expected to be in a format
        PROJECT_ID.LOCATION.ASPECT_TYPE_ID.

        PATH can be either empty (which means a 'root' path, such that Aspect
        is attached to the entry itself) or point to a specific column defined
        in the schema. For example: Schema.some_column.

        Example YAML format:

              project-id1.us-central1.my-aspect-type1:
                data:
                  aspectField1: someValue
                  aspectField2: someOtherValue
              project-id2.us-central1.my-aspect-type2@Schema.column1:
                data:
                  aspectField3: someValue3

        Example JSON format:

              {
                "project-id1.us-central1.my-aspect-type1": {
                  "data": {
                    "aspectField1": "someValue",
                    "aspectField2": "someOtherValue"
                  }
                },
                "project-id2.us-central1.my-aspect-type2@Schema.column1": {
                  "data": {
                    "aspectField3": "someValue3"
                  }
                }
              }

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex entries update-aspects
```

### gcloud alpha dataplex entries create

```text
NAME
    gcloud alpha dataplex entries create - create a Dataplex Entry resource

SYNOPSIS
    gcloud alpha dataplex entries create
        (ENTRY : --entry-group=ENTRY_GROUP --location=LOCATION)
        (--entry-type=ENTRY_TYPE : --entry-type-location=ENTRY_TYPE_LOCATION
          --entry-type-project=ENTRY_TYPE_PROJECT)
        [--aspects=YAML_OR_JSON_FILE]
        [--fully-qualified-name=FULLY_QUALIFIED_NAME]
        [--parent-entry=PARENT_ENTRY]
        [--entry-source-ancestors=[ANCESTORS,...]
          --entry-source-create-time=DATE_TIME
          --entry-source-description=DESCRIPTION
          --entry-source-display-name=DISPLAY_NAME
          --entry-source-labels=[KEY=VALUE,...]
          --entry-source-platform=PLATFORM_NAME
          --entry-source-resource=RESOURCE --entry-source-system=SYSTEM_NAME
          --entry-source-update-time=DATE_TIME] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha dataplex entries create ENTRY_ID \
    --entry-group=ENTRY_GROUP \
    --location=LOCATION \
    --entry-type=ENTRY_TYPE \
    --entry-type-location=ENTRY_TYPE_LOCATION \
    --entry-type-project=ENTRY_TYPE_PROJECT \
    --project=PROJECT_ID
```

### gcloud alpha dataplex entries delete

```text
NAME
    gcloud alpha dataplex entries delete - delete a Dataplex entry

SYNOPSIS
    gcloud alpha dataplex entries delete
        (ENTRY : --entry-group=ENTRY_GROUP --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha dataplex entries delete ENTRY_ID \
    --entry-group=ENTRY_GROUP \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha dataplex entries describe

```text
NAME
    gcloud alpha dataplex entries describe - describe a Dataplex entry

SYNOPSIS
    gcloud alpha dataplex entries describe
        (ENTRY : --entry-group=ENTRY_GROUP --location=LOCATION)
        [--aspect-types=[ASPECT_TYPES,...]] [--paths=[PATHS,...]] [--view=VIEW]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha dataplex entries describe ENTRY_ID \
    --entry-group=ENTRY_GROUP \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha dataplex entries list

```text
NAME
    gcloud alpha dataplex entries list - list Dataplex entries

SYNOPSIS
    gcloud alpha dataplex entries list
        (--entry-group=ENTRY_GROUP : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha dataplex entries list \
    --entry-group=ENTRY_GROUP \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha dataplex entries lookup

```text
NAME
    gcloud alpha dataplex entries lookup - lookup a Dataplex entry

SYNOPSIS
    gcloud alpha dataplex entries lookup
        (ENTRY : --entry-group=ENTRY_GROUP --location=LOCATION)
        [--aspect-types=[ASPECT_TYPES,...]] [--paths=[PATHS,...]] [--view=VIEW]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha dataplex entries lookup ENTRY_ID \
    --entry-group=ENTRY_GROUP \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha dataplex entries modify

```text
NAME
    gcloud alpha dataplex entries modify - modify a Dataplex Entry

SYNOPSIS
    gcloud alpha dataplex entries modify
        (ENTRY : --entry-group=ENTRY_GROUP --location=LOCATION)
        [--remove-aspects=[ASPECT_TYPE@PATH,...]]
        [--update-aspects=YAML_OR_JSON_FILE]
        [--clear-fully-qualified-name
          | --fully-qualified-name=FULLY_QUALIFIED_NAME]
        [--entry-source-update-time=DATE_TIME
          : --clear-entry-source-create-time
          | --entry-source-create-time=DATE_TIME
          --clear-entry-source-description
          | --entry-source-description=DESCRIPTION
          --clear-entry-source-display-name
          | --entry-source-display-name=DISPLAY_NAME
          --clear-entry-source-labels
          | --entry-source-labels=[KEY=VALUE,...] --clear-entry-source-platform
          | --entry-source-platform=PLATFORM_NAME --clear-entry-source-resource
          | --entry-source-resource=RESOURCE --clear-entry-source-system
          | --entry-source-system=SYSTEM_NAME] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha dataplex entries modify ENTRY_ID \
    --entry-group=ENTRY_GROUP \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha dataplex entries remove-aspects

```text
NAME
    gcloud alpha dataplex entries remove-aspects - remove aspects from a
        Dataplex Entry

SYNOPSIS
    gcloud alpha dataplex entries remove-aspects
        (ENTRY : --entry-group=ENTRY_GROUP --location=LOCATION)
        --keys=[ASPECT_TYPE@PATH,...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex entries search

```text
NAME
    gcloud alpha dataplex entries search - searches for Dataplex entries

SYNOPSIS
    gcloud alpha dataplex entries search QUERY --project=PROJECT
        [--limit=LIMIT] [--order-by=ORDER_BY] [--page-size=PAGE_SIZE]
        [--scope=SCOPE] [--semantic-search] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders (`QUERY` is the search query string, not a resource ID; the required `--project` is given once, as `--project=PROJECT_ID`).

```bash
gcloud alpha dataplex entries search QUERY \
    --project=PROJECT_ID
```

### gcloud alpha dataplex entries update

```text
NAME
    gcloud alpha dataplex entries update - update a Dataplex Entry

SYNOPSIS
    gcloud alpha dataplex entries update
        (ENTRY : --entry-group=ENTRY_GROUP --location=LOCATION)
        [--remove-aspects=[ASPECT_TYPE@PATH,...]]
        [--update-aspects=YAML_OR_JSON_FILE]
        [--clear-fully-qualified-name
          | --fully-qualified-name=FULLY_QUALIFIED_NAME]
        [--entry-source-update-time=DATE_TIME
          : --clear-entry-source-create-time
          | --entry-source-create-time=DATE_TIME
          --clear-entry-source-description
          | --entry-source-description=DESCRIPTION
          --clear-entry-source-display-name
          | --entry-source-display-name=DISPLAY_NAME
          --clear-entry-source-labels
          | --entry-source-labels=[KEY=VALUE,...] --clear-entry-source-platform
          | --entry-source-platform=PLATFORM_NAME --clear-entry-source-resource
          | --entry-source-resource=RESOURCE --clear-entry-source-system
          | --entry-source-system=SYSTEM_NAME] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--update-aspects=YAML_OR_JSON_FILE`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha dataplex entries update ENTRY_ID \
    --entry-group=ENTRY_GROUP \
    --location=LOCATION \
    --update-aspects=YAML_OR_JSON_FILE \
    --project=PROJECT_ID
```

### gcloud alpha dataplex entries update-aspects

```text
NAME
    gcloud alpha dataplex entries update-aspects - add or update aspects for a
        Dataplex Entry

SYNOPSIS
    gcloud alpha dataplex entries update-aspects
        (ENTRY : --entry-group=ENTRY_GROUP --location=LOCATION)
        --aspects=YAML_OR_JSON_FILE [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex entries update-aspects` | `ENTRY` | POSITIONAL ARGUMENTS | ID of the entry or fully qualified identifier for the entry. |
| `gcloud dataplex entries update-aspects` | `--entry-group=ENTRY_GROUP` | POSITIONAL ARGUMENTS | Entry group containing Dataplex Entries. |
| `gcloud dataplex entries update-aspects` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex entries update-aspects` | `--aspects=YAML_OR_JSON_FILE` | REQUIRED FLAGS | Path to a YAML or JSON file containing Aspects to add or update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha dataplex entries create` / `gcloud alpha dataplex entries delete` / `gcloud alpha dataplex entries describe` / `gcloud alpha dataplex entries list` / `gcloud alpha dataplex entries lookup` / `gcloud alpha dataplex entries modify` / `gcloud alpha dataplex entries search` / `gcloud alpha dataplex entries update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha dataplex entries create` / `gcloud alpha dataplex entries delete` / `gcloud alpha dataplex entries modify` / `gcloud alpha dataplex entries update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud alpha dataplex entries update` also passes `--update-aspects=YAML_OR_JSON_FILE`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update-aspects` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/entries (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
