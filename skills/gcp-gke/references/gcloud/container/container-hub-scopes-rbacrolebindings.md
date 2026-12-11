---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/hub/scopes/rbacrolebindings
---

# gcloud container hub scopes rbacrolebindings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container hub scopes rbacrolebindings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_ROLE`), and adds `--location=LOCATION`, which the SYNOPSIS requires; the email addresses and domains on real email domains use the reserved `example.com` domain; the viewer example passes `--role=view`, one of the values that `--role` accepts (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container hub scopes rbacrolebindings create - create an RBAC
        RoleBinding

SYNOPSIS
    gcloud container hub scopes rbacrolebindings create
        (NAME : --location=LOCATION --scope=SCOPE)
        (--custom-role=CUSTOM_ROLE | --role=ROLE) (--group=GROUP | --user=USER)
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can fail for the following reasons:
      o The RBAC RoleBinding already exists.
      o The caller does not have permission to access the given scope.

EXAMPLES
    To create an admin RBAC RoleBinding RBRB in scope SCOPE for user
    person@example.com, run:

        $ gcloud container hub scopes rbacrolebindings create RBRB \
            --scope=SCOPE --role=admin --user=person@example.com \
            --project=PROJECT_ID \
            --location=LOCATION

    To create a viewer RBAC RoleBinding RBRB in scope SCOPE for group
    people@example.com, run:

        $ gcloud container hub scopes rbacrolebindings create RBRB \
            --scope=SCOPE --role=view --group=people@example.com \
            --project=PROJECT_ID \
            --location=LOCATION

    To create an RBAC RoleBinding with a custom role custom-role in scope SCOPE
    for user person@example.com, run:

        $ gcloud container hub scopes rbacrolebindings create RBRB \
            --scope=SCOPE --role=admin --user=person@example.com \
            --custom-role=CUSTOM_ROLE \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Rbacrolebinding resource - The group of arguments defining an
     RBACRoleBinding. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument NAME on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the rbacrolebinding or fully qualified identifier for the
          rbacrolebinding.

          To set the rbacrolebinding attribute:
          + provide the argument NAME on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location for the rbacrolebinding.

          To set the location attribute:
          + provide the argument NAME on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property gkehub/location.

       --scope=SCOPE
          Name of the rbacrolebinding.

          To set the scope attribute:
          + provide the argument NAME on the command line with a fully
            specified name;
          + provide the argument --scope on the command line.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --custom-role=CUSTOM_ROLE
          Custom role to assign to principal.

       --role=ROLE
          Predefined role to assign to principal (admin, edit, view). ROLE must
          be one of: admin, edit, view.

     Exactly one of these must be specified:

       --group=GROUP
          Group for the RoleBinding.

       --user=USER
          User for the RoleBinding.

OPTIONAL FLAGS
     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container hub scopes rbacrolebindings create

        $ gcloud beta container hub scopes rbacrolebindings create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud container hub scopes rbacrolebindings create RBRB \
    --scope=SCOPE \
    --user=person@example.com \
    --custom-role=CUSTOM_ROLE \
    --project=PROJECT_ID \
    --location=LOCATION
```

### gcloud container hub scopes rbacrolebindings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container hub scopes rbacrolebindings delete - delete a fleet scope
        RBAC RoleBinding

SYNOPSIS
    gcloud container hub scopes rbacrolebindings delete
        (NAME : --location=LOCATION --scope=SCOPE) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can fail for the following reasons:
      o The RoleBinding specified does not exist.
      o The caller does not have permission to access the given RoleBinding.

EXAMPLES
    To delete RBAC RoleBinding RBRB in scope SCOPE in the active project:

        $ gcloud container hub scopes rbacrolebindings delete RBRB \
            --scope=SCOPE \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Rbacrolebinding resource - The group of arguments defining an
     RBACRoleBinding. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument NAME on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the rbacrolebinding or fully qualified identifier for the
          rbacrolebinding.

          To set the rbacrolebinding attribute:
          + provide the argument NAME on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location for the rbacrolebinding.

          To set the location attribute:
          + provide the argument NAME on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property gkehub/location.

       --scope=SCOPE
          Name of the rbacrolebinding.

          To set the scope attribute:
          + provide the argument NAME on the command line with a fully
            specified name;
          + provide the argument --scope on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container hub scopes rbacrolebindings delete

        $ gcloud beta container hub scopes rbacrolebindings delete
```

### gcloud container hub scopes rbacrolebindings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container hub scopes rbacrolebindings describe - show fleet scope
        RBAC RoleBinding information

