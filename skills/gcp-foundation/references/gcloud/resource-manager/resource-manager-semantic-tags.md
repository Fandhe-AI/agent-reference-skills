---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/resource-manager/semantic-tags
---

# gcloud resource-manager semantic-tags

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha resource-manager semantic-tags bindings create

Adapted (not in the official docs): in this help text, the `create` example uses the `PROJECT_ID` placeholder in `--parent` and the resource names, with no `--project` (the Google-managed catalog project `gcp-semantic-tags-catalog` keeps its fixed name); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha resource-manager semantic-tags bindings create - create a
        Semantic Tag Binding

SYNOPSIS
    gcloud alpha resource-manager semantic-tags bindings create
        --semantic-tag-value=VALUE --target-resource=FULL_RESOURCE_URI
        [--async] [--location=LOCATION; default="global"] [--parent=PARENT]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To bind a Compute Engine VM instance to a customer-managed Semantic Tag
    Value under projects/PROJECT_ID in us-central1, run:

        $ gcloud alpha resource-manager semantic-tags bindings create \
            --target-resource=//compute.googleapis.com/projects/PROJECT_ID/zones/us-central1-a/instances/order-matcher-01 \
            --semantic-tag-value=projects/PROJECT_ID/locations/us-central1/semanticTagValues/pci-dss --location=us-central1 \
            --parent=projects/PROJECT_ID

    To bind a Cloud Spanner database to a predefined Semantic Tag Value in the
    Google Cloud Semantic Tags Catalog, run:

        $ gcloud alpha resource-manager semantic-tags bindings create \
            --target-resource=//spanner.googleapis.com/projects/PROJECT_ID/instances/prod-db/databases/orders \
            --semantic-tag-value=projects/gcp-semantic-tags-catalog/locations/us-central1/semanticTagValues/prod \
            --location=us-central1 --parent=projects/PROJECT_ID
```

### gcloud alpha resource-manager semantic-tags bindings delete

Adapted (not in the official docs): in this help text, the `delete` examples use the `projects/PROJECT_ID` placeholder in the full resource name and `organizations/ORGANIZATION_ID` for `--parent`, which decides the target, with no `--project` in any of them; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha resource-manager semantic-tags bindings delete - delete a
        Semantic Tag Binding

SYNOPSIS
    gcloud alpha resource-manager semantic-tags bindings delete BINDING_NAME
        [--async] [--location=LOCATION; default="global"] [--parent=PARENT]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a Semantic Tag Binding by its full resource name, run:

        $ gcloud alpha resource-manager semantic-tags bindings delete \
            projects/PROJECT_ID/locations/us-central1/semanticTagBindings/stb-bk3v7q2m6x4t5p2c6r5n7w

    To delete a Semantic Tag Binding by its short ID under organizations/ORGANIZATION_ID
    in us-central1, run:

        $ gcloud alpha resource-manager semantic-tags bindings delete \
            stb-bk3v7q2m6x4t5p2c6r5n7w --parent=organizations/ORGANIZATION_ID \
            --location=us-central1
```

### gcloud alpha resource-manager semantic-tags bindings describe

Adapted (not in the official docs): in this help text, the `describe` examples add `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and use the placeholder `PROJECT_ID` in the full resource name of the first, for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha resource-manager semantic-tags bindings describe - describe a
        Semantic Tag Binding

SYNOPSIS
    gcloud alpha resource-manager semantic-tags bindings describe BINDING_NAME
        [--location=LOCATION; default="global"] [--parent=PARENT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Semantic Tag Binding by its full resource name, run:

        $ gcloud alpha resource-manager semantic-tags bindings describe \
            projects/PROJECT_ID/locations/us-central1/semanticTagBindings/stb-bk3v7q2m6x4t5p2c6r5n7w \
            --project=PROJECT_ID

    To describe a Semantic Tag Binding by its short ID under organizations/1001
    in us-central1, run:

        $ gcloud alpha resource-manager semantic-tags bindings describe \
            stb-bk3v7q2m6x4t5p2c6r5n7w --parent=organizations/1001 \
            --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha resource-manager semantic-tags bindings list

Adapted (not in the official docs): in this help text, the `projects/PROJECT_ID` placeholder replaces the fixed project ID in the example, and example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha resource-manager semantic-tags bindings list - list Semantic
        Tag Bindings

SYNOPSIS
    gcloud alpha resource-manager semantic-tags bindings list
        --target-resource=FULL_RESOURCE_URI
        [--location=LOCATION; default="global"] [--parent=PARENT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all Semantic Tag Bindings attached to a Compute Engine VM instance
    under projects/PROJECT_ID in us-central1, run:

        $ gcloud alpha resource-manager semantic-tags bindings list \
            --location=us-central1 --parent=projects/PROJECT_ID \
            --target-resource=//compute.googleapis.com/projects/PROJECT_ID/zones/us-central1-a/instances/order-matcher-01
```

