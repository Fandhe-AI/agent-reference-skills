---
source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/levels
---

# gcloud access-context-manager levels

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud access-context-manager levels conditions list

```text
NAME
    gcloud access-context-manager levels conditions list - list conditions for
        an access level

SYNOPSIS
    gcloud access-context-manager levels conditions list
        (--level=LEVEL : --policy=POLICY) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List conditions for a basic access level.

REQUIRED FLAGS
     Level resource - The access level you want to list the conditions for. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       --level=LEVEL
          ID of the level or fully qualified identifier for the level.

          To set the level attribute:
          + provide the argument --level on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --policy=POLICY
          The ID of the access policy.

          To set the policy attribute:
          + provide the argument --level on the command line with a fully
            specified name;
          + provide the argument --policy on the command line;
          + set the property access_context_manager/policy;
          + automatically, if the current account belongs to an organization
            with exactly one access policy..

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager levels conditions list

        $ gcloud beta access-context-manager levels conditions list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud access-context-manager levels conditions list \
    --level=LEVEL \
    --policy=POLICY \
    --project=PROJECT_ID
```

### gcloud access-context-manager levels create

```text
NAME
    gcloud access-context-manager levels create - create a new access level

SYNOPSIS
    gcloud access-context-manager levels create (LEVEL : --policy=POLICY)
        --title=TITLE
        (--custom-level-spec=CUSTOM_LEVEL_SPEC
          | [--basic-level-spec=BASIC_LEVEL_SPEC
          : --combine-function=COMBINE_FUNCTION; default="and"]) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new access level in a given access policy.

POSITIONAL ARGUMENTS
     Level resource - The access level to create. The arguments in this group
     can be used to specify the attributes of this resource.

     This must be specified.

       LEVEL
          ID of the level or fully qualified identifier for the level.

          To set the level attribute:
          + provide the argument level on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --policy=POLICY
          The ID of the access policy.

          To set the policy attribute:
          + provide the argument level on the command line with a fully
            specified name;
          + provide the argument --policy on the command line;
          + set the property access_context_manager/policy;
          + automatically, if the current account belongs to an organization
            with exactly one access policy..

REQUIRED FLAGS
     --title=TITLE
        Short human-readable title of the access level.

     Level specification.

     Exactly one of these must be specified:

       Custom level specification.

       --custom-level-spec=CUSTOM_LEVEL_SPEC
          Path to a file representing an expression that represents an access
          level.

          The expression is in the Common Expression Language (CEL) format. For
          example:

                expression: "origin.region_code in ['US', 'CA']"

       Basic level specification.

       --basic-level-spec=BASIC_LEVEL_SPEC
          Path to a file containing a list of basic access level conditions.

          An access level condition file is a YAML-formatted list of
          conditions, which are YAML objects representing a Condition as
          described in the API reference. For example:

               - ipSubnetworks:
                 - 162.222.181.197/24
                 - 2001:db8::/48
               - members:
                 - user:user@example.com

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --combine-function=COMBINE_FUNCTION; default="and"
          For a basic level, determines how conditions are combined.
          COMBINE_FUNCTION must be one of: and, or.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Long-form description of access level.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager levels create

        $ gcloud beta access-context-manager levels create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--custom-level-spec=CUSTOM_LEVEL_SPEC`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud access-context-manager levels create LEVEL_ID \
    --policy=POLICY \
    --title=TITLE \
    --custom-level-spec=CUSTOM_LEVEL_SPEC \
    --project=PROJECT_ID
```

### gcloud access-context-manager levels delete

```text
NAME
    gcloud access-context-manager levels delete - delete an access level

SYNOPSIS
    gcloud access-context-manager levels delete (LEVEL : --policy=POLICY)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an access level in a given access policy.

POSITIONAL ARGUMENTS
     Level resource - The access level you want to delete. The arguments in
     this group can be used to specify the attributes of this resource.

     This must be specified.

       LEVEL
          ID of the level or fully qualified identifier for the level.

          To set the level attribute:
          + provide the argument level on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --policy=POLICY
          The ID of the access policy.

          To set the policy attribute:
          + provide the argument level on the command line with a fully
            specified name;
          + provide the argument --policy on the command line;
          + set the property access_context_manager/policy;
          + automatically, if the current account belongs to an organization
            with exactly one access policy..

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

API REFERENCE
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager levels delete

        $ gcloud beta access-context-manager levels delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud access-context-manager levels delete LEVEL_ID \
    --policy=POLICY \
    --project=PROJECT_ID
