---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/bindings
---

# gcloud container fleet memberships bindings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet memberships bindings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet memberships bindings create - create a Membership
        Binding

SYNOPSIS
    gcloud container fleet memberships bindings create
        (BINDING : --location=LOCATION --membership=MEMBERSHIP) --scope=SCOPE
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can fail for the following reasons:
      o The Membership Binding already exists.
      o The caller does not have permission to access the given Membership.
      o The Scope or the Membership does not exist.
      o The caller did not specify the location (--location) if referring to
        location other than global.

EXAMPLES
    To create a membership binding BINDING_NAME in global membership
    MEMBERSHIP_NAME for scope SCOPE_NAME, run:

        $ gcloud container fleet memberships bindings create BINDING_NAME \
            --membership=MEMBERSHIP_NAME --scope=SCOPE_NAME \
            --project=PROJECT_ID \
            --location=LOCATION

    To create a Binding BINDING_NAME associated with regional membership
    MEMBERSHIP_NAME, provide the location LOCATION_NAME for the Membership
    where the Binding belongs along with membership name and associated Scope
    SCOPE_NAME.

        $ gcloud container fleet memberships bindings create BINDING_NAME \
            --membership=MEMBERSHIP_NAME --scope=SCOPE_NAME \
            --location=LOCATION_NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Binding resource - The group of arguments defining a Membership Binding.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument BINDING on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BINDING
          ID of the binding or fully qualified identifier for the binding.

          To set the binding attribute:
          + provide the argument BINDING on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location for the binding.

          To set the location attribute:
          + provide the argument BINDING on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property gkehub/location.

       --membership=MEMBERSHIP
          Name of the binding.

          To set the membership attribute:
          + provide the argument BINDING on the command line with a fully
            specified name;
          + provide the argument --membership on the command line.

REQUIRED FLAGS
     --scope=SCOPE
        ID of the scope or fully qualified identifier for the scope.

        To set the scope attribute:
        * provide the argument --scope on the command line.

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

        $ gcloud alpha container fleet memberships bindings create

        $ gcloud beta container fleet memberships bindings create
```

### gcloud container fleet memberships bindings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet memberships bindings delete - delete a Membership
        Binding

SYNOPSIS
    gcloud container fleet memberships bindings delete
        (BINDING : --location=LOCATION --membership=MEMBERSHIP)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can fail for the following reasons:
      o The Membership specified does not exist.
      o The Membership Binding specified does not exist.
      o The caller does not have permission to access the given Membership.
      o The caller did not specify the location (--location) if referring to
        location other than global.

EXAMPLES
    To delete Membership Binding BINDING_NAME in global Membership
    MEMBERSHIP_NAME for a global membership:

        $ gcloud container fleet memberships bindings delete BINDING_NAME \
            --membership=MEMBERSHIP_NAME \
            --project=PROJECT_ID \
            --location=LOCATION

    To delete a Binding BINDING_NAME associated with regional membership
    MEMBERSHIP_NAME, provide the location LOCATION_NAME for the Membership
    where the Binding belongs along with the membership name.

        $ gcloud container fleet memberships bindings delete BINDING_NAME \
            --membership=MEMBERSHIP_NAME --location=LOCATION_NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Binding resource - The group of arguments defining a Membership Binding.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument BINDING on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BINDING
          ID of the binding or fully qualified identifier for the binding.

          To set the binding attribute:
          + provide the argument BINDING on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location for the binding.

          To set the location attribute:
          + provide the argument BINDING on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property gkehub/location.

       --membership=MEMBERSHIP
          Name of the binding.

          To set the membership attribute:
          + provide the argument BINDING on the command line with a fully
            specified name;
          + provide the argument --membership on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet memberships bindings delete

        $ gcloud beta container fleet memberships bindings delete
```

### gcloud container fleet memberships bindings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet memberships bindings describe - show
        Membership-Binding info

