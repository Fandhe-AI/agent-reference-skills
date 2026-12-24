---
source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/branch-rules
---

# gcloud source-manager branch-rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud source-manager branch-rules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager branch-rules create - create a Secure Source Manager
        branch rule

SYNOPSIS
    gcloud source-manager branch-rules create
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY)
        --include-pattern=INCLUDE_PATTERN [--allow-stale-reviews] [--async]
        [--disabled] [--endpoint-mode=ENDPOINT_MODE]
        [--minimum-approvals-count=MINIMUM_APPROVALS_COUNT]
        [--minimum-reviews-count=MINIMUM_REVIEWS_COUNT]
        [--require-code-owner-approval] [--require-comments-resolved]
        [--require-linear-history] [--require-pull-request]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Secure Source Manager branch rule.

EXAMPLES
    To create a branch rule called my-rule in repository REPOSITORY_ID in location
    us-central1 protecting the main branch with pull request requirement, run
    the following command:

        $ gcloud source-manager branch-rules create my-rule \
            --repository=REPOSITORY_ID --region=us-central1 \
            --include-pattern=main --require-pull-request \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Branch rule resource - The Secure Source Manager branch rule to create.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument branch_rule on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BRANCH_RULE
          ID of the branch_rule or fully qualified identifier for the
          branch_rule.

          To set the branch_rule attribute:
          + provide the argument branch_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument branch_rule on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

       --repository=REPOSITORY
          Secure Source Manager repository.

          To set the repository attribute:
          + provide the argument branch_rule on the command line with a fully
            specified name;
          + provide the argument --repository on the command line.

REQUIRED FLAGS
     --include-pattern=INCLUDE_PATTERN
        The pattern of the branch that can match to this branch rule.

OPTIONAL FLAGS
     --allow-stale-reviews
        Allows stale reviews or approvals.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --disabled
        Determines if the branch rule is disabled.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --minimum-approvals-count=MINIMUM_APPROVALS_COUNT
        The minimum number of approvals required.

     --minimum-reviews-count=MINIMUM_REVIEWS_COUNT
        The minimum number of reviews required.

     --require-code-owner-approval
        Determines if code owners must approve.

     --require-comments-resolved
        Determines if comments must be resolved.

     --require-linear-history
        Requires linear history.

     --require-pull-request
        Determines if a pull request is required.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager branch-rules create

        $ gcloud beta source-manager branch-rules create
```

### gcloud source-manager branch-rules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BRANCH_RULE_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager branch-rules delete - delete a Secure Source Manager
        branch rule

SYNOPSIS
    gcloud source-manager branch-rules delete
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Secure Source Manager branch rule.

EXAMPLES
    To delete a branch rule called BRANCH_RULE_ID in repository REPOSITORY_ID and location
    us-central1, run the following command:

        $ gcloud source-manager branch-rules delete BRANCH_RULE_ID \
            --repository=REPOSITORY_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Branch rule resource - The Secure Source Manager branch rule to delete.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument branch_rule on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BRANCH_RULE
          ID of the branch_rule or fully qualified identifier for the
          branch_rule.

          To set the branch_rule attribute:
          + provide the argument branch_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument branch_rule on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

       --repository=REPOSITORY
          Secure Source Manager repository.

          To set the repository attribute:
          + provide the argument branch_rule on the command line with a fully
            specified name;
          + provide the argument --repository on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager branch-rules delete

        $ gcloud beta source-manager branch-rules delete
```

### gcloud source-manager branch-rules describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BRANCH_RULE_ID`, `REPOSITORY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager branch-rules describe - describe a Secure Source
        Manager branch rule

SYNOPSIS
    gcloud source-manager branch-rules describe
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Secure Source Manager branch rule.

EXAMPLES
    To describe a branch rule called BRANCH_RULE_ID in repository REPOSITORY_ID and location
    us-central1, run the following command:

        $ gcloud source-manager branch-rules describe BRANCH_RULE_ID \
            --repository=REPOSITORY_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Branch rule resource - The Secure Source Manager branch rule to describe.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument branch_rule on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BRANCH_RULE
          ID of the branch_rule or fully qualified identifier for the
          branch_rule.

          To set the branch_rule attribute:
          + provide the argument branch_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument branch_rule on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

       --repository=REPOSITORY
          Secure Source Manager repository.

          To set the repository attribute:
          + provide the argument branch_rule on the command line with a fully
            specified name;
          + provide the argument --repository on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securesourcemanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/secure-source-manager

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager branch-rules describe

        $ gcloud beta source-manager branch-rules describe
