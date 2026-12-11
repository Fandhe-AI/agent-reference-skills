---
source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/saved-queries
---

# gcloud logging saved-queries

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud logging saved-queries create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder (the saved query that the example creates keeps its name `my-saved-query`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging saved-queries create - create a Logging saved query

SYNOPSIS
    gcloud logging saved-queries create --display-name=DISPLAY_NAME
        --location=LOCATION --visibility=VISIBILITY
        (--sql-query-text=SQL_QUERY_TEXT | --log-filter=LOG_FILTER
          --summary-fields=SUMMARY_FIELDS --summary-field-end=SUMMARY_FIELD_END
          | --summary-field-start=SUMMARY_FIELD_START)
        [--description=DESCRIPTION] [--id=ID]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a saved query.

EXAMPLES
    To create a saved query in a project, run:

        $ gcloud logging saved-queries create --id=my-saved-query \
           --location=global --display-name="My saved query" \
           --visibility=private --sql-query-text="SELECT * FROM my_table" \
           --project=PROJECT_ID

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Display name for the saved query.

     --location=LOCATION
        Location to create the saved query in.

     --visibility=VISIBILITY
        Visibility of the saved query. VISIBILITY must be one of: private,
        shared.

     Exactly one of these must be specified:

       --sql-query-text=SQL_QUERY_TEXT
          SQL query text.

       Or at least one of these can be specified:

         --log-filter=LOG_FILTER
            Filter expression for the log-based query.

         --summary-fields=SUMMARY_FIELDS
            Comma-separated list of fields to include in the summary. This flag
            must be specified if --summary-field-start or --summary-field-end
            are provided.

         At most one of these can be specified:

           --summary-field-end=SUMMARY_FIELD_END
              Setting for number of characters to display for each summary
              field: characters will be counted from the end of the string.
              Requires the --summary-fields flag to be specified as well.

           --summary-field-start=SUMMARY_FIELD_START
              Setting for number of characters to display for each summary
              field: characters will be counted from the start of the string.
              Requires the --summary-fields flag to be specified as well.

OPTIONAL FLAGS
     --description=DESCRIPTION
        A textual description for the saved query.

     --id=ID
        ID of the saved query to create.

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the saved query to create.

       --folder=FOLDER_ID
          Folder of the saved query to create.

       --organization=ORGANIZATION_ID
          Organization of the saved query to create.

       --project=PROJECT_ID
          Project of the saved query to create.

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

### gcloud logging saved-queries delete

```text
NAME
    gcloud logging saved-queries delete - delete a Logging saved query

SYNOPSIS
    gcloud logging saved-queries delete ID --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a saved query.

EXAMPLES
    To delete a saved query in a project, run:

        $ gcloud logging saved-queries delete MY_QUERY_ID \
            --project=MY_PROJECT_ID --location=global

POSITIONAL ARGUMENTS
     ID
        ID of the saved query to delete.

REQUIRED FLAGS
     --location=LOCATION
        Location of the saved query to delete.

OPTIONAL FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the saved query to delete.

       --folder=FOLDER_ID
          Folder of the saved query to delete.

       --organization=ORGANIZATION_ID
          Organization of the saved query to delete.

       --project=PROJECT_ID
          Project of the saved query to delete.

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

### gcloud logging saved-queries describe

```text
NAME
    gcloud logging saved-queries describe - a command that describes a Logging
        saved query

SYNOPSIS
    gcloud logging saved-queries describe ID --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a saved query.

EXAMPLES
    To describe a saved query in a project, run:

        $ gcloud logging saved-queries describe ID --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     ID
        ID of the saved query to describe.

REQUIRED FLAGS
     --location=LOCATION
        Location of the saved query to describe.

OPTIONAL FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the saved query to describe.

       --folder=FOLDER_ID
          Folder of the saved query to describe.

       --organization=ORGANIZATION_ID
          Organization of the saved query to describe.

       --project=PROJECT_ID
          Project of the saved query to describe.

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

### gcloud logging saved-queries list

```text
NAME
    gcloud logging saved-queries list - list Logging saved queries

SYNOPSIS
    gcloud logging saved-queries list --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List saved queries for a parent resource. (project, billing account,
    folder, or organization)

EXAMPLES
    To list saved queries in a project, run:

        $ gcloud logging saved-queries list --location=LOCATION \
            --project=PROJECT_ID

REQUIRED FLAGS
     --location=LOCATION
        Location of the saved queries to list.

FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the parent resource for saved queries to list.

       --folder=FOLDER_ID
          Folder of the parent resource for saved queries to list.

       --organization=ORGANIZATION_ID
          Organization of the parent resource for saved queries to list.

       --project=PROJECT_ID
          Project of the parent resource for saved queries to list.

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

### gcloud logging saved-queries update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SAVED_QUERY_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging saved-queries update - update Logging saved queries

SYNOPSIS
    gcloud logging saved-queries update SAVED_QUERY_ID
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--location=LOCATION] [--name=NAME] [--visibility=VISIBILITY]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--sql-query-text=SQL_QUERY_TEXT
          | --add-summary-field=ADD_SUMMARY_FIELD --clear-summary-fields
          --log-filter=LOG_FILTER --remove-summary-field=REMOVE_SUMMARY_FIELD
          --summary-field-end=SUMMARY_FIELD_END
          | --summary-field-start=SUMMARY_FIELD_START] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a saved query.

EXAMPLES
    To update the display name and description of a saved query, run:

        $ gcloud logging saved-queries update SAVED_QUERY_ID \
            --display-name="New Name" --description="New Description" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SAVED_QUERY_ID
        ID of the saved query to update.

FLAGS
     --description=DESCRIPTION
        The description of the saved query.

     --display-name=DISPLAY_NAME
        The display name of the saved query.

     --location=LOCATION
        Location of the saved query.

     --name=NAME
        The resource name of the saved query.

     --visibility=VISIBILITY
        The visibility of the saved query.

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the saved query to update.

       --folder=FOLDER_ID
          Folder of the saved query to update.

       --organization=ORGANIZATION_ID
          Organization of the saved query to update.

       --project=PROJECT_ID
          Project of the saved query to update.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

     At most one of these can be specified:

       --sql-query-text=SQL_QUERY_TEXT
          The SQL query text. If this argument is specified, no LoggingQuery
          arguments (--log-filter, --add-summary-field, etc.) may be specified.

       Or at least one of these can be specified:

         --add-summary-field=ADD_SUMMARY_FIELD
            Add a summary field.

         --clear-summary-fields
            Clear all summary fields.

         --log-filter=LOG_FILTER
            The logging filter. If this argument is specified, --sql-query-text
            may not be specified.

         --remove-summary-field=REMOVE_SUMMARY_FIELD
            Remove a summary field.

         At most one of these can be specified:

           --summary-field-end=SUMMARY_FIELD_END
              Summary field end.

           --summary-field-start=SUMMARY_FIELD_START
              Summary field start.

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
| `gcloud logging saved-queries create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name for the saved query. |
| `gcloud logging saved-queries create` | `--location=LOCATION` | REQUIRED FLAGS | Location to create the saved query in. |
| `gcloud logging saved-queries create` | `--visibility=VISIBILITY` | REQUIRED FLAGS | Visibility of the saved query. |
| `gcloud logging saved-queries create` | `--sql-query-text=SQL_QUERY_TEXT` | REQUIRED FLAGS | SQL query text. |
| `gcloud logging saved-queries create` | `--log-filter=LOG_FILTER` | REQUIRED FLAGS | Filter expression for the log-based query. |
| `gcloud logging saved-queries create` | `--summary-fields=SUMMARY_FIELDS` | REQUIRED FLAGS | Comma-separated list of fields to include in the summary. |
| `gcloud logging saved-queries create` | `--summary-field-end=SUMMARY_FIELD_END` | REQUIRED FLAGS | Setting for number of characters to display for each summary field: characters will be counted from the end of the string. |
| `gcloud logging saved-queries create` | `--summary-field-start=SUMMARY_FIELD_START` | REQUIRED FLAGS | Setting for number of characters to display for each summary field: characters will be counted from the start of the string. |
| `gcloud logging saved-queries create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A textual description for the saved query. |
| `gcloud logging saved-queries create` | `--id=ID` | OPTIONAL FLAGS | ID of the saved query to create. |
| `gcloud logging saved-queries create` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the saved query to create. |
| `gcloud logging saved-queries create` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the saved query to create. |
| `gcloud logging saved-queries create` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the saved query to create. |
| `gcloud logging saved-queries create` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the saved query to create. |
| `gcloud logging saved-queries delete` | `ID` | POSITIONAL ARGUMENTS | ID of the saved query to delete. |
| `gcloud logging saved-queries delete` | `--location=LOCATION` | REQUIRED FLAGS | Location of the saved query to delete. |
| `gcloud logging saved-queries delete` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the saved query to delete. |
| `gcloud logging saved-queries delete` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the saved query to delete. |
| `gcloud logging saved-queries delete` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the saved query to delete. |
| `gcloud logging saved-queries delete` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the saved query to delete. |
| `gcloud logging saved-queries describe` | `ID` | POSITIONAL ARGUMENTS | ID of the saved query to describe. |
| `gcloud logging saved-queries describe` | `--location=LOCATION` | REQUIRED FLAGS | Location of the saved query to describe. |
| `gcloud logging saved-queries describe` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the saved query to describe. |
| `gcloud logging saved-queries describe` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the saved query to describe. |
| `gcloud logging saved-queries describe` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the saved query to describe. |
| `gcloud logging saved-queries describe` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the saved query to describe. |
| `gcloud logging saved-queries list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the saved queries to list. |
| `gcloud logging saved-queries list` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the parent resource for saved queries to list. |
| `gcloud logging saved-queries list` | `--folder=FOLDER_ID` | FLAGS | Folder of the parent resource for saved queries to list. |
| `gcloud logging saved-queries list` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the parent resource for saved queries to list. |
| `gcloud logging saved-queries list` | `--project=PROJECT_ID` | FLAGS | Project of the parent resource for saved queries to list. |
| `gcloud logging saved-queries list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud logging saved-queries list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud logging saved-queries list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud logging saved-queries list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud logging saved-queries list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud logging saved-queries update` | `SAVED_QUERY_ID` | POSITIONAL ARGUMENTS | ID of the saved query to update. |
| `gcloud logging saved-queries update` | `--description=DESCRIPTION` | FLAGS | The description of the saved query. |
| `gcloud logging saved-queries update` | `--display-name=DISPLAY_NAME` | FLAGS | The display name of the saved query. |
| `gcloud logging saved-queries update` | `--location=LOCATION` | FLAGS | Location of the saved query. |
| `gcloud logging saved-queries update` | `--name=NAME` | FLAGS | The resource name of the saved query. |
| `gcloud logging saved-queries update` | `--visibility=VISIBILITY` | FLAGS | The visibility of the saved query. |
| `gcloud logging saved-queries update` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the saved query to update. |
| `gcloud logging saved-queries update` | `--folder=FOLDER_ID` | FLAGS | Folder of the saved query to update. |
| `gcloud logging saved-queries update` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the saved query to update. |
| `gcloud logging saved-queries update` | `--project=PROJECT_ID` | FLAGS | Project of the saved query to update. |
| `gcloud logging saved-queries update` | `--sql-query-text=SQL_QUERY_TEXT` | FLAGS | The SQL query text. |
| `gcloud logging saved-queries update` | `--add-summary-field=ADD_SUMMARY_FIELD` | FLAGS | Add a summary field. |
| `gcloud logging saved-queries update` | `--clear-summary-fields` | FLAGS | Clear all summary fields. |
| `gcloud logging saved-queries update` | `--log-filter=LOG_FILTER` | FLAGS | The logging filter. |
| `gcloud logging saved-queries update` | `--remove-summary-field=REMOVE_SUMMARY_FIELD` | FLAGS | Remove a summary field. |
| `gcloud logging saved-queries update` | `--summary-field-end=SUMMARY_FIELD_END` | FLAGS | Summary field end. |
| `gcloud logging saved-queries update` | `--summary-field-start=SUMMARY_FIELD_START` | FLAGS | Summary field start. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SAVED_QUERY_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/saved-queries (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