SYNOPSIS
    gcloud container fleet memberships bindings describe
        (BINDING : --location=LOCATION --membership=MEMBERSHIP)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can fail for the following reasons:
      o The Membership specified does not exist.
      o The Membership Binding specified does not exist in the project.
      o The caller does not have permission to access the Membership Binding.
      o The caller did not specify the location (--location) if referring to
        location other than global.

EXAMPLES
    To print metadata for the membership Binding BINDING_NAME in a global
    membership MEMBERSHIP_NAME, run:

        $ gcloud container fleet memberships bindings describe \
            BINDING_NAME --membership=MEMBERSHIP_NAME \
            --project=PROJECT_ID \
            --location=LOCATION

    To print metadata for the Binding BINDING_NAME associated with regional
    membership MEMBERSHIP_NAME, provide the location LOCATION_NAME for the
    Membership where the Binding belongs along with membership name.

        $ gcloud container fleet memberships bindings describe \
            BINDING_NAME --membership=MEMBERSHIP_NAME \
            --location=LOCATION_NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Binding resource - The group of arguments defining a Membership Binding.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument BINDING on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BINDING
          ID of the binding or fully qualified identifier for the binding.

          To set the binding attribute:
          + provide the argument BINDING on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location for the binding.

          To set the location attribute:
          + provide the argument BINDING on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property gkehub/location.

       --membership=MEMBERSHIP
          Name of the binding.

          To set the membership attribute:
          + provide the argument BINDING on the command line with a fully
            specified name;
          + provide the argument --membership on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet memberships bindings describe

        $ gcloud beta container fleet memberships bindings describe
```

### gcloud container fleet memberships bindings list

```text
NAME
    gcloud container fleet memberships bindings list - list Bindings in a
        Membership

SYNOPSIS
    gcloud container fleet memberships bindings list --membership=MEMBERSHIP
        [--location=LOCATION; default="global"] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can fail for the following reasons:
      o The Membership specified does not exist.
      o The user does not have access to the Membership specified.
      o The caller did not specify the location (--location) if referring to
        location other than global.

EXAMPLES
    The following command lists Bindings in global Membership MEMBERSHIP_NAME:

        $ gcloud container fleet memberships bindings list \
            --membership=MEMBERSHIP_NAME

    To list all the bindings associated with regional membership
    MEMBERSHIP_NAME, provide the location LOCATION_NAME for the Membership
    where the Binding belongs along with membership name.

        $ gcloud container fleet memberships bindings list \
            --membership=MEMBERSHIP_NAME --location=LOCATION_NAME

REQUIRED FLAGS
     --membership=MEMBERSHIP
        Name of the Membership to list Bindings from.

FLAGS
     --location=LOCATION; default="global"
        Name of the Membership location to list Bindings from.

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

        $ gcloud alpha container fleet memberships bindings list

        $ gcloud beta container fleet memberships bindings list
