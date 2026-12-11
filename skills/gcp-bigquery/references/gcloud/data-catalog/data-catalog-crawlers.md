---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/data-catalog/crawlers
---

# gcloud data-catalog crawlers

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha data-catalog crawlers create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--run-schedule=RUN_SCHEDULE`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha data-catalog crawlers create - create a new Data Catalog
        crawler

SYNOPSIS
    gcloud alpha data-catalog crawlers create CRAWLER
        (--crawl-scope=CRAWL_SCOPE : --buckets=[BUCKET,...])
        (--run-option=RUN_OPTION : --run-schedule=RUN_SCHEDULE)
        [--bundle-specs=[PATTERN,...]] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Create a project-scoped crawler:

        $ gcloud alpha data-catalog crawlers create crawler1 \
            --run-option=MANUAL --display-name=my-crawler \
            --crawl-scope=PROJECT \
            --project=PROJECT_ID \
            --run-schedule=RUN_SCHEDULE

    Create a bucket-scoped crawler that runs weekly:

        $ gcloud alpha data-catalog crawlers create crawler1 \
            --display-name=my-crawler --crawl-scope=BUCKET \
            --buckets="gs://bucket1,gs://bucket2,gs://bucket3" \
            --run-option=SCHEDULED --run-schedule=WEEKLY \
            --project=PROJECT_ID
```

### gcloud alpha data-catalog crawlers delete

```text
NAME
    gcloud alpha data-catalog crawlers delete - delete a Data Catalog crawler

SYNOPSIS
    gcloud alpha data-catalog crawlers delete CRAWLER [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha data-catalog crawlers delete CRAWLER_ID \
    --project=PROJECT_ID
```

### gcloud alpha data-catalog crawlers describe

```text
NAME
    gcloud alpha data-catalog crawlers describe - describe a Data Catalog
        crawler

SYNOPSIS
    gcloud alpha data-catalog crawlers describe CRAWLER [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha data-catalog crawlers describe CRAWLER_ID \
    --project=PROJECT_ID
```

### gcloud alpha data-catalog crawlers list

```text
NAME
    gcloud alpha data-catalog crawlers list - list Data Catalog crawlers

SYNOPSIS
    gcloud alpha data-catalog crawlers list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha data-catalog crawlers list \
    --project=PROJECT_ID
```

### gcloud alpha data-catalog crawlers update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha data-catalog crawlers update - update a Data Catalog crawler