### gcloud alpha resource-manager semantic-tags keys describe

Adapted (not in the official docs): in this help text, the `describe` examples add `--project=PROJECT_ID`, for checking a resource before a change (give it the same project, location and ID as the change; Notes).

```text
NAME
    gcloud alpha resource-manager semantic-tags keys describe - describe a
        Semantic Tag Key

SYNOPSIS
    gcloud alpha resource-manager semantic-tags keys describe KEY
        [--location=LOCATION; default="global"] [--view=VIEW; default="basic"]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the placement.latency-optimized Semantic Tag Key in global
    (default basic view), run:

        $ gcloud alpha resource-manager semantic-tags keys describe \
            placement.latency-optimized --location=global \
            --project=PROJECT_ID

    To describe the composite placement Semantic Tag Key including its direct
    child keys (full view), run:

        $ gcloud alpha resource-manager semantic-tags keys describe \
            placement --location=global --view=full \
            --project=PROJECT_ID
```

### gcloud alpha resource-manager semantic-tags keys list

```text
NAME
    gcloud alpha resource-manager semantic-tags keys list - list Semantic Tag
        Keys

SYNOPSIS
    gcloud alpha resource-manager semantic-tags keys list
        [--location=LOCATION; default="global"] [--parent-key=KEY]
        [--view=VIEW; default="basic"] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all Semantic Tag Keys in global (default basic view), run:

        $ gcloud alpha resource-manager semantic-tags keys list \
            --location=global

    To list all Semantic Tag Keys in global including direct child keys (full
    view), run:

        $ gcloud alpha resource-manager semantic-tags keys list \
            --location=global --view=full

    To list immediate child Semantic Tag Keys under placement in global, run:

        $ gcloud alpha resource-manager semantic-tags keys list \
            --location=global --parent-key=placement

    To list only SCALAR Semantic Tag Keys in global, run:

        $ gcloud alpha resource-manager semantic-tags keys list \
            --location=global --filter="keyType=SCALAR"
```

### gcloud alpha resource-manager semantic-tags values create

Adapted (not in the official docs): in this help text, the `create` examples use `organizations/ORGANIZATION_ID` or `projects/PROJECT_ID` for `--parent`, which decides the target, with no `--project` in any of them (the Google-managed catalog project `gcp-semantic-tags-catalog` keeps its fixed name); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha resource-manager semantic-tags values create - create a
        Semantic Tag Value

SYNOPSIS
    gcloud alpha resource-manager semantic-tags values create VALUE_ID
        --key=KEY
        (--value=STRING | --value-field=FIELD=VALUE,[FIELD=VALUE,...]
          | --value-file=FILE) [--async] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--location=LOCATION; default="global"]
        [--parent=PARENT] [--validate-only] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a composite Semantic Tag Value cc-01 under organizations/ORGANIZATION_ID
    using inline --value-field flags, run:

        $ gcloud alpha resource-manager semantic-tags values create cc-01 \
            --key=projects/gcp-semantic-tags-catalog/locations/global/semanticTagKeys/costcenter.allocation --parent=organizations/ORGANIZATION_ID \
            --value-field=sre=40,infra=60 \
            --display-name="Core Payments Allocation" \
            --description="Cost allocation for core payments services"

    To create a composite Semantic Tag Value Trading under
    organizations/ORGANIZATION_ID from a YAML file trading_value.yaml, run:

        $ gcloud alpha resource-manager semantic-tags values create \
            Trading --key=placement.latency \
            --parent=organizations/ORGANIZATION_ID \
            --value-file=trading_value.yaml

    To create a Semantic Tag Value eng under projects/PROJECT_ID for key
    costcenter.department, run:

        $ gcloud alpha resource-manager semantic-tags values create eng \
            --key=projects/gcp-semantic-tags-catalog/locations/global/semanticTagKeys/costcenter.department --parent=projects/PROJECT_ID \
            --value=engineering --display-name="Engineering" \
            --description="Engineering department tag value"