```

### gcloud source-manager branch-rules list

```text
NAME
    gcloud source-manager branch-rules list - list Secure Source Manager branch
        rules

SYNOPSIS
    gcloud source-manager branch-rules list
        (--repository=REPOSITORY : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Secure Source Manager branch rules in a repository.

EXAMPLES
    To list branch rules in repository my-repo and location us-central1, run
    the following command:

        $ gcloud source-manager branch-rules list --repository=my-repo \
            --region=us-central1

REQUIRED FLAGS
     Repository resource - The Secure Source Manager repository to list branch
     rules from. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --repository=REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument --repository on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument --repository on the command line with a
            fully specified name;
          + provide the argument --region on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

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

API REFERENCE
    This command uses the securesourcemanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/secure-source-manager

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager branch-rules list

        $ gcloud beta source-manager branch-rules list
```

### gcloud source-manager branch-rules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BRANCH_RULE_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager branch-rules update - update a Secure Source Manager
        branch rule

SYNOPSIS
    gcloud source-manager branch-rules update
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY)
        [--[no-]allow-stale-reviews] [--async] [--[no-]disabled]
        [--endpoint-mode=ENDPOINT_MODE] [--include-pattern=INCLUDE_PATTERN]
        [--minimum-approvals-count=MINIMUM_APPROVALS_COUNT]
        [--minimum-reviews-count=MINIMUM_REVIEWS_COUNT]
        [--[no-]require-code-owner-approval] [--[no-]require-comments-resolved]
        [--[no-]require-linear-history] [--[no-]require-pull-request]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Secure Source Manager branch rule.

EXAMPLES
    To disable a branch rule called BRANCH_RULE_ID in repository REPOSITORY_ID and location
    us-central1, run the following command:

        $ gcloud source-manager branch-rules update BRANCH_RULE_ID \
            --repository=REPOSITORY_ID --region=us-central1 --disabled \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Branch rule resource - The Secure Source Manager branch rule to update.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument branch_rule on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BRANCH_RULE
          ID of the branch_rule or fully qualified identifier for the
          branch_rule.

          To set the branch_rule attribute:
          + provide the argument branch_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument branch_rule on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

       --repository=REPOSITORY
          Secure Source Manager repository.

          To set the repository attribute:
          + provide the argument branch_rule on the command line with a fully
            specified name;
          + provide the argument --repository on the command line.

FLAGS
     --[no-]allow-stale-reviews
        Allows stale reviews or approvals. Use --allow-stale-reviews to enable
        and --no-allow-stale-reviews to disable.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --[no-]disabled
        Determines if the branch rule is disabled. Use --disabled to enable and
        --no-disabled to disable.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --include-pattern=INCLUDE_PATTERN
        The pattern of the branch that can match to this branch rule.

     --minimum-approvals-count=MINIMUM_APPROVALS_COUNT
        The minimum number of approvals required.

     --minimum-reviews-count=MINIMUM_REVIEWS_COUNT
        The minimum number of reviews required.

     --[no-]require-code-owner-approval
        Determines if code owners must approve. Use
        --require-code-owner-approval to enable and
        --no-require-code-owner-approval to disable.

     --[no-]require-comments-resolved
        Determines if comments must be resolved. Use
        --require-comments-resolved to enable and
        --no-require-comments-resolved to disable.

     --[no-]require-linear-history
        Requires linear history. Use --require-linear-history to enable and
        --no-require-linear-history to disable.

     --[no-]require-pull-request
        Determines if a pull request is required. Use --require-pull-request to
        enable and --no-require-pull-request to disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager branch-rules update

        $ gcloud beta source-manager branch-rules update
```

### gcloud beta source-manager branch-rules create

```text
NAME
    gcloud beta source-manager branch-rules create - create a Secure Source
        Manager branch rule

SYNOPSIS
    gcloud beta source-manager branch-rules create
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY)
        --include-pattern=INCLUDE_PATTERN [--allow-stale-reviews] [--async]
        [--disabled] [--endpoint-mode=ENDPOINT_MODE]
        [--minimum-approvals-count=MINIMUM_APPROVALS_COUNT]
        [--minimum-reviews-count=MINIMUM_REVIEWS_COUNT]
        [--require-code-owner-approval] [--require-comments-resolved]
        [--require-linear-history] [--require-pull-request]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager branch-rules delete

```text
NAME
    gcloud beta source-manager branch-rules delete - delete a Secure Source
        Manager branch rule

SYNOPSIS
    gcloud beta source-manager branch-rules delete
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager branch-rules describe

```text
NAME
    gcloud beta source-manager branch-rules describe - describe a Secure Source
        Manager branch rule

SYNOPSIS
    gcloud beta source-manager branch-rules describe
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager branch-rules list

```text
NAME
    gcloud beta source-manager branch-rules list - list Secure Source Manager
        branch rules

SYNOPSIS
    gcloud beta source-manager branch-rules list
        (--repository=REPOSITORY : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager branch-rules update

```text
NAME
    gcloud beta source-manager branch-rules update - update a Secure Source
        Manager branch rule

SYNOPSIS
    gcloud beta source-manager branch-rules update
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY)
        [--[no-]allow-stale-reviews] [--async] [--[no-]disabled]
        [--endpoint-mode=ENDPOINT_MODE] [--include-pattern=INCLUDE_PATTERN]
        [--minimum-approvals-count=MINIMUM_APPROVALS_COUNT]
        [--minimum-reviews-count=MINIMUM_REVIEWS_COUNT]
        [--[no-]require-code-owner-approval] [--[no-]require-comments-resolved]
        [--[no-]require-linear-history] [--[no-]require-pull-request]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager branch-rules create

```text
NAME
    gcloud alpha source-manager branch-rules create - create a Secure Source
        Manager branch rule

SYNOPSIS
    gcloud alpha source-manager branch-rules create
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY)
        --include-pattern=INCLUDE_PATTERN [--allow-stale-reviews] [--async]
        [--disabled] [--endpoint-mode=ENDPOINT_MODE]
        [--minimum-approvals-count=MINIMUM_APPROVALS_COUNT]
        [--minimum-reviews-count=MINIMUM_REVIEWS_COUNT]
        [--require-code-owner-approval] [--require-comments-resolved]
        [--require-linear-history] [--require-pull-request]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager branch-rules delete

```text
NAME
    gcloud alpha source-manager branch-rules delete - delete a Secure Source
        Manager branch rule

SYNOPSIS
    gcloud alpha source-manager branch-rules delete
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager branch-rules describe

```text
NAME
    gcloud alpha source-manager branch-rules describe - describe a Secure
        Source Manager branch rule

SYNOPSIS
    gcloud alpha source-manager branch-rules describe
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager branch-rules list

```text
NAME
    gcloud alpha source-manager branch-rules list - list Secure Source Manager
        branch rules

SYNOPSIS
    gcloud alpha source-manager branch-rules list
        (--repository=REPOSITORY : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager branch-rules update

```text
NAME
    gcloud alpha source-manager branch-rules update - update a Secure Source
        Manager branch rule

SYNOPSIS
    gcloud alpha source-manager branch-rules update
        (BRANCH_RULE : --region=REGION --repository=REPOSITORY)
        [--[no-]allow-stale-reviews] [--async] [--[no-]disabled]
        [--endpoint-mode=ENDPOINT_MODE] [--include-pattern=INCLUDE_PATTERN]
        [--minimum-approvals-count=MINIMUM_APPROVALS_COUNT]
        [--minimum-reviews-count=MINIMUM_REVIEWS_COUNT]
        [--[no-]require-code-owner-approval] [--[no-]require-comments-resolved]
        [--[no-]require-linear-history] [--[no-]require-pull-request]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud source-manager branch-rules create` | `BRANCH_RULE` | POSITIONAL ARGUMENTS | ID of the branch\_rule or fully qualified identifier for the branch\_rule. |
| `gcloud source-manager branch-rules create` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager branch-rules create` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud source-manager branch-rules create` | `--include-pattern=INCLUDE_PATTERN` | REQUIRED FLAGS | The pattern of the branch that can match to this branch rule. |
| `gcloud source-manager branch-rules create` | `--allow-stale-reviews` | OPTIONAL FLAGS | Allows stale reviews or approvals. |
| `gcloud source-manager branch-rules create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud source-manager branch-rules create` | `--disabled` | OPTIONAL FLAGS | Determines if the branch rule is disabled. |
| `gcloud source-manager branch-rules create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager branch-rules create` | `--minimum-approvals-count=MINIMUM_APPROVALS_COUNT` | OPTIONAL FLAGS | The minimum number of approvals required. |
| `gcloud source-manager branch-rules create` | `--minimum-reviews-count=MINIMUM_REVIEWS_COUNT` | OPTIONAL FLAGS | The minimum number of reviews required. |
| `gcloud source-manager branch-rules create` | `--require-code-owner-approval` | OPTIONAL FLAGS | Determines if code owners must approve. |
| `gcloud source-manager branch-rules create` | `--require-comments-resolved` | OPTIONAL FLAGS | Determines if comments must be resolved. |
| `gcloud source-manager branch-rules create` | `--require-linear-history` | OPTIONAL FLAGS | Requires linear history. |
| `gcloud source-manager branch-rules create` | `--require-pull-request` | OPTIONAL FLAGS | Determines if a pull request is required. |
| `gcloud source-manager branch-rules delete` | `BRANCH_RULE` | POSITIONAL ARGUMENTS | ID of the branch\_rule or fully qualified identifier for the branch\_rule. |
| `gcloud source-manager branch-rules delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager branch-rules delete` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud source-manager branch-rules delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud source-manager branch-rules delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager branch-rules describe` | `BRANCH_RULE` | POSITIONAL ARGUMENTS | ID of the branch\_rule or fully qualified identifier for the branch\_rule. |
| `gcloud source-manager branch-rules describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager branch-rules describe` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud source-manager branch-rules describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager branch-rules list` | `--repository=REPOSITORY` | REQUIRED FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud source-manager branch-rules list` | `--region=REGION` | REQUIRED FLAGS | Secure Source Manager location. |
| `gcloud source-manager branch-rules list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager branch-rules list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud source-manager branch-rules list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud source-manager branch-rules list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud source-manager branch-rules list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud source-manager branch-rules list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud source-manager branch-rules update` | `BRANCH_RULE` | POSITIONAL ARGUMENTS | ID of the branch\_rule or fully qualified identifier for the branch\_rule. |
| `gcloud source-manager branch-rules update` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager branch-rules update` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud source-manager branch-rules update` | `--[no-]allow-stale-reviews` | FLAGS | Allows stale reviews or approvals. |
| `gcloud source-manager branch-rules update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud source-manager branch-rules update` | `--[no-]disabled` | FLAGS | Determines if the branch rule is disabled. |
| `gcloud source-manager branch-rules update` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager branch-rules update` | `--include-pattern=INCLUDE_PATTERN` | FLAGS | The pattern of the branch that can match to this branch rule. |
| `gcloud source-manager branch-rules update` | `--minimum-approvals-count=MINIMUM_APPROVALS_COUNT` | FLAGS | The minimum number of approvals required. |
| `gcloud source-manager branch-rules update` | `--minimum-reviews-count=MINIMUM_REVIEWS_COUNT` | FLAGS | The minimum number of reviews required. |
| `gcloud source-manager branch-rules update` | `--[no-]require-code-owner-approval` | FLAGS | Determines if code owners must approve. |
| `gcloud source-manager branch-rules update` | `--[no-]require-comments-resolved` | FLAGS | Determines if comments must be resolved. |
| `gcloud source-manager branch-rules update` | `--[no-]require-linear-history` | FLAGS | Requires linear history. |
| `gcloud source-manager branch-rules update` | `--[no-]require-pull-request` | FLAGS | Determines if a pull request is required. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BRANCH_RULE_ID`, `REPOSITORY_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/branch-rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