SYNOPSIS
    gcloud container hub scopes rbacrolebindings describe
        (NAME : --location=LOCATION --scope=SCOPE) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can fail for the following reasons:
      o The RoleBinding specified does not exist in the project.
      o The caller does not have permission to access the RoleBinding.

EXAMPLES
    To print metadata for RBAC RoleBinding RBRB in the scope SCOPE, run:

        $ gcloud container hub scopes rbacrolebindings describe RBRB \
            --scope=SCOPE \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Rbacrolebinding resource - The group of arguments defining an
     RBACRoleBinding. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument NAME on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the rbacrolebinding or fully qualified identifier for the
          rbacrolebinding.

          To set the rbacrolebinding attribute:
          + provide the argument NAME on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location for the rbacrolebinding.

          To set the location attribute:
          + provide the argument NAME on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property gkehub/location.

       --scope=SCOPE
          Name of the rbacrolebinding.

          To set the scope attribute:
          + provide the argument NAME on the command line with a fully
            specified name;
          + provide the argument --scope on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container hub scopes rbacrolebindings describe

        $ gcloud beta container hub scopes rbacrolebindings describe
```

### gcloud container hub scopes rbacrolebindings list

```text
NAME
    gcloud container hub scopes rbacrolebindings list - list RBAC RoleBindings
        in a fleet scope

SYNOPSIS
    gcloud container hub scopes rbacrolebindings list --scope=SCOPE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can fail for the following reasons:
      o The scope specified does not exist.
      o The user does not have access to the specified scope.

EXAMPLES
    The following command lists RBAC RoleBindings in scope SCOPE in project
    PROJECT_ID:

        $ gcloud container hub scopes rbacrolebindings list --scope=SCOPE \
            --project=PROJECT_ID

REQUIRED FLAGS
     --scope=SCOPE
        Name of the fleet scope to list RBAC RoleBindings from.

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

        $ gcloud alpha container hub scopes rbacrolebindings list

        $ gcloud beta container hub scopes rbacrolebindings list
```

### gcloud container hub scopes rbacrolebindings update

Adapted (not in the official docs): in this help text, the `--clear-labels` example in the flag descriptions that `gcloud help` writes on one line with the command adds the arguments that the SYNOPSIS requires and the target project (`NAME_ID --location=LOCATION --scope=SCOPE --project=PROJECT_ID`); the other `--clear-labels` example is left verbatim (Notes); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_ROLE`), and adds `--location=LOCATION`, which the SYNOPSIS requires; the email addresses and domains on real email domains use the reserved `example.com` domain; the viewer example passes `--role=view`, one of the values that `--role` accepts (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container hub scopes rbacrolebindings update - update a fleet scope
        RBAC RoleBinding

SYNOPSIS
    gcloud container hub scopes rbacrolebindings update
        (NAME : --location=LOCATION --scope=SCOPE)
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--custom-role=CUSTOM_ROLE | --role=ROLE] [--group=GROUP | --user=USER]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can fail for the following reasons:
      o The RoleBinding does not exist in the project.
      o The caller does not have permission to access the RoleBinding.

EXAMPLES
    To update the RBAC RoleBinding RBRB in scope SCOPE in the active project to
    the viewer role:

        $ gcloud container hub scopes rbacrolebindings update RBRB \
            --scope=SCOPE --role=view \
            --project=PROJECT_ID \
            --location=LOCATION

    To update the RBAC RoleBinding RBRB in scope SCOPE in the active project to
    the custom role custom-role:

        $ gcloud container hub scopes rbacrolebindings update RBRB \
            --scope=SCOPE --custom-role=CUSTOM_ROLE \
            --project=PROJECT_ID \
            --location=LOCATION

    To update the RBAC RoleBinding RBRB in scope SCOPE in the active project to
    the user someone@example.com:

        $ gcloud container hub scopes rbacrolebindings update RBRB \
            --scope=SCOPE --user=someone@example.com \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Rbacrolebinding resource - The group of arguments defining an
     RBACRoleBinding. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument NAME on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the rbacrolebinding or fully qualified identifier for the
          rbacrolebinding.

          To set the rbacrolebinding attribute:
          + provide the argument NAME on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location for the rbacrolebinding.

          To set the location attribute:
          + provide the argument NAME on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property gkehub/location.

       --scope=SCOPE
          Name of the rbacrolebinding.

          To set the scope attribute:
          + provide the argument NAME on the command line with a fully
            specified name;
          + provide the argument --scope on the command line.