```

### gcloud alpha resource-manager semantic-tags values describe

Adapted (not in the official docs): in this help text, the `describe` examples add `--project=PROJECT_ID` (it does not select the target: `--parent` or the full resource name does, and a short ID without `--parent` is looked up in the Google Cloud Semantic Tags Catalog) and use the placeholders `PROJECT_ID` (in the full resource name of the last) and `ORGANIZATION_ID` (in `--parent`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha resource-manager semantic-tags values describe - describe a
        Semantic Tag Value

SYNOPSIS
    gcloud alpha resource-manager semantic-tags values describe VALUE_ID
        [--location=LOCATION; default="global"] [--parent=PARENT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Google Cloud predefined Semantic Tag Value prod in
    us-central1, run:

        $ gcloud alpha resource-manager semantic-tags values describe prod \
            --location=us-central1 \
            --project=PROJECT_ID

    To describe a customer Semantic Tag Value Trading under organizations/ORGANIZATION_ID
    in us-central1, run:

        $ gcloud alpha resource-manager semantic-tags values describe \
            Trading --location=us-central1 --parent=organizations/ORGANIZATION_ID \
            --project=PROJECT_ID

    To describe a Semantic Tag Value by its full resource name, run:

        $ gcloud alpha resource-manager semantic-tags values describe \
            projects/PROJECT_ID/locations/us-central1/semanticTagValues/eng \
            --project=PROJECT_ID
```

### gcloud alpha resource-manager semantic-tags values list

Adapted (not in the official docs): in this help text, the `organizations/ORGANIZATION_ID` placeholder replaces the fixed ID in the examples, and example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha resource-manager semantic-tags values list - list Semantic Tag
        Values

