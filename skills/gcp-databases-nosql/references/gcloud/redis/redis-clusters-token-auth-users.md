---
source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/token-auth-users
---

# gcloud redis clusters token-auth-users

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud redis clusters token-auth-users auth-tokens delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTH_TOKEN_ID`, `CLUSTER_ID`, `TOKEN_AUTH_USER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters token-auth-users auth-tokens delete - delete a
        Memorystore for Redis Cluster auth token

SYNOPSIS
    gcloud redis clusters token-auth-users auth-tokens delete
        (AUTH_TOKEN : --cluster=CLUSTER
          --region=REGION --token-auth-user=TOKEN_AUTH_USER) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Memorystore for Redis Cluster auth token.

    This command can fail for the following reasons:
      o The auth token specified does not exist.
      o The active account does not have permission to access the given auth
        token.

EXAMPLES
    To delete an auth token with the name AUTH_TOKEN_ID of token auth user
    TOKEN_AUTH_USER_ID under cluster CLUSTER_ID in us-central1 region, run:

        $ gcloud redis clusters token-auth-users auth-tokens delete \
            AUTH_TOKEN_ID --token-auth-user=TOKEN_AUTH_USER_ID \
            --cluster=CLUSTER_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Auth token resource - Arguments and flags that specify the Redis auth
     token you want to delete. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument auth_token on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTH_TOKEN
          ID of the auth token or fully qualified identifier for the auth
          token.

          To set the auth_token attribute:
          + provide the argument auth_token on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The name of the Redis cluster.

          To set the cluster attribute:
          + provide the argument auth_token on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --region=REGION
          The name of the Redis region of the auth token. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument auth_token on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

       --token-auth-user=TOKEN_AUTH_USER
          The name of the Redis cluster token auth user.

          To set the token-auth-user attribute:
          + provide the argument auth_token on the command line with a fully
            specified name;
          + provide the argument --token-auth-user on the command line.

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
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters token-auth-users auth-tokens delete

        $ gcloud beta redis clusters token-auth-users auth-tokens delete
```

### gcloud redis clusters token-auth-users auth-tokens describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTH_TOKEN_ID`, `CLUSTER_ID`, `TOKEN_AUTH_USER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters token-auth-users auth-tokens describe - show metadata
        for a Memorystore for Redis Cluster auth token

SYNOPSIS
    gcloud redis clusters token-auth-users auth-tokens describe
        (AUTH_TOKEN : --cluster=CLUSTER
          --region=REGION --token-auth-user=TOKEN_AUTH_USER)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show metadata for a Memorystore for Redis Cluster auth token.

    Displays all metadata associated with an auth token given a valid auth
    token name.

    This command can fail for the following reasons:
      o The auth token specified does not exist.
      o The active account does not have permission to access the given auth
        token.

EXAMPLES
    To display metadata for an auth token named AUTH_TOKEN_ID for the user
    TOKEN_AUTH_USER_ID in the CLUSTER_ID cluster in us-central1 region, run:

        $ gcloud redis clusters token-auth-users auth-tokens describe \
            AUTH_TOKEN_ID --cluster=CLUSTER_ID \
            --token-auth-user=TOKEN_AUTH_USER_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Auth token resource - The name of the Redis cluster auth token you want to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument auth_token on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTH_TOKEN
          ID of the auth token or fully qualified identifier for the auth
          token.

          To set the auth_token attribute:
          + provide the argument auth_token on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The name of the Redis cluster.

          To set the cluster attribute:
          + provide the argument auth_token on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --region=REGION
          The name of the Redis region of the auth token. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument auth_token on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

       --token-auth-user=TOKEN_AUTH_USER
          The name of the Redis cluster token auth user.

          To set the token-auth-user attribute:
          + provide the argument auth_token on the command line with a fully
            specified name;
          + provide the argument --token-auth-user on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters token-auth-users auth-tokens describe

        $ gcloud beta redis clusters token-auth-users auth-tokens describe
```