FLAGS
     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud container hub scopes rbacrolebindings update NAME_ID --location=LOCATION --scope=SCOPE --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud container hub scopes rbacrolebindings update \
                --clear-labels --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --custom-role=CUSTOM_ROLE
          Custom role to assign to principal.

       --role=ROLE
          Predefined role to assign to principal (admin, edit, view). ROLE must
          be one of: admin, edit, view.

     At most one of these can be specified:

       --group=GROUP
          Group for the RBACRoleBinding to update to.

       --user=USER
          User for the RBACRoleBinding to update to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container hub scopes rbacrolebindings update

        $ gcloud beta container hub scopes rbacrolebindings update
```

### gcloud beta container hub scopes rbacrolebindings create

```text
NAME
    gcloud beta container hub scopes rbacrolebindings create - create an RBAC
        RoleBinding

SYNOPSIS
    gcloud beta container hub scopes rbacrolebindings create
        (NAME : --location=LOCATION --scope=SCOPE)
        (--custom-role=CUSTOM_ROLE | --role=ROLE) (--group=GROUP | --user=USER)
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container hub scopes rbacrolebindings delete

```text
NAME
    gcloud beta container hub scopes rbacrolebindings delete - delete a fleet
        scope RBAC RoleBinding

SYNOPSIS
    gcloud beta container hub scopes rbacrolebindings delete
        (NAME : --location=LOCATION --scope=SCOPE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container hub scopes rbacrolebindings describe

```text
NAME
    gcloud beta container hub scopes rbacrolebindings describe - show fleet
        scope RBAC RoleBinding information

