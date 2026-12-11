---
source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/boundaries
---

# gcloud resource-manager boundaries

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud resource-manager boundaries create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`FOLDER_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager boundaries create - create a new boundary

SYNOPSIS
    gcloud resource-manager boundaries create
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION) [--async]
        [--display-name=DISPLAY_NAME] [--tag-key=TAG_KEY]
        [--tag-value=TAG_VALUE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud resource-manager boundaries create creates a new boundary under the
    specified organization or folder.

EXAMPLES
    To create a boundary with ID my-boundary in an organization with ID
    ORGANIZATION_ID, run:

        $ gcloud resource-manager boundaries create my-boundary \
            --organization=ORGANIZATION_ID --display-name="My Boundary"

    To create a boundary with ID my-boundary in an organization with ID
    ORGANIZATION_ID with a tag filter, run:

        $ gcloud resource-manager boundaries create my-boundary \
            --organization=ORGANIZATION_ID --display-name="My Boundary" \
            --tag-key=ORGANIZATION_ID/env --tag-value=production

    To create a boundary with ID my-boundary in a folder with ID FOLDER_ID,
    run:

        $ gcloud resource-manager boundaries create my-boundary \
            --folder=FOLDER_ID --display-name="My Boundary" \
            --tag-key=ORGANIZATION_ID/env --tag-value=production

POSITIONAL ARGUMENTS
     Boundary resource - The boundary to create. The arguments in this group
     can be used to specify the attributes of this resource. This resource can
     be one of the following types:
     [cloudresourcemanager.organizations.boundaries,
     cloudresourcemanager.folders.boundaries].

     This must be specified.

       BOUNDARY
          ID of the boundary or fully qualified identifier for the boundary.

          To set the boundary attribute:
          + provide the argument boundary on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder ID or full resource name of the boundary.

          To set the folder attribute:
          + provide the argument boundary on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.folders.boundaries].

       --organization=ORGANIZATION
          Organization ID or full resource name of the boundary.

          To set the organization attribute:
          + provide the argument boundary on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.organizations.boundaries].

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        Friendly display name to use for the boundary.

     --tag-key=TAG_KEY
        The namespaced name of the tag key (e.g. 123456789012/env).

     --tag-value=TAG_VALUE
        The short name of the tag value (e.g. production).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager boundaries create

        $ gcloud beta resource-manager boundaries create
```

### gcloud resource-manager boundaries delete

Adapted (not in the official docs): in this help text, the `delete` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and the existing resources with placeholders (`BOUNDARY_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager boundaries delete - delete a boundary

SYNOPSIS
    gcloud resource-manager boundaries delete
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud resource-manager boundaries delete deletes an existing boundary
    given its ID and parent or its full resource name.

EXAMPLES
    To delete a boundary with ID BOUNDARY_ID in an organization with ID
    ORGANIZATION_ID, run:

        $ gcloud resource-manager boundaries delete BOUNDARY_ID \
            --organization=ORGANIZATION_ID

    To delete a boundary by full resource name, run:

        $ gcloud resource-manager boundaries delete \
            organizations/ORGANIZATION_ID/boundaries/BOUNDARY_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Boundary resource - The boundary to delete. The arguments in this group
     can be used to specify the attributes of this resource. This resource can
     be one of the following types:
     [cloudresourcemanager.organizations.boundaries,
     cloudresourcemanager.folders.boundaries].

     This must be specified.

       BOUNDARY
          ID of the boundary or fully qualified identifier for the boundary.

          To set the boundary attribute:
          + provide the argument boundary on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder ID or full resource name of the boundary.

          To set the folder attribute:
          + provide the argument boundary on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.folders.boundaries].

       --organization=ORGANIZATION
          Organization ID or full resource name of the boundary.

          To set the organization attribute:
          + provide the argument boundary on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.organizations.boundaries].

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager boundaries delete

        $ gcloud beta resource-manager boundaries delete
```

### gcloud resource-manager boundaries describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and the existing resources with placeholders (`BOUNDARY_ID`, `ORGANIZATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager boundaries describe - describe a boundary

SYNOPSIS
    gcloud resource-manager boundaries describe
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud resource-manager boundaries describe describes a boundary given its
    ID and parent or its full resource name.

EXAMPLES
    To describe a boundary with ID BOUNDARY_ID in an organization with ID
    ORGANIZATION_ID, run:

        $ gcloud resource-manager boundaries describe BOUNDARY_ID \
            --organization=ORGANIZATION_ID

    To describe a boundary by full resource name, run:

        $ gcloud resource-manager boundaries describe \
            organizations/ORGANIZATION_ID/boundaries/BOUNDARY_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Boundary resource - The boundary to describe. The arguments in this group
     can be used to specify the attributes of this resource. This resource can
     be one of the following types:
     [cloudresourcemanager.organizations.boundaries,
     cloudresourcemanager.folders.boundaries].

     This must be specified.

       BOUNDARY
          ID of the boundary or fully qualified identifier for the boundary.

          To set the boundary attribute:
          + provide the argument boundary on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder ID or full resource name of the boundary.

          To set the folder attribute:
          + provide the argument boundary on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.folders.boundaries].

       --organization=ORGANIZATION
          Organization ID or full resource name of the boundary.

          To set the organization attribute:
          + provide the argument boundary on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.organizations.boundaries].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager boundaries describe

        $ gcloud beta resource-manager boundaries describe