SYNOPSIS
    gcloud alpha data-catalog crawlers update CRAWLER
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--add-bundle-specs=[PATTERN,...] --clear-bundle-specs
          | --remove-bundle-specs=[PATTERN,...]]
        [--crawl-scope=CRAWL_SCOPE --add-buckets=[BUCKET,...] --clear-buckets
          | --remove-buckets=[BUCKET,...]]
        [--run-option=RUN_OPTION --run-schedule=RUN_SCHEDULE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Update the display name of a crawler:

        $ gcloud alpha data-catalog crawlers update crawler1 \
            --display-name="my-crawler" \
            --project=PROJECT_ID

    Add buckets to a BUCKET-scoped crawler:

        $ gcloud alpha data-catalog crawlers update crawler1 \
            --add-buckets=bucket1,bucket2 \
            --project=PROJECT_ID

    Remove buckets from a BUCKET-scoped crawler:

        $ gcloud alpha data-catalog crawlers update crawler1 \
            --remove-buckets=bucket1,bucket2 \
            --project=PROJECT_ID

    Overwrite buckets in a BUCKET-scoped crawler with bucket1, bucket2:

        $ gcloud alpha data-catalog crawlers update crawler1 \
            --clear-buckets --add-buckets=bucker1,bucket2 \
            --project=PROJECT_ID

    Change the schedule of a manual crawler to run daily:

        $ gcloud alpha data-catalog crawlers update crawler1 \
            --run-option=SCHEDULED --run-schedule=DAILY \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha data-catalog crawlers create` | `CRAWLER` | POSITIONAL ARGUMENTS | ID of the crawler or fully qualified identifier for the crawler. |
| `gcloud alpha data-catalog crawlers create` | `--crawl-scope=CRAWL_SCOPE` | REQUIRED FLAGS | Scope of the crawler. |
| `gcloud alpha data-catalog crawlers create` | `--buckets=[BUCKET,...]` | REQUIRED FLAGS | A list of buckets to crawl. |
| `gcloud alpha data-catalog crawlers create` | `--run-option=RUN_OPTION` | REQUIRED FLAGS | Run option of the crawler. |
| `gcloud alpha data-catalog crawlers create` | `--run-schedule=RUN_SCHEDULE` | REQUIRED FLAGS | Schedule for the crawler run. |
| `gcloud alpha data-catalog crawlers create` | `--bundle-specs=[PATTERN,...]` | OPTIONAL FLAGS | A list of bundling specifications for the crawler. |
| `gcloud alpha data-catalog crawlers create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Textual description of the crawler. |
| `gcloud alpha data-catalog crawlers create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Human-readable display name for the crawler. |
| `gcloud alpha data-catalog crawlers delete` | `CRAWLER` | POSITIONAL ARGUMENTS | ID of the crawler or fully qualified identifier for the crawler. |
| `gcloud alpha data-catalog crawlers describe` | `CRAWLER` | POSITIONAL ARGUMENTS | ID of the crawler or fully qualified identifier for the crawler. |
| `gcloud alpha data-catalog crawlers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha data-catalog crawlers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha data-catalog crawlers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha data-catalog crawlers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha data-catalog crawlers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha data-catalog crawlers update` | `CRAWLER` | POSITIONAL ARGUMENTS | ID of the crawler or fully qualified identifier for the crawler. |
| `gcloud alpha data-catalog crawlers update` | `--description=DESCRIPTION` | FLAGS | Textual description of the crawler. |
| `gcloud alpha data-catalog crawlers update` | `--display-name=DISPLAY_NAME` | FLAGS | Human-readable display name for the crawler. |
| `gcloud alpha data-catalog crawlers update` | `--add-bundle-specs=[PATTERN,...]` | FLAGS | A list of bundling specifications to add to the existing ones. |
| `gcloud alpha data-catalog crawlers update` | `--clear-bundle-specs` | FLAGS | If specified, clear the existing list of bundling specifications. |
| `gcloud alpha data-catalog crawlers update` | `--remove-bundle-specs=[PATTERN,...]` | FLAGS | A list of bundling specifications to remove from the existing ones. |
| `gcloud alpha data-catalog crawlers update` | `--crawl-scope=CRAWL_SCOPE` | FLAGS | Scope of the crawler. |
| `gcloud alpha data-catalog crawlers update` | `--add-buckets=[BUCKET,...]` | FLAGS | List of buckets to add to the crawl scope. |
| `gcloud alpha data-catalog crawlers update` | `--clear-buckets` | FLAGS | If specified, clear the existing list of buckets in the crawl scope. |
| `gcloud alpha data-catalog crawlers update` | `--remove-buckets=[BUCKET,...]` | FLAGS | List of buckets to remove from the crawl scope. |
| `gcloud alpha data-catalog crawlers update` | `--run-option=RUN_OPTION` | FLAGS | Run option of the crawler. |
| `gcloud alpha data-catalog crawlers update` | `--run-schedule=RUN_SCHEDULE` | FLAGS | Schedule for the crawler run. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha data-catalog crawlers delete` / `gcloud alpha data-catalog crawlers describe` / `gcloud alpha data-catalog crawlers list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha data-catalog crawlers delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--run-schedule` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--run-schedule=RUN_SCHEDULE`.
- Deprecated: the Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", and says "This deprecation applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates). The Policy Tag Manager service (taxonomies and policy tags), which is used for column-level access control and dynamic data masking in BigQuery, isn't deprecated and continues to be served under the `datacatalog.googleapis.com` API endpoint. The `datacatalog.googleapis.com` API must remain enabled for projects that use BigQuery policy tags."; for metadata search and cataloging it points to Knowledge Catalog (https://docs.cloud.google.com/dataplex/docs/transition-to-dataplex-catalog) (https://docs.cloud.google.com/data-catalog/docs/deprecations, retrieved 2026-11-19). The commands on this page belong to the deprecated metadata search and cataloging features; they are still in the gcloud 593.0.0 help.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/data-catalog/crawlers (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
