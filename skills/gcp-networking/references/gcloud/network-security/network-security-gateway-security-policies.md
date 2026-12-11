---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/gateway-security-policies
---

# gcloud network-security gateway-security-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-security gateway-security-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_SECURITY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security gateway-security-policies delete - delete Gateway
        Security Policy

SYNOPSIS
    gcloud network-security gateway-security-policies delete
        (GATEWAY_SECURITY_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified Gateway Security Policy.

EXAMPLES
    To delete a Gateway Security Policy called 'GATEWAY_SECURITY_POLICY_ID',
    run:

        $ gcloud network-security gateway-security-policies delete \
            GATEWAY_SECURITY_POLICY_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway security policy resource - Name of the Gateway Security Policy you
     want to delete. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway_security_policy on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY_SECURITY_POLICY
          ID of the gateway security policy or fully qualified identifier for
          the gateway security policy.

          To set the gateway_security_policy attribute:
          + provide the argument gateway_security_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument gateway_security_policy on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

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
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security gateway-security-policies delete

        $ gcloud beta network-security gateway-security-policies delete
```

### gcloud network-security gateway-security-policies export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_SECURITY_POLICY_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security gateway-security-policies export - export Gateway
        Security Policy

SYNOPSIS
    gcloud network-security gateway-security-policies export
        (GATEWAY_SECURITY_POLICY : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export a Gateway Security Policy.

EXAMPLES
    To export a Gateway Security Policy, run:

        $ gcloud network-security gateway-security-policies export \
            GATEWAY_SECURITY_POLICY_ID \
            --destination=my-gateway-security-policy-list.yaml \
            --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway security policy resource - Name of the Gateway Security Policy to
     export. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway_security_policy on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY_SECURITY_POLICY
          ID of the gateway security policy or fully qualified identifier for
          the gateway security policy.

          To set the gateway_security_policy attribute:
          + provide the argument gateway_security_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument gateway_security_policy on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported. The
        exported data will not contain any output-only fields. Alternatively,
        you may omit this flag to write to standard output. For a schema
        describing the export/import format, see
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security gateway-security-policies export

        $ gcloud beta network-security gateway-security-policies export
```

### gcloud network-security gateway-security-policies import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security gateway-security-policies import - import Gateway
        Security Policy

SYNOPSIS
    gcloud network-security gateway-security-policies import
        (GATEWAY_SECURITY_POLICY : --location=LOCATION) [--async]
        [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import a Gateway Security Policy.

EXAMPLES
    To import a Gateway Security Policy from a YAML file, run:

        $ gcloud network-security gateway-security-policies import \
            my-gateway-security-policy \
            --source=my-gateway-security-policy-list.yaml --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway security policy resource - Name of the Gateway Security Policy to
     import. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway_security_policy on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY_SECURITY_POLICY
          ID of the gateway security policy or fully qualified identifier for
          the gateway security policy.

          To set the gateway_security_policy attribute:
          + provide the argument gateway_security_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument gateway_security_policy on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --source=SOURCE
        Path to a YAML file containing the configuration export data. The YAML
        file must not contain any output-only fields. Alternatively, you may
        omit this flag to read from standard input. For a schema describing the
        export/import format, see: $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

        $CLOUDSDKROOT is can be obtained with the following command:

            $ gcloud info --format='value(installation.sdk_root)'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security gateway-security-policies import

        $ gcloud beta network-security gateway-security-policies import
```

### gcloud network-security gateway-security-policies list

```text
NAME
    gcloud network-security gateway-security-policies list - list Gateway
        Security Policies

SYNOPSIS
    gcloud network-security gateway-security-policies list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Gateway Security Policies in the specified location of the current
    project.

EXAMPLES
    To list Gateway Security Policies in the current project, run:

        $ gcloud network-security gateway-security-policies list \
            --location=global

REQUIRED FLAGS
     Location resource - The project of the Gateway Security Policies to
     display. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security gateway-security-policies list

        $ gcloud beta network-security gateway-security-policies list
```

### gcloud network-security gateway-security-policies rules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_SECURITY_POLICY_RULE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security gateway-security-policies rules delete - delete
        Gateway Security Policy Rule

SYNOPSIS
    gcloud network-security gateway-security-policies rules delete
        (GATEWAY_SECURITY_POLICY_RULE
          : --gateway-security-policy=GATEWAY_SECURITY_POLICY
          --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified Gateway Security Policy Rule.

EXAMPLES
    To delete a Gateway Security Policy Rule called 'GATEWAY_SECURITY_POLICY_RULE_ID', run:

        $ gcloud network-security gateway-security-policies rules delete \
            GATEWAY_SECURITY_POLICY_RULE_ID --location={region} \
            --gateway-security-policy={policy-name} \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway security policy rule resource - Name of the Gateway Security
     Policy Rule you want to delete. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway_security_policy_rule on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY_SECURITY_POLICY_RULE
          ID of the gateway security policy rule or fully qualified identifier
          for the gateway security policy rule.

          To set the gateway_security_policy_rule attribute:
          + provide the argument gateway_security_policy_rule on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --gateway-security-policy=GATEWAY_SECURITY_POLICY
          Id of the gateway security policy.

          To set the gateway-security-policy attribute:
          + provide the argument gateway_security_policy_rule on the command
            line with a fully specified name;
          + provide the argument --gateway-security-policy on the command
            line.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument gateway_security_policy_rule on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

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
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security gateway-security-policies rules \
            delete

        $ gcloud beta network-security gateway-security-policies rules delete
```

### gcloud network-security gateway-security-policies rules export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_SECURITY_POLICY_RULE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security gateway-security-policies rules export - export
        Gateway Security Policy Rule

SYNOPSIS
    gcloud network-security gateway-security-policies rules export
        (GATEWAY_SECURITY_POLICY_RULE
          : --gateway-security-policy=GATEWAY_SECURITY_POLICY
          --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export a Gateway Security Policy Rule.

EXAMPLES
    To export a Gateway Security Policy Rule, run:

        $ gcloud network-security gateway-security-policies rules export \
            GATEWAY_SECURITY_POLICY_RULE_ID --destination=my-rule.yaml --location={region} \
            --gateway-security-policy={policy-name} \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway security policy rule resource - Name of the Gateway Security
     Policy Rule to export. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway_security_policy_rule on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY_SECURITY_POLICY_RULE
          ID of the gateway security policy rule or fully qualified identifier
          for the gateway security policy rule.

          To set the gateway_security_policy_rule attribute:
          + provide the argument gateway_security_policy_rule on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --gateway-security-policy=GATEWAY_SECURITY_POLICY
          Id of the gateway security policy.

          To set the gateway-security-policy attribute:
          + provide the argument gateway_security_policy_rule on the command
            line with a fully specified name;
          + provide the argument --gateway-security-policy on the command
            line.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument gateway_security_policy_rule on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported. The
        exported data will not contain any output-only fields. Alternatively,
        you may omit this flag to write to standard output. For a schema
        describing the export/import format, see
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security gateway-security-policies rules \
            export

        $ gcloud beta network-security gateway-security-policies rules export
```

### gcloud network-security gateway-security-policies rules import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_SECURITY_POLICY_RULE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security gateway-security-policies rules import - import
        Gateway Security Policy Rule

SYNOPSIS
    gcloud network-security gateway-security-policies rules import
        (GATEWAY_SECURITY_POLICY_RULE
          : --gateway-security-policy=GATEWAY_SECURITY_POLICY
          --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import a Gateway Security Policy Rule.

EXAMPLES
    To import a Gateway Security Policy Rule from a YAML file, run:

        $ gcloud network-security gateway-security-policies rules import \
            GATEWAY_SECURITY_POLICY_RULE_ID --source=my-rule.yaml --location={region} \
            --gateway-security-policy={policy-name} \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway security policy rule resource - Name of the Gateway Security
     Policy Rule to import. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway_security_policy_rule on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY_SECURITY_POLICY_RULE
          ID of the gateway security policy rule or fully qualified identifier
          for the gateway security policy rule.

          To set the gateway_security_policy_rule attribute:
          + provide the argument gateway_security_policy_rule on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --gateway-security-policy=GATEWAY_SECURITY_POLICY
          Id of the gateway security policy.

          To set the gateway-security-policy attribute:
          + provide the argument gateway_security_policy_rule on the command
            line with a fully specified name;
          + provide the argument --gateway-security-policy on the command
            line.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument gateway_security_policy_rule on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --source=SOURCE
        Path to a YAML file containing the configuration export data. The YAML
        file must not contain any output-only fields. Alternatively, you may
        omit this flag to read from standard input. For a schema describing the
        export/import format, see: $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

        $CLOUDSDKROOT is can be obtained with the following command:

            $ gcloud info --format='value(installation.sdk_root)'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security gateway-security-policies rules \
            import

        $ gcloud beta network-security gateway-security-policies rules import
```

### gcloud network-security gateway-security-policies rules list

```text
NAME
    gcloud network-security gateway-security-policies rules list - list Gateway
        Security Policy Rules

SYNOPSIS
    gcloud network-security gateway-security-policies rules list
        (--gateway-security-policy=GATEWAY_SECURITY_POLICY
          : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Gateway Security Policy Rules in the specified location of the
    current project.

EXAMPLES
    To list Gateway Security Policy Rules in the current project, run:

        $ gcloud network-security gateway-security-policies rules list \
            --location={region} --gateway-security-policy={policy-name}

REQUIRED FLAGS
     Gateway security policy resource - The project of the Gateway Security
     Policy Rules to display. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --gateway-security-policy on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --gateway-security-policy=GATEWAY_SECURITY_POLICY
          ID of the gateway security policy or fully qualified identifier for
          the gateway security policy.

          To set the gateway-security-policy attribute:
          + provide the argument --gateway-security-policy on the command
            line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument --gateway-security-policy on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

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
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security gateway-security-policies rules list

        $ gcloud beta network-security gateway-security-policies rules list
```

### gcloud beta network-security gateway-security-policies delete

```text
NAME
    gcloud beta network-security gateway-security-policies delete - delete
        Gateway Security Policy

SYNOPSIS
    gcloud beta network-security gateway-security-policies delete
        (GATEWAY_SECURITY_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security gateway-security-policies export

```text
NAME
    gcloud beta network-security gateway-security-policies export - export
        Gateway Security Policy

SYNOPSIS
    gcloud beta network-security gateway-security-policies export
        (GATEWAY_SECURITY_POLICY : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security gateway-security-policies import

```text
NAME
    gcloud beta network-security gateway-security-policies import - import
        Gateway Security Policy

SYNOPSIS
    gcloud beta network-security gateway-security-policies import
        (GATEWAY_SECURITY_POLICY : --location=LOCATION) [--async]
        [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security gateway-security-policies list

```text
NAME
    gcloud beta network-security gateway-security-policies list - list Gateway
        Security Policies

SYNOPSIS
    gcloud beta network-security gateway-security-policies list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security gateway-security-policies rules delete

```text
NAME
    gcloud beta network-security gateway-security-policies rules delete -
        delete Gateway Security Policy Rule

SYNOPSIS
    gcloud beta network-security gateway-security-policies rules delete
        (GATEWAY_SECURITY_POLICY_RULE
          : --gateway-security-policy=GATEWAY_SECURITY_POLICY
          --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security gateway-security-policies rules export

```text
NAME
    gcloud beta network-security gateway-security-policies rules export -
        export Gateway Security Policy Rule

SYNOPSIS
    gcloud beta network-security gateway-security-policies rules export
        (GATEWAY_SECURITY_POLICY_RULE
          : --gateway-security-policy=GATEWAY_SECURITY_POLICY
          --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security gateway-security-policies rules import

```text
NAME
    gcloud beta network-security gateway-security-policies rules import -
        import Gateway Security Policy Rule

SYNOPSIS
    gcloud beta network-security gateway-security-policies rules import
        (GATEWAY_SECURITY_POLICY_RULE
          : --gateway-security-policy=GATEWAY_SECURITY_POLICY
          --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security gateway-security-policies rules list

```text
NAME
    gcloud beta network-security gateway-security-policies rules list - list
        Gateway Security Policy Rules

SYNOPSIS
    gcloud beta network-security gateway-security-policies rules list
        (--gateway-security-policy=GATEWAY_SECURITY_POLICY
          : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security gateway-security-policies delete

```text
NAME
    gcloud alpha network-security gateway-security-policies delete - delete
        Gateway Security Policy

SYNOPSIS
    gcloud alpha network-security gateway-security-policies delete
        (GATEWAY_SECURITY_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security gateway-security-policies export

```text
NAME
    gcloud alpha network-security gateway-security-policies export - export
        Gateway Security Policy

SYNOPSIS
    gcloud alpha network-security gateway-security-policies export
        (GATEWAY_SECURITY_POLICY : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security gateway-security-policies import

```text
NAME
    gcloud alpha network-security gateway-security-policies import - import
        Gateway Security Policy

SYNOPSIS
    gcloud alpha network-security gateway-security-policies import
        (GATEWAY_SECURITY_POLICY : --location=LOCATION) [--async]
        [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security gateway-security-policies list

```text
NAME
    gcloud alpha network-security gateway-security-policies list - list Gateway
        Security Policies

SYNOPSIS
    gcloud alpha network-security gateway-security-policies list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security gateway-security-policies rules delete

```text
NAME
    gcloud alpha network-security gateway-security-policies rules delete -
        delete Gateway Security Policy Rule

SYNOPSIS
    gcloud alpha network-security gateway-security-policies rules delete
        (GATEWAY_SECURITY_POLICY_RULE
          : --gateway-security-policy=GATEWAY_SECURITY_POLICY
          --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security gateway-security-policies rules export

```text
NAME
    gcloud alpha network-security gateway-security-policies rules export -
        export Gateway Security Policy Rule

SYNOPSIS
    gcloud alpha network-security gateway-security-policies rules export
        (GATEWAY_SECURITY_POLICY_RULE
          : --gateway-security-policy=GATEWAY_SECURITY_POLICY
          --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security gateway-security-policies rules import

```text
NAME
    gcloud alpha network-security gateway-security-policies rules import -
        import Gateway Security Policy Rule

SYNOPSIS
    gcloud alpha network-security gateway-security-policies rules import
        (GATEWAY_SECURITY_POLICY_RULE
          : --gateway-security-policy=GATEWAY_SECURITY_POLICY
          --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security gateway-security-policies rules list

```text
NAME
    gcloud alpha network-security gateway-security-policies rules list - list
        Gateway Security Policy Rules

SYNOPSIS
    gcloud alpha network-security gateway-security-policies rules list
        (--gateway-security-policy=GATEWAY_SECURITY_POLICY
          : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-security gateway-security-policies delete` | `GATEWAY_SECURITY_POLICY` | POSITIONAL ARGUMENTS | ID of the gateway security policy or fully qualified identifier for the gateway security policy. |
| `gcloud network-security gateway-security-policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security gateway-security-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security gateway-security-policies export` | `GATEWAY_SECURITY_POLICY` | POSITIONAL ARGUMENTS | ID of the gateway security policy or fully qualified identifier for the gateway security policy. |
| `gcloud network-security gateway-security-policies export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security gateway-security-policies export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud network-security gateway-security-policies import` | `GATEWAY_SECURITY_POLICY` | POSITIONAL ARGUMENTS | ID of the gateway security policy or fully qualified identifier for the gateway security policy. |
| `gcloud network-security gateway-security-policies import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security gateway-security-policies import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security gateway-security-policies import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud network-security gateway-security-policies list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-security gateway-security-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security gateway-security-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security gateway-security-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security gateway-security-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-security gateway-security-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-security gateway-security-policies rules delete` | `GATEWAY_SECURITY_POLICY_RULE` | POSITIONAL ARGUMENTS | ID of the gateway security policy rule or fully qualified identifier for the gateway security policy rule. |
| `gcloud network-security gateway-security-policies rules delete` | `--gateway-security-policy=GATEWAY_SECURITY_POLICY` | POSITIONAL ARGUMENTS | Id of the gateway security policy. |
| `gcloud network-security gateway-security-policies rules delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security gateway-security-policies rules delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security gateway-security-policies rules export` | `GATEWAY_SECURITY_POLICY_RULE` | POSITIONAL ARGUMENTS | ID of the gateway security policy rule or fully qualified identifier for the gateway security policy rule. |
| `gcloud network-security gateway-security-policies rules export` | `--gateway-security-policy=GATEWAY_SECURITY_POLICY` | POSITIONAL ARGUMENTS | Id of the gateway security policy. |
| `gcloud network-security gateway-security-policies rules export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security gateway-security-policies rules export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud network-security gateway-security-policies rules import` | `GATEWAY_SECURITY_POLICY_RULE` | POSITIONAL ARGUMENTS | ID of the gateway security policy rule or fully qualified identifier for the gateway security policy rule. |
| `gcloud network-security gateway-security-policies rules import` | `--gateway-security-policy=GATEWAY_SECURITY_POLICY` | POSITIONAL ARGUMENTS | Id of the gateway security policy. |
| `gcloud network-security gateway-security-policies rules import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security gateway-security-policies rules import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security gateway-security-policies rules import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud network-security gateway-security-policies rules list` | `--gateway-security-policy=GATEWAY_SECURITY_POLICY` | REQUIRED FLAGS | ID of the gateway security policy or fully qualified identifier for the gateway security policy. |
| `gcloud network-security gateway-security-policies rules list` | `--location=LOCATION` | REQUIRED FLAGS | The location Id. |
| `gcloud network-security gateway-security-policies rules list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security gateway-security-policies rules list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security gateway-security-policies rules list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security gateway-security-policies rules list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-security gateway-security-policies rules list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` / `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`GATEWAY_SECURITY_POLICY_ID`, `GATEWAY_SECURITY_POLICY_RULE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/gateway-security-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
