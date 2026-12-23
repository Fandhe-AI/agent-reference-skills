---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app-lifecycle-manager/flags/releases
---

# gcloud app-lifecycle-manager flags releases

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta app-lifecycle-manager flags releases create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FLAG_RELEASE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app-lifecycle-manager flags releases create - create Flag
        Release

SYNOPSIS
    gcloud beta app-lifecycle-manager flags releases create FLAG_RELEASE
        --unit-kind=UNIT_KIND [--annotations=[ANNOTATIONS,...]]
        [--labels=[LABELS,...]] [--location=LOCATION]
        [--obsolete-flags=[OBSOLETE_FLAGS,...]]
        [--all-flags | --flag-sets=[FLAG_SETS,...] | --flags=[FLAGS,...]
          | --revisions=[REVISIONS,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a Flag Release for specific flags, run:

        $ gcloud beta app-lifecycle-manager flags releases create \
          FLAG_RELEASE_ID --unit-kind=my-unit-kind --flags=flag-1,flag-2 \
          --location=global \
          --project=PROJECT_ID

    To create a targeted Flag Release for specific flag revisions, run:

        $ gcloud beta app-lifecycle-manager flags releases create \
          FLAG_RELEASE_ID --unit-kind=my-unit-kind --revisions=rev-1,rev-2 \
          --location=global \
          --project=PROJECT_ID

    To create a Flag Release that includes all current flags in a UnitKind,
    run:

        $ gcloud beta app-lifecycle-manager flags releases create \
          full-sync --unit-kind=my-unit-kind --all-flags --location=global \
          --project=PROJECT_ID
```

### gcloud beta app-lifecycle-manager flags releases delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app-lifecycle-manager flags releases delete - delete Flag
        Release

SYNOPSIS
    gcloud beta app-lifecycle-manager flags releases delete
        (FLAG_RELEASE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a Flag Release named 'v1-release' in the 'global' location, run:

        $ gcloud beta app-lifecycle-manager flags releases delete \
          v1-release --location=global \
          --project=PROJECT_ID

    To delete a Flag Release using a fully qualified resource name (useful for
    automation), run:

        $ gcloud beta app-lifecycle-manager flags releases delete \
          projects/PROJECT_ID/locations/global/flagReleases/v1-release
```

### gcloud beta app-lifecycle-manager flags releases describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FLAG_RELEASE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app-lifecycle-manager flags releases describe - describe Flag
        Release

SYNOPSIS
    gcloud beta app-lifecycle-manager flags releases describe
        (FLAG_RELEASE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Flag Release named FLAG_RELEASE_ID in the global location, run:

        $ gcloud beta app-lifecycle-manager flags releases describe \
          FLAG_RELEASE_ID --location=global \
          --project=PROJECT_ID

    To describe a Flag Release using its fully qualified resource name, run:

        $ gcloud beta app-lifecycle-manager flags releases describe \
          projects/PROJECT_ID/locations/global/flagReleases/FLAG_RELEASE_ID

    To inspect the revisions in JSON format for automated auditing or recovery,
    run:

        $ gcloud beta app-lifecycle-manager flags releases describe \
          FLAG_RELEASE_ID --location=global --format=json \
          --project=PROJECT_ID
```

### gcloud beta app-lifecycle-manager flags releases list

```text
NAME
    gcloud beta app-lifecycle-manager flags releases list - list Flag Releases

SYNOPSIS
    gcloud beta app-lifecycle-manager flags releases list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all Flag Releases across all locations in the current project, run:

        $ gcloud beta app-lifecycle-manager flags releases list

    To list Flag Releases for a specific location (typically global; regional
    locations are also supported), run:

        $ gcloud beta app-lifecycle-manager flags releases list \
          --location=global

    To filter releases belonging to a specific UnitKind, run:

        $ gcloud beta app-lifecycle-manager flags releases list \
          --filter="unitKind:my-unit-kind"

    To list releases and output in JSON format for automation/scripting, run:

        $ gcloud beta app-lifecycle-manager flags releases list --format=json
```

### gcloud beta app-lifecycle-manager flags releases update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FLAG_RELEASE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app-lifecycle-manager flags releases update - update a Flag
        Release

SYNOPSIS
    gcloud beta app-lifecycle-manager flags releases update
        (FLAG_RELEASE : --location=LOCATION)
        [--annotations=[ANNOTATIONS,...]
          | --update-annotations=[UPDATE_ANNOTATIONS,...] --clear-annotations
          | --remove-annotations=REMOVE_ANNOTATIONS]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update labels and annotations for a flag release in the global location
    (regional locations are also supported), run:

        $ gcloud beta app-lifecycle-manager flags releases update \
          FLAG_RELEASE_ID --location=global --labels=env=prod \
          --annotations=ticket=123 \
          --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta app-lifecycle-manager flags releases create` | `FLAG_RELEASE` | POSITIONAL ARGUMENTS | ID of the flagRelease or fully qualified identifier for the flagRelease. |
| `gcloud beta app-lifecycle-manager flags releases create` | `--unit-kind=UNIT_KIND` | REQUIRED FLAGS | ID of the unitKind or fully qualified identifier for the unitKind. |
| `gcloud beta app-lifecycle-manager flags releases create` | `--annotations=[ANNOTATIONS,...]` | OPTIONAL FLAGS | Unstructured key-value map stored with a resource that may be set by external tools to store and retrieve arbitrary metadata. |
| `gcloud beta app-lifecycle-manager flags releases create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels on the resource, which can be used for categorization. |
| `gcloud beta app-lifecycle-manager flags releases create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[flag\_release, flags, obsolete-flags, revisions, unit-kind\], provides fallback value for resource location attribute. |
| `gcloud beta app-lifecycle-manager flags releases create` | `--obsolete-flags=[OBSOLETE_FLAGS,...]` | OPTIONAL FLAGS | IDs of the flags or fully qualified identifiers for the flags. |
| `gcloud beta app-lifecycle-manager flags releases create` | `--all-flags` | OPTIONAL FLAGS | All flags in the flag release's unit kind will be included to be rolled out. |
| `gcloud beta app-lifecycle-manager flags releases create` | `--flag-sets=[FLAG_SETS,...]` | OPTIONAL FLAGS | Flag sets to be rolled out. |
| `gcloud beta app-lifecycle-manager flags releases create` | `--flags=[FLAGS,...]` | OPTIONAL FLAGS | IDs of the flags or fully qualified identifiers for the flags. |
| `gcloud beta app-lifecycle-manager flags releases create` | `--revisions=[REVISIONS,...]` | OPTIONAL FLAGS | IDs of the flagRevisions or fully qualified identifiers for the flagRevisions. |
| `gcloud beta app-lifecycle-manager flags releases delete` | `FLAG_RELEASE` | POSITIONAL ARGUMENTS | ID of the flagRelease or fully qualified identifier for the flagRelease. |
| `gcloud beta app-lifecycle-manager flags releases delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud beta app-lifecycle-manager flags releases describe` | `FLAG_RELEASE` | POSITIONAL ARGUMENTS | ID of the flagRelease or fully qualified identifier for the flagRelease. |
| `gcloud beta app-lifecycle-manager flags releases describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud beta app-lifecycle-manager flags releases list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta app-lifecycle-manager flags releases list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta app-lifecycle-manager flags releases list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta app-lifecycle-manager flags releases list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta app-lifecycle-manager flags releases list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta app-lifecycle-manager flags releases list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta app-lifecycle-manager flags releases update` | `FLAG_RELEASE` | POSITIONAL ARGUMENTS | ID of the flagRelease or fully qualified identifier for the flagRelease. |
| `gcloud beta app-lifecycle-manager flags releases update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud beta app-lifecycle-manager flags releases update` | `--annotations=[ANNOTATIONS,...]` | FLAGS | Set annotations to new value. |
| `gcloud beta app-lifecycle-manager flags releases update` | `--update-annotations=[UPDATE_ANNOTATIONS,...]` | FLAGS | Update annotations value or add key value pair. |
| `gcloud beta app-lifecycle-manager flags releases update` | `--clear-annotations` | FLAGS | Clear annotations value and set to empty map. |
| `gcloud beta app-lifecycle-manager flags releases update` | `--remove-annotations=REMOVE_ANNOTATIONS` | FLAGS | Remove existing value from map annotations. |
| `gcloud beta app-lifecycle-manager flags releases update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud beta app-lifecycle-manager flags releases update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud beta app-lifecycle-manager flags releases update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud beta app-lifecycle-manager flags releases update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`FLAG_RELEASE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app-lifecycle-manager/flags/releases (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
