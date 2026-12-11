---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/registry-books
---

# gcloud number-registry registry-books

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha number-registry registry-books create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry registry-books create - create a registry book
        resource

SYNOPSIS
    gcloud alpha number-registry registry-books create
        (REGISTRY_BOOK : --location=LOCATION) [--async]
        [--claimed-scopes=[CLAIMED_SCOPES,...]] [--labels=[LABELS,...]]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an registry book my-registry-book run:

        $ gcloud alpha number-registry registry-books create \
            my-registry-book --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry registry-books delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REGISTRY_BOOK_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry registry-books delete - delete a single
        registry book resource

SYNOPSIS
    gcloud alpha number-registry registry-books delete
        (REGISTRY_BOOK : --location=LOCATION) [--async] [--force]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a registry book REGISTRY_BOOK_ID run:

        $ gcloud alpha number-registry registry-books delete \
            REGISTRY_BOOK_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry registry-books describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REGISTRY_BOOK_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry registry-books describe - gets details of a
        single registry book resource

SYNOPSIS
    gcloud alpha number-registry registry-books describe
        (REGISTRY_BOOK : --location=LOCATION) [--view=VIEW]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of a single registry book REGISTRY_BOOK_ID run:

        $ gcloud alpha number-registry registry-books describe \
            REGISTRY_BOOK_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry registry-books list

```text
NAME
    gcloud alpha number-registry registry-books list - list registry book
        resources

SYNOPSIS
    gcloud alpha number-registry registry-books list --location=LOCATION
        [--view=VIEW] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all registry books run:

        $ gcloud alpha number-registry registry-books list --location=global
```

### gcloud alpha number-registry registry-books search-ip-resources

```text
NAME
    gcloud alpha number-registry registry-books search-ip-resources - search IP
        resources in a registry book

SYNOPSIS
    gcloud alpha number-registry registry-books search-ip-resources
        (REGISTRY_BOOK : --location=LOCATION) [--query=QUERY]
        [--search-resource-types=[SEARCH_RESOURCE_TYPES,...]]
        [--show-utilization] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To search for an ip address across ranges in a registry book run:

        $ gcloud alpha number-registry registry-books search-ip-resources \
            my-registry-book --location=global \
            --query="ip_address=10.0.0.1 AND ip_version=IPV4"

    To search for a range in a registry book with text in its attributes run:

        $ gcloud alpha number-registry registry-books search-ip-resources \
            my-registry-book --location=global --query="attribute_text=foo"

    To search for a range in a registry book with exact text in its attributes
    run:

        $ gcloud alpha number-registry registry-books search-ip-resources \
            my-registry-book --location=global --query="attribute:(foo=bar)"

    To additionally show the utilization of a range in a registry book run:

        $ gcloud alpha number-registry registry-books search-ip-resources \
            my-registry-book --location=global \
            --query="ip_address=10.0.0.1 AND ip_version=IPV4" \
            --show-utilization
```

### gcloud alpha number-registry registry-books update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REGISTRY_BOOK_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry registry-books update - update the parameters
        of a single registry book resource

SYNOPSIS
    gcloud alpha number-registry registry-books update
        (REGISTRY_BOOK : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID]
        [--claimed-scopes=[CLAIMED_SCOPES,...]
          | --add-claimed-scopes=[ADD_CLAIMED_SCOPES,...]
          --clear-claimed-scopes
          | --remove-claimed-scopes=[REMOVE_CLAIMED_SCOPES,...]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the labels of a registry book REGISTRY_BOOK_ID run:

        $ gcloud alpha number-registry registry-books update \
            REGISTRY_BOOK_ID --location=global --labels=env=prod \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha number-registry registry-books create` | `REGISTRY_BOOK` | POSITIONAL ARGUMENTS | ID of the registryBook or fully qualified identifier for the registryBook. |
| `gcloud alpha number-registry registry-books create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the registryBook resource. |
| `gcloud alpha number-registry registry-books create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry registry-books create` | `--claimed-scopes=[CLAIMED_SCOPES,...]` | FLAGS | List of scopes claimed by the RegistryBook. |
| `gcloud alpha number-registry registry-books create` | `--labels=[LABELS,...]` | FLAGS | User-defined labels. |
| `gcloud alpha number-registry registry-books create` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry registry-books delete` | `REGISTRY_BOOK` | POSITIONAL ARGUMENTS | ID of the registryBook or fully qualified identifier for the registryBook. |
| `gcloud alpha number-registry registry-books delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the registryBook resource. |
| `gcloud alpha number-registry registry-books delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry registry-books delete` | `--force` | FLAGS | If set to true, all associated resources will be deleted. |
| `gcloud alpha number-registry registry-books delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry registry-books describe` | `REGISTRY_BOOK` | POSITIONAL ARGUMENTS | ID of the registryBook or fully qualified identifier for the registryBook. |
| `gcloud alpha number-registry registry-books describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the registryBook resource. |
| `gcloud alpha number-registry registry-books describe` | `--view=VIEW` | FLAGS | The view of the RegistryBook to retrieve. |
| `gcloud alpha number-registry registry-books list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha number-registry registry-books list` | `--view=VIEW` | FLAGS | The view of the RegistryBook to retrieve. |
| `gcloud alpha number-registry registry-books list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha number-registry registry-books list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha number-registry registry-books list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha number-registry registry-books list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha number-registry registry-books list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha number-registry registry-books search-ip-resources` | `REGISTRY_BOOK` | POSITIONAL ARGUMENTS | ID of the registryBook or fully qualified identifier for the registryBook. |
| `gcloud alpha number-registry registry-books search-ip-resources` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the registryBook resource. |
| `gcloud alpha number-registry registry-books search-ip-resources` | `--query=QUERY` | FLAGS | Search query. |
| `gcloud alpha number-registry registry-books search-ip-resources` | `--search-resource-types=[SEARCH_RESOURCE_TYPES,...]` | FLAGS | The type of resources to search for. |
| `gcloud alpha number-registry registry-books search-ip-resources` | `--show-utilization` | FLAGS | Whether to show the utilization of the Ranges in the response. |
| `gcloud alpha number-registry registry-books update` | `REGISTRY_BOOK` | POSITIONAL ARGUMENTS | ID of the registryBook or fully qualified identifier for the registryBook. |
| `gcloud alpha number-registry registry-books update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the registryBook resource. |
| `gcloud alpha number-registry registry-books update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry registry-books update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry registry-books update` | `--claimed-scopes=[CLAIMED_SCOPES,...]` | FLAGS | Set claimed\_scopes to new value. |
| `gcloud alpha number-registry registry-books update` | `--add-claimed-scopes=[ADD_CLAIMED_SCOPES,...]` | FLAGS | Add new value to claimed\_scopes list. |
| `gcloud alpha number-registry registry-books update` | `--clear-claimed-scopes` | FLAGS | Clear claimed\_scopes value and set to empty list. |
| `gcloud alpha number-registry registry-books update` | `--remove-claimed-scopes=[REMOVE_CLAIMED_SCOPES,...]` | FLAGS | Remove existing value from claimed\_scopes list. |
| `gcloud alpha number-registry registry-books update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud alpha number-registry registry-books update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud alpha number-registry registry-books update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud alpha number-registry registry-books update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`REGISTRY_BOOK_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/registry-books (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
