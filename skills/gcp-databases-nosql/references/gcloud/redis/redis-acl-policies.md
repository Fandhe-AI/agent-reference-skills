---
source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/acl-policies
---

# gcloud redis acl-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud redis acl-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis acl-policies create - create a Redis ACL Policy

SYNOPSIS
    gcloud redis acl-policies create (ACL_POLICY : --region=REGION)
        --rules=[rule=RULE],[username=USERNAME] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Redis ACL Policy with the specified rules.

EXAMPLES
    To create an ACL Policy named my-acl-policy in region us-east1 with two
    rules, run:

        $ gcloud redis acl-policies create my-acl-policy --region=us-east1 \
            --rules="username=user1,rule='on ~keys:* +get'" \
            --rules="username=user2,rule='off ~* -@all'" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Acl policy resource - The ACL Policy to create. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument acl_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACL_POLICY
          ID of the acl policy or fully qualified identifier for the acl
          policy.

          To set the acl_policy attribute:
          + provide the argument acl_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Redis region of the acl policy. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument acl_policy on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

REQUIRED FLAGS
     --rules=[rule=RULE],[username=USERNAME]
        Required, The ACL rules within the ACL policy. Specify this flag
        multiple times for multiple rules. Each rule consists of 'username' and
        'rule'.

         rule
            The Redis ACL rule string.

         username
            The username for the ACL rule.

        Shorthand Example:

            --rules=rule=string,username=string --rules=rule=string,username=string

        JSON Example:

            --rules='[{"rule": "string", "username": "string"}]'

        File Example:

            --rules=path_to_file.(yaml|json)

OPTIONAL FLAGS
     --request-id=REQUEST_ID
        Idempotent request UUID.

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

        $ gcloud alpha redis acl-policies create

        $ gcloud beta redis acl-policies create
```

### gcloud redis acl-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ACL_POLICY_ID`), also in its description; the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis acl-policies delete - delete a Redis ACL Policy