SYNOPSIS
    gcloud beta container hub scopes rbacrolebindings describe
        (NAME : --location=LOCATION --scope=SCOPE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container hub scopes rbacrolebindings list

```text
NAME
    gcloud beta container hub scopes rbacrolebindings list - list RBAC
        RoleBindings in a fleet scope

SYNOPSIS
    gcloud beta container hub scopes rbacrolebindings list --scope=SCOPE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container hub scopes rbacrolebindings update

```text
NAME
    gcloud beta container hub scopes rbacrolebindings update - update a fleet
        scope RBAC RoleBinding

SYNOPSIS
    gcloud beta container hub scopes rbacrolebindings update
        (NAME : --location=LOCATION --scope=SCOPE)
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--custom-role=CUSTOM_ROLE | --role=ROLE] [--group=GROUP | --user=USER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container hub scopes rbacrolebindings create

```text
NAME
    gcloud alpha container hub scopes rbacrolebindings create - create an RBAC
        RoleBinding

SYNOPSIS
    gcloud alpha container hub scopes rbacrolebindings create
        (NAME : --location=LOCATION --scope=SCOPE)
        (--custom-role=CUSTOM_ROLE | --role=ROLE) (--group=GROUP | --user=USER)
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container hub scopes rbacrolebindings delete

```text
NAME
    gcloud alpha container hub scopes rbacrolebindings delete - delete a fleet
        scope RBAC RoleBinding

SYNOPSIS
    gcloud alpha container hub scopes rbacrolebindings delete
        (NAME : --location=LOCATION --scope=SCOPE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container hub scopes rbacrolebindings describe

```text
NAME
    gcloud alpha container hub scopes rbacrolebindings describe - show fleet
        scope RBAC RoleBinding information

SYNOPSIS
    gcloud alpha container hub scopes rbacrolebindings describe
        (NAME : --location=LOCATION --scope=SCOPE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container hub scopes rbacrolebindings list

```text
NAME
    gcloud alpha container hub scopes rbacrolebindings list - list RBAC
        RoleBindings in a fleet scope

SYNOPSIS
    gcloud alpha container hub scopes rbacrolebindings list --scope=SCOPE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container hub scopes rbacrolebindings update

```text
NAME
    gcloud alpha container hub scopes rbacrolebindings update - update a fleet
        scope RBAC RoleBinding

SYNOPSIS
    gcloud alpha container hub scopes rbacrolebindings update
        (NAME : --location=LOCATION --scope=SCOPE)
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--custom-role=CUSTOM_ROLE | --role=ROLE] [--group=GROUP | --user=USER]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container hub scopes rbacrolebindings create` | `NAME` | POSITIONAL ARGUMENTS | ID of the rbacrolebinding or fully qualified identifier for the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location for the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings create` | `--scope=SCOPE` | POSITIONAL ARGUMENTS | Name of the fleet scope that contains the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings create` | `--custom-role=CUSTOM_ROLE` | REQUIRED FLAGS | Custom role to assign to principal. |
| `gcloud container hub scopes rbacrolebindings create` | `--role=ROLE` | REQUIRED FLAGS | Predefined role to assign to principal (admin, edit, view). |
| `gcloud container hub scopes rbacrolebindings create` | `--group=GROUP` | REQUIRED FLAGS | Group for the RoleBinding. |
| `gcloud container hub scopes rbacrolebindings create` | `--user=USER` | REQUIRED FLAGS | User for the RoleBinding. |
| `gcloud container hub scopes rbacrolebindings create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud container hub scopes rbacrolebindings delete` | `NAME` | POSITIONAL ARGUMENTS | ID of the rbacrolebinding or fully qualified identifier for the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location for the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings delete` | `--scope=SCOPE` | POSITIONAL ARGUMENTS | Name of the fleet scope that contains the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings describe` | `NAME` | POSITIONAL ARGUMENTS | ID of the rbacrolebinding or fully qualified identifier for the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location for the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings describe` | `--scope=SCOPE` | POSITIONAL ARGUMENTS | Name of the fleet scope that contains the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings list` | `--scope=SCOPE` | REQUIRED FLAGS | Name of the fleet scope to list RBAC RoleBindings from. |
| `gcloud container hub scopes rbacrolebindings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container hub scopes rbacrolebindings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container hub scopes rbacrolebindings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container hub scopes rbacrolebindings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container hub scopes rbacrolebindings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container hub scopes rbacrolebindings update` | `NAME` | POSITIONAL ARGUMENTS | ID of the rbacrolebinding or fully qualified identifier for the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location for the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings update` | `--scope=SCOPE` | POSITIONAL ARGUMENTS | Name of the fleet scope that contains the rbacrolebinding. |
| `gcloud container hub scopes rbacrolebindings update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud container hub scopes rbacrolebindings update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud container hub scopes rbacrolebindings update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud container hub scopes rbacrolebindings update` | `--custom-role=CUSTOM_ROLE` | FLAGS | Custom role to assign to principal. |
| `gcloud container hub scopes rbacrolebindings update` | `--role=ROLE` | FLAGS | Predefined role to assign to principal (admin, edit, view). |
| `gcloud container hub scopes rbacrolebindings update` | `--group=GROUP` | FLAGS | Group for the RBACRoleBinding to update to. |
| `gcloud container hub scopes rbacrolebindings update` | `--user=USER` | FLAGS | User for the RBACRoleBinding to update to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`custom-role`) are written as placeholders (`CUSTOM_ROLE`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud container hub scopes rbacrolebindings update` (added: `NAME_ID --location=LOCATION --scope=SCOPE --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); this page adds them to the examples that `gcloud help` writes on one line with the command, as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values. The other `--clear-labels` examples (one in `gcloud container hub scopes rbacrolebindings update`) are left verbatim and also omit them; add the same arguments when you run one.
- Corrected from the official docs: the viewer examples of `create` and `update` pass `--role=viewer`, but `--role` must be one of `admin`, `edit` and `view` (the help: "Predefined role to assign to principal (admin, edit, view)"; `choices=['admin', 'edit', 'view']` in `surface/container/fleet/scopes/rbacrolebindings/create.py` and `update.py` of Google Cloud CLI 593.0.0, which `gcloud_main.py` also loads as `container hub`), and gcloud 593.0.0 rejects the value ("Invalid choice: 'viewer'. Did you mean 'view'?"); this page uses `--role=view` in those examples (Adapted).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `person@google.com`, `people@google.com`, `someone@google.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `person@example.com` for `person@google.com`, `people@example.com` for `people@google.com`, `someone@example.com` for `someone@google.com`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the custom-role example passes both `--role=admin` and `--custom-role=custom-role`, but the SYNOPSIS takes exactly one of `--custom-role` and `--role` (gcloud 593.0.0: "Exactly one of (--custom-role | --role) must be specified"); the runnable form drops `--role=admin`.
- Adapted from the official docs (flag descriptions): the `--scope` description in `gcloud help` of `create` / `delete` / `describe` / `update` reads "Name of the rbacrolebinding.", but `--scope` names the parent fleet scope (the `list` help: "Name of the fleet scope to list RBAC RoleBindings from.") and the rbacrolebinding itself is the positional `NAME`; the table here says so. The help text above is verbatim.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/hub/scopes/rbacrolebindings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
