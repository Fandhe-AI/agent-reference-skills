---
source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/issues/comments
---

# gcloud source-manager issues comments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud source-manager issues comments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ISSUE_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager issues comments create - create a Secure Source
        Manager issue comment

SYNOPSIS
    gcloud source-manager issues comments create --body=BODY
        (--issue=ISSUE : --region=REGION --repository=REPOSITORY) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Secure Source Manager issue comment.

EXAMPLES
    To create an issue comment in issue ISSUE_ID of repository REPOSITORY_ID in location
    us-central1 with body My comment, run the following command:

        $ gcloud source-manager issues comments create --issue=ISSUE_ID \
            --repository=REPOSITORY_ID --region=us-central1 --body='My comment' \
            --project=PROJECT_ID

REQUIRED FLAGS
     --body=BODY
        The body of the issue comment.

     Issue resource - The Secure Source Manager issue to create comment in. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --issue on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --issue=ISSUE
          ID of the issue or fully qualified identifier for the issue.

          To set the issue attribute:
          + provide the argument --issue on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument --issue on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

       --repository=REPOSITORY
          Secure Source Manager repository.

          To set the repository attribute:
          + provide the argument --issue on the command line with a fully
            specified name;
          + provide the argument --repository on the command line.

OPTIONAL FLAGS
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

        $ gcloud alpha source-manager issues comments create

        $ gcloud beta source-manager issues comments create
```

### gcloud source-manager issues comments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ISSUE_COMMENT_ID`, `ISSUE_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager issues comments delete - delete a Secure Source
        Manager issue comment

SYNOPSIS
    gcloud source-manager issues comments delete
        (ISSUE_COMMENT : --issue=ISSUE --region=REGION --repository=REPOSITORY)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Secure Source Manager issue comment.

EXAMPLES
    To delete a comment ISSUE_COMMENT_ID on issue ISSUE_ID in repository REPOSITORY_ID and location
    us-central1, run the following command:

        $ gcloud source-manager issues comments delete ISSUE_COMMENT_ID --issue=ISSUE_ID \
            --repository=REPOSITORY_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Issue comment resource - The Secure Source Manager issue comment to
     delete. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument issue_comment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ISSUE_COMMENT
          ID of the issue_comment or fully qualified identifier for the
          issue_comment.

          To set the issue_comment attribute:
          + provide the argument issue_comment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --issue=ISSUE
          Secure Source Manager issue.

          To set the issue attribute:
          + provide the argument issue_comment on the command line with a
            fully specified name;
          + provide the argument --issue on the command line.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument issue_comment on the command line with a
            fully specified name;
          + provide the argument --region on the command line.

       --repository=REPOSITORY
          Secure Source Manager repository.

          To set the repository attribute:
          + provide the argument issue_comment on the command line with a
            fully specified name;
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

        $ gcloud alpha source-manager issues comments delete

        $ gcloud beta source-manager issues comments delete
```

### gcloud source-manager issues comments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ISSUE_COMMENT_ID`, `ISSUE_ID`, `REPOSITORY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager issues comments describe - describe a Secure Source
        Manager issue comment