SYNOPSIS
    gcloud redis acl-policies delete (ACL_POLICY : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Redis ACL Policy. This command can fail for the following reasons:
      o The ACL Policy specified does not exist.
      o The active account does not have permission to access the given ACL
        Policy.

EXAMPLES
    To delete a ACL Policy with the name ACL_POLICY_ID in us-central1 region,
    run:

        $ gcloud redis acl-policies delete ACL_POLICY_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Acl policy resource - Arguments and flags that specify the Redis ACL
     Policy you want to delete. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument acl_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACL_POLICY
          ID of the acl policy or fully qualified identifier for the acl
          policy.

          To set the acl_policy attribute:
          + provide the argument acl_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Redis region of the acl policy. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument acl_policy on the command line with a fully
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

        $ gcloud alpha redis acl-policies delete

        $ gcloud beta redis acl-policies delete
```

### gcloud redis acl-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ACL_POLICY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis acl-policies describe - show metadata for a Memorystore for
        Redis Cluster ACL policy

SYNOPSIS
    gcloud redis acl-policies describe (ACL_POLICY : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show metadata for a Memorystore for Redis Cluster ACL policy.

    Displays all metadata associated with an ACL policy given a valid ACL
    policy name.

    This command can fail for the following reasons:
      o The ACL policy specified does not exist.
      o The active account does not have permission to access the given ACL
        policy.

EXAMPLES
    To display the metadata for a ACL policy named ACL_POLICY_ID,in us-central1
    region, run:

        $ gcloud redis acl-policies describe ACL_POLICY_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Acl policy resource - Arguments and flags that specify the ACL policy you
     want to describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument acl_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACL_POLICY
          ID of the acl policy or fully qualified identifier for the acl
          policy.

          To set the acl_policy attribute:
          + provide the argument acl_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Redis region of the acl policy. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument acl_policy on the command line with a fully
            specified name;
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

        $ gcloud alpha redis acl-policies describe

        $ gcloud beta redis acl-policies describe
```

### gcloud redis acl-policies list

```text
NAME
    gcloud redis acl-policies list - list Redis ACL Policies

SYNOPSIS
    gcloud redis acl-policies list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Redis ACL Policies for a given project and region.

EXAMPLES
    To list all ACL Policies in region us-central1, run:

        $ gcloud alpha redis acl-policies list --region=us-central1

FLAGS
     Region resource - The region of the acl policies to display. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property redis/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property redis/region.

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

        $ gcloud alpha redis acl-policies list

        $ gcloud beta redis acl-policies list
```

### gcloud redis acl-policies revisions describe

```text
NAME
    gcloud redis acl-policies revisions describe - show metadata for a
        Memorystore for Redis Cluster ACL policy revision

SYNOPSIS
    gcloud redis acl-policies revisions describe
        (REVISION : --acl-policy=ACL_POLICY --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show metadata for a Memorystore for Redis Cluster ACL policy revision.

    Displays all metadata associated with an ACL policy revision given a valid
    ACL policy revision name.

    This command can fail for the following reasons:
      o The ACL policy revision specified does not exist.
      o The active account does not have permission to access the given ACL
        policy revision.

EXAMPLES
    To display the metadata for an ACL policy revision named
    my-acl-policy-revision for ACL policy my-acl-policy, in us-central1 region,
    run:

        $ gcloud redis acl-policies revisions describe \
            my-acl-policy-revision --acl-policy=my-acl-policy \
            --region=us-central1

POSITIONAL ARGUMENTS
     Revision resource - Arguments and flags that specify the ACL policy
     revision you want to describe. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument revision on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument revision on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --acl-policy=ACL_POLICY
          The ID of the ACL Policy.

          To set the acl-policy attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --acl-policy on the command line.

       --region=REGION
          The name of the Redis region of the revision. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument revision on the command line with a fully
            specified name;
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

        $ gcloud alpha redis acl-policies revisions describe

        $ gcloud beta redis acl-policies revisions describe
```

### gcloud redis acl-policies revisions list

```text
NAME
    gcloud redis acl-policies revisions list - list Redis ACL Policy Revisions

SYNOPSIS
    gcloud redis acl-policies revisions list
        (--acl-policy=ACL_POLICY : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Redis ACL Policy Revisions for a given ACL policy.

EXAMPLES
    To list all ACL Policy Revisions for ACL policy my-acl-policy in region
    us-central1, run:

        $ gcloud redis acl-policies revisions list \
            --acl-policy=my-acl-policy --region=us-central1

REQUIRED FLAGS
     Acl policy resource - The ACL policy of the revisions to display. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --acl-policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --acl-policy=ACL_POLICY
          ID of the acl policy or fully qualified identifier for the acl
          policy.

          To set the acl-policy attribute:
          + provide the argument --acl-policy on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          The name of the Redis region of the acl policy. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --acl-policy on the command line with a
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

        $ gcloud alpha redis acl-policies revisions list

        $ gcloud beta redis acl-policies revisions list
```

### gcloud redis acl-policies update

Adapted (not in the official docs): in this help text, the `gcloud redis acl-policies update` example adds the arguments that the SYNOPSIS requires (`ACL_POLICY --region=REGION`) and the target project (`--project=PROJECT_ID`); the `update` example is removed (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis acl-policies update - update aclPolicies

SYNOPSIS
    gcloud redis acl-policies update (ACL_POLICY : --region=REGION) [--async]
        [--request-id=REQUEST_ID]
        [--rules=[rule=RULE],[username=USERNAME]
          | --add-rules=[rule=RULE],[username=USERNAME] --clear-rules
          | --remove-rules=[rule=RULE],[username=USERNAME]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an aclPolicy

POSITIONAL ARGUMENTS
     Acl policy resource - Identifier. Full resource path of the ACL policy.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument acl_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACL_POLICY
          ID of the acl policy or fully qualified identifier for the acl
          policy.

          To set the acl_policy attribute:
          + provide the argument acl_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Redis region of the acl policy. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument acl_policy on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        Idempotent request UUID.

     Update rules.

     At most one of these can be specified:

       --rules=[rule=RULE],[username=USERNAME]
          Set rules to new value. The ACL rules within the ACL policy.

           rule
              The rule to be applied to the username. Ex: "on >password123 ~
              +@all" The format of the rule is defined by Redis OSS:
              https://redis.io/docs/latest/operate/oss_and_stack/management/security/acl/.

           username
              Specifies the IAM user or service account to be added to the ACL
              policy. This username will be directly set on the Redis OSS.

          Shorthand Example:

              --rules=rule=string,username=string --rules=rule=string,username=string

          JSON Example:

              --rules='[{"rule": "string", "username": "string"}]'

          File Example:

              --rules=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-rules=[rule=RULE],[username=USERNAME]
            Add new value to rules list. The ACL rules within the ACL policy.

             rule
                The rule to be applied to the username. Ex: "on >password123 ~
                +@all" The format of the rule is defined by Redis OSS:
                https://redis.io/docs/latest/operate/oss_and_stack/management/security/acl/.

             username
                Specifies the IAM user or service account to be added to the
                ACL policy. This username will be directly set on the Redis
                OSS.

            Shorthand Example:

                --add-rules=rule=string,username=string --add-rules=rule=string,username=string

            JSON Example:

                --add-rules='[{"rule": "string", "username": "string"}]'

            File Example:

                --add-rules=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-rules
              Clear rules value and set to empty list.

           --remove-rules=[rule=RULE],[username=USERNAME]
              Remove existing value from rules list. The ACL rules within the
              ACL policy.

               rule
                  The rule to be applied to the username. Ex: "on >password123
                  ~ +@all" The format of the rule is defined by Redis OSS:
                  https://redis.io/docs/latest/operate/oss_and_stack/management/security/acl/.

               username
                  Specifies the IAM user or service account to be added to the
                  ACL policy. This username will be directly set on the Redis
                  OSS.

              Shorthand Example:

                  --remove-rules=rule=string,username=string --remove-rules=rule=string,username=string

              JSON Example:

                  --remove-rules='[{"rule": "string", "username": "string"}]'

              File Example:

                  --remove-rules=path_to_file.(yaml|json)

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

        $ gcloud alpha redis acl-policies update

        $ gcloud beta redis acl-policies update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud redis acl-policies update ACL_POLICY_ID \
    --region=us-central1 \
    --add-rules=rule=RULE,username=USERNAME \
    --project=PROJECT_ID
```

### gcloud beta redis acl-policies create

```text
NAME
    gcloud beta redis acl-policies create - create a Redis ACL Policy

SYNOPSIS
    gcloud beta redis acl-policies create (ACL_POLICY : --region=REGION)
        --rules=[rule=RULE],[username=USERNAME] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis acl-policies delete

```text
NAME
    gcloud beta redis acl-policies delete - delete a Redis ACL Policy

SYNOPSIS
    gcloud beta redis acl-policies delete (ACL_POLICY : --region=REGION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis acl-policies describe

```text
NAME
    gcloud beta redis acl-policies describe - show metadata for a Memorystore
        for Redis Cluster ACL policy

SYNOPSIS
    gcloud beta redis acl-policies describe (ACL_POLICY : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis acl-policies list

```text
NAME
    gcloud beta redis acl-policies list - list Redis ACL Policies

SYNOPSIS
    gcloud beta redis acl-policies list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis acl-policies revisions describe

```text
NAME
    gcloud beta redis acl-policies revisions describe - show metadata for a
        Memorystore for Redis Cluster ACL policy revision

SYNOPSIS
    gcloud beta redis acl-policies revisions describe
        (REVISION : --acl-policy=ACL_POLICY --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis acl-policies revisions list

```text
NAME
    gcloud beta redis acl-policies revisions list - list Redis ACL Policy
        Revisions

SYNOPSIS
    gcloud beta redis acl-policies revisions list
        (--acl-policy=ACL_POLICY : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis acl-policies update

```text
NAME
    gcloud beta redis acl-policies update - update aclPolicies

SYNOPSIS
    gcloud beta redis acl-policies update (ACL_POLICY : --region=REGION)
        [--async] [--request-id=REQUEST_ID]
        [--rules=[rule=RULE],[username=USERNAME]
          | --add-rules=[rule=RULE],[username=USERNAME] --clear-rules
          | --remove-rules=[rule=RULE],[username=USERNAME]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis acl-policies create

```text
NAME
    gcloud alpha redis acl-policies create - create a Redis ACL Policy

SYNOPSIS
    gcloud alpha redis acl-policies create (ACL_POLICY : --region=REGION)
        --rules=[rule=RULE],[username=USERNAME] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis acl-policies delete

```text
NAME
    gcloud alpha redis acl-policies delete - delete a Redis ACL Policy

SYNOPSIS
    gcloud alpha redis acl-policies delete (ACL_POLICY : --region=REGION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis acl-policies describe

```text
NAME
    gcloud alpha redis acl-policies describe - show metadata for a Memorystore
        for Redis Cluster ACL policy

SYNOPSIS
    gcloud alpha redis acl-policies describe (ACL_POLICY : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis acl-policies list

```text
NAME
    gcloud alpha redis acl-policies list - list Redis ACL Policies

SYNOPSIS
    gcloud alpha redis acl-policies list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis acl-policies revisions describe

```text
NAME
    gcloud alpha redis acl-policies revisions describe - show metadata for a
        Memorystore for Redis Cluster ACL policy revision

SYNOPSIS
    gcloud alpha redis acl-policies revisions describe
        (REVISION : --acl-policy=ACL_POLICY --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis acl-policies revisions list

```text
NAME
    gcloud alpha redis acl-policies revisions list - list Redis ACL Policy
        Revisions

SYNOPSIS
    gcloud alpha redis acl-policies revisions list
        (--acl-policy=ACL_POLICY : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis acl-policies update

```text
NAME
    gcloud alpha redis acl-policies update - update aclPolicies

SYNOPSIS
    gcloud alpha redis acl-policies update (ACL_POLICY : --region=REGION)
        [--async] [--request-id=REQUEST_ID]
        [--rules=[rule=RULE],[username=USERNAME]
          | --add-rules=[rule=RULE],[username=USERNAME] --clear-rules
          | --remove-rules=[rule=RULE],[username=USERNAME]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud redis acl-policies create` | `ACL_POLICY` | POSITIONAL ARGUMENTS | ID of the acl policy or fully qualified identifier for the acl policy. |
| `gcloud redis acl-policies create` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the acl policy. |
| `gcloud redis acl-policies create` | `--rules=[rule=RULE],[username=USERNAME]` | REQUIRED FLAGS | Required, The ACL rules within the ACL policy. |
| `gcloud redis acl-policies create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | Idempotent request UUID. |
| `gcloud redis acl-policies delete` | `ACL_POLICY` | POSITIONAL ARGUMENTS | ID of the acl policy or fully qualified identifier for the acl policy. |
| `gcloud redis acl-policies delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the acl policy. |
| `gcloud redis acl-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud redis acl-policies describe` | `ACL_POLICY` | POSITIONAL ARGUMENTS | ID of the acl policy or fully qualified identifier for the acl policy. |
| `gcloud redis acl-policies describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the acl policy. |
| `gcloud redis acl-policies list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud redis acl-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud redis acl-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud redis acl-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud redis acl-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud redis acl-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud redis acl-policies revisions describe` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud redis acl-policies revisions describe` | `--acl-policy=ACL_POLICY` | POSITIONAL ARGUMENTS | The ID of the ACL Policy. |
| `gcloud redis acl-policies revisions describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the revision. |
| `gcloud redis acl-policies revisions list` | `--acl-policy=ACL_POLICY` | REQUIRED FLAGS | ID of the acl policy or fully qualified identifier for the acl policy. |
| `gcloud redis acl-policies revisions list` | `--region=REGION` | REQUIRED FLAGS | The name of the Redis region of the acl policy. |
| `gcloud redis acl-policies revisions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud redis acl-policies revisions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud redis acl-policies revisions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud redis acl-policies revisions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud redis acl-policies revisions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud redis acl-policies update` | `ACL_POLICY` | POSITIONAL ARGUMENTS | ID of the acl policy or fully qualified identifier for the acl policy. |
| `gcloud redis acl-policies update` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the acl policy. |
| `gcloud redis acl-policies update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud redis acl-policies update` | `--request-id=REQUEST_ID` | FLAGS | Idempotent request UUID. |
| `gcloud redis acl-policies update` | `--rules=[rule=RULE],[username=USERNAME]` | FLAGS | Set rules to new value. |
| `gcloud redis acl-policies update` | `--add-rules=[rule=RULE],[username=USERNAME]` | FLAGS | Add new value to rules list. |
| `gcloud redis acl-policies update` | `--clear-rules` | FLAGS | Clear rules value and set to empty list. |
| `gcloud redis acl-policies update` | `--remove-rules=[rule=RULE],[username=USERNAME]` | FLAGS | Remove existing value from rules list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ACL_POLICY_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the example of `gcloud redis acl-policies update` (added: `ACL_POLICY --region=REGION`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Incomplete example: the `gcloud redis acl-policies update` example names no field to change, and its SYNOPSIS has no update flag that takes a single value to use as a placeholder; add the update flags for the fields to change (see the flags on this page).
- Removed from the official examples: the `gcloud redis acl-policies update` example in `gcloud help` names no field to change, and its SYNOPSIS has no update flag that takes a single value to use as a placeholder; see the update flags on this page.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud redis acl-policies delete` example on the same line as the sentence before it ("... run:        $ gcloud redis acl-policies delete ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the examples give only the command, without the ACL policy and `--region` that the SYNOPSIS requires (gcloud 593.0.0: "Must be specified"); the runnable form adds sample values and adds a rule with `--add-rules`, since an update without a change flag has nothing to apply. Replace `RULE` with a Redis ACL rule and quote it when it contains spaces, and `USERNAME` with the IAM user or service account.
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/acl-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