```

### gcloud access-context-manager levels describe

Adapted (not in the official docs): in this help text, the `describe` example uses `--project=PROJECT_ID` (a placeholder; `--project` does not select the target, see Notes) and the existing resources with placeholders (`LEVEL_ID`), and adds `--policy=POLICY`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same policy or organization and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-context-manager levels describe - show details about an
        access level

SYNOPSIS
    gcloud access-context-manager levels describe (LEVEL : --policy=POLICY)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about an access level in a given access policy.

EXAMPLES
    To show the details of the access level LEVEL_ID, run:

        $ gcloud access-context-manager levels describe LEVEL_ID \
            --project=PROJECT_ID \
            --policy=POLICY

POSITIONAL ARGUMENTS
     Level resource - The access level you want to show details about. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       LEVEL
          ID of the level or fully qualified identifier for the level.

          To set the level attribute:
          + provide the argument level on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --policy=POLICY
          The ID of the access policy.

          To set the policy attribute:
          + provide the argument level on the command line with a fully
            specified name;
          + provide the argument --policy on the command line;
          + set the property access_context_manager/policy;
          + automatically, if the current account belongs to an organization
            with exactly one access policy..

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager levels describe

        $ gcloud beta access-context-manager levels describe
```

### gcloud access-context-manager levels list

```text
NAME
    gcloud access-context-manager levels list - list access levels

SYNOPSIS
    gcloud access-context-manager levels list [--policy=POLICY]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List access levels.

FLAGS
     Policy resource - The access policy you want to list the access levels
     for. This represents a Cloud resource.

     --policy=POLICY
        ID of the policy or fully qualified identifier for the policy.

        To set the policy attribute:
        * provide the argument --policy on the command line;
        * set the property access_context_manager/policy;
        * automatically, if the current account belongs to an organization
          with exactly one access policy..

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager levels list

        $ gcloud beta access-context-manager levels list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud access-context-manager levels list \
    --project=PROJECT_ID
```

### gcloud access-context-manager levels replace-all

