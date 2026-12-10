---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dataplex/entry-links
---

# gcloud dataplex entry-links

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha dataplex entry-links create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENTRY_GROUP_ID`), also in the entry_references.yaml example, which starts on its own line after its heading; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dataplex entry-links create - create a Dataplex Entry Link

SYNOPSIS
    gcloud alpha dataplex entry-links create
        (ENTRY_LINK : --entry-group=ENTRY_GROUP --location=LOCATION)
        --entry-link-type=ENTRY_LINK_TYPE --entry-references=ENTRY_REFERENCES
        [--aspects=YAML_OR_JSON_FILE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a Dataplex Entry Link, you need to provide the entry link ID, the
    entry group, the location, the project, the entry link type, and a path to
    a YAML file containing the entry references. The entry references file
    should contain a list of dictionaries, each representing an entry
    reference.

    For example, to create an entry link of entry link type
    'projects/655216118709/locations/global/entryLinkTypes/synonym' named
    'my-entry-link' using entry references from 'entry_references.yaml', run:

        $ gcloud alpha dataplex entry-links create my-entry-link \
        --entry-group=ENTRY_GROUP_ID --location=us-central1 \
        --project=PROJECT_ID \
        --entry-link-type=projects/655216118709/locations/global/entryLinkTypes/synonym \
            --entry-references=path/to/entry_references.yaml

    Example of entry_references.yaml file:

          - name: projects/PROJECT_ID/locations/us-central1/entryGroups/ENTRY_GROUP_ID/entries/my-entry-1
            type: SOURCE
            path: my_path
          - name: projects/PROJECT_ID/locations/us-central1/entryGroups/ENTRY_GROUP_ID/entries/my-entry-2
            type: TARGET
```

### gcloud alpha dataplex entry-links delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and uses `--entry-group` (the flag in the SYNOPSIS) in place of the `--entry_group` that `gcloud help` writes in its example; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dataplex entry-links delete - delete a Dataplex entryLink

SYNOPSIS
    gcloud alpha dataplex entry-links delete
        (ENTRY_LINK : --entry-group=ENTRY_GROUP --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the entryLink 'entryLink1' in the entry group 'entry-group1' in
    the project 'PROJECT_ID' in the location 'us-central1', run:

        $ gcloud alpha dataplex entry-links delete entryLink1 \
            --entry-group=entry-group1 --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha dataplex entry-links describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes), and uses `--entry-group` in the example in place of the `--entry_group` that `gcloud help` writes (the SYNOPSIS below is as `gcloud alpha` prints it); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dataplex entry-links describe - describe a Dataplex entry link

SYNOPSIS
    gcloud alpha dataplex entry-links describe
        (ENTRY_LINK : --entry_group=ENTRY_GROUP --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Dataplex entry entry-link1 within entry group entry-group1 in
    location us-central1, run:

        $ gcloud alpha dataplex entry-links describe entry-link1 \
            --entry-group=entry-group1 --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha dataplex entry-links update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dataplex entry-links update - update a Dataplex Entry Link

SYNOPSIS
    gcloud alpha dataplex entry-links update
        (ENTRY_LINK : --entry-group=ENTRY_GROUP --location=LOCATION)
        [--update-aspects=YAML_OR_JSON_FILE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To add or update aspects from the YAML/JSON file, run:

        $ gcloud alpha dataplex entry-links update entrylink1 \
            --project=PROJECT_ID --location=us-central1 \
            --entry-group=entry-group1 \
            --update-aspects=path-to-a-file-with-aspects.json
```

### gcloud alpha dataplex entry-links update-aspects

Adapted (not in the official docs): in this help text, the `update-aspects` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dataplex entry-links update-aspects - add or update one aspect
        for a Dataplex Entry Link

SYNOPSIS
    gcloud alpha dataplex entry-links update-aspects
        (ENTRY_LINK : --entry-group=ENTRY_GROUP --location=LOCATION)
        --aspects=YAML_OR_JSON_FILE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To add or update an aspect for the Dataplex entry link entrylink1 within
    the entry group entry-group1 in location us-central1 from a YAML/JSON file,
    run:

        $ gcloud alpha dataplex entry-links update-aspects entrylink1 \
            --project=PROJECT_ID --location=us-central1 \
            --entry-group entry-group1 \
            --aspects=path-to-a-file-with-aspect.json
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha dataplex entry-links create` | `ENTRY_LINK` | POSITIONAL ARGUMENTS | ID of the entry link or fully qualified identifier for the entry link. |
| `gcloud alpha dataplex entry-links create` | `--entry-group=ENTRY_GROUP` | POSITIONAL ARGUMENTS | The name of entry link to use. |
| `gcloud alpha dataplex entry-links create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud alpha dataplex entry-links create` | `--entry-link-type=ENTRY_LINK_TYPE` | REQUIRED FLAGS | Required. |
| `gcloud alpha dataplex entry-links create` | `--entry-references=ENTRY_REFERENCES` | REQUIRED FLAGS | Required. |
| `gcloud alpha dataplex entry-links create` | `--aspects=YAML_OR_JSON_FILE` | OPTIONAL FLAGS | Path to a YAML or JSON file containing Aspects to add or update for the EntryLink. |
| `gcloud alpha dataplex entry-links delete` | `ENTRY_LINK` | POSITIONAL ARGUMENTS | ID of the entry link or fully qualified identifier for the entry link. |
| `gcloud alpha dataplex entry-links delete` | `--entry-group=ENTRY_GROUP` | POSITIONAL ARGUMENTS | Entry group containing Dataplex Entries. |
| `gcloud alpha dataplex entry-links delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud alpha dataplex entry-links describe` | `ENTRY_LINK` | POSITIONAL ARGUMENTS | ID of the entry link or fully qualified identifier for the entry link. |
| `gcloud alpha dataplex entry-links describe` | `--entry_group=ENTRY_GROUP` | POSITIONAL ARGUMENTS | Entry group containing Dataplex Entries. |
| `gcloud alpha dataplex entry-links describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud alpha dataplex entry-links update` | `ENTRY_LINK` | POSITIONAL ARGUMENTS | ID of the entry link or fully qualified identifier for the entry link. |
| `gcloud alpha dataplex entry-links update` | `--entry-group=ENTRY_GROUP` | POSITIONAL ARGUMENTS | The name of entry link to use. |
| `gcloud alpha dataplex entry-links update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud alpha dataplex entry-links update` | `--update-aspects=YAML_OR_JSON_FILE` | FLAGS | Path to a YAML or JSON file containing Aspects to add or update for the EntryLink. |
| `gcloud alpha dataplex entry-links update-aspects` | `ENTRY_LINK` | POSITIONAL ARGUMENTS | ID of the entry link or fully qualified identifier for the entry link. |
| `gcloud alpha dataplex entry-links update-aspects` | `--entry-group=ENTRY_GROUP` | POSITIONAL ARGUMENTS | The name of entry link to use. |
| `gcloud alpha dataplex entry-links update-aspects` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud alpha dataplex entry-links update-aspects` | `--aspects=YAML_OR_JSON_FILE` | REQUIRED FLAGS | Path to a YAML or JSON file containing Aspects to add or update for the EntryLink. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` / `update-aspects` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ENTRY_GROUP_ID`), also in their descriptions. Examples that omit the `--entry-group` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--entry-group=ENTRY_GROUP`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dataplex/entry-links (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