```

### gcloud resource-manager boundaries list

```text
NAME
    gcloud resource-manager boundaries list - list boundaries

SYNOPSIS
    gcloud resource-manager boundaries list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud resource-manager boundaries list lists all boundaries under the
    specified organization or folder.

EXAMPLES
    To list boundaries under an organization with ID 123456789012, run:

        $ gcloud resource-manager boundaries list --organization=123456789012

    To list boundaries under a folder with ID 456789012345, run:

        $ gcloud resource-manager boundaries list --folder=456789012345

REQUIRED FLAGS
     Parent resource of the boundary.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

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

        $ gcloud alpha resource-manager boundaries list

        $ gcloud beta resource-manager boundaries list
```

### gcloud resource-manager boundaries update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources with placeholders (`BOUNDARY_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager boundaries update - update a boundary

SYNOPSIS
    gcloud resource-manager boundaries update
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION) [--async]
        [--display-name=DISPLAY_NAME] [--etag=ETAG] [--tag-value=TAG_VALUE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud resource-manager boundaries update updates the display name or tag
    value of an existing boundary.

EXAMPLES
    To update a boundary with ID BOUNDARY_ID in an organization with ID
    ORGANIZATION_ID, run:

        $ gcloud resource-manager boundaries update BOUNDARY_ID \
            --organization=ORGANIZATION_ID --display-name="Updated Name" \
            --tag-value=staging

POSITIONAL ARGUMENTS
     Boundary resource - The boundary to update. The arguments in this group
     can be used to specify the attributes of this resource. This resource can
     be one of the following types:
     [cloudresourcemanager.organizations.boundaries,
     cloudresourcemanager.folders.boundaries].

     This must be specified.

       BOUNDARY
          ID of the boundary or fully qualified identifier for the boundary.

          To set the boundary attribute:
          + provide the argument boundary on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder ID or full resource name of the boundary.

          To set the folder attribute:
          + provide the argument boundary on the command line with a fully
            specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.folders.boundaries].

       --organization=ORGANIZATION
          Organization ID or full resource name of the boundary.

          To set the organization attribute:
          + provide the argument boundary on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudresourcemanager.organizations.boundaries].

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        Friendly display name to use for the boundary.

     --etag=ETAG
        The etag of the boundary.

     --tag-value=TAG_VALUE
        The short name of the tag value (e.g. production).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager boundaries update

        $ gcloud beta resource-manager boundaries update
```

### gcloud beta resource-manager boundaries create

```text
NAME
    gcloud beta resource-manager boundaries create - create a new boundary

