---
source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/tags/bindings
---

# gcloud resource-manager tags bindings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud resource-manager tags bindings create

Adapted (not in the official docs): in this help text, the `create` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and the project number placeholder `PROJECT_NUMBER` in `--parent`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags bindings create - creates a TagBinding
        resource

SYNOPSIS
    gcloud resource-manager tags bindings create --parent=PARENT
        --tag-value=TAG_VALUE [--async] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a TagBinding given the TagValue and the parent cloud resource the
    TagValue will be attached to. The TagValue can be represented with its
    numeric id or its namespaced name of
    {parent_namespace}/{tag_key_short_name}/{tag_value_short_name}. The parent
    resource should be represented with its full resource name. See:
    https://cloud.google.com/apis/design/resource_names#full_resource_name.

EXAMPLES
    To create a TagBinding between tagValues/123 and Project with name
    //cloudresourcemanager.googleapis.com/projects/1234 run:

        $ gcloud resource-manager tags bindings create \
            --tag-value=tagValues/123 \
            --parent=//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER \
            --project=PROJECT_ID

    To create a TagBinding between TagValue test under TagKey env and Project
    with name //cloudresourcemanager.googleapis.com/projects/1234 run:

        $ gcloud resource-manager tags bindings create \
            --tag-value=789/env/test \
            --parent=//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER \
            --project=PROJECT_ID

REQUIRED FLAGS
     --parent=PARENT
        Full resource name of the resource to attach to the tagValue.

     --tag-value=TAG_VALUE
        Tag value name or namespaced name. The name should be in the form
        tagValues/{numeric_id}. The namespaced name should be in the form
        {org_id}/{tag_key_short_name}/{short_name} where short_name must be
        1-63 characters, beginning and ending with an alphanumeric character
        ([a-z0-9A-Z]) with dashes (-), underscores (), dots (.), and
        alphanumerics between.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --location=LOCATION
        Region or zone of the resource to bind to the TagValue. This field is
        not required if the resource is a global resource like projects,
        folders and organizations.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags bindings create

        $ gcloud beta resource-manager tags bindings create
```

### gcloud resource-manager tags bindings delete

Adapted (not in the official docs): in this help text, the `delete` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and the project number placeholder `PROJECT_NUMBER` in `--parent`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags bindings delete - deletes a TagBinding

SYNOPSIS
    gcloud resource-manager tags bindings delete --parent=PARENT
        --tag-value=TAG_VALUE [--async] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a TagBinding given the TagValue and the parent resource that the
    TagValue is attached to. The parent must be given as the full resource
    name. See:
    https://cloud.google.com/apis/design/resource_names#full_resource_name. The
    TagValue can be represented with its numeric id or its namespaced name of
    {parent_namespace}/{tag_key_short_name}/{tag_value_short_name}.

EXAMPLES
    To delete a TagBinding between tagValue/111 and Project with name
    //cloudresourcemanager.googleapis.com/projects/1234 run:

        $ gcloud resource-manager tags bindings delete \
            --tag-value=tagValue/123 \
            --parent=//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER \
            --project=PROJECT_ID

    To delete a binding between TagValue test under TagKey env that lives under
    organizations/789 and Project with name
    //cloudresourcemanager.googleapis.com/projects/1234 run:

        $ gcloud resource-manager tags bindings delete \
            --tag-value=789/env/test \
            --parent=//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER \
            --project=PROJECT_ID

REQUIRED FLAGS
     --parent=PARENT
        Full resource name of the resource attached to the tagValue.

     --tag-value=TAG_VALUE
        Tag value name or namespaced name. The name should be in the form
        tagValues/{numeric_id}. The namespaced name should be in the form
        {org_id}/{tag_key_short_name}/{short_name} where short_name must be
        1-63 characters, beginning and ending with an alphanumeric character
        ([a-z0-9A-Z]) with dashes (-), underscores (), dots (.), and
        alphanumerics between.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --location=LOCATION
        Region or zone of the resource to unbind from the TagValue. This field
        is not required if the resource is a global resource like projects,
        folders and organizations.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags bindings delete

        $ gcloud beta resource-manager tags bindings delete
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud resource-manager tags bindings delete \
    --tag-value=tagValues/123 \
    --parent=//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER \
    --project=PROJECT_ID
```

### gcloud resource-manager tags bindings list

```text
NAME
    gcloud resource-manager tags bindings list - lists TagBindings bound to the
        specified resource

SYNOPSIS
    gcloud resource-manager tags bindings list --parent=PARENT [--effective]
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    When specifying a parent resource, the full name of the parent resource
    must be used. See:
    https://cloud.google.com/apis/design/resource_names#full_resource_name.

EXAMPLES
    To list TagBindings for
    '//cloudresourcemanager.googleapis.com/projects/123' run:

        $ gcloud resource-manager tags bindings list \
            --parent=//cloudresourcemanager.googleapis.com/projects/123

REQUIRED FLAGS
     --parent=PARENT
        Full resource name attached to the binding

FLAGS
     --effective
        Show all effective TagBindings on the resource. TagBindings applied at
        a higher level will be inherited to all descendants.

     --location=LOCATION
        Region or zone of the resource for listing TagBindings. This field
        should not be set if the resource is a global resource like projects,
        folders and organizations.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags bindings list

        $ gcloud beta resource-manager tags bindings list
```

### gcloud beta resource-manager tags bindings create

```text
NAME
    gcloud beta resource-manager tags bindings create - creates a TagBinding
        resource

SYNOPSIS
    gcloud beta resource-manager tags bindings create --parent=PARENT
        --tag-value=TAG_VALUE [--async] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags bindings delete

```text
NAME
    gcloud beta resource-manager tags bindings delete - deletes a TagBinding