### gcloud redis clusters token-auth-users auth-tokens list

```text
NAME
    gcloud redis clusters token-auth-users auth-tokens list - list auth tokens
        for a token auth user

SYNOPSIS
    gcloud redis clusters token-auth-users auth-tokens list
        (--token-auth-user=TOKEN_AUTH_USER : --cluster=CLUSTER --region=REGION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List auth tokens for a token auth user.

EXAMPLES
    To list up to 2 auth tokens for a token auth user named
    'my-token-auth-user' on a cluster named 'my-cluster' in the us-central1
    region, run:

        $ gcloud redis clusters token-auth-users auth-tokens list \
            --cluster=my-cluster --token-auth-user=my-token-auth-user \
            --region=us-central1 --limit=2

REQUIRED FLAGS
     Token auth user resource - The token auth user to whom the auth tokens
     belong. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --token-auth-user on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --token-auth-user=TOKEN_AUTH_USER
          ID of the token auth user or fully qualified identifier for the token
          auth user.

          To set the token-auth-user attribute:
          + provide the argument --token-auth-user on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --cluster=CLUSTER
          The name of the Redis cluster.

          To set the cluster attribute:
          + provide the argument --token-auth-user on the command line with a
            fully specified name;
          + provide the argument --cluster on the command line.

       --region=REGION
          The name of the Redis region of the token auth user. Overrides the
          default redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --token-auth-user on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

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
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters token-auth-users auth-tokens list

        $ gcloud beta redis clusters token-auth-users auth-tokens list
```

### gcloud redis clusters token-auth-users create-auth-token

Adapted (not in the official docs): in this help text, the `create-auth-token` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `USER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters token-auth-users create-auth-token - create an auth
        token for a token auth user of a Redis cluster

SYNOPSIS
    gcloud redis clusters token-auth-users create-auth-token
        (USER : --cluster=CLUSTER --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an auth token for a token auth user of a token auth enabled Redis
    cluster.

EXAMPLES
    To create a new auth token, run:

        $ gcloud redis clusters token-auth-users create-auth-token USER_ID \
            --cluster=CLUSTER_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Token auth user resource - Arguments and flags that specify the
     Memorystore Redis token auth user to create an auth token for. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument user on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       USER
          ID of the token auth user or fully qualified identifier for the token
          auth user.

          To set the token-auth-user attribute:
          + provide the argument user on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The name of the Redis cluster.

          To set the cluster attribute:
          + provide the argument user on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --region=REGION
          The name of the Redis region of the token auth user. Overrides the
          default redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument user on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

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
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters token-auth-users create-auth-token

        $ gcloud beta redis clusters token-auth-users create-auth-token
```

### gcloud redis clusters token-auth-users delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `TOKEN_AUTH_USER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters token-auth-users delete - delete a Memorystore for
        Redis Cluster token auth user

SYNOPSIS
    gcloud redis clusters token-auth-users delete
        (TOKEN_AUTH_USER : --cluster=CLUSTER --region=REGION) [--async]
        [--no-force] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Memorystore for Redis Cluster token auth user.

    This command can fail for the following reasons:
      o The token auth user specified does not exist.
      o The active account does not have permission to access the given token
        auth user.

EXAMPLES
    To delete a token auth user with the name TOKEN_AUTH_USER_ID for cluster
    CLUSTER_ID in us-central1 region, run:

        $ gcloud redis clusters token-auth-users delete TOKEN_AUTH_USER_ID \
            --cluster=CLUSTER_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Token auth user resource - Arguments and flags that specify the Redis
     token auth user you want to delete. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument token_auth_user on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TOKEN_AUTH_USER
          ID of the token auth user or fully qualified identifier for the token
          auth user.

          To set the token_auth_user attribute:
          + provide the argument token_auth_user on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The name of the Redis cluster.

          To set the cluster attribute:
          + provide the argument token_auth_user on the command line with a
            fully specified name;
          + provide the argument --cluster on the command line.

       --region=REGION
          The name of the Redis region of the token auth user. Overrides the
          default redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument token_auth_user on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --force
        If set to true, the token auth user and its nested resources will be
        deleted. Enabled by default, use --no-force to disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters token-auth-users delete

        $ gcloud beta redis clusters token-auth-users delete
