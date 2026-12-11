---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/storage/feature-configs
---

# gcloud storage feature-configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha storage feature-configs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage feature-configs create - create a new Feature Config

SYNOPSIS
    gcloud alpha storage feature-configs create CONFIG_ID
        (--auto-annotate-models=[AUTO_ANNOTATE_MODELS,...]
          --auto-annotate-processing-location=AUTO_ANNOTATE_PROCESSING_LOCATION)
        [--async] [--description=DESCRIPTION]
        [--exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]
          | --include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]]
        [--exclude-locations=[EXCLUDE_LOCATIONS,...]
          | --include-locations=[INCLUDE_LOCATIONS,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a Feature Config with config ID "sample_config", auto-annotate
    model "face-detector", and specified processing location:

        $ gcloud alpha storage feature-configs create sample_config \
           --auto-annotate-models=face-detector \
           --auto-annotate-processing-location=us \
           --project=PROJECT_ID
```

### gcloud alpha storage feature-configs delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage feature-configs delete - delete a Feature Config

SYNOPSIS
    gcloud alpha storage feature-configs delete CONFIG_ID [--async]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a Feature Config named "my_config":

        $ gcloud alpha storage feature-configs delete my_config \
            --project=PROJECT_ID
```

### gcloud alpha storage feature-configs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage feature-configs describe - describe a Feature Config

SYNOPSIS
    gcloud alpha storage feature-configs describe CONFIG_ID
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Feature Config named "my_config":

        $ gcloud alpha storage feature-configs describe my_config \
            --project=PROJECT_ID
```

### gcloud alpha storage feature-configs list

```text
NAME
    gcloud alpha storage feature-configs list - list Cloud Storage Smart
        Storage Feature Configurations

SYNOPSIS
    gcloud alpha storage feature-configs list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all Feature Configurations:

        $ gcloud alpha storage feature-configs list

    To list Feature Configurations with custom filtering:

        $ gcloud alpha storage feature-configs list \
            --filter="type: 'AUTO_ANNOTATE'"
```

### gcloud alpha storage feature-configs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage feature-configs update - update a Feature Config

SYNOPSIS
    gcloud alpha storage feature-configs update CONFIG_ID [--async]
        [--auto-annotate-models=[AUTO_ANNOTATE_MODELS,...]]
        [--auto-annotate-processing-location=AUTO_ANNOTATE_PROCESSING_LOCATION]
        [--description=DESCRIPTION]
        [--exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]
          | --include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]]
        [--exclude-locations=[EXCLUDE_LOCATIONS,...]
          | --include-locations=[INCLUDE_LOCATIONS,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a Feature Config named "my_config" to clear include locations:

        $ gcloud alpha storage feature-configs update my_config \
           --include-locations="" \
           --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha storage feature-configs create` | `CONFIG_ID` | POSITIONAL ARGUMENTS | The ID of the feature configuration to create. |
| `gcloud alpha storage feature-configs create` | `--auto-annotate-models=[AUTO_ANNOTATE_MODELS,...]` | REQUIRED FLAGS | Comma-separated list of models to configure. |
| `gcloud alpha storage feature-configs create` | `--auto-annotate-processing-location=AUTO_ANNOTATE_PROCESSING_LOCATION` | REQUIRED FLAGS | Specifies the geographic location (case-sensitive) where data is processed. |
| `gcloud alpha storage feature-configs create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha storage feature-configs create` | `--description=DESCRIPTION` | FLAGS | The description of the feature configuration. |
| `gcloud alpha storage feature-configs create` | `--exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]` | BUCKET REGEXES FLAGS | Comma-separated list of bucket ID regexes to exclude. |
| `gcloud alpha storage feature-configs create` | `--include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]` | BUCKET REGEXES FLAGS | Comma-separated list of bucket ID regexes to include. |
| `gcloud alpha storage feature-configs create` | `--exclude-locations=[EXCLUDE_LOCATIONS,...]` | LOCATIONS FLAGS | Comma-separated list of locations to exclude. |
| `gcloud alpha storage feature-configs create` | `--include-locations=[INCLUDE_LOCATIONS,...]` | LOCATIONS FLAGS | Comma-separated list of locations to include. |
| `gcloud alpha storage feature-configs delete` | `CONFIG_ID` | POSITIONAL ARGUMENTS | The ID of the feature configuration to delete. |
| `gcloud alpha storage feature-configs delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha storage feature-configs describe` | `CONFIG_ID` | POSITIONAL ARGUMENTS | The ID of the feature configuration to describe. |
| `gcloud alpha storage feature-configs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha storage feature-configs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha storage feature-configs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha storage feature-configs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha storage feature-configs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha storage feature-configs update` | `CONFIG_ID` | POSITIONAL ARGUMENTS | The ID of the feature configuration to update. |
| `gcloud alpha storage feature-configs update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha storage feature-configs update` | `--auto-annotate-models=[AUTO_ANNOTATE_MODELS,...]` | FLAGS | Comma-separated list of models to configure. |
| `gcloud alpha storage feature-configs update` | `--auto-annotate-processing-location=AUTO_ANNOTATE_PROCESSING_LOCATION` | FLAGS | Specifies the geographic location (case-sensitive) where data is processed. |
| `gcloud alpha storage feature-configs update` | `--description=DESCRIPTION` | FLAGS | The description of the feature configuration. |
| `gcloud alpha storage feature-configs update` | `--exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]` | BUCKET REGEXES FLAGS | Comma-separated list of bucket ID regexes to exclude. |
| `gcloud alpha storage feature-configs update` | `--include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]` | BUCKET REGEXES FLAGS | Comma-separated list of bucket ID regexes to include. |
| `gcloud alpha storage feature-configs update` | `--exclude-locations=[EXCLUDE_LOCATIONS,...]` | LOCATIONS FLAGS | Comma-separated list of locations to exclude. |
| `gcloud alpha storage feature-configs update` | `--include-locations=[INCLUDE_LOCATIONS,...]` | LOCATIONS FLAGS | Comma-separated list of locations to include. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/storage/feature-configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