SYNOPSIS
    gcloud beta resource-manager boundaries create
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION) [--async]
        [--display-name=DISPLAY_NAME] [--tag-key=TAG_KEY]
        [--tag-value=TAG_VALUE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager boundaries delete

```text
NAME
    gcloud beta resource-manager boundaries delete - delete a boundary

SYNOPSIS
    gcloud beta resource-manager boundaries delete
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager boundaries describe

```text
NAME
    gcloud beta resource-manager boundaries describe - describe a boundary

SYNOPSIS
    gcloud beta resource-manager boundaries describe
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager boundaries list

```text
NAME
    gcloud beta resource-manager boundaries list - list boundaries

SYNOPSIS
    gcloud beta resource-manager boundaries list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager boundaries update

```text
NAME
    gcloud beta resource-manager boundaries update - update a boundary

SYNOPSIS
    gcloud beta resource-manager boundaries update
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION) [--async]
        [--display-name=DISPLAY_NAME] [--etag=ETAG] [--tag-value=TAG_VALUE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager boundaries create

```text
NAME
    gcloud alpha resource-manager boundaries create - create a new boundary

SYNOPSIS
    gcloud alpha resource-manager boundaries create
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION) [--async]
        [--display-name=DISPLAY_NAME] [--tag-key=TAG_KEY]
        [--tag-value=TAG_VALUE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager boundaries delete

```text
NAME
    gcloud alpha resource-manager boundaries delete - delete a boundary

SYNOPSIS
    gcloud alpha resource-manager boundaries delete
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager boundaries describe

```text
NAME
    gcloud alpha resource-manager boundaries describe - describe a boundary

SYNOPSIS
    gcloud alpha resource-manager boundaries describe
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager boundaries list

```text
NAME
    gcloud alpha resource-manager boundaries list - list boundaries

SYNOPSIS
    gcloud alpha resource-manager boundaries list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager boundaries update

```text
NAME
    gcloud alpha resource-manager boundaries update - update a boundary

SYNOPSIS
    gcloud alpha resource-manager boundaries update
        (BOUNDARY : --folder=FOLDER --organization=ORGANIZATION) [--async]
        [--display-name=DISPLAY_NAME] [--etag=ETAG] [--tag-value=TAG_VALUE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud resource-manager boundaries create` | `BOUNDARY` | POSITIONAL ARGUMENTS | ID of the boundary or fully qualified identifier for the boundary. |
| `gcloud resource-manager boundaries create` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder ID or full resource name of the boundary. |
| `gcloud resource-manager boundaries create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID or full resource name of the boundary. |
| `gcloud resource-manager boundaries create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager boundaries create` | `--display-name=DISPLAY_NAME` | FLAGS | Friendly display name to use for the boundary. |
| `gcloud resource-manager boundaries create` | `--tag-key=TAG_KEY` | FLAGS | The namespaced name of the tag key (e.g. 123456789012/env). |
| `gcloud resource-manager boundaries create` | `--tag-value=TAG_VALUE` | FLAGS | The short name of the tag value (e.g. production). |
| `gcloud resource-manager boundaries delete` | `BOUNDARY` | POSITIONAL ARGUMENTS | ID of the boundary or fully qualified identifier for the boundary. |
| `gcloud resource-manager boundaries delete` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder ID or full resource name of the boundary. |
| `gcloud resource-manager boundaries delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID or full resource name of the boundary. |
| `gcloud resource-manager boundaries delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager boundaries describe` | `BOUNDARY` | POSITIONAL ARGUMENTS | ID of the boundary or fully qualified identifier for the boundary. |
| `gcloud resource-manager boundaries describe` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder ID or full resource name of the boundary. |
| `gcloud resource-manager boundaries describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID or full resource name of the boundary. |
| `gcloud resource-manager boundaries list` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud resource-manager boundaries list` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud resource-manager boundaries list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud resource-manager boundaries list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud resource-manager boundaries list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud resource-manager boundaries list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud resource-manager boundaries list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud resource-manager boundaries update` | `BOUNDARY` | POSITIONAL ARGUMENTS | ID of the boundary or fully qualified identifier for the boundary. |
| `gcloud resource-manager boundaries update` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder ID or full resource name of the boundary. |
| `gcloud resource-manager boundaries update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID or full resource name of the boundary. |
| `gcloud resource-manager boundaries update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager boundaries update` | `--display-name=DISPLAY_NAME` | FLAGS | Friendly display name to use for the boundary. |
| `gcloud resource-manager boundaries update` | `--etag=ETAG` | FLAGS | The etag of the boundary. |
| `gcloud resource-manager boundaries update` | `--tag-value=TAG_VALUE` | FLAGS | The short name of the tag value (e.g. production). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID` (replace it with your project). These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing). Replace the resource IDs in the example with your values, and check the target first by its ID and parent with the `describe` command of the same group where it exists. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BOUNDARY_ID`, `FOLDER_ID`, `ORGANIZATION_ID`), also in their descriptions; the IDs in read-only examples (such as `list`) and in flag descriptions are kept as the help gives them.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (resource IDs are written as placeholders only where the Adapted line of the example says so; otherwise they are kept as the help gives them), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same resource ID (and, where the command takes one, location) as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/boundaries (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