SYNOPSIS
    gcloud beta resource-manager tags bindings delete --parent=PARENT
        --tag-value=TAG_VALUE [--async] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags bindings list

```text
NAME
    gcloud beta resource-manager tags bindings list - lists TagBindings bound
        to the specified resource

SYNOPSIS
    gcloud beta resource-manager tags bindings list --parent=PARENT
        [--effective] [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags bindings create

```text
NAME
    gcloud alpha resource-manager tags bindings create - creates a TagBinding
        resource

SYNOPSIS
    gcloud alpha resource-manager tags bindings create --parent=PARENT
        --tag-value=TAG_VALUE [--async] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags bindings delete

```text
NAME
    gcloud alpha resource-manager tags bindings delete - deletes a TagBinding

SYNOPSIS
    gcloud alpha resource-manager tags bindings delete --parent=PARENT
        --tag-value=TAG_VALUE [--async] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags bindings list

```text
NAME
    gcloud alpha resource-manager tags bindings list - lists TagBindings bound
        to the specified resource

SYNOPSIS
    gcloud alpha resource-manager tags bindings list --parent=PARENT
        [--effective] [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags bindings update

```text
NAME
    gcloud alpha resource-manager tags bindings update - updates TagBindings
        bound to the specified resource

SYNOPSIS
    gcloud alpha resource-manager tags bindings update
        --resource-name=RESOURCE_NAME
        (--clear-tags | --replace-tags=[REPLACE_TAGS,...]
          | --remove-tags=REMOVE_TAGS,[REMOVE_TAGS,...]
          --update-tags=[UPDATE_TAGS,...]) [--async] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud resource-manager tags bindings create` | `--parent=PARENT` | REQUIRED FLAGS | Full resource name of the resource to attach to the tagValue. |
| `gcloud resource-manager tags bindings create` | `--tag-value=TAG_VALUE` | REQUIRED FLAGS | Tag value name or namespaced name. |
| `gcloud resource-manager tags bindings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager tags bindings create` | `--location=LOCATION` | OPTIONAL FLAGS | Region or zone of the resource to bind to the TagValue. |
| `gcloud resource-manager tags bindings delete` | `--parent=PARENT` | REQUIRED FLAGS | Full resource name of the resource attached to the tagValue. |
| `gcloud resource-manager tags bindings delete` | `--tag-value=TAG_VALUE` | REQUIRED FLAGS | Tag value name or namespaced name. |
| `gcloud resource-manager tags bindings delete` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager tags bindings delete` | `--location=LOCATION` | OPTIONAL FLAGS | Region or zone of the resource to unbind from the TagValue. |
| `gcloud resource-manager tags bindings list` | `--parent=PARENT` | REQUIRED FLAGS | Full resource name attached to the binding |
| `gcloud resource-manager tags bindings list` | `--effective` | FLAGS | Show all effective TagBindings on the resource. |
| `gcloud resource-manager tags bindings list` | `--location=LOCATION` | FLAGS | Region or zone of the resource for listing TagBindings. |
| `gcloud resource-manager tags bindings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud resource-manager tags bindings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud resource-manager tags bindings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud resource-manager tags bindings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud resource-manager tags bindings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha resource-manager tags bindings update` | `--resource-name=RESOURCE_NAME` | REQUIRED FLAGS | Full resource name of the resource to attach to the tagValue. |
| `gcloud alpha resource-manager tags bindings update` | `--clear-tags` | REQUIRED FLAGS | Clear all tags on the resource. |
| `gcloud alpha resource-manager tags bindings update` | `--replace-tags=[REPLACE_TAGS,...]` | REQUIRED FLAGS | Replace all existing tags on the resource with the specified key-value pairs. |
| `gcloud alpha resource-manager tags bindings update` | `--remove-tags=REMOVE_TAGS,[REMOVE_TAGS,...]` | REQUIRED FLAGS | Remove the specified tags from the resource. |
| `gcloud alpha resource-manager tags bindings update` | `--update-tags=[UPDATE_TAGS,...]` | REQUIRED FLAGS | Add/update tags to the resource. |
| `gcloud alpha resource-manager tags bindings update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha resource-manager tags bindings update` | `--location=LOCATION` | OPTIONAL FLAGS | Region or zone of the resource to bind to the TagValue. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- No example (not in the official docs): the help of `gcloud alpha resource-manager tags bindings update` has no EXAMPLES in any release track on this page, and its SYNOPSIS requires `--resource-name=RESOURCE_NAME` plus one of the mutually exclusive tag flags (`--clear-tags`, `--replace-tags`, `--remove-tags` with `--update-tags`), each of which changes or removes the existing tags of the resource, so this page adds no minimal example for it; see the SYNOPSIS and the flag descriptions above.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID` (replace it with your project). These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing). Replace the resource IDs in the example with your values, and check the target first by its ID and parent with the `describe` command of the same group where it exists. `--parent` takes the full resource name of the project, which needs the project number, so it is written as `PROJECT_NUMBER` (not the project ID in `--project=PROJECT_ID`). The fixed IDs of the TagValues and of the project in the examples (such as `tagValues/123` and `projects/1234` in the descriptions) are kept as the help gives them: replace them with your values (the project in `--parent` is written as `PROJECT_NUMBER` in the help text and in the runnable form).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): `tagValue/...` in the example is corrected to `tagValues/...`, the TagValue resource name format (`tagValues/{numeric_id}`) required by the flags.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/tags/bindings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