```

### gcloud container fleet memberships bindings update

Adapted (not in the official docs): in this help text, the `--clear-labels` example in the flag descriptions that `gcloud help` writes on one line with the command adds the arguments that the SYNOPSIS requires and the target project (`BINDING_ID --location=LOCATION --membership=MEMBERSHIP --scope=SCOPE --project=PROJECT_ID`); the other `--clear-labels` example is left verbatim (Notes); the `update` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet memberships bindings update - update the Binding in
        a Membership

SYNOPSIS
    gcloud container fleet memberships bindings update
        (BINDING : --location=LOCATION --membership=MEMBERSHIP) --scope=SCOPE
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can fail for the following reasons:
      o The Membership specified does not exist.
      o The Binding does not exist in the Membership.
      o The caller does not have permission to access the Membership/Binding.
      o The Scope specified does not exist.
      o The caller did not specify the location (--location) if referring to
        location other than global.

EXAMPLES
    To update the binding BINDING_NAME in global membership MEMBERSHIP_NAME in
    the active project:

        $ gcloud container fleet memberships bindings update BINDING_NAME \
            --membership=MEMBERSHIP_NAME \
            --project=PROJECT_ID \
            --location=LOCATION

    To update a Binding BINDING_NAME associated with regional membership
    MEMBERSHIP_NAME, provide the location LOCATION_NAME for the Membership
    where the Binding belongs along with membership name and associated Scope
    SCOPE_NAME.

        $ gcloud container fleet memberships bindings update BINDING_NAME \
            --membership=MEMBERSHIP_NAME --scope=SCOPE_NAME \
            --location=LOCATION_NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Binding resource - The group of arguments defining a Membership Binding.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument BINDING on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BINDING
          ID of the binding or fully qualified identifier for the binding.

          To set the binding attribute:
          + provide the argument BINDING on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location for the binding.

          To set the location attribute:
          + provide the argument BINDING on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property gkehub/location.

       --membership=MEMBERSHIP
          Name of the binding.

          To set the membership attribute:
          + provide the argument BINDING on the command line with a fully
            specified name;
          + provide the argument --membership on the command line.

REQUIRED FLAGS
     --scope=SCOPE
        ID of the scope or fully qualified identifier for the scope.

        To set the scope attribute:
        * provide the argument --scope on the command line.

OPTIONAL FLAGS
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

              $ gcloud container fleet memberships bindings update BINDING_ID --location=LOCATION --membership=MEMBERSHIP --scope=SCOPE --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud container fleet memberships bindings update \
                --clear-labels --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet memberships bindings update

        $ gcloud beta container fleet memberships bindings update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud container fleet memberships bindings update BINDING_NAME \
    --membership=MEMBERSHIP_NAME \
    --scope=SCOPE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION
```

### gcloud beta container fleet memberships bindings create

```text
NAME
    gcloud beta container fleet memberships bindings create - create a
        Membership Binding

SYNOPSIS
    gcloud beta container fleet memberships bindings create
        (BINDING : --location=LOCATION --membership=MEMBERSHIP) --scope=SCOPE
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet memberships bindings delete

```text
NAME
    gcloud beta container fleet memberships bindings delete - delete a
        Membership Binding

SYNOPSIS
    gcloud beta container fleet memberships bindings delete
        (BINDING : --location=LOCATION --membership=MEMBERSHIP)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet memberships bindings describe

```text
NAME
    gcloud beta container fleet memberships bindings describe - show
        Membership-Binding info

SYNOPSIS
    gcloud beta container fleet memberships bindings describe
        (BINDING : --location=LOCATION --membership=MEMBERSHIP)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet memberships bindings list

```text
NAME
    gcloud beta container fleet memberships bindings list - list Bindings in a
        Membership