SYNOPSIS
    gcloud source-manager issues comments describe
        (ISSUE_COMMENT : --issue=ISSUE --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Secure Source Manager issue comment.

EXAMPLES
    To describe a comment ISSUE_COMMENT_ID in issue ISSUE_ID of repository REPOSITORY_ID and location
    us-central1, run the following command:

        $ gcloud source-manager issues comments describe ISSUE_COMMENT_ID --issue=ISSUE_ID \
            --repository=REPOSITORY_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Issue comment resource - The Secure Source Manager issue comment to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument issue_comment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ISSUE_COMMENT
          ID of the issue_comment or fully qualified identifier for the
          issue_comment.

          To set the issue_comment attribute:
          + provide the argument issue_comment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --issue=ISSUE
          Secure Source Manager issue.

          To set the issue attribute:
          + provide the argument issue_comment on the command line with a
            fully specified name;
          + provide the argument --issue on the command line.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument issue_comment on the command line with a
            fully specified name;
          + provide the argument --region on the command line.

       --repository=REPOSITORY
          Secure Source Manager repository.

          To set the repository attribute:
          + provide the argument issue_comment on the command line with a
            fully specified name;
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

        $ gcloud alpha source-manager issues comments describe

        $ gcloud beta source-manager issues comments describe
```

### gcloud source-manager issues comments list

```text
NAME
    gcloud source-manager issues comments list - list Secure Source Manager
        comments under an issue

SYNOPSIS
    gcloud source-manager issues comments list
        (--issue=ISSUE : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Secure Source Manager comments under an issue.

EXAMPLES
    To list comments in issue 123 of repository my-repo and location
    us-central1, run the following command:

        $ gcloud source-manager issues comments list --issue=123 \
            --repository=my-repo --region=us-central1

REQUIRED FLAGS
     Issue resource - The issue you want to list the comments for. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --issue on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --issue=ISSUE
          ID of the issue or fully qualified identifier for the issue.

          To set the issue attribute:
          + provide the argument --issue on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument --issue on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

       --repository=REPOSITORY
          Secure Source Manager repository.

          To set the repository attribute:
          + provide the argument --issue on the command line with a fully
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

        $ gcloud alpha source-manager issues comments list

        $ gcloud beta source-manager issues comments list
```

### gcloud source-manager issues comments update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ISSUE_COMMENT_ID`, `ISSUE_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager issues comments update - update a Secure Source
        Manager issue comment

SYNOPSIS
    gcloud source-manager issues comments update
        (ISSUE_COMMENT : --issue=ISSUE --region=REGION --repository=REPOSITORY)
        --body=BODY [--async] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Secure Source Manager issue comment.

EXAMPLES
    To update the body of comment ISSUE_COMMENT_ID on issue ISSUE_ID in repository REPOSITORY_ID and
    location us-central1, run the following command:

        $ gcloud source-manager issues comments update ISSUE_COMMENT_ID --issue=ISSUE_ID \
            --repository=REPOSITORY_ID --region=us-central1 --body='New message' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Issue comment resource - The Secure Source Manager issue comment to
     update. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument issue_comment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ISSUE_COMMENT
          ID of the issue_comment or fully qualified identifier for the
          issue_comment.

          To set the issue_comment attribute:
          + provide the argument issue_comment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --issue=ISSUE
          Secure Source Manager issue.

          To set the issue attribute:
          + provide the argument issue_comment on the command line with a
            fully specified name;
          + provide the argument --issue on the command line.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument issue_comment on the command line with a
            fully specified name;
          + provide the argument --region on the command line.

       --repository=REPOSITORY
          Secure Source Manager repository.

          To set the repository attribute:
          + provide the argument issue_comment on the command line with a
            fully specified name;
          + provide the argument --repository on the command line.

REQUIRED FLAGS
     --body=BODY
        The new body of the issue comment.

OPTIONAL FLAGS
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

        $ gcloud alpha source-manager issues comments update

        $ gcloud beta source-manager issues comments update
```

### gcloud beta source-manager issues comments create

```text
NAME
    gcloud beta source-manager issues comments create - create a Secure Source
        Manager issue comment

SYNOPSIS
    gcloud beta source-manager issues comments create --body=BODY
        (--issue=ISSUE : --region=REGION --repository=REPOSITORY) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager issues comments delete

```text
NAME
    gcloud beta source-manager issues comments delete - delete a Secure Source
        Manager issue comment

SYNOPSIS
    gcloud beta source-manager issues comments delete
        (ISSUE_COMMENT : --issue=ISSUE --region=REGION --repository=REPOSITORY)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager issues comments describe

```text
NAME
    gcloud beta source-manager issues comments describe - describe a Secure
        Source Manager issue comment

SYNOPSIS
    gcloud beta source-manager issues comments describe
        (ISSUE_COMMENT : --issue=ISSUE --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager issues comments list

```text
NAME
    gcloud beta source-manager issues comments list - list Secure Source
        Manager comments under an issue

SYNOPSIS
    gcloud beta source-manager issues comments list
        (--issue=ISSUE : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager issues comments update

```text
NAME
    gcloud beta source-manager issues comments update - update a Secure Source
        Manager issue comment

SYNOPSIS
    gcloud beta source-manager issues comments update
        (ISSUE_COMMENT : --issue=ISSUE --region=REGION --repository=REPOSITORY)
        --body=BODY [--async] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager issues comments create

```text
NAME
    gcloud alpha source-manager issues comments create - create a Secure Source
        Manager issue comment

SYNOPSIS
    gcloud alpha source-manager issues comments create --body=BODY
        (--issue=ISSUE : --region=REGION --repository=REPOSITORY) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager issues comments delete

```text
NAME
    gcloud alpha source-manager issues comments delete - delete a Secure Source
        Manager issue comment

SYNOPSIS
    gcloud alpha source-manager issues comments delete
        (ISSUE_COMMENT : --issue=ISSUE --region=REGION --repository=REPOSITORY)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager issues comments describe

```text
NAME
    gcloud alpha source-manager issues comments describe - describe a Secure
        Source Manager issue comment

SYNOPSIS
    gcloud alpha source-manager issues comments describe
        (ISSUE_COMMENT : --issue=ISSUE --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager issues comments list

```text
NAME
    gcloud alpha source-manager issues comments list - list Secure Source
        Manager comments under an issue

SYNOPSIS
    gcloud alpha source-manager issues comments list
        (--issue=ISSUE : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager issues comments update

```text
NAME
    gcloud alpha source-manager issues comments update - update a Secure Source
        Manager issue comment

SYNOPSIS
    gcloud alpha source-manager issues comments update
        (ISSUE_COMMENT : --issue=ISSUE --region=REGION --repository=REPOSITORY)
        --body=BODY [--async] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud source-manager issues comments create` | `--body=BODY` | REQUIRED FLAGS | The body of the issue comment. |
| `gcloud source-manager issues comments create` | `--issue=ISSUE` | REQUIRED FLAGS | ID of the issue or fully qualified identifier for the issue. |
| `gcloud source-manager issues comments create` | `--region=REGION` | REQUIRED FLAGS | Secure Source Manager location. |
| `gcloud source-manager issues comments create` | `--repository=REPOSITORY` | REQUIRED FLAGS | Secure Source Manager repository. |
| `gcloud source-manager issues comments create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud source-manager issues comments create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager issues comments delete` | `ISSUE_COMMENT` | POSITIONAL ARGUMENTS | ID of the issue\_comment or fully qualified identifier for the issue\_comment. |
| `gcloud source-manager issues comments delete` | `--issue=ISSUE` | POSITIONAL ARGUMENTS | Secure Source Manager issue. |
| `gcloud source-manager issues comments delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager issues comments delete` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud source-manager issues comments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud source-manager issues comments delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager issues comments describe` | `ISSUE_COMMENT` | POSITIONAL ARGUMENTS | ID of the issue\_comment or fully qualified identifier for the issue\_comment. |
| `gcloud source-manager issues comments describe` | `--issue=ISSUE` | POSITIONAL ARGUMENTS | Secure Source Manager issue. |
| `gcloud source-manager issues comments describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager issues comments describe` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud source-manager issues comments describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager issues comments list` | `--issue=ISSUE` | REQUIRED FLAGS | ID of the issue or fully qualified identifier for the issue. |
| `gcloud source-manager issues comments list` | `--region=REGION` | REQUIRED FLAGS | Secure Source Manager location. |
| `gcloud source-manager issues comments list` | `--repository=REPOSITORY` | REQUIRED FLAGS | Secure Source Manager repository. |
| `gcloud source-manager issues comments list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager issues comments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud source-manager issues comments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud source-manager issues comments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud source-manager issues comments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud source-manager issues comments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud source-manager issues comments update` | `ISSUE_COMMENT` | POSITIONAL ARGUMENTS | ID of the issue\_comment or fully qualified identifier for the issue\_comment. |
| `gcloud source-manager issues comments update` | `--issue=ISSUE` | POSITIONAL ARGUMENTS | Secure Source Manager issue. |
| `gcloud source-manager issues comments update` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager issues comments update` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud source-manager issues comments update` | `--body=BODY` | REQUIRED FLAGS | The new body of the issue comment. |
| `gcloud source-manager issues comments update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud source-manager issues comments update` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ISSUE_COMMENT_ID`, `ISSUE_ID`, `REPOSITORY_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/issues/comments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
