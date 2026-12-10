---
source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/scopes
---

# gcloud logging scopes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud logging scopes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`, `LOG_SCOPE_ID`, `VIEW_ID_1`, `VIEW_ID_2`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging scopes create - create a log scope

SYNOPSIS
    gcloud logging scopes create LOG_SCOPE_ID
        --resource-names=[RESOURCE_NAMES,...] [--description=DESCRIPTION]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    After creating a log scope, you can use it to view logs in 1 or more
    resources.

EXAMPLES
    To create a log scope in a project, run:

        $ gcloud logging scopes create LOG_SCOPE_ID \
            --resource-names=projects/my-project \
            --project=PROJECT_ID

    To create a log scope in a project with a description, run:

        $ gcloud logging scopes create LOG_SCOPE_ID \
            --resource-names=projects/my-project --description="my
        custom log scope" \
            --project=PROJECT_ID

    To create a log scope that contains more than 1 resource, such as projects
    and views, run:

        $ gcloud logging scopes create LOG_SCOPE_ID \
            --resource-names=projects/my-project,projects/my-project2, \
            projects/PROJECT_ID/locations/global/buckets/BUCKET_ID/views/VIEW_ID_1, \
            projects/PROJECT_ID/locations/global/buckets/BUCKET_ID/views/VIEW_ID_2, \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     LOG_SCOPE_ID
        ID of the log scope to create.

REQUIRED FLAGS
     --resource-names=[RESOURCE_NAMES,...]
        Comma-separated list of resource names in this log scope. It could be
        one or more parent resources or one or more views. A log scope can
        include a maximum of 50 projects and a maximum of 100 resources in
        total. For example, projects/[PROJECT_ID],
        projects/[PROJECT_ID]/locations/[LOCATION_ID]/buckets/[BUCKET_ID]/views/[VIEW_ID]

OPTIONAL FLAGS
     --description=DESCRIPTION
        A textual description for the log scope.

     At most one of these can be specified:

       --folder=FOLDER_ID
          Folder of the log scope to create.

       --organization=ORGANIZATION_ID
          Organization of the log scope to create.

       --project=PROJECT_ID
          Project of the log scope to create.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud logging scopes create LOG_SCOPE_ID \
    --resource-names=projects/my-project \
    --description="my custom log scope" \
    --project=PROJECT_ID

gcloud logging scopes create LOG_SCOPE_ID \
    --resource-names=projects/my-project,projects/my-project2,projects/PROJECT_ID/locations/global/buckets/BUCKET_ID/views/VIEW_ID_1,projects/PROJECT_ID/locations/global/buckets/BUCKET_ID/views/VIEW_ID_2 \
    --project=PROJECT_ID
```

### gcloud logging scopes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`LOG_SCOPE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging scopes delete - delete a log scope

SYNOPSIS
    gcloud logging scopes delete LOG_SCOPE_ID
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a log scope, run:

        $ gcloud logging scopes delete LOG_SCOPE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     LOG_SCOPE_ID
        ID of the log scope to delete.

FLAGS
     At most one of these can be specified:

       --folder=FOLDER_ID
          Folder of the log scope to delete.

       --organization=ORGANIZATION_ID
          Organization of the log scope to delete.

       --project=PROJECT_ID
          Project of the log scope to delete.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud logging scopes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`LOG_SCOPE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging scopes describe - display information about a log scope

SYNOPSIS
    gcloud logging scopes describe LOG_SCOPE_ID
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display information about a log scope.

EXAMPLES
    To describe a log scope in a project, run:

        $ gcloud logging scopes describe LOG_SCOPE_ID --project=PROJECT_ID

POSITIONAL ARGUMENTS
     LOG_SCOPE_ID
        The ID of the log scope to describe.

FLAGS
     At most one of these can be specified:

       --folder=FOLDER_ID
          Folder of the log scope to describe.

       --organization=ORGANIZATION_ID
          Organization of the log scope to describe.

       --project=PROJECT_ID
          Project of the log scope to describe.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud logging scopes list

```text
NAME
    gcloud logging scopes list - list the defined log scopes

SYNOPSIS
    gcloud logging scopes list
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the log scopes for a project.

