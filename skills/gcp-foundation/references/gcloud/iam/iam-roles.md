---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/roles
---

# gcloud iam roles

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam roles copy

Adapted (not in the official docs): in this help text, the `copy` examples name the organization and the destination project with placeholders (`ORGANIZATION_ID`, `PROJECT_ID`) and add no `--project`, because the destination is given by `--dest-organization` / `--dest-project`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam roles copy - create a role from an existing role

SYNOPSIS
    gcloud iam roles copy [--dest-organization=DEST_ORGANIZATION]
        [--dest-project=DEST_PROJECT] [--destination=DESTINATION]
        [--source=SOURCE] [--source-organization=SOURCE_ORGANIZATION]
        [--source-project=SOURCE_PROJECT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a role from an existing role.

EXAMPLES
    To create a copy of an existing role spanner.databaseAdmin into an
    organization with ORGANIZATION_ID, run:

        $ gcloud iam roles copy --source="roles/spanner.databaseAdmin" \
            --destination=CustomViewer --dest-organization=ORGANIZATION_ID

    To create a copy of an existing role spanner.databaseAdmin into a project
    with PROJECT_ID, run:

        $ gcloud iam roles copy --source="roles/spanner.databaseAdmin" \
            --destination=CustomSpannerDbAdmin --dest-project=PROJECT_ID

    To modify the newly created role see the roles update command.

FLAGS
     --dest-organization=DEST_ORGANIZATION
        The organization of the destination role.

     --dest-project=DEST_PROJECT
        The project of the destination role.

     --destination=DESTINATION
        The destination role ID for the new custom role. For example: viewer.

     --source=SOURCE
        The source role ID. For predefined roles, for example: roles/viewer.
        For custom roles, for example: myCompanyAdmin.

     --source-organization=SOURCE_ORGANIZATION
        The organization of the source role if it is an custom role.

     --source-project=SOURCE_PROJECT
        The project of the source role if it is an custom role.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam roles copy

        $ gcloud beta iam roles copy
```

### gcloud iam roles create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam roles create - create a custom role for a project or an
        organization

SYNOPSIS
    gcloud iam roles create ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID)
        [--file=FILE | --description=DESCRIPTION
          --permissions=PERMISSIONS --stage=STAGE --title=TITLE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a custom role with the provided information.

EXAMPLES
    To create a custom role ProjectUpdater from a YAML file, run:

        $ gcloud iam roles create ProjectUpdater --organization=12345 \
            --file=role_file_path

    To create a custom role ProjectUpdater with flags, run:

        $ gcloud iam roles create ProjectUpdater --project=PROJECT_ID \
            --title=ProjectUpdater \
            --description="Have access to get and update the project" \
            --permissions=resourcemanager.projects.get,resourcemanager.projects.update

POSITIONAL ARGUMENTS
     ROLE_ID
        ID of the custom role to create. You must also specify the
        --organization or --project flag.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --organization=ORGANIZATION
          Organization of the role you want to create.

       --project=PROJECT_ID
          Project of the role you want to create.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

OPTIONAL FLAGS
     At most one of these can be specified:

       --file=FILE
          The JSON or YAML file with the IAM Role to create. See
          https://docs.cloud.google.com/iam/docs/reference/rest/v1/projects.roles.

       Or at least one of these can be specified:

         Roles Settings

         --description=DESCRIPTION
            The description of the role you want to create.

         --permissions=PERMISSIONS
            The permissions of the role you want to create. Use commas to
            separate them.

         --stage=STAGE
            The state of the role you want to create. This represents a role's
            lifecycle phase: ALPHA, BETA, GA, DEPRECATED, DISABLED, EAP.

         --title=TITLE
            The title of the role you want to create.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam roles create

        $ gcloud beta iam roles create
```

### gcloud iam roles delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam roles delete - delete a custom role from an organization or a
        project

SYNOPSIS
    gcloud iam roles delete ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command deletes a role.

    This command can fail for the following reasons:
      o The role specified does not exist.
      o The active user does not have permission to access the given role.

EXAMPLES
    To delete the role ProjectUpdater of the organization 1234567, run:

        $ gcloud iam roles delete ProjectUpdater --organization=1234567

    To delete the role ProjectUpdater of the project PROJECT_ID, run:

        $ gcloud iam roles delete ProjectUpdater --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ROLE_ID
        ID of the custom role to delete. You must also specify the
        --organization or --project flag.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --organization=ORGANIZATION
          Organization of the role you want to delete.

       --project=PROJECT_ID
          Project of the role you want to delete.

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

NOTES
    These variants are also available:

        $ gcloud alpha iam roles delete

        $ gcloud beta iam roles delete
```

### gcloud iam roles describe

Adapted (not in the official docs): in this help text, the `describe` example writes the project name `myproject` as the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam roles describe - show metadata for a role

SYNOPSIS
    gcloud iam roles describe ROLE_ID
        [--organization=ORGANIZATION | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command shows metadata for a role.

    This command can fail for the following reasons:
      o The role specified does not exist.
      o The active user does not have permission to access the given role.

EXAMPLES
    To print metadata for the role spanner.databaseAdmin of the organization
    1234567, run:

        $ gcloud iam roles describe roles/spanner.databaseAdmin \
            --organization=1234567

    To print metadata for the role spanner.databaseAdmin of the project
    PROJECT_ID, run:

        $ gcloud iam roles describe roles/spanner.databaseAdmin \
            --project=PROJECT_ID

    To print metadata for a predefined role, spanner.databaseAdmin, run:

        $ gcloud iam roles describe roles/spanner.databaseAdmin

POSITIONAL ARGUMENTS
     ROLE_ID
        ID of the role to describe. Curated roles example: roles/viewer. Custom
        roles example: CustomRole. For custom roles, you must also specify the
        --organization or --project flag.

FLAGS
     At most one of these can be specified:

       --organization=ORGANIZATION
          Organization of the role you want to describe.

       --project=PROJECT_ID
          Project of the role you want to describe.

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

NOTES
    These variants are also available:

        $ gcloud alpha iam roles describe

        $ gcloud beta iam roles describe
```

### gcloud iam roles list

```text
NAME
    gcloud iam roles list - list predefined roles, or the custom roles for an
        organization or project

SYNOPSIS
    gcloud iam roles list [--show-deleted]
        [--organization=ORGANIZATION | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    When an organization or project is specified, this command lists the custom
    roles that are defined for that organization or project.

    Otherwise, this command lists IAM's predefined roles.

EXAMPLES
    To list custom roles for the organization 12345, run:

        $ gcloud iam roles list --organization=12345

    To list custom roles for the project myproject, run:

        $ gcloud iam roles list --project=myproject

    To list all predefined roles, run:

        $ gcloud iam roles list

FLAGS
     --show-deleted
        Show deleted roles by specifying this flag.

     At most one of these can be specified:

       --organization=ORGANIZATION
          Organization of the role you want to list.

       --project=PROJECT_ID
          Project of the role you want to list.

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

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam roles list

        $ gcloud beta iam roles list
```

### gcloud iam roles undelete

Adapted (not in the official docs): in this help text, the `undelete` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam roles undelete - undelete a custom role from an organization or
        a project

SYNOPSIS
    gcloud iam roles undelete ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command undeletes a role. Roles that have been deleted for certain
    long time can't be undeleted.

    This command can fail for the following reasons:
      o The role specified does not exist.
      o The active user does not have permission to access the given role.

EXAMPLES
    To undelete the role ProjectUpdater of the organization 1234567, run:

        $ gcloud iam roles undelete ProjectUpdater --organization=1234567

    To undelete the role ProjectUpdater of the project PROJECT_ID, run:

        $ gcloud iam roles undelete ProjectUpdater --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ROLE_ID
        ID of the custom role to undelete. You must also specify the
        --organization or --project flag.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --organization=ORGANIZATION
          Organization of the role you want to undelete.

       --project=PROJECT_ID
          Project of the role you want to undelete.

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

NOTES
    These variants are also available:

        $ gcloud alpha iam roles undelete

        $ gcloud beta iam roles undelete
```

### gcloud iam roles update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam roles update - update an IAM custom role

SYNOPSIS
    gcloud iam roles update ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID) [--file=FILE]
        [--add-permissions=ADD_PERMISSIONS --description=DESCRIPTION
          --permissions=PERMISSIONS
          --remove-permissions=REMOVE_PERMISSIONS --stage=STAGE --title=TITLE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command updates an IAM custom role.

EXAMPLES
    To update the role ProjectUpdater from a YAML file, run:

        $ gcloud iam roles update ProjectUpdater --organization=123 \
            --file=role_file_path

    To update the role ProjectUpdater with flags, run:

        $ gcloud iam roles update ProjectUpdater --project=PROJECT_ID \
            --permissions=permission1,permission2

POSITIONAL ARGUMENTS
     ROLE_ID
        ID of the custom role to update. You must also specify the
        --organization or --project flag.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --organization=ORGANIZATION
          Organization of the role you want to update.

       --project=PROJECT_ID
          Project of the role you want to update.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

OPTIONAL FLAGS
     --file=FILE
        The YAML file you want to use to update a role. Can not be specified
        with other flags except role-id.

     The following flags determine the fields need to be updated. You can
     update a role by specifying the following flags, or you can update a role
     from a YAML file by specifying the file flag.

     --add-permissions=ADD_PERMISSIONS
        The permissions you want to add to the role. Use commas to separate
        them.

     --description=DESCRIPTION
        The description of the role you want to update.

     --permissions=PERMISSIONS
        The permissions of the role you want to set. Use commas to separate
        them.

     --remove-permissions=REMOVE_PERMISSIONS
        The permissions you want to remove from the role. Use commas to
        separate them.

     --stage=STAGE
        The state of the role you want to update.

     --title=TITLE
        The title of the role you want to update.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam roles update

        $ gcloud beta iam roles update
```

### gcloud beta iam roles copy

```text
NAME
    gcloud beta iam roles copy - create a role from an existing role

SYNOPSIS
    gcloud beta iam roles copy [--dest-organization=DEST_ORGANIZATION]
        [--dest-project=DEST_PROJECT] [--destination=DESTINATION]
        [--source=SOURCE] [--source-organization=SOURCE_ORGANIZATION]
        [--source-project=SOURCE_PROJECT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam roles create

```text
NAME
    gcloud beta iam roles create - create a custom role for a project or an
        organization

SYNOPSIS
    gcloud beta iam roles create ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID)
        [--file=FILE | --description=DESCRIPTION
          --permissions=PERMISSIONS --stage=STAGE --title=TITLE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam roles delete

```text
NAME
    gcloud beta iam roles delete - delete a custom role from an organization or
        a project

SYNOPSIS
    gcloud beta iam roles delete ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam roles describe

```text
NAME
    gcloud beta iam roles describe - show metadata for a role

SYNOPSIS
    gcloud beta iam roles describe ROLE_ID
        [--organization=ORGANIZATION | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam roles list

```text
NAME
    gcloud beta iam roles list - list predefined roles, or the custom roles for
        an organization or project

SYNOPSIS
    gcloud beta iam roles list [--show-deleted]
        [--organization=ORGANIZATION | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam roles undelete

```text
NAME
    gcloud beta iam roles undelete - undelete a custom role from an
        organization or a project

SYNOPSIS
    gcloud beta iam roles undelete ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam roles update

```text
NAME
    gcloud beta iam roles update - update an IAM custom role

SYNOPSIS
    gcloud beta iam roles update ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID) [--file=FILE]
        [--add-permissions=ADD_PERMISSIONS --description=DESCRIPTION
          --permissions=PERMISSIONS
          --remove-permissions=REMOVE_PERMISSIONS --stage=STAGE --title=TITLE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam roles copy

```text
NAME
    gcloud alpha iam roles copy - create a role from an existing role

SYNOPSIS
    gcloud alpha iam roles copy [--dest-organization=DEST_ORGANIZATION]
        [--dest-project=DEST_PROJECT] [--destination=DESTINATION]
        [--source=SOURCE] [--source-organization=SOURCE_ORGANIZATION]
        [--source-project=SOURCE_PROJECT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam roles create

```text
NAME
    gcloud alpha iam roles create - create a custom role for a project or an
        organization

SYNOPSIS
    gcloud alpha iam roles create ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID)
        [--file=FILE | --description=DESCRIPTION
          --permissions=PERMISSIONS --stage=STAGE --title=TITLE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam roles delete

```text
NAME
    gcloud alpha iam roles delete - delete a custom role from an organization
        or a project

SYNOPSIS
    gcloud alpha iam roles delete ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam roles describe

```text
NAME
    gcloud alpha iam roles describe - show metadata for a role

SYNOPSIS
    gcloud alpha iam roles describe ROLE_ID
        [--organization=ORGANIZATION | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam roles list

```text
NAME
    gcloud alpha iam roles list - list predefined roles, or the custom roles
        for an organization or project

SYNOPSIS
    gcloud alpha iam roles list [--show-deleted]
        [--organization=ORGANIZATION | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam roles undelete

```text
NAME
    gcloud alpha iam roles undelete - undelete a custom role from an
        organization or a project

SYNOPSIS
    gcloud alpha iam roles undelete ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam roles update

```text
NAME
    gcloud alpha iam roles update - update an IAM custom role

SYNOPSIS
    gcloud alpha iam roles update ROLE_ID
        (--organization=ORGANIZATION | --project=PROJECT_ID) [--file=FILE]
        [--add-permissions=ADD_PERMISSIONS --description=DESCRIPTION
          --permissions=PERMISSIONS
          --remove-permissions=REMOVE_PERMISSIONS --stage=STAGE --title=TITLE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam roles copy` | `--dest-organization=DEST_ORGANIZATION` | FLAGS | The organization of the destination role. |
| `gcloud iam roles copy` | `--dest-project=DEST_PROJECT` | FLAGS | The project of the destination role. |
| `gcloud iam roles copy` | `--destination=DESTINATION` | FLAGS | The destination role ID for the new custom role. |
| `gcloud iam roles copy` | `--source=SOURCE` | FLAGS | The source role ID. |
| `gcloud iam roles copy` | `--source-organization=SOURCE_ORGANIZATION` | FLAGS | The organization of the source role if it is an custom role. |
| `gcloud iam roles copy` | `--source-project=SOURCE_PROJECT` | FLAGS | The project of the source role if it is an custom role. |
| `gcloud iam roles create` | `ROLE_ID` | POSITIONAL ARGUMENTS | ID of the custom role to create. |
| `gcloud iam roles create` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization of the role you want to create. |
| `gcloud iam roles create` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project of the role you want to create. |
| `gcloud iam roles create` | `--file=FILE` | OPTIONAL FLAGS | The JSON or YAML file with the IAM Role to create. |
| `gcloud iam roles create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description of the role you want to create. |
| `gcloud iam roles create` | `--permissions=PERMISSIONS` | OPTIONAL FLAGS | The permissions of the role you want to create. |
| `gcloud iam roles create` | `--stage=STAGE` | OPTIONAL FLAGS | The state of the role you want to create. |
| `gcloud iam roles create` | `--title=TITLE` | OPTIONAL FLAGS | The title of the role you want to create. |
| `gcloud iam roles delete` | `ROLE_ID` | POSITIONAL ARGUMENTS | ID of the custom role to delete. |
| `gcloud iam roles delete` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization of the role you want to delete. |
| `gcloud iam roles delete` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project of the role you want to delete. |
| `gcloud iam roles describe` | `ROLE_ID` | POSITIONAL ARGUMENTS | ID of the role to describe. |
| `gcloud iam roles describe` | `--organization=ORGANIZATION` | FLAGS | Organization of the role you want to describe. |
| `gcloud iam roles describe` | `--project=PROJECT_ID` | FLAGS | Project of the role you want to describe. |
| `gcloud iam roles list` | `--show-deleted` | FLAGS | Show deleted roles by specifying this flag. |
| `gcloud iam roles list` | `--organization=ORGANIZATION` | FLAGS | Organization of the role you want to list. |
| `gcloud iam roles list` | `--project=PROJECT_ID` | FLAGS | Project of the role you want to list. |
| `gcloud iam roles list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iam roles list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iam roles list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iam roles undelete` | `ROLE_ID` | POSITIONAL ARGUMENTS | ID of the custom role to undelete. |
| `gcloud iam roles undelete` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization of the role you want to undelete. |
| `gcloud iam roles undelete` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project of the role you want to undelete. |
| `gcloud iam roles update` | `ROLE_ID` | POSITIONAL ARGUMENTS | ID of the custom role to update. |
| `gcloud iam roles update` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization of the role you want to update. |
| `gcloud iam roles update` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project of the role you want to update. |
| `gcloud iam roles update` | `--file=FILE` | OPTIONAL FLAGS | The YAML file you want to use to update a role. |
| `gcloud iam roles update` | `--add-permissions=ADD_PERMISSIONS` | OPTIONAL FLAGS | The permissions you want to add to the role. |
| `gcloud iam roles update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description of the role you want to update. |
| `gcloud iam roles update` | `--permissions=PERMISSIONS` | OPTIONAL FLAGS | The permissions of the role you want to set. |
| `gcloud iam roles update` | `--remove-permissions=REMOVE_PERMISSIONS` | OPTIONAL FLAGS | The permissions you want to remove from the role. |
| `gcloud iam roles update` | `--stage=STAGE` | OPTIONAL FLAGS | The state of the role you want to update. |
| `gcloud iam roles update` | `--title=TITLE` | OPTIONAL FLAGS | The title of the role you want to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `undelete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the `copy` examples in `gcloud help` name the organization as `1234567`; the examples here write it as the `ORGANIZATION_ID` placeholder. The destination is given by `--dest-organization` / `--dest-project`, so no `--project` is added. Replace the placeholders with your values.
- Corrected from the official docs (examples for checking before a change): the `describe` example in `gcloud help` writes the project name `myproject` as a project ID; the example here writes it as the `PROJECT_ID` placeholder, which `--project` takes for a project role. Give it the same project and role ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/roles (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