Adapted (not in the official docs): in this help text, the `replace-all` example uses `--project=PROJECT_ID` (a placeholder; `--project` does not select the target, see Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-context-manager levels replace-all - replace all existing
        access levels

SYNOPSIS
    gcloud access-context-manager levels replace-all [POLICY]
        --source-file=SOURCE_FILE [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Replace all existing access level in specified access policy with access
    levels specified in a file.

EXAMPLES
    To replace all levels within a policy, using etag:

        $ gcloud access-context-manager levels replace-all \
            my-policy-number \
            --source-file=path-to-file-containing-all-replacement-access-levels.yaml --etag=optional-latest-etag-of-policy \
            --project=PROJECT_ID

    To replace all levels within a policy, without using etag:

        $ gcloud access-context-manager levels replace-all \
            my-policy-number \
            --source-file=path-to-file-containing-all-replacement-access-levels.yaml \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy resource - The access policy that contains the levels you want to
     replace. This represents a Cloud resource.

     [POLICY]
        ID of the policy or fully qualified identifier for the policy.

        To set the policy attribute:
        * provide the argument policy on the command line;
        * set the property access_context_manager/policy;
        * automatically, if the current account belongs to an organization
          with exactly one access policy..

REQUIRED FLAGS
     --source-file=SOURCE_FILE
        Path to a file containing a list of access levels.

        An access level file is a YAML-formatted list of access levels, which
        are YAML objects representing a Basic or Custom level as described in
        the API reference. For example:

            - name: accessPolicies/my_policy/accessLevels/my_level
              title: My Basic Level
              description: Basic level for foo.
              basic:
                combiningFunction: AND
                conditions:
                - ipSubnetworks:
                  - 192.168.100.14/24
                  - 2001:db8::/48
                - members
                  - user1:user1@example.com
            - name: accessPolicies/my_policy/accessLevels/my_other_level
              title: My Other Custom Level
              description: Custom level for bar.
              custom:
                expr:
                  expression: "origin.region_code in ['US', 'CA']"

        For more information about the alpha version, see:
        https://cloud.google.com/access-context-manager/docs/reference/rest/v1alpha/accessPolicies.accessLevels
        For other versions, see:
        https://cloud.google.com/access-context-manager/docs/reference/rest/v1/accessPolicies.accessLevels

OPTIONAL FLAGS
     --etag=ETAG
        An etag which specifies the version of the Access Policy. Only etags
        that represent the latest version of the Access Policy will be
        accepted.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager levels replace-all

        $ gcloud beta access-context-manager levels replace-all
```

### gcloud access-context-manager levels update

```text
NAME
    gcloud access-context-manager levels update - update an existing access
        level

SYNOPSIS
    gcloud access-context-manager levels update (LEVEL : --policy=POLICY)
        [--description=DESCRIPTION] [--title=TITLE]
        [--custom-level-spec=CUSTOM_LEVEL_SPEC
          | --basic-level-spec=BASIC_LEVEL_SPEC
          --combine-function=COMBINE_FUNCTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing access level.

POSITIONAL ARGUMENTS
     Level resource - The access level to update. The arguments in this group
     can be used to specify the attributes of this resource.

     This must be specified.

       LEVEL
          ID of the level or fully qualified identifier for the level.

          To set the level attribute:
          + provide the argument level on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --policy=POLICY
          The ID of the access policy.

          To set the policy attribute:
          + provide the argument level on the command line with a fully
            specified name;
          + provide the argument --policy on the command line;
          + set the property access_context_manager/policy.

FLAGS
     --description=DESCRIPTION
        Long-form description of access level.

     --title=TITLE
        Short human-readable title of the access level.

     Level specification.

     At most one of these can be specified:

       Custom level specification.

       --custom-level-spec=CUSTOM_LEVEL_SPEC
          Path to a file representing an expression for an access level.

          The expression is in the Common Expression Langague (CEL) format.For
          example:

               expression: "origin.region_code in ['US', 'CA']"

       Basic level specification.

       --basic-level-spec=BASIC_LEVEL_SPEC
          Path to a file containing a list of basic access level conditions.

          An access level condition file is a YAML-formatted list of
          conditions,which are YAML objects representing a Condition as
          described in the API reference. For example:

               - ipSubnetworks:
                 - 162.222.181.197/24
                 - 2001:db8::/48
               - members:
                 - user:user@example.com

       --combine-function=COMBINE_FUNCTION
          For a basic level, determines how conditions are combined.
          COMBINE_FUNCTION must be one of: and, or.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager levels update

        $ gcloud beta access-context-manager levels update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud access-context-manager levels update LEVEL_ID \
    --policy=POLICY \
    --description=DESCRIPTION \
    --project=PROJECT_ID
```

### gcloud beta access-context-manager levels conditions list

```text
NAME
    gcloud beta access-context-manager levels conditions list - list conditions
        for an access level

SYNOPSIS
    gcloud beta access-context-manager levels conditions list
        (--level=LEVEL : --policy=POLICY) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager levels create

```text
NAME
    gcloud beta access-context-manager levels create - create a new access
        level

SYNOPSIS
    gcloud beta access-context-manager levels create (LEVEL : --policy=POLICY)
        --title=TITLE
        (--custom-level-spec=CUSTOM_LEVEL_SPEC
          | [--basic-level-spec=BASIC_LEVEL_SPEC
          : --combine-function=COMBINE_FUNCTION; default="and"]) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager levels delete

```text
NAME
    gcloud beta access-context-manager levels delete - delete an access level

SYNOPSIS
    gcloud beta access-context-manager levels delete (LEVEL : --policy=POLICY)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager levels describe

```text
NAME
    gcloud beta access-context-manager levels describe - show details about an
        access level

SYNOPSIS
    gcloud beta access-context-manager levels describe
        (LEVEL : --policy=POLICY) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager levels list

```text
NAME
    gcloud beta access-context-manager levels list - list access levels

SYNOPSIS
    gcloud beta access-context-manager levels list [--policy=POLICY]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager levels replace-all

```text
NAME
    gcloud beta access-context-manager levels replace-all - replace all
        existing access levels

SYNOPSIS
    gcloud beta access-context-manager levels replace-all [POLICY]
        --source-file=SOURCE_FILE [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager levels update

```text
NAME
    gcloud beta access-context-manager levels update -

SYNOPSIS
    gcloud beta access-context-manager levels update (LEVEL : --policy=POLICY)
        [--description=DESCRIPTION] [--title=TITLE]
        [--custom-level-spec=CUSTOM_LEVEL_SPEC
          | --basic-level-spec=BASIC_LEVEL_SPEC
          --combine-function=COMBINE_FUNCTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager levels conditions list

```text
NAME
    gcloud alpha access-context-manager levels conditions list - list
        conditions for an access level

SYNOPSIS
    gcloud alpha access-context-manager levels conditions list
        (--level=LEVEL : --policy=POLICY) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager levels config export

Adapted (not in the official docs): in this help text, the `export` example uses `--project=PROJECT_ID` (a placeholder; `--project` does not select the target, see Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha access-context-manager levels config export - export the
        configuration for a Access Context Manager access level

SYNOPSIS
    gcloud alpha access-context-manager levels config export
        ([LEVEL : --policy=POLICY] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for an access level, run:

        $ gcloud alpha access-context-manager levels config export \
            my-access-level \
            --project=PROJECT_ID

    To export the configuration for an access level to a file, run:

        $ gcloud alpha access-context-manager levels config export \
            my-access-level --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for an access level in Terraform HCL format,
    run:

        $ gcloud alpha access-context-manager levels config export \
            my-access-level --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all access levels within a project, run:

        $ gcloud alpha access-context-manager levels config export --all \
            --project=PROJECT_ID
```

### gcloud alpha access-context-manager levels create

```text
NAME
    gcloud alpha access-context-manager levels create - create a new access
        level

SYNOPSIS
    gcloud alpha access-context-manager levels create (LEVEL : --policy=POLICY)
        --title=TITLE
        (--custom-level-spec=CUSTOM_LEVEL_SPEC
          | [--basic-level-spec=BASIC_LEVEL_SPEC
          : --combine-function=COMBINE_FUNCTION; default="and"]) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager levels delete

```text
NAME
    gcloud alpha access-context-manager levels delete - delete an access level

SYNOPSIS
    gcloud alpha access-context-manager levels delete (LEVEL : --policy=POLICY)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager levels describe

```text
NAME
    gcloud alpha access-context-manager levels describe - show details about an
        access level

SYNOPSIS
    gcloud alpha access-context-manager levels describe
        (LEVEL : --policy=POLICY) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager levels list

```text
NAME
    gcloud alpha access-context-manager levels list - list access levels

SYNOPSIS
    gcloud alpha access-context-manager levels list [--policy=POLICY]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager levels replace-all

```text
NAME
    gcloud alpha access-context-manager levels replace-all - replace all
        existing access levels

SYNOPSIS
    gcloud alpha access-context-manager levels replace-all [POLICY]
        --source-file=SOURCE_FILE [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager levels update

```text
NAME
    gcloud alpha access-context-manager levels update -

SYNOPSIS
    gcloud alpha access-context-manager levels update (LEVEL : --policy=POLICY)
        [--description=DESCRIPTION] [--title=TITLE]
        [--custom-level-spec=CUSTOM_LEVEL_SPEC
          | --basic-level-spec=BASIC_LEVEL_SPEC
          --combine-function=COMBINE_FUNCTION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud access-context-manager levels conditions list` | `--level=LEVEL` | REQUIRED FLAGS | ID of the level or fully qualified identifier for the level. |
| `gcloud access-context-manager levels conditions list` | `--policy=POLICY` | REQUIRED FLAGS | The ID of the access policy. |
| `gcloud access-context-manager levels create` | `LEVEL` | POSITIONAL ARGUMENTS | ID of the level or fully qualified identifier for the level. |
| `gcloud access-context-manager levels create` | `--policy=POLICY` | POSITIONAL ARGUMENTS | The ID of the access policy. |
| `gcloud access-context-manager levels create` | `--title=TITLE` | REQUIRED FLAGS | Short human-readable title of the access level. |
| `gcloud access-context-manager levels create` | `--custom-level-spec=CUSTOM_LEVEL_SPEC` | REQUIRED FLAGS | Path to a file representing an expression that represents an access level. |
| `gcloud access-context-manager levels create` | `--basic-level-spec=BASIC_LEVEL_SPEC` | REQUIRED FLAGS | Path to a file containing a list of basic access level conditions. |
| `gcloud access-context-manager levels create` | `--combine-function=COMBINE_FUNCTION` | REQUIRED FLAGS | For a basic level, determines how conditions are combined. Default: "and". |
| `gcloud access-context-manager levels create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud access-context-manager levels create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Long-form description of access level. |
| `gcloud access-context-manager levels delete` | `LEVEL` | POSITIONAL ARGUMENTS | ID of the level or fully qualified identifier for the level. |
| `gcloud access-context-manager levels delete` | `--policy=POLICY` | POSITIONAL ARGUMENTS | The ID of the access policy. |
| `gcloud access-context-manager levels delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud access-context-manager levels describe` | `LEVEL` | POSITIONAL ARGUMENTS | ID of the level or fully qualified identifier for the level. |
| `gcloud access-context-manager levels describe` | `--policy=POLICY` | POSITIONAL ARGUMENTS | The ID of the access policy. |
| `gcloud access-context-manager levels list` | `--policy=POLICY` | FLAGS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud access-context-manager levels list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud access-context-manager levels list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud access-context-manager levels list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud access-context-manager levels list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud access-context-manager levels replace-all` | `[POLICY]` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud access-context-manager levels replace-all` | `--source-file=SOURCE_FILE` | REQUIRED FLAGS | Path to a file containing a list of access levels. |
| `gcloud access-context-manager levels replace-all` | `--etag=ETAG` | OPTIONAL FLAGS | An etag which specifies the version of the Access Policy. |
| `gcloud access-context-manager levels update` | `LEVEL` | POSITIONAL ARGUMENTS | ID of the level or fully qualified identifier for the level. |
| `gcloud access-context-manager levels update` | `--policy=POLICY` | POSITIONAL ARGUMENTS | The ID of the access policy. |
| `gcloud access-context-manager levels update` | `--description=DESCRIPTION` | FLAGS | Long-form description of access level. |
| `gcloud access-context-manager levels update` | `--title=TITLE` | FLAGS | Short human-readable title of the access level. |
| `gcloud access-context-manager levels update` | `--custom-level-spec=CUSTOM_LEVEL_SPEC` | FLAGS | Path to a file representing an expression for an access level. |
| `gcloud access-context-manager levels update` | `--basic-level-spec=BASIC_LEVEL_SPEC` | FLAGS | Path to a file containing a list of basic access level conditions. |
| `gcloud access-context-manager levels update` | `--combine-function=COMBINE_FUNCTION` | FLAGS | For a basic level, determines how conditions are combined. |
| `gcloud alpha access-context-manager levels config export` | `LEVEL` | POSITIONAL ARGUMENTS | ID of the level or fully qualified identifier for the level. |
| `gcloud alpha access-context-manager levels config export` | `--policy=POLICY` | POSITIONAL ARGUMENTS | The ID of the access policy. |
| `gcloud alpha access-context-manager levels config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha access-context-manager levels config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha access-context-manager levels config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud access-context-manager levels conditions list` / `gcloud access-context-manager levels create` / `gcloud access-context-manager levels delete` / `gcloud access-context-manager levels list` / `gcloud access-context-manager levels update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud access-context-manager levels create` / `gcloud access-context-manager levels delete` / `gcloud access-context-manager levels update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same policy or organization and ID as the change. The minimal example of `gcloud access-context-manager levels update` also passes `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `replace-all` examples in `gcloud help` (`export` only reads; its example differs only in the `--project=PROJECT_ID` placeholder) name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID`. In Access Context Manager `--project` does not select the target: the target is set by the access policy (`--policy`, or the `access_context_manager/policy` property) and, for cloud access bindings, by the organization (`access_context_manager/organization`; a short binding ID resolves against it, so a command can change a binding of a different organization than the project's). Replace the placeholders and the resource IDs in the example with your values, give the full resource name (`accessPolicies/POLICY_ID/...`, `organizations/ORGANIZATION_ID/gcpUserAccessBindings/BINDING_ID`) or the explicit `--policy` / `--organization`, and before the change check the target with the `describe` command of the same group where it exists, using the same policy or organization and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use placeholders for resource IDs (and `--project=PROJECT_ID`, which does not select the target), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same policy or organization and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--policy` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--policy=POLICY`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Corrected from the official docs (the help text above differs only where marked Adapted; the quotation is from the original `gcloud help`): the `describe` EXAMPLES say "To show the details of the access policy my-policy, run: $ gcloud access-context-manager levels describe my-policy", but the positional argument of `levels describe` is LEVEL (SYNOPSIS: `(LEVEL : --policy=POLICY)`), so `my-policy` is read as an access level name; to show an access level, run `gcloud access-context-manager levels describe my-level --policy=my-policy` (access policies are shown with `gcloud access-context-manager policies describe`). In addition, the `replace-all` `--source-file` example writes `- members` without a colon and the member `user1:user1@example.com`; `members` is a list field of the condition (Discovery document `Condition`), and members use the `user:` prefix as in the `create` and `update` examples on this page. Write the condition as `- members:` followed by the list item `- user:user1@example.com`, indented two spaces further than `members`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/levels (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