EXAMPLES
    To list the log scopes in a project, run:

        $ gcloud logging scopes list --project=my-project

FLAGS
     At most one of these can be specified:

       --folder=FOLDER_ID
          Folder of the log scopes to list.

       --organization=ORGANIZATION_ID
          Organization of the log scopes to list.

       --project=PROJECT_ID
          Project of the log scopes to list.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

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
```

### gcloud logging scopes update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`LOG_SCOPE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging scopes update - update a log scope

SYNOPSIS
    gcloud logging scopes update LOG_SCOPE_ID [--description=DESCRIPTION]
        [--resource-names=[RESOURCE_NAMES,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the properties of a log scope.

EXAMPLES
    To update the description of a log scope in a project, run:

        $ gcloud logging scopes update LOG_SCOPE_ID \
           --description=my-new-description --project=PROJECT_ID

    To update the resource name of a log scope in a project. Ensure that you
    provide all the resource names including the existing ones. For example, if
    the log scope has the resource name my-project, and you want to update the
    log scope to have the resource name another-project, run the following:

        $ gcloud logging scopes update LOG_SCOPE_ID \
           --resource-names=projects/my-project,projects/another-project \
           --project=PROJECT_ID

POSITIONAL ARGUMENTS
     LOG_SCOPE_ID
        The ID of the log scope to update.

FLAGS
     --description=DESCRIPTION
        A new description for the log scope.

     --resource-names=[RESOURCE_NAMES,...]
        A new set of resource names for the log scope.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud logging scopes create` | `LOG_SCOPE_ID` | POSITIONAL ARGUMENTS | ID of the log scope to create. |
| `gcloud logging scopes create` | `--resource-names=[RESOURCE_NAMES,...]` | REQUIRED FLAGS | Comma-separated list of resource names in this log scope. |
| `gcloud logging scopes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A textual description for the log scope. |
| `gcloud logging scopes create` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the log scope to create. |
| `gcloud logging scopes create` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the log scope to create. |
| `gcloud logging scopes create` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the log scope to create. |
| `gcloud logging scopes delete` | `LOG_SCOPE_ID` | POSITIONAL ARGUMENTS | ID of the log scope to delete. |
| `gcloud logging scopes delete` | `--folder=FOLDER_ID` | FLAGS | Folder of the log scope to delete. |
| `gcloud logging scopes delete` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the log scope to delete. |
| `gcloud logging scopes delete` | `--project=PROJECT_ID` | FLAGS | Project of the log scope to delete. |
| `gcloud logging scopes describe` | `LOG_SCOPE_ID` | POSITIONAL ARGUMENTS | The ID of the log scope to describe. |
| `gcloud logging scopes describe` | `--folder=FOLDER_ID` | FLAGS | Folder of the log scope to describe. |
| `gcloud logging scopes describe` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the log scope to describe. |
| `gcloud logging scopes describe` | `--project=PROJECT_ID` | FLAGS | Project of the log scope to describe. |
| `gcloud logging scopes list` | `--folder=FOLDER_ID` | FLAGS | Folder of the log scopes to list. |
| `gcloud logging scopes list` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the log scopes to list. |
| `gcloud logging scopes list` | `--project=PROJECT_ID` | FLAGS | Project of the log scopes to list. |
| `gcloud logging scopes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud logging scopes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud logging scopes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud logging scopes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud logging scopes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud logging scopes update` | `LOG_SCOPE_ID` | POSITIONAL ARGUMENTS | The ID of the log scope to update. |
| `gcloud logging scopes update` | `--description=DESCRIPTION` | FLAGS | A new description for the log scope. |
| `gcloud logging scopes update` | `--resource-names=[RESOURCE_NAMES,...]` | FLAGS | A new set of resource names for the log scope. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BUCKET_ID`, `LOG_SCOPE_ID`, `VIEW_ID_1`, `VIEW_ID_2`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the multi-resource example writes `--resource-names` as a comma list with spaces after the commas and a trailing comma; the shell splits it at the spaces (gcloud 593.0.0: "unrecognized arguments"), so the runnable form writes the list without spaces or the trailing comma.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/scopes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