SYNOPSIS
    gcloud alpha resource-manager semantic-tags values list [--key=KEY]
        [--location=LOCATION; default="global"] [--parent=PARENT]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all Semantic Tag Values under organizations/ORGANIZATION_ID in global, run:

        $ gcloud alpha resource-manager semantic-tags values list \
            --location=global --parent=organizations/ORGANIZATION_ID

    To list predefined Semantic Tag Values in the Google Cloud Semantic Tags
    Catalog for the environment key, run:

        $ gcloud alpha resource-manager semantic-tags values list \
            --location=global --parent=projects/gcp-semantic-tags-catalog \
            --key=environment

    To list Semantic Tag Values under organizations/ORGANIZATION_ID filtered to a specific
    Semantic Tag Key, run:

        $ gcloud alpha resource-manager semantic-tags values list \
            --location=global --parent=organizations/ORGANIZATION_ID \
            --filter="semanticTagKey=projects/gcp-semantic-tags-catalog/locations/global/semanticTagKeys/costcenter.allocation"
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha resource-manager semantic-tags bindings create` | `--semantic-tag-value=VALUE` | REQUIRED FLAGS | Resource name of the Semantic Tag Value being bound (for example, projects/my-proj/locations/global/semanticTagValues/val-1, organizations/1001/locations/global/semanticTagValues/val-1, or projects/gcp-semantic-tags-catalog/locations/global/semanticTagValues/prod). |
| `gcloud alpha resource-manager semantic-tags bindings create` | `--target-resource=FULL_RESOURCE_URI` | REQUIRED FLAGS | Full resource name of the target Google Cloud resource (for example, //compute.googleapis.com/projects/my-proj/zones/us-central1-a/instances/vm-1 or //cloudresourcemanager.googleapis.com/projects/123456). |
| `gcloud alpha resource-manager semantic-tags bindings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha resource-manager semantic-tags bindings create` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the Semantic Tag resource (for example, global or us-central1). Default: "global". |
| `gcloud alpha resource-manager semantic-tags bindings create` | `--parent=PARENT` | OPTIONAL FLAGS | Parent container of the Semantic Tag Binding in the form organizations/{organization\_id} or projects/{project\_id\_or\_number}. |
| `gcloud alpha resource-manager semantic-tags bindings create` | `--validate-only` | OPTIONAL FLAGS | Validate the create request without actually performing the operation. |
| `gcloud alpha resource-manager semantic-tags bindings delete` | `BINDING_NAME` | POSITIONAL ARGUMENTS | Resource name or short ID of the Semantic Tag Binding to delete. |
| `gcloud alpha resource-manager semantic-tags bindings delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha resource-manager semantic-tags bindings delete` | `--location=LOCATION` | FLAGS | Location of the Semantic Tag resource (for example, global or us-central1). Default: "global". |
| `gcloud alpha resource-manager semantic-tags bindings delete` | `--parent=PARENT` | FLAGS | Parent container of the Semantic Tag Binding in the form organizations/{organization\_id} or projects/{project\_id\_or\_number}. |
| `gcloud alpha resource-manager semantic-tags bindings delete` | `--validate-only` | FLAGS | Validate the delete request without actually performing the operation. |
| `gcloud alpha resource-manager semantic-tags bindings describe` | `BINDING_NAME` | POSITIONAL ARGUMENTS | Resource name or short ID of the Semantic Tag Binding to describe. |
| `gcloud alpha resource-manager semantic-tags bindings describe` | `--location=LOCATION` | FLAGS | Location of the Semantic Tag resource (for example, global or us-central1). Default: "global". |
| `gcloud alpha resource-manager semantic-tags bindings describe` | `--parent=PARENT` | FLAGS | Parent container of the Semantic Tag Binding in the form organizations/{organization\_id} or projects/{project\_id\_or\_number}. |
| `gcloud alpha resource-manager semantic-tags bindings list` | `--target-resource=FULL_RESOURCE_URI` | REQUIRED FLAGS | Full resource name of the target Google Cloud resource (for example, //compute.googleapis.com/projects/my-proj/zones/us-central1-a/instances/vm-1 or //cloudresourcemanager.googleapis.com/projects/123456). |
| `gcloud alpha resource-manager semantic-tags bindings list` | `--location=LOCATION` | FLAGS | Location of the Semantic Tag resource (for example, global or us-central1). Default: "global". |
| `gcloud alpha resource-manager semantic-tags bindings list` | `--parent=PARENT` | FLAGS | Parent container of the Semantic Tag Binding in the form organizations/{organization\_id} or projects/{project\_id\_or\_number}. |
| `gcloud alpha resource-manager semantic-tags bindings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha resource-manager semantic-tags bindings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha resource-manager semantic-tags bindings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha resource-manager semantic-tags keys describe` | `KEY` | POSITIONAL ARGUMENTS | Semantic Tag Key to describe: its key ID (for example, placement.latency-optimized), semanticTagKeys/{key}, locations/{location}/semanticTagKeys/{key}, or its full resource name (projects/gcp-semantic-tags-catalog/locations/{location}/semanticTagKeys/{key}). |
| `gcloud alpha resource-manager semantic-tags keys describe` | `--location=LOCATION` | FLAGS | Location of the Semantic Tag resource (for example, global or us-central1). Default: "global". |
| `gcloud alpha resource-manager semantic-tags keys describe` | `--view=VIEW` | FLAGS | Level of detail to return (basic or full). basic returns standard semantic key attributes without child keys; full additionally populates childSemanticTagKeys with direct child key resource names. Default: "basic". |
| `gcloud alpha resource-manager semantic-tags keys list` | `--location=LOCATION` | FLAGS | Location of the Semantic Tag resource (for example, global or us-central1). Default: "global". |
| `gcloud alpha resource-manager semantic-tags keys list` | `--parent-key=KEY` | FLAGS | Filter results to immediate child Semantic Tag Keys of the specified parent key. |
| `gcloud alpha resource-manager semantic-tags keys list` | `--view=VIEW` | FLAGS | Level of detail to return (basic or full). basic returns standard semantic key attributes without child keys; full additionally populates childSemanticTagKeys with direct child key resource names. Default: "basic". |
| `gcloud alpha resource-manager semantic-tags keys list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha resource-manager semantic-tags keys list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha resource-manager semantic-tags keys list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha resource-manager semantic-tags values create` | `VALUE_ID` | POSITIONAL ARGUMENTS | ID of the Semantic Tag Value to create, or its full resource name. |
| `gcloud alpha resource-manager semantic-tags values create` | `--key=KEY` | REQUIRED FLAGS | Semantic Tag Key associated with the value. |
| `gcloud alpha resource-manager semantic-tags values create` | `--value=STRING` | REQUIRED FLAGS | Scalar string value for the Semantic Tag Value. |
| `gcloud alpha resource-manager semantic-tags values create` | `--value-field=FIELD=VALUE,[FIELD=VALUE,...]` | REQUIRED FLAGS | Key-value pairs for a composite Semantic Tag Value (for example, --value-field=sre=40,infra=60 or --value-field=sre=40 --value-field=infra=60). |
| `gcloud alpha resource-manager semantic-tags values create` | `--value-file=FILE` | REQUIRED FLAGS | Path to a YAML or JSON file defining a Semantic Tag Value payload (containing compositeValue, and optionally displayName and description). |
| `gcloud alpha resource-manager semantic-tags values create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha resource-manager semantic-tags values create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | User-assigned description of the Semantic Tag Value. |
| `gcloud alpha resource-manager semantic-tags values create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | User-friendly display name for the Semantic Tag Value. |
| `gcloud alpha resource-manager semantic-tags values create` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the Semantic Tag resource (for example, global or us-central1). Default: "global". |
| `gcloud alpha resource-manager semantic-tags values create` | `--parent=PARENT` | OPTIONAL FLAGS | Parent container of the Semantic Tag Value in the form organizations/{organization\_id} or projects/{project\_id\_or\_number}. |
| `gcloud alpha resource-manager semantic-tags values create` | `--validate-only` | OPTIONAL FLAGS | Validate the create request without actually performing the operation. |
| `gcloud alpha resource-manager semantic-tags values describe` | `VALUE_ID` | POSITIONAL ARGUMENTS | ID of the Semantic Tag Value to describe, or its full resource name. |
| `gcloud alpha resource-manager semantic-tags values describe` | `--location=LOCATION` | FLAGS | Location of the Semantic Tag resource (for example, global or us-central1). Default: "global". |
| `gcloud alpha resource-manager semantic-tags values describe` | `--parent=PARENT` | FLAGS | Parent container of the Semantic Tag Value in the form organizations/{organization\_id} or projects/{project\_id\_or\_number}. |
| `gcloud alpha resource-manager semantic-tags values list` | `--key=KEY` | FLAGS | Filter results to Semantic Tag Values associated with the specified Semantic Tag Key. |
| `gcloud alpha resource-manager semantic-tags values list` | `--location=LOCATION` | FLAGS | Location of the Semantic Tag resource (for example, global or us-central1). Default: "global". |
| `gcloud alpha resource-manager semantic-tags values list` | `--parent=PARENT` | FLAGS | Parent container of the Semantic Tag Value in the form organizations/{organization\_id} or projects/{project\_id\_or\_number}. |
| `gcloud alpha resource-manager semantic-tags values list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha resource-manager semantic-tags values list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha resource-manager semantic-tags values list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here do not use `--project`: `--parent` (or the full resource name) decides the target and `--project` does not select it, so they use `projects/PROJECT_ID` or `organizations/ORGANIZATION_ID` there (the Google-managed catalog project `gcp-semantic-tags-catalog` keeps its fixed name). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (resource IDs are written as placeholders only where the Adapted line of the example says so; otherwise they are kept as the help gives them), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/resource-manager/semantic-tags (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