SYNOPSIS
    gcloud beta container fleet memberships bindings list
        --membership=MEMBERSHIP [--location=LOCATION; default="global"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet memberships bindings update

```text
NAME
    gcloud beta container fleet memberships bindings update - update the
        Binding in a Membership

SYNOPSIS
    gcloud beta container fleet memberships bindings update
        (BINDING : --location=LOCATION --membership=MEMBERSHIP) --scope=SCOPE
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet memberships bindings create

```text
NAME
    gcloud alpha container fleet memberships bindings create - create a
        Membership Binding

SYNOPSIS
    gcloud alpha container fleet memberships bindings create
        (BINDING : --location=LOCATION --membership=MEMBERSHIP) --scope=SCOPE
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet memberships bindings delete

```text
NAME
    gcloud alpha container fleet memberships bindings delete - delete a
        Membership Binding

SYNOPSIS
    gcloud alpha container fleet memberships bindings delete
        (BINDING : --location=LOCATION --membership=MEMBERSHIP)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet memberships bindings describe

```text
NAME
    gcloud alpha container fleet memberships bindings describe - show
        Membership-Binding info

SYNOPSIS
    gcloud alpha container fleet memberships bindings describe
        (BINDING : --location=LOCATION --membership=MEMBERSHIP)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet memberships bindings list

```text
NAME
    gcloud alpha container fleet memberships bindings list - list Bindings in a
        Membership

SYNOPSIS
    gcloud alpha container fleet memberships bindings list
        --membership=MEMBERSHIP [--location=LOCATION; default="global"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet memberships bindings update

```text
NAME
    gcloud alpha container fleet memberships bindings update - update the
        Binding in a Membership

SYNOPSIS
    gcloud alpha container fleet memberships bindings update
        (BINDING : --location=LOCATION --membership=MEMBERSHIP) --scope=SCOPE
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet memberships bindings create` | `BINDING` | POSITIONAL ARGUMENTS | ID of the binding or fully qualified identifier for the binding. |
| `gcloud container fleet memberships bindings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location for the binding. |
| `gcloud container fleet memberships bindings create` | `--membership=MEMBERSHIP` | POSITIONAL ARGUMENTS | Name of the binding. |
| `gcloud container fleet memberships bindings create` | `--scope=SCOPE` | REQUIRED FLAGS | ID of the scope or fully qualified identifier for the scope. |
| `gcloud container fleet memberships bindings create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud container fleet memberships bindings delete` | `BINDING` | POSITIONAL ARGUMENTS | ID of the binding or fully qualified identifier for the binding. |
| `gcloud container fleet memberships bindings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location for the binding. |
| `gcloud container fleet memberships bindings delete` | `--membership=MEMBERSHIP` | POSITIONAL ARGUMENTS | Name of the binding. |
| `gcloud container fleet memberships bindings describe` | `BINDING` | POSITIONAL ARGUMENTS | ID of the binding or fully qualified identifier for the binding. |
| `gcloud container fleet memberships bindings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location for the binding. |
| `gcloud container fleet memberships bindings describe` | `--membership=MEMBERSHIP` | POSITIONAL ARGUMENTS | Name of the binding. |
| `gcloud container fleet memberships bindings list` | `--membership=MEMBERSHIP` | REQUIRED FLAGS | Name of the Membership to list Bindings from. |
| `gcloud container fleet memberships bindings list` | `--location=LOCATION` | FLAGS | Name of the Membership location to list Bindings from. Default: "global". |
| `gcloud container fleet memberships bindings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container fleet memberships bindings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container fleet memberships bindings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container fleet memberships bindings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container fleet memberships bindings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container fleet memberships bindings update` | `BINDING` | POSITIONAL ARGUMENTS | ID of the binding or fully qualified identifier for the binding. |
| `gcloud container fleet memberships bindings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location for the binding. |
| `gcloud container fleet memberships bindings update` | `--membership=MEMBERSHIP` | POSITIONAL ARGUMENTS | Name of the binding. |
| `gcloud container fleet memberships bindings update` | `--scope=SCOPE` | REQUIRED FLAGS | ID of the scope or fully qualified identifier for the scope. |
| `gcloud container fleet memberships bindings update` | `--update-labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud container fleet memberships bindings update` | `--clear-labels` | OPTIONAL FLAGS | Remove all labels. |
| `gcloud container fleet memberships bindings update` | `--remove-labels=[KEY,...]` | OPTIONAL FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud container fleet memberships bindings update` (added: `BINDING_ID --location=LOCATION --membership=MEMBERSHIP --scope=SCOPE --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); this page adds them to the examples that `gcloud help` writes on one line with the command, as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values. The other `--clear-labels` examples (one in `gcloud container fleet memberships bindings update`) are left verbatim and also omit them; add the same arguments when you run one.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example omits `--scope` in the first `update` example, which the SYNOPSIS requires (gcloud 593.0.0: "Must be specified"); the runnable form adds `--scope=SCOPE_NAME`, as in the regional example.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/memberships/bindings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
