---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iap/web
---

# gcloud iap web

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iap web add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap web add-iam-policy-binding - add IAM policy binding to an IAP
        IAM resource

SYNOPSIS
    gcloud iap web add-iam-policy-binding --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [--region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of an IAP IAM resource. One binding
    consists of a member, a role, and an optional condition. See $ gcloud iap
    web get-iam-policy for examples of how to specify an IAP IAM resource.

EXAMPLES
    See $ gcloud iap web get-iam-policy for examples of how to specify an IAP
    IAM resource.

    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on IAP IAM resource IAP_IAM_RESOURCE, run:

        $ gcloud iap web add-iam-policy-binding \
            --resource-type=IAP_IAM_RESOURCE \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --project=PROJECT_ID

    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on regional IAP IAM resource IAP_IAM_RESOURCE, run:

        $ gcloud iap web add-iam-policy-binding \
            --resource-type=IAP_IAM_RESOURCE \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --region=REGION \
            --project=PROJECT_ID

    To add an IAM policy binding for the role of 'ROLE_ID' for all
    authenticated users on IAP IAM resource IAP_IAM_RESOURCE, run:

        $ gcloud iap web add-iam-policy-binding \
            --resource-type=IAP_IAM_RESOURCE \
            --member='allAuthenticatedUsers' --role='ROLE_ID' \
            --project=PROJECT_ID

    To add an IAM policy binding which expires at the end of the year 2018 for
    the role of 'ROLE_ID' and the user 'PRINCIPAL_EMAIL' on IAP IAM
    resource IAP_IAM_RESOURCE, run:

        $ gcloud iap web add-iam-policy-binding \
            --resource-type=IAP_IAM_RESOURCE \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --condition='expression=request.time <
            timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,
            description=Expires at midnight on 2018-12-31' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to add the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        Role name to assign to the principal. The role name is the complete
        path of a predefined role, such as roles/logging.viewer, or the role ID
        for a custom role, such as
        organizations/{ORGANIZATION_ID}/roles/logging.viewer.

OPTIONAL FLAGS
     At most one of these can be specified:

       --condition=[KEY=VALUE,...]
          A condition to include in the binding. When the condition is
          explicitly specified as None (--condition=None), a binding without a
          condition is added. When the condition is specified and is not None,
          --role cannot be a basic role. Basic roles are roles/editor,
          roles/owner, and roles/viewer. For more on conditions, refer to the
          conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

     --region=REGION
        Region name. Not applicable for resource-type=app-engine. Required when
        resource-type=backend-services and regional scoped. Not applicable for
        global backend-services. Required when resource-type=cloud-run.

     --resource-type=RESOURCE_TYPE
        Resource type of the IAP resource. RESOURCE_TYPE must be one of:
        app-engine, backend-services, forwarding-rule, cloud-run,
        agent-registry.

     --service=SERVICE
        Service name.

     --version=VERSION
        Service version. Should only be specified with
        --resource-type=app-engine.

     At most one of these can be specified:

       --agent=AGENT
          Agent ID for the agent-registry resource type.

       --endpoint=ENDPOINT
          Endpoint ID for the agent-registry resource type.

       --mcp-server=MCP_SERVER
          MCP server ID for the agent-registry resource type.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iap web add-iam-policy-binding

        $ gcloud beta iap web add-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud iap web add-iam-policy-binding \
    --resource-type=IAP_IAM_RESOURCE \
    --member='user:PRINCIPAL_EMAIL' \
    --role='ROLE_ID' \
    --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
    --project=PROJECT_ID
```

### gcloud iap web disable

Adapted (not in the official docs): in this help text, the `disable` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, `--service=SERVICE`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap web disable - disable Cloud Identity-Aware Proxy (Cloud IAP) on
        an IAP resource

SYNOPSIS
    gcloud iap web disable
        [--resource-type=RESOURCE_TYPE : --region=REGION --service=SERVICE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command disables Cloud Identity-Aware Proxy on an IAP resource.
    Disabling IAP does not clear the OAuth 2.0 credentials.

EXAMPLES
    To disable IAP on an App Engine application, run:

        $ gcloud iap web disable --resource-type=app-engine \
            --project=PROJECT_ID \
            --region=REGION \
            --service=SERVICE

    To disable IAP on a global backend service, run:

        $ gcloud iap web disable --resource-type=backend-services \
            --service=SERVICE_ID \
            --project=PROJECT_ID \
            --region=REGION

    To disable IAP on a region backend service, run:

        $ gcloud iap web disable --resource-type=backend-services \
            --service=SERVICE_ID --region=REGION \
            --project=PROJECT_ID

FLAGS
     --resource-type=RESOURCE_TYPE
        Resource type of the IAP resource. RESOURCE_TYPE must be one of:
        app-engine, backend-services.

     --region=REGION
        Region name. Not applicable for app-engine. Optional when resource-type
        is compute.

     --service=SERVICE
        Service name. Required with --resource-type=backend-services.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iap web disable

        $ gcloud beta iap web disable
```

### gcloud iap web enable

Adapted (not in the official docs): in this help text, the `enable` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, `--service=SERVICE`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap web enable - enable Cloud Identity-Aware Proxy (Cloud IAP) on an
        IAP resource

SYNOPSIS
    gcloud iap web enable
        [--oauth2-client-id=OAUTH2_CLIENT_ID
          --oauth2-client-secret=OAUTH2_CLIENT_SECRET]
        [--resource-type=RESOURCE_TYPE : --region=REGION --service=SERVICE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command enables Cloud Identity-Aware Proxy on an IAP resource. OAuth
    2.0 credentials must be set, or must have been previously set, to enable
    IAP.

EXAMPLES
    To enable IAP on an App Engine application, run:

        $ gcloud iap web enable --resource-type=app-engine \
            --oauth2-client-id=CLIENT_ID --oauth2-client-secret=SECRET \
            --project=PROJECT_ID \
            --region=REGION \
            --service=SERVICE

    To enable IAP on a global backend service, run:

        $ gcloud iap web enable --resource-type=backend-services \
            --oauth2-client-id=CLIENT_ID --oauth2-client-secret=SECRET \
            --service=SERVICE_ID \
            --project=PROJECT_ID \
            --region=REGION

    To enable IAP on a region backend service, run:

        $ gcloud iap web enable --resource-type=backend-services \
            --oauth2-client-id=CLIENT_ID --oauth2-client-secret=SECRET \
            --service=SERVICE_ID --region=REGION \
            --project=PROJECT_ID

FLAGS
     --oauth2-client-id=OAUTH2_CLIENT_ID
        OAuth 2.0 client ID to use.

     --oauth2-client-secret=OAUTH2_CLIENT_SECRET
        OAuth 2.0 client secret to use.

     --resource-type=RESOURCE_TYPE
        Resource type of the IAP resource. RESOURCE_TYPE must be one of:
        app-engine, backend-services.

     --region=REGION
        Region name. Not applicable for app-engine. Optional when resource-type
        is compute.

     --service=SERVICE
        Service name. Required with --resource-type=backend-services.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iap web enable

        $ gcloud beta iap web enable
```

### gcloud iap web get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap web get-iam-policy - get IAM policy for an IAP IAM resource

SYNOPSIS
    gcloud iap web get-iam-policy
        [--region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud iap web get-iam-policy displays the IAM policy associated with an
    IAP IAM resource. If formatted as JSON, the output can be edited and used
    as a policy file for set-iam-policy. The output includes an "etag" field
    identifying the version emitted and allowing detection of concurrent policy
    updates; see $ gcloud iap web set-iam-policy for additional details.

EXAMPLES
    To get the IAM policy for the web accesses to the IAP protected resources
    within the active project, run:

        $ gcloud iap web get-iam-policy \
            --project=PROJECT_ID

    To get the IAM policy for the web accesses to the IAP protected resources
    within a project, run:

        $ gcloud iap web get-iam-policy --project=PROJECT_ID

    To get the IAM policy for the web accesses to the IAP protected resources
    within an App Engine application, run:

        $ gcloud iap web get-iam-policy --resource-type=app-engine \
            --project=PROJECT_ID

    To get the IAM policy for the web accesses to the IAP protected resources
    within an App Engine service, run:

        $ gcloud iap web get-iam-policy --resource-type=app-engine \
            --service=SERVICE_ID \
            --project=PROJECT_ID

    To get the IAM policy for the web accesses to the IAP protected resources
    within an App Engine service version, run:

        $ gcloud iap web get-iam-policy --resource-type=app-engine \
            --service=SERVICE_ID --version=VERSION \
            --project=PROJECT_ID

    To get the IAM policy for the web accesses to the IAP protected resources
    within all backend services, run:

        $ gcloud iap web get-iam-policy --resource-type=backend-services \
            --project=PROJECT_ID

    To get the IAM policy for the web accesses to the IAP protected resources
    within a backend service, run:

        $ gcloud iap web get-iam-policy --resource-type=backend-services \
            --service=SERVICE_ID \
            --project=PROJECT_ID

    To get the IAM policy for the web accesses to the IAP protected resources
    within a regional backend service, run:

        $ gcloud iap web get-iam-policy --resource-type=backend-services \
            --service=SERVICE_ID --region=REGION \
            --project=PROJECT_ID

    To get the IAM policy for the web accesses to the IAP protected resources
    within a Cloud Run service, run:

        $ gcloud iap web get-iam-policy --resource-type=cloud-run \
            --service=SERVICE_ID --region=REGION \
            --project=PROJECT_ID

FLAGS
     --region=REGION
        Region name. Not applicable for resource-type=app-engine. Required when
        resource-type=backend-services and regional scoped. Not applicable for
        global backend-services. Required when resource-type=cloud-run.

     --resource-type=RESOURCE_TYPE
        Resource type of the IAP resource. RESOURCE_TYPE must be one of:
        app-engine, backend-services, forwarding-rule, cloud-run,
        agent-registry.

     --service=SERVICE
        Service name.

     --version=VERSION
        Service version. Should only be specified with
        --resource-type=app-engine.

     At most one of these can be specified:

       --agent=AGENT
          Agent ID for the agent-registry resource type.

       --endpoint=ENDPOINT
          Endpoint ID for the agent-registry resource type.

       --mcp-server=MCP_SERVER
          MCP server ID for the agent-registry resource type.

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

NOTES
    These variants are also available:

        $ gcloud alpha iap web get-iam-policy

        $ gcloud beta iap web get-iam-policy
```

### gcloud iap web remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap web remove-iam-policy-binding - remove IAM policy binding from
        an IAP IAM resource

SYNOPSIS
    gcloud iap web remove-iam-policy-binding --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE]
        [--region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding from the IAM policy of an IAP IAM resource. One
    binding consists of a member, a role and an optional condition. See $
    gcloud iap web get-iam-policy for examples of how to specify an IAP IAM
    resource.

EXAMPLES
    See $ gcloud iap web get-iam-policy for examples of how to specify an IAP
    IAM resource.

    To remove an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on IAP IAM resource IAP_IAM_RESOURCE, run:

        $ gcloud iap web remove-iam-policy-binding \
            --resource-type=IAP_IAM_RESOURCE \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --project=PROJECT_ID

    To remove an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on regional IAP IAM resource IAP_IAM_RESOURCE, run:

        $ gcloud iap web remove-iam-policy-binding \
            --resource-type=IAP_IAM_RESOURCE \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --region=REGION \
            --project=PROJECT_ID

    To remove an IAM policy binding for the role of 'ROLE_ID' from all
    authenticated users on IAP IAM resource IAP_IAM_RESOURCE,run:

        $ gcloud iap web remove-iam-policy-binding \
            --resource-type=IAP_IAM_RESOURCE \
            --member='allAuthenticatedUsers' --role='ROLE_ID' \
            --project=PROJECT_ID

    To remove an IAM policy binding with a condition of
    expression='request.time < timestamp("2019-01-01T00:00:00Z")',
    title='expires_end_of_2018', and description='Expires at midnight on
    2018-12-31' for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on IAP IAM resource IAP_IAM_RESOURCE, run:

        $ gcloud iap web remove-iam-policy-binding \
            --resource-type=IAP_IAM_RESOURCE \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --condition='expression=request.time <
            timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,
            description=Expires at midnight on 2018-12-31' \
            --project=PROJECT_ID

    To remove all IAM policy bindings regardless of the condition for the role
    of 'ROLE_ID' and for the user 'PRINCIPAL_EMAIL' on IAP IAM
    resource IAP_IAM_RESOURCE, run:

        $ gcloud iap web remove-iam-policy-binding \
            --resource-type=IAP_IAM_RESOURCE \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' --all \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to remove the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Deleted principals have an additional deleted: prefix and a ?uid=UID
        suffix, where UID is a unique identifier for the principal. Example:
        deleted:user:test-user@example.com?uid=123456789012345678901.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        The role to remove the principal from.

OPTIONAL FLAGS
     At most one of these can be specified:

       --all
          Remove all bindings with this role and principal, irrespective of any
          conditions.

       --condition=[KEY=VALUE,...]
          The condition of the binding that you want to remove. When the
          condition is explicitly specified as None (--condition=None), a
          binding without a condition is removed. Otherwise, only a binding
          with a condition that exactly matches the specified condition
          (including the optional description) is removed. For more on
          conditions, refer to the conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

     --region=REGION
        Region name. Not applicable for resource-type=app-engine. Required when
        resource-type=backend-services and regional scoped. Not applicable for
        global backend-services. Required when resource-type=cloud-run.

     --resource-type=RESOURCE_TYPE
        Resource type of the IAP resource. RESOURCE_TYPE must be one of:
        app-engine, backend-services, forwarding-rule, cloud-run,
        agent-registry.

     --service=SERVICE
        Service name.

     --version=VERSION
        Service version. Should only be specified with
        --resource-type=app-engine.

     At most one of these can be specified:

       --agent=AGENT
          Agent ID for the agent-registry resource type.

       --endpoint=ENDPOINT
          Endpoint ID for the agent-registry resource type.

       --mcp-server=MCP_SERVER
          MCP server ID for the agent-registry resource type.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iap web remove-iam-policy-binding

        $ gcloud beta iap web remove-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud iap web remove-iam-policy-binding \
    --resource-type=IAP_IAM_RESOURCE \
    --member='user:PRINCIPAL_EMAIL' \
    --role='ROLE_ID' \
    --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
    --project=PROJECT_ID
```

### gcloud iap web set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` examples are removed because they replace the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap web set-iam-policy - set the IAM policy for an IAP IAM resource

SYNOPSIS
    gcloud iap web set-iam-policy POLICY_FILE
        [--region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command replaces the existing IAM policy for an IAP IAM resource,
    given a file encoded in JSON or YAML that contains the IAM policy. If the
    given policy file specifies an "etag" value, then the replacement will
    succeed only if the policy already in place matches that etag. (An etag
    obtained via $ gcloud iap web get-iam-policy will prevent the replacement
    if the policy for the resource has been subsequently updated.) A policy
    file that does not contain an etag value will replace any existing policy
    for the resource.

POSITIONAL ARGUMENTS
     POLICY_FILE
        JSON or YAML file containing the IAM policy.

FLAGS
     --region=REGION
        Region name. Not applicable for resource-type=app-engine. Required when
        resource-type=backend-services and regional scoped. Not applicable for
        global backend-services. Required when resource-type=cloud-run.

     --resource-type=RESOURCE_TYPE
        Resource type of the IAP resource. RESOURCE_TYPE must be one of:
        app-engine, backend-services, forwarding-rule, cloud-run,
        agent-registry.

     --service=SERVICE
        Service name.

     --version=VERSION
        Service version. Should only be specified with
        --resource-type=app-engine.

     At most one of these can be specified:

       --agent=AGENT
          Agent ID for the agent-registry resource type.

       --endpoint=ENDPOINT
          Endpoint ID for the agent-registry resource type.

       --mcp-server=MCP_SERVER
          MCP server ID for the agent-registry resource type.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iap web set-iam-policy

        $ gcloud beta iap web set-iam-policy
```

Adapted (not in the official docs): read-only examples in place of the removed `set-iam-policy` examples; they show the current IAM policy of the same resource and change nothing (see Notes).

```bash
gcloud iap web get-iam-policy \
    --project=PROJECT_ID

gcloud iap web get-iam-policy \
    --project=PROJECT_ID

gcloud iap web get-iam-policy \
    --resource-type=app-engine \
    --project=PROJECT_ID

gcloud iap web get-iam-policy \
    --resource-type=app-engine \
    --service=SERVICE_ID \
    --project=PROJECT_ID

gcloud iap web get-iam-policy \
    --resource-type=app-engine \
    --service=SERVICE_ID \
    --version=VERSION \
    --project=PROJECT_ID

gcloud iap web get-iam-policy \
    --resource-type=backend-services \
    --project=PROJECT_ID

gcloud iap web get-iam-policy \
    --resource-type=backend-services \
    --service=SERVICE_ID \
    --project=PROJECT_ID

gcloud iap web get-iam-policy \
    --resource-type=backend-services \
    --service=SERVICE_ID \
    --region=REGION \
    --project=PROJECT_ID

gcloud iap web get-iam-policy \
    --resource-type=cloud-run \
    --service=SERVICE_ID \
    --region=REGION \
    --project=PROJECT_ID
```

### gcloud beta iap web add-iam-policy-binding

```text
NAME
    gcloud beta iap web add-iam-policy-binding - add IAM policy binding to an
        IAP IAM resource

SYNOPSIS
    gcloud beta iap web add-iam-policy-binding --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [--region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap web disable

```text
NAME
    gcloud beta iap web disable - disable Cloud Identity-Aware Proxy
        (Cloud IAP) on an IAP resource

SYNOPSIS
    gcloud beta iap web disable
        [--resource-type=RESOURCE_TYPE : --region=REGION --service=SERVICE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap web enable

```text
NAME
    gcloud beta iap web enable - enable Cloud Identity-Aware Proxy (Cloud IAP)
        on an IAP resource

SYNOPSIS
    gcloud beta iap web enable
        [--oauth2-client-id=OAUTH2_CLIENT_ID
          --oauth2-client-secret=OAUTH2_CLIENT_SECRET]
        [--resource-type=RESOURCE_TYPE : --region=REGION --service=SERVICE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap web get-iam-policy

```text
NAME
    gcloud beta iap web get-iam-policy - get IAM policy for an IAP IAM resource

SYNOPSIS
    gcloud beta iap web get-iam-policy
        [--region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap web remove-iam-policy-binding

```text
NAME
    gcloud beta iap web remove-iam-policy-binding - remove IAM policy binding
        from an IAP IAM resource

SYNOPSIS
    gcloud beta iap web remove-iam-policy-binding --member=PRINCIPAL
        --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE]
        [--region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap web set-iam-policy

```text
NAME
    gcloud beta iap web set-iam-policy - set the IAM policy for an IAP IAM
        resource

SYNOPSIS
    gcloud beta iap web set-iam-policy POLICY_FILE
        [--region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap web add-iam-policy-binding

```text
NAME
    gcloud alpha iap web add-iam-policy-binding - add IAM policy binding to an
        IAP IAM resource

SYNOPSIS
    gcloud alpha iap web add-iam-policy-binding --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [--instance=INSTANCE --region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap web disable

```text
NAME
    gcloud alpha iap web disable - disable Cloud Identity-Aware Proxy
        (Cloud IAP) on an IAP resource

SYNOPSIS
    gcloud alpha iap web disable
        [--resource-type=RESOURCE_TYPE : --region=REGION --service=SERVICE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap web enable

```text
NAME
    gcloud alpha iap web enable - enable Cloud Identity-Aware Proxy (Cloud IAP)
        on an IAP resource

SYNOPSIS
    gcloud alpha iap web enable
        [--oauth2-client-id=OAUTH2_CLIENT_ID
          --oauth2-client-secret=OAUTH2_CLIENT_SECRET]
        [--resource-type=RESOURCE_TYPE : --region=REGION --service=SERVICE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap web get-iam-policy

```text
NAME
    gcloud alpha iap web get-iam-policy - get IAM policy for an IAP IAM
        resource

SYNOPSIS
    gcloud alpha iap web get-iam-policy
        [--instance=INSTANCE --region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap web remove-iam-policy-binding

```text
NAME
    gcloud alpha iap web remove-iam-policy-binding - remove IAM policy binding
        from an IAP IAM resource

SYNOPSIS
    gcloud alpha iap web remove-iam-policy-binding --member=PRINCIPAL
        --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE]
        [--instance=INSTANCE --region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap web set-iam-policy

```text
NAME
    gcloud alpha iap web set-iam-policy - set the IAM policy for an IAP IAM
        resource

SYNOPSIS
    gcloud alpha iap web set-iam-policy POLICY_FILE
        [--instance=INSTANCE --region=REGION --resource-type=RESOURCE_TYPE
          --service=SERVICE --version=VERSION --agent=AGENT
          | --endpoint=ENDPOINT | --mcp-server=MCP_SERVER]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iap web add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud iap web add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud iap web add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud iap web add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud iap web add-iam-policy-binding` | `--region=REGION` | OPTIONAL FLAGS | Region name. |
| `gcloud iap web add-iam-policy-binding` | `--resource-type=RESOURCE_TYPE` | OPTIONAL FLAGS | Resource type of the IAP resource. |
| `gcloud iap web add-iam-policy-binding` | `--service=SERVICE` | OPTIONAL FLAGS | Service name. |
| `gcloud iap web add-iam-policy-binding` | `--version=VERSION` | OPTIONAL FLAGS | Service version. |
| `gcloud iap web add-iam-policy-binding` | `--agent=AGENT` | OPTIONAL FLAGS | Agent ID for the agent-registry resource type. |
| `gcloud iap web add-iam-policy-binding` | `--endpoint=ENDPOINT` | OPTIONAL FLAGS | Endpoint ID for the agent-registry resource type. |
| `gcloud iap web add-iam-policy-binding` | `--mcp-server=MCP_SERVER` | OPTIONAL FLAGS | MCP server ID for the agent-registry resource type. |
| `gcloud iap web disable` | `--resource-type=RESOURCE_TYPE` | FLAGS | Resource type of the IAP resource. |
| `gcloud iap web disable` | `--region=REGION` | FLAGS | Region name. |
| `gcloud iap web disable` | `--service=SERVICE` | FLAGS | Service name. |
| `gcloud iap web enable` | `--oauth2-client-id=OAUTH2_CLIENT_ID` | FLAGS | OAuth 2.0 client ID to use. |
| `gcloud iap web enable` | `--oauth2-client-secret=OAUTH2_CLIENT_SECRET` | FLAGS | OAuth 2.0 client secret to use. |
| `gcloud iap web enable` | `--resource-type=RESOURCE_TYPE` | FLAGS | Resource type of the IAP resource. |
| `gcloud iap web enable` | `--region=REGION` | FLAGS | Region name. |
| `gcloud iap web enable` | `--service=SERVICE` | FLAGS | Service name. |
| `gcloud iap web get-iam-policy` | `--region=REGION` | FLAGS | Region name. |
| `gcloud iap web get-iam-policy` | `--resource-type=RESOURCE_TYPE` | FLAGS | Resource type of the IAP resource. |
| `gcloud iap web get-iam-policy` | `--service=SERVICE` | FLAGS | Service name. |
| `gcloud iap web get-iam-policy` | `--version=VERSION` | FLAGS | Service version. |
| `gcloud iap web get-iam-policy` | `--agent=AGENT` | FLAGS | Agent ID for the agent-registry resource type. |
| `gcloud iap web get-iam-policy` | `--endpoint=ENDPOINT` | FLAGS | Endpoint ID for the agent-registry resource type. |
| `gcloud iap web get-iam-policy` | `--mcp-server=MCP_SERVER` | FLAGS | MCP server ID for the agent-registry resource type. |
| `gcloud iap web get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iap web get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iap web get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iap web get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iap web remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud iap web remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud iap web remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud iap web remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud iap web remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud iap web remove-iam-policy-binding` | `--region=REGION` | OPTIONAL FLAGS | Region name. |
| `gcloud iap web remove-iam-policy-binding` | `--resource-type=RESOURCE_TYPE` | OPTIONAL FLAGS | Resource type of the IAP resource. |
| `gcloud iap web remove-iam-policy-binding` | `--service=SERVICE` | OPTIONAL FLAGS | Service name. |
| `gcloud iap web remove-iam-policy-binding` | `--version=VERSION` | OPTIONAL FLAGS | Service version. |
| `gcloud iap web remove-iam-policy-binding` | `--agent=AGENT` | OPTIONAL FLAGS | Agent ID for the agent-registry resource type. |
| `gcloud iap web remove-iam-policy-binding` | `--endpoint=ENDPOINT` | OPTIONAL FLAGS | Endpoint ID for the agent-registry resource type. |
| `gcloud iap web remove-iam-policy-binding` | `--mcp-server=MCP_SERVER` | OPTIONAL FLAGS | MCP server ID for the agent-registry resource type. |
| `gcloud iap web set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | JSON or YAML file containing the IAM policy. |
| `gcloud iap web set-iam-policy` | `--region=REGION` | FLAGS | Region name. |
| `gcloud iap web set-iam-policy` | `--resource-type=RESOURCE_TYPE` | FLAGS | Resource type of the IAP resource. |
| `gcloud iap web set-iam-policy` | `--service=SERVICE` | FLAGS | Service name. |
| `gcloud iap web set-iam-policy` | `--version=VERSION` | FLAGS | Service version. |
| `gcloud iap web set-iam-policy` | `--agent=AGENT` | FLAGS | Agent ID for the agent-registry resource type. |
| `gcloud iap web set-iam-policy` | `--endpoint=ENDPOINT` | FLAGS | Endpoint ID for the agent-registry resource type. |
| `gcloud iap web set-iam-policy` | `--mcp-server=MCP_SERVER` | FLAGS | MCP server ID for the agent-registry resource type. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/browser` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `disable` / `enable` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--region` / `--service` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`, `--service=SERVICE`.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the help wraps the `--condition` value after `title=expires_end_of_2018,`, so the joined value has a space before `description=`; gcloud 593.0.0 rejects it ("argument --condition: valid keys are [None, description, expression, title]; received: description"). The runnable form removes the space.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iap/web (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
