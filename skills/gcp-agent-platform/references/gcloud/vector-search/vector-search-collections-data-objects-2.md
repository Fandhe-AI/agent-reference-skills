---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/data-objects
---

# gcloud vector-search collections data-objects (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus the EXAMPLES of one read-only command on a split page that has no GA command (see Notes; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta vector-search collections data-objects batch-search

```text
NAME
    gcloud beta vector-search collections data-objects batch-search - batch
        search data objects from a Vector Search collection

SYNOPSIS
    gcloud beta vector-search collections data-objects batch-search
        --collection=COLLECTION --location=LOCATION
        --searches-from-file=SEARCHES_FROM_FILE
        [[--rrf-weights=[WEIGHT,...]
          : --combine-output-data-fields=[DATA_OUTPUT_FIELD,...]
          --combine-output-metadata-fields=[METADATA_OUTPUT_FIELD,...]
          --combine-output-vector-fields=[VECTOR_OUTPUT_FIELD,...]
          --combine-top-k=COMBINE_TOP_K]] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud beta vector-search collections data-objects batch-search \
    --collection=COLLECTION \
    --location=LOCATION \
    --searches-from-file=SEARCHES_FROM_FILE
```

### gcloud beta vector-search collections data-objects batch-update

```text
NAME
    gcloud beta vector-search collections data-objects batch-update - update a
        batch of data objects

SYNOPSIS
    gcloud beta vector-search collections data-objects batch-update
        --requests=[dataObject=DATAOBJECT],[updateMask=UPDATEMASK]
        (--collection=COLLECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta vector-search collections data-objects create

```text
NAME
    gcloud beta vector-search collections data-objects create - create a data
        object

SYNOPSIS
    gcloud beta vector-search collections data-objects create
        (DATA_OBJECT : --collection=COLLECTION --location=LOCATION)
        [--data=DATA] [--etag=ETAG] [--vectors=[VECTORS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta vector-search collections data-objects create DATA_OBJECT_ID \
    --collection=COLLECTION \
    --location=LOCATION
```

### gcloud beta vector-search collections data-objects delete

```text
NAME
    gcloud beta vector-search collections data-objects delete - delete a data
        object

SYNOPSIS
    gcloud beta vector-search collections data-objects delete
        (DATA_OBJECT : --collection=COLLECTION --location=LOCATION)
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta vector-search collections data-objects delete DATA_OBJECT_ID \
    --collection=COLLECTION \
    --location=LOCATION
```

### gcloud beta vector-search collections data-objects describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`, `DATA_OBJECT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta vector-search collections data-objects describe - describe a
        data object

SYNOPSIS
    gcloud beta vector-search collections data-objects describe
        (DATA_OBJECT : --collection=COLLECTION --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe data object DATA_OBJECT_ID from collection COLLECTION_ID, project
    PROJECT_ID and location us-central1, run:

        $ gcloud beta vector-search collections data-objects describe \
            DATA_OBJECT_ID --collection=COLLECTION_ID --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta vector-search collections data-objects query

```text
NAME
    gcloud beta vector-search collections data-objects query - query data
        objects from a Vector Search collection

SYNOPSIS
    gcloud beta vector-search collections data-objects query
        --collection=COLLECTION --location=LOCATION [--json-filter=JSON_FILTER]
        [--output-data-fields=[DATA_OUTPUT_FIELD,...]
          --output-metadata-fields=[METADATA_OUTPUT_FIELD,...]
          --output-vector-fields=[VECTOR_OUTPUT_FIELD,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud beta vector-search collections data-objects query \
    --collection=COLLECTION \
    --location=LOCATION
```

### gcloud beta vector-search collections data-objects search

```text
NAME
    gcloud beta vector-search collections data-objects search - search data
        objects from a Vector Search collection

SYNOPSIS
    gcloud beta vector-search collections data-objects search
        --collection=COLLECTION --location=LOCATION
        (--semantic-search-field=SEMANTIC_SEARCH_FIELD
          --semantic-search-text=SEMANTIC_SEARCH_TEXT
          --semantic-task-type=SEMANTIC_TASK_TYPE
          | --text-search-data-fields=[DATA_FIELD_NAME,...]
          --text-search-text=TEXT_SEARCH_TEXT
          | [--vector-from-file=VECTOR_FROM_FILE
          --vector-search-field=VECTOR_SEARCH_FIELD
          : --distance-metric=DISTANCE_METRIC]) [--json-filter=JSON_FILTER]
        [--top-k=TOP_K]
        [--output-data-fields=[DATA_OUTPUT_FIELD,...]
          --output-metadata-fields=[METADATA_OUTPUT_FIELD,...]
          --output-vector-fields=[VECTOR_OUTPUT_FIELD,...]]
        [--use-knn
          | [--use-index=INDEX : --dense-scann-target-recall=TARGET_RECALL
          | --dense-scann-initial-candidate-count=CANDIDATE_COUNT
          --dense-scann-search-leaves-pct=PERCENTAGE]] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; for each required choice it uses the first alternative (`--semantic-search-field=SEMANTIC_SEARCH_FIELD --semantic-search-text=SEMANTIC_SEARCH_TEXT --semantic-task-type=SEMANTIC_TASK_TYPE`); the flag takes one of a list of values, so `retrieval-query`, the value of the help examples, is used.

```bash
gcloud beta vector-search collections data-objects search \
    --collection=COLLECTION \
    --location=LOCATION \
    --semantic-search-field=SEMANTIC_SEARCH_FIELD \
    --semantic-search-text=SEMANTIC_SEARCH_TEXT \
    --semantic-task-type=retrieval-query
```

### gcloud beta vector-search collections data-objects update

```text
NAME
    gcloud beta vector-search collections data-objects update - update a data
        object

SYNOPSIS
    gcloud beta vector-search collections data-objects update
        (DATA_OBJECT : --collection=COLLECTION --location=LOCATION)
        [--data=DATA] [--etag=ETAG]
        [--vectors=[VECTORS,...]
          | --update-vectors=[UPDATE_VECTORS,...] --clear-vectors
          | --remove-vectors=REMOVE_VECTORS] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; the flag takes a map, so the value of the help example is used; it also passes `--data=DATA`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta vector-search collections data-objects update DATA_OBJECT_ID \
    --collection=COLLECTION \
    --location=LOCATION \
    --data='{"year":1995}'
```

## Notes

- Adapted from the official docs: the help of `gcloud beta vector-search collections data-objects batch-search` / `gcloud beta vector-search collections data-objects create` / `gcloud beta vector-search collections data-objects delete` / `gcloud beta vector-search collections data-objects query` / `gcloud beta vector-search collections data-objects search` / `gcloud beta vector-search collections data-objects update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud beta vector-search collections data-objects create` / `gcloud beta vector-search collections data-objects delete` / `gcloud beta vector-search collections data-objects update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud beta vector-search collections data-objects update` also passes `--data=DATA`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The alpha / beta commands on this page have GA versions; the help text and EXAMPLES of the GA commands (including their runnable forms) are on [vector-search-collections-data-objects-1.md](./vector-search-collections-data-objects-1.md).
- So that this split page has a code example, the EXAMPLES of `gcloud beta vector-search collections data-objects describe` (a read-only command) are verbatim from `gcloud beta vector-search collections data-objects describe --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23); the other alpha / beta commands on this page show NAME and SYNOPSIS only.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command on this page; the EXAMPLES of `gcloud beta vector-search collections data-objects describe` come from its `--help` (see the line on the split page above). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/data-objects (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