```

### gcloud redis clusters token-auth-users describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `TOKEN_AUTH_USER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters token-auth-users describe - show metadata for a
        Memorystore for Redis Cluster token auth user

SYNOPSIS
    gcloud redis clusters token-auth-users describe
        (TOKEN_AUTH_USER : --cluster=CLUSTER --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show metadata for a Memorystore for Redis Cluster token auth user.

    Displays all metadata associated with a token auth user given a valid token
    auth user name.

    This command can fail for the following reasons:
      o The token auth user specified does not exist.
      o The active account does not have permission to access the given token
        auth user.

EXAMPLES
    To display the metadata for a token auth user named TOKEN_AUTH_USER_ID for
    cluster CLUSTER_ID in us-central1 region, run:

        $ gcloud redis clusters token-auth-users describe \
            TOKEN_AUTH_USER_ID --cluster=CLUSTER_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Token auth user resource - The name of the Redis cluster token auth user
     you want to describe. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument token_auth_user on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TOKEN_AUTH_USER
          ID of the token auth user or fully qualified identifier for the token
          auth user.

          To set the token_auth_user attribute:
          + provide the argument token_auth_user on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The name of the Redis cluster.

          To set the cluster attribute:
          + provide the argument token_auth_user on the command line with a
            fully specified name;
          + provide the argument --cluster on the command line.

       --region=REGION
          The name of the Redis region of the token auth user. Overrides the
          default redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument token_auth_user on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters token-auth-users describe

        $ gcloud beta redis clusters token-auth-users describe
```

### gcloud redis clusters token-auth-users list

```text
NAME
    gcloud redis clusters token-auth-users list - list token auth users of a
        Redis cluster in a region

SYNOPSIS
    gcloud redis clusters token-auth-users list
        (--cluster=CLUSTER : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List token auth users of a Redis cluster in a region.

EXAMPLES
    To list up to 5 token auth users for a cluster named 'my-cluster' in the
    us-central1 region, run:

        $ gcloud redis clusters token-auth-users list --cluster=my-cluster \
            --region=us-central1 --limit=5

REQUIRED FLAGS
     Cluster resource - The cluster of the token auth users to display. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --cluster=CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument --cluster on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          The name of the Redis region of the cluster. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --cluster on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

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
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters token-auth-users list

        $ gcloud beta redis clusters token-auth-users list
```

### gcloud beta redis clusters token-auth-users auth-tokens delete

```text
NAME
    gcloud beta redis clusters token-auth-users auth-tokens delete - delete a
        Memorystore for Redis Cluster auth token

SYNOPSIS
    gcloud beta redis clusters token-auth-users auth-tokens delete
        (AUTH_TOKEN : --cluster=CLUSTER
          --region=REGION --token-auth-user=TOKEN_AUTH_USER) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis clusters token-auth-users auth-tokens describe

```text
NAME
    gcloud beta redis clusters token-auth-users auth-tokens describe - show
        metadata for a Memorystore for Redis Cluster auth token

SYNOPSIS
    gcloud beta redis clusters token-auth-users auth-tokens describe
        (AUTH_TOKEN : --cluster=CLUSTER
          --region=REGION --token-auth-user=TOKEN_AUTH_USER)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis clusters token-auth-users auth-tokens list

```text
NAME
    gcloud beta redis clusters token-auth-users auth-tokens list - list auth
        tokens for a token auth user

SYNOPSIS
    gcloud beta redis clusters token-auth-users auth-tokens list
        (--token-auth-user=TOKEN_AUTH_USER : --cluster=CLUSTER --region=REGION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis clusters token-auth-users create-auth-token

```text
NAME
    gcloud beta redis clusters token-auth-users create-auth-token - create an
        auth token for a token auth user of a Redis cluster

SYNOPSIS
    gcloud beta redis clusters token-auth-users create-auth-token
        (USER : --cluster=CLUSTER --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis clusters token-auth-users delete

```text
NAME
    gcloud beta redis clusters token-auth-users delete - delete a Memorystore
        for Redis Cluster token auth user

SYNOPSIS
    gcloud beta redis clusters token-auth-users delete
        (TOKEN_AUTH_USER : --cluster=CLUSTER --region=REGION) [--async]
        [--no-force] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis clusters token-auth-users describe

```text
NAME
    gcloud beta redis clusters token-auth-users describe - show metadata for a
        Memorystore for Redis Cluster token auth user

SYNOPSIS
    gcloud beta redis clusters token-auth-users describe
        (TOKEN_AUTH_USER : --cluster=CLUSTER --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis clusters token-auth-users list

```text
NAME
    gcloud beta redis clusters token-auth-users list - list token auth users of
        a Redis cluster in a region

SYNOPSIS
    gcloud beta redis clusters token-auth-users list
        (--cluster=CLUSTER : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters token-auth-users auth-tokens delete

```text
NAME
    gcloud alpha redis clusters token-auth-users auth-tokens delete - delete a
        Memorystore for Redis Cluster auth token

SYNOPSIS
    gcloud alpha redis clusters token-auth-users auth-tokens delete
        (AUTH_TOKEN : --cluster=CLUSTER
          --region=REGION --token-auth-user=TOKEN_AUTH_USER) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters token-auth-users auth-tokens describe

```text
NAME
    gcloud alpha redis clusters token-auth-users auth-tokens describe - show
        metadata for a Memorystore for Redis Cluster auth token

SYNOPSIS
    gcloud alpha redis clusters token-auth-users auth-tokens describe
        (AUTH_TOKEN : --cluster=CLUSTER
          --region=REGION --token-auth-user=TOKEN_AUTH_USER)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters token-auth-users auth-tokens list

```text
NAME
    gcloud alpha redis clusters token-auth-users auth-tokens list - list auth
        tokens for a token auth user

SYNOPSIS
    gcloud alpha redis clusters token-auth-users auth-tokens list
        (--token-auth-user=TOKEN_AUTH_USER : --cluster=CLUSTER --region=REGION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters token-auth-users create-auth-token

```text
NAME
    gcloud alpha redis clusters token-auth-users create-auth-token - create an
        auth token for a token auth user of a Redis cluster

SYNOPSIS
    gcloud alpha redis clusters token-auth-users create-auth-token
        (USER : --cluster=CLUSTER --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters token-auth-users delete

```text
NAME
    gcloud alpha redis clusters token-auth-users delete - delete a Memorystore
        for Redis Cluster token auth user

SYNOPSIS
    gcloud alpha redis clusters token-auth-users delete
        (TOKEN_AUTH_USER : --cluster=CLUSTER --region=REGION) [--async]
        [--no-force] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters token-auth-users describe

```text
NAME
    gcloud alpha redis clusters token-auth-users describe - show metadata for a
        Memorystore for Redis Cluster token auth user

SYNOPSIS
    gcloud alpha redis clusters token-auth-users describe
        (TOKEN_AUTH_USER : --cluster=CLUSTER --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters token-auth-users list

```text
NAME
    gcloud alpha redis clusters token-auth-users list - list token auth users
        of a Redis cluster in a region

SYNOPSIS
    gcloud alpha redis clusters token-auth-users list
        (--cluster=CLUSTER : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud redis clusters token-auth-users auth-tokens delete` | `AUTH_TOKEN` | POSITIONAL ARGUMENTS | ID of the auth token or fully qualified identifier for the auth token. |
| `gcloud redis clusters token-auth-users auth-tokens delete` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The name of the Redis cluster. |
| `gcloud redis clusters token-auth-users auth-tokens delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the auth token. |
| `gcloud redis clusters token-auth-users auth-tokens delete` | `--token-auth-user=TOKEN_AUTH_USER` | POSITIONAL ARGUMENTS | The name of the Redis cluster token auth user. |
| `gcloud redis clusters token-auth-users auth-tokens delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud redis clusters token-auth-users auth-tokens describe` | `AUTH_TOKEN` | POSITIONAL ARGUMENTS | ID of the auth token or fully qualified identifier for the auth token. |
| `gcloud redis clusters token-auth-users auth-tokens describe` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The name of the Redis cluster. |
| `gcloud redis clusters token-auth-users auth-tokens describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the auth token. |
| `gcloud redis clusters token-auth-users auth-tokens describe` | `--token-auth-user=TOKEN_AUTH_USER` | POSITIONAL ARGUMENTS | The name of the Redis cluster token auth user. |
| `gcloud redis clusters token-auth-users auth-tokens list` | `--token-auth-user=TOKEN_AUTH_USER` | REQUIRED FLAGS | ID of the token auth user or fully qualified identifier for the token auth user. |
| `gcloud redis clusters token-auth-users auth-tokens list` | `--cluster=CLUSTER` | REQUIRED FLAGS | The name of the Redis cluster. |
| `gcloud redis clusters token-auth-users auth-tokens list` | `--region=REGION` | REQUIRED FLAGS | The name of the Redis region of the token auth user. |
| `gcloud redis clusters token-auth-users auth-tokens list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud redis clusters token-auth-users auth-tokens list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud redis clusters token-auth-users auth-tokens list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud redis clusters token-auth-users auth-tokens list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud redis clusters token-auth-users auth-tokens list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud redis clusters token-auth-users create-auth-token` | `USER` | POSITIONAL ARGUMENTS | ID of the token auth user or fully qualified identifier for the token auth user. |
| `gcloud redis clusters token-auth-users create-auth-token` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The name of the Redis cluster. |
| `gcloud redis clusters token-auth-users create-auth-token` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the token auth user. |
| `gcloud redis clusters token-auth-users create-auth-token` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud redis clusters token-auth-users delete` | `TOKEN_AUTH_USER` | POSITIONAL ARGUMENTS | ID of the token auth user or fully qualified identifier for the token auth user. |
| `gcloud redis clusters token-auth-users delete` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The name of the Redis cluster. |
| `gcloud redis clusters token-auth-users delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the token auth user. |
| `gcloud redis clusters token-auth-users delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud redis clusters token-auth-users delete` | `--force` | FLAGS | If set to true, the token auth user and its nested resources will be deleted. |
| `gcloud redis clusters token-auth-users describe` | `TOKEN_AUTH_USER` | POSITIONAL ARGUMENTS | ID of the token auth user or fully qualified identifier for the token auth user. |
| `gcloud redis clusters token-auth-users describe` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The name of the Redis cluster. |
| `gcloud redis clusters token-auth-users describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the token auth user. |
| `gcloud redis clusters token-auth-users list` | `--cluster=CLUSTER` | REQUIRED FLAGS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud redis clusters token-auth-users list` | `--region=REGION` | REQUIRED FLAGS | The name of the Redis region of the cluster. |
| `gcloud redis clusters token-auth-users list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud redis clusters token-auth-users list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud redis clusters token-auth-users list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud redis clusters token-auth-users list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud redis clusters token-auth-users list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create-auth-token` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`AUTH_TOKEN_ID`, `CLUSTER_ID`, `TOKEN_AUTH_USER_ID`, `USER_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/token-auth-users (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
