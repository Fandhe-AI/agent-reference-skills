---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/response-policies
---

# gcloud dns response-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dns response-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns response-policies create - creates a new Cloud DNS response
        policy

SYNOPSIS
    gcloud dns response-policies create RESPONSE_POLICIES
        --description=DESCRIPTION [--gkeclusters=[GKECLUSTERS,...]]
        [--location=LOCATION] [--networks=[NETWORKS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a new Cloud DNS response policy.

EXAMPLES
    To create a new response policy with minimal arguments, run:

        $ gcloud dns response-policies create myresponsepolicy \
            --description='My new response policy.' --networks='' \
            --project=PROJECT_ID

    To create a new response policy with all optional arguments, run:

        $ gcloud dns response-policies create myresponsepolicy \
            --description='My new response policy.' \
            --networks=network1,network2 \
            --project=PROJECT_ID

    To create a new zonal response policy scoped to a GKE cluster in        us-central1-a, run (alpha/beta):

        $ gcloud dns response-policies create beta myresponsepolicy \
            --description='My new response
        policy.' --gkeclusters=cluster1 --location=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Response policy resource - The response policy to create. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument response_policies on the command line with a
        fully specified name;
      * set the property core/project.

     This must be specified.

       RESPONSE_POLICIES
          ID of the response_policy or fully qualified identifier for the
          response_policy.

          To set the response-policy attribute:
          + provide the argument response_policies on the command line.

REQUIRED FLAGS
     --description=DESCRIPTION
        A description of the response policy.

OPTIONAL FLAGS
     --gkeclusters=[GKECLUSTERS,...]
        The comma-separated list of GKE cluster names to associate with the
        response policy.

     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

     --networks=[NETWORKS,...]
        The comma-separated list of network names to associate with the
        response policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns response-policies create

        $ gcloud beta dns response-policies create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud dns response-policies create myresponsepolicy \
    --description='My new response policy.' \
    --gkeclusters=cluster1 \
    --location=us-central1-a \
    --project=PROJECT_ID
```

### gcloud dns response-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns response-policies delete - deletes a Cloud DNS response policy

SYNOPSIS
    gcloud dns response-policies delete RESPONSE_POLICIES [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command deletes a new Cloud DNS response policy.

EXAMPLES
    To delete a global response policy (default), run:

        $ gcloud dns response-policies delete myresponsepolicy \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Response policy resource - The response policy to describe. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument response_policies on the command line with a
        fully specified name;
      * set the property core/project.

     This must be specified.

       RESPONSE_POLICIES
          ID of the response_policy or fully qualified identifier for the
          response_policy.

          To set the response-policy attribute:
          + provide the argument response_policies on the command line.

FLAGS
     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns response-policies delete

        $ gcloud beta dns response-policies delete
```

### gcloud dns response-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns response-policies describe - describes a Cloud DNS response
        policy

SYNOPSIS
    gcloud dns response-policies describe RESPONSE_POLICIES
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command describes details of a Cloud DNS response policy.

EXAMPLES
    To describe a global response policy (default), run:

        $ gcloud dns response-policies describe myresponsepolicy \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Response policy resource - The response policy to describe. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument response_policies on the command line with a
        fully specified name;
      * set the property core/project.

     This must be specified.

       RESPONSE_POLICIES
          ID of the response_policy or fully qualified identifier for the
          response_policy.

          To set the response-policy attribute:
          + provide the argument response_policies on the command line.

FLAGS
     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns response-policies describe

        $ gcloud beta dns response-policies describe
```

### gcloud dns response-policies list

```text
NAME
    gcloud dns response-policies list - displays the list of all Cloud DNS
        response policies in a given project

SYNOPSIS
    gcloud dns response-policies list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list response policies in Global Cloud DNS server (default), run:

        $ gcloud dns response-policies list

FLAGS
     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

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

        $ gcloud alpha dns response-policies list

        $ gcloud beta dns response-policies list
```

### gcloud dns response-policies rules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns response-policies rules create - creates a new Cloud DNS
        response policy rule

SYNOPSIS
    gcloud dns response-policies rules create
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        --dns-name=DNS_NAME [--behavior=BEHAVIOR]
        [--local-data=[LOCAL_DATA,...]] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a new response policy rule with local data rrsets, run:

        $ gcloud dns response-policies rules create myresponsepolicyrule \
            --response-policy="myresponsepolicy" \
            --dns-name="www.zone.com." \
            --local-data=name=www.zone.com.,type=CNAME,ttl=21600,rrdatas=zone.com. \
            --project=PROJECT_ID

    To create a new response policy rule with behavior, run:

        $ gcloud dns response-policies rules create myresponsepolicyrule \
            --response-policy="myresponsepolicy" \
            --dns-name="www.zone.com." --behavior=bypassResponsePolicy \
            --project=PROJECT_ID

    To create a new response policy rule with behavior in a zonal response
    policy in us-east1-a, run:

        $ gcloud dns response-policies rules create myresponsepolicyrule \
            --response-policy="myresponsepolicy" \
            --dns-name="www.zone.com." --behavior=bypassResponsePolicy \
            --location=us-east1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Response policy rule resource - The response policy rule to create. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument response_policy_rule on the command line with a
        fully specified name;
      * set the property core/project.

     This must be specified.

       RESPONSE_POLICY_RULE
          ID of the response_policy_rule or fully qualified identifier for the
          response_policy_rule.

          To set the response-policy-rule attribute:
          + provide the argument response_policy_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --response-policy=RESPONSE_POLICY
          The Cloud DNS response policy name response_policy_rule.

          To set the response-policy attribute:
          + provide the argument response_policy_rule on the command line
            with a fully specified name;
          + provide the argument --response-policy on the command line.

REQUIRED FLAGS
     --dns-name=DNS_NAME
        DNS name (wildcard or exact) to apply this rule to.

OPTIONAL FLAGS
     --behavior=BEHAVIOR
        The response policy rule query behavior. BEHAVIOR must be one of:
        behaviorUnspecified, bypassResponsePolicy.

     --local-data=[LOCAL_DATA,...]
        All resource record sets for this selector, one per resource record
        type. The name must match the dns_name.

        This is a repeated argument that can be specified multiple times to
        specify multiple local data rrsets. (e.g.
        --local-data=name="zone.com.",type="A",ttl=21600,rrdata="1.2.3.4 "
        --local-data=name="www.zone.com.",type="CNAME",ttl=21600,rrdata="1.2.3.4|5.6.7.8")

         name
            The DnsName of a resource record set.

         type
            Type of all resource records in this set. For example, A, AAAA,
            SOA, MX, NS, TXT ...

         ttl
            Number of seconds that this ResourceRecordSet can be cached by
            resolvers.

         rrdatas
            The list of datas for this record, split by "|".

     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns response-policies rules create

        $ gcloud beta dns response-policies rules create
```

### gcloud dns response-policies rules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns response-policies rules delete - deletes a Cloud DNS response
        policy rule

SYNOPSIS
    gcloud dns response-policies rules delete
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a response policy rule, run:

        $ gcloud dns response-policies rules delete \
            --response-policy=myresponsepolicy rulename \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Response policy rule resource - The response policy rule to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument response_policy_rule on the command line with a
        fully specified name;
      * set the property core/project.

     This must be specified.

       RESPONSE_POLICY_RULE
          ID of the response_policy_rule or fully qualified identifier for the
          response_policy_rule.

          To set the response-policy-rule attribute:
          + provide the argument response_policy_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --response-policy=RESPONSE_POLICY
          The Cloud DNS response policy name response_policy_rule.

          To set the response-policy attribute:
          + provide the argument response_policy_rule on the command line
            with a fully specified name;
          + provide the argument --response-policy on the command line.

FLAGS
     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns response-policies rules delete

        $ gcloud beta dns response-policies rules delete
```

### gcloud dns response-policies rules describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns response-policies rules describe - shows details about a Cloud
        DNS response policy rule

SYNOPSIS
    gcloud dns response-policies rules describe
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To show details about a response policy rule, run:

        $ gcloud dns response-policies rules describe \
            --response-policy=myresponsepolicy rulename \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Response policy rule resource - The response policy rule to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument response_policy_rule on the command line with a
        fully specified name;
      * set the property core/project.

     This must be specified.

       RESPONSE_POLICY_RULE
          ID of the response_policy_rule or fully qualified identifier for the
          response_policy_rule.

          To set the response-policy-rule attribute:
          + provide the argument response_policy_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --response-policy=RESPONSE_POLICY
          The Cloud DNS response policy name response_policy_rule.

          To set the response-policy attribute:
          + provide the argument response_policy_rule on the command line
            with a fully specified name;
          + provide the argument --response-policy on the command line.

FLAGS
     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns response-policies rules describe

        $ gcloud beta dns response-policies rules describe
```

### gcloud dns response-policies rules list

```text
NAME
    gcloud dns response-policies rules list - displays the list of all a Cloud
        DNS response policy rules

SYNOPSIS
    gcloud dns response-policies rules list RESPONSE_POLICIES
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list response policie rules in Global Cloud DNS server (default), run:

        $ gcloud dns response-policies rules list myresponsepolicy

POSITIONAL ARGUMENTS
     Response policy resource - The response policy to list. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument response_policies on the command line with a
        fully specified name;
      * set the property core/project.

     This must be specified.

       RESPONSE_POLICIES
          ID of the response_policy or fully qualified identifier for the
          response_policy.

          To set the response-policy attribute:
          + provide the argument response_policies on the command line.

FLAGS
     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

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

        $ gcloud alpha dns response-policies rules list

        $ gcloud beta dns response-policies rules list
```

### gcloud dns response-policies rules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, and the `# pylint: disable=line-too-long` comment, which would make the next line (`--project=PROJECT_ID`) part of the comment, is removed; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns response-policies rules update - updates a new Cloud DNS
        response policy rule

SYNOPSIS
    gcloud dns response-policies rules update
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        [--behavior=BEHAVIOR] [--dns-name=DNS_NAME]
        [--local-data=[LOCAL_DATA,...]] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command updates a new Cloud DNS response policy rule.

EXAMPLES
    To update a new response policy rule with DNS name, run:

        $ gcloud dns response-policies rules update myresponsepolicyrule \
            --response-policy="myresponsepolicy" \
            --dns-name="www.newzone.com." \
            --project=PROJECT_ID

    To update a new response policy rule with local data rrsets, run:

        $ gcloud dns response-policies rules update myresponsepolicyrule \
            --response-policy="myresponsepolicy" \
            --local-data=name=www.zone.com.,type=A,ttl=21600,rrdatas=1.2.3.4 \
            --project=PROJECT_ID

    To update a new response policy rule with behavior, run:

        $ gcloud dns response-policies rules update myresponsepolicyrule \
            --response-policy="myresponsepolicy" \
            --behavior=bypassResponsePolicy \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Response policy rule resource - The response policy rule to update. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument response_policy_rule on the command line with a
        fully specified name;
      * set the property core/project.

     This must be specified.

       RESPONSE_POLICY_RULE
          ID of the response_policy_rule or fully qualified identifier for the
          response_policy_rule.

          To set the response-policy-rule attribute:
          + provide the argument response_policy_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --response-policy=RESPONSE_POLICY
          The Cloud DNS response policy name response_policy_rule.

          To set the response-policy attribute:
          + provide the argument response_policy_rule on the command line
            with a fully specified name;
          + provide the argument --response-policy on the command line.

FLAGS
     --behavior=BEHAVIOR
        The response policy rule query behavior. BEHAVIOR must be one of:
        behaviorUnspecified, bypassResponsePolicy.

     --dns-name=DNS_NAME
        DNS name (wildcard or exact) to apply this rule to.

     --local-data=[LOCAL_DATA,...]
        All resource record sets for this selector, one per resource record
        type. The name must match the dns_name.

        This is a repeated argument that can be specified multiple times to
        specify multiple local data rrsets. (e.g.
        --local-data=name="zone.com.",type="A",ttl=21600,rrdata="1.2.3.4 "
        --local-data=name="www.zone.com.",type="CNAME",ttl=21600,rrdata="1.2.3.4|5.6.7.8")

         name
            The DnsName of a resource record set.

         type
            Type of all resource records in this set. For example, A, AAAA,
            SOA, MX, NS, TXT ...

         ttl
            Number of seconds that this ResourceRecordSet can be cached by
            resolvers.

         rrdatas
            The list of datas for this record, split by "|".

     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns response-policies rules update

        $ gcloud beta dns response-policies rules update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud dns response-policies rules update myresponsepolicyrule \
    --response-policy="myresponsepolicy" \
    --dns-name="www.newzone.com." \
    --project=PROJECT_ID
```

### gcloud dns response-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns response-policies update - updates a Cloud DNS response policy

SYNOPSIS
    gcloud dns response-policies update RESPONSE_POLICIES
        [--description=DESCRIPTION] [--gkeclusters=[GKECLUSTERS,...]]
        [--location=LOCATION] [--networks=[NETWORKS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command updates a Cloud DNS response policy.

EXAMPLES
    To update a response policy with minimal arguments, run:

        $ gcloud dns response-policies update myresponsepolicy \
            --description='My updated response policy.' --networks='' \
            --project=PROJECT_ID

    To update a response policy with all optional arguments, run:

        $ gcloud dns response-policies update myresponsepolicy \
            --description='My updated response policy.' \
            --networks=network1,network2 \
            --project=PROJECT_ID

    To update a new zonal response policy scoped to a GKE cluster in
    us-central1-a, run:

        $ gcloud dns response-policies update myresponsepolicy \
            --description='My new response policy.' --gkeclusters=cluster1 \
            --location=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Response policy resource - The response policy to update. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument response_policies on the command line with a
        fully specified name;
      * set the property core/project.

     This must be specified.

       RESPONSE_POLICIES
          ID of the response_policy or fully qualified identifier for the
          response_policy.

          To set the response-policy attribute:
          + provide the argument response_policies on the command line.

FLAGS
     --description=DESCRIPTION
        A description of the response policy.

     --gkeclusters=[GKECLUSTERS,...]
        The comma-separated list of GKE cluster names to associate with the
        response policy.

     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

     --networks=[NETWORKS,...]
        The comma-separated list of network names to associate with the
        response policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns response-policies update

        $ gcloud beta dns response-policies update
```

### gcloud beta dns response-policies create

```text
NAME
    gcloud beta dns response-policies create - creates a new Cloud DNS response
        policy

SYNOPSIS
    gcloud beta dns response-policies create RESPONSE_POLICIES
        --description=DESCRIPTION [--gkeclusters=[GKECLUSTERS,...]]
        [--location=LOCATION] [--networks=[NETWORKS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns response-policies delete

```text
NAME
    gcloud beta dns response-policies delete - deletes a Cloud DNS response
        policy

SYNOPSIS
    gcloud beta dns response-policies delete RESPONSE_POLICIES
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns response-policies describe

```text
NAME
    gcloud beta dns response-policies describe - describes a Cloud DNS response
        policy

SYNOPSIS
    gcloud beta dns response-policies describe RESPONSE_POLICIES
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns response-policies list

```text
NAME
    gcloud beta dns response-policies list - displays the list of all Cloud DNS
        response policies in a given project

SYNOPSIS
    gcloud beta dns response-policies list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns response-policies rules create

```text
NAME
    gcloud beta dns response-policies rules create - creates a new Cloud DNS
        response policy rule

SYNOPSIS
    gcloud beta dns response-policies rules create
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        --dns-name=DNS_NAME [--behavior=BEHAVIOR]
        [--local-data=[LOCAL_DATA,...]] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns response-policies rules delete

```text
NAME
    gcloud beta dns response-policies rules delete - deletes a Cloud DNS
        response policy rule

SYNOPSIS
    gcloud beta dns response-policies rules delete
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns response-policies rules describe

```text
NAME
    gcloud beta dns response-policies rules describe - shows details about a
        Cloud DNS response policy rule

SYNOPSIS
    gcloud beta dns response-policies rules describe
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns response-policies rules list

```text
NAME
    gcloud beta dns response-policies rules list - displays the list of all a
        Cloud DNS response policy rules

SYNOPSIS
    gcloud beta dns response-policies rules list RESPONSE_POLICIES
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns response-policies rules update

```text
NAME
    gcloud beta dns response-policies rules update - updates a new Cloud DNS
        response policy rule

SYNOPSIS
    gcloud beta dns response-policies rules update
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        [--behavior=BEHAVIOR] [--dns-name=DNS_NAME]
        [--local-data=[LOCAL_DATA,...]] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns response-policies update

```text
NAME
    gcloud beta dns response-policies update - updates a Cloud DNS response
        policy

SYNOPSIS
    gcloud beta dns response-policies update RESPONSE_POLICIES
        [--description=DESCRIPTION] [--gkeclusters=[GKECLUSTERS,...]]
        [--location=LOCATION] [--networks=[NETWORKS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns response-policies create

```text
NAME
    gcloud alpha dns response-policies create - creates a new Cloud DNS
        response policy

SYNOPSIS
    gcloud alpha dns response-policies create RESPONSE_POLICIES
        --description=DESCRIPTION [--gkeclusters=[GKECLUSTERS,...]]
        [--location=LOCATION] [--networks=[NETWORKS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns response-policies delete

```text
NAME
    gcloud alpha dns response-policies delete - deletes a Cloud DNS response
        policy

SYNOPSIS
    gcloud alpha dns response-policies delete RESPONSE_POLICIES
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns response-policies describe

```text
NAME
    gcloud alpha dns response-policies describe - describes a Cloud DNS
        response policy

SYNOPSIS
    gcloud alpha dns response-policies describe RESPONSE_POLICIES
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns response-policies list

```text
NAME
    gcloud alpha dns response-policies list - displays the list of all Cloud
        DNS response policies in a given project

SYNOPSIS
    gcloud alpha dns response-policies list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns response-policies rules create

```text
NAME
    gcloud alpha dns response-policies rules create - creates a new Cloud DNS
        response policy rule

SYNOPSIS
    gcloud alpha dns response-policies rules create
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        --dns-name=DNS_NAME [--behavior=BEHAVIOR]
        [--local-data=[LOCAL_DATA,...]] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns response-policies rules delete

```text
NAME
    gcloud alpha dns response-policies rules delete - deletes a Cloud DNS
        response policy rule

SYNOPSIS
    gcloud alpha dns response-policies rules delete
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns response-policies rules describe

```text
NAME
    gcloud alpha dns response-policies rules describe - shows details about a
        Cloud DNS response policy rule

SYNOPSIS
    gcloud alpha dns response-policies rules describe
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns response-policies rules list

```text
NAME
    gcloud alpha dns response-policies rules list - displays the list of all a
        Cloud DNS response policy rules

SYNOPSIS
    gcloud alpha dns response-policies rules list RESPONSE_POLICIES
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns response-policies rules update

```text
NAME
    gcloud alpha dns response-policies rules update - updates a new Cloud DNS
        response policy rule

SYNOPSIS
    gcloud alpha dns response-policies rules update
        (RESPONSE_POLICY_RULE : --response-policy=RESPONSE_POLICY)
        [--behavior=BEHAVIOR] [--dns-name=DNS_NAME]
        [--local-data=[LOCAL_DATA,...]] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns response-policies update

```text
NAME
    gcloud alpha dns response-policies update - updates a Cloud DNS response
        policy

SYNOPSIS
    gcloud alpha dns response-policies update RESPONSE_POLICIES
        [--description=DESCRIPTION] [--gkeclusters=[GKECLUSTERS,...]]
        [--location=LOCATION] [--networks=[NETWORKS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dns response-policies create` | `RESPONSE_POLICIES` | POSITIONAL ARGUMENTS | ID of the response\_policy or fully qualified identifier for the response\_policy. |
| `gcloud dns response-policies create` | `--description=DESCRIPTION` | REQUIRED FLAGS | A description of the response policy. |
| `gcloud dns response-policies create` | `--gkeclusters=[GKECLUSTERS,...]` | OPTIONAL FLAGS | The comma-separated list of GKE cluster names to associate with the response policy. |
| `gcloud dns response-policies create` | `--location=LOCATION` | OPTIONAL FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns response-policies create` | `--networks=[NETWORKS,...]` | OPTIONAL FLAGS | The comma-separated list of network names to associate with the response policy. |
| `gcloud dns response-policies delete` | `RESPONSE_POLICIES` | POSITIONAL ARGUMENTS | ID of the response\_policy or fully qualified identifier for the response\_policy. |
| `gcloud dns response-policies delete` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns response-policies describe` | `RESPONSE_POLICIES` | POSITIONAL ARGUMENTS | ID of the response\_policy or fully qualified identifier for the response\_policy. |
| `gcloud dns response-policies describe` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns response-policies list` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns response-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dns response-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dns response-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dns response-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dns response-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud dns response-policies rules create` | `RESPONSE_POLICY_RULE` | POSITIONAL ARGUMENTS | ID of the response\_policy\_rule or fully qualified identifier for the response\_policy\_rule. |
| `gcloud dns response-policies rules create` | `--response-policy=RESPONSE_POLICY` | POSITIONAL ARGUMENTS | The Cloud DNS response policy name response\_policy\_rule. |
| `gcloud dns response-policies rules create` | `--dns-name=DNS_NAME` | REQUIRED FLAGS | DNS name (wildcard or exact) to apply this rule to. |
| `gcloud dns response-policies rules create` | `--behavior=BEHAVIOR` | OPTIONAL FLAGS | The response policy rule query behavior. |
| `gcloud dns response-policies rules create` | `--local-data=[LOCAL_DATA,...]` | OPTIONAL FLAGS | All resource record sets for this selector, one per resource record type. |
| `gcloud dns response-policies rules create` | `--location=LOCATION` | OPTIONAL FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns response-policies rules delete` | `RESPONSE_POLICY_RULE` | POSITIONAL ARGUMENTS | ID of the response\_policy\_rule or fully qualified identifier for the response\_policy\_rule. |
| `gcloud dns response-policies rules delete` | `--response-policy=RESPONSE_POLICY` | POSITIONAL ARGUMENTS | The Cloud DNS response policy name response\_policy\_rule. |
| `gcloud dns response-policies rules delete` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns response-policies rules describe` | `RESPONSE_POLICY_RULE` | POSITIONAL ARGUMENTS | ID of the response\_policy\_rule or fully qualified identifier for the response\_policy\_rule. |
| `gcloud dns response-policies rules describe` | `--response-policy=RESPONSE_POLICY` | POSITIONAL ARGUMENTS | The Cloud DNS response policy name response\_policy\_rule. |
| `gcloud dns response-policies rules describe` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns response-policies rules list` | `RESPONSE_POLICIES` | POSITIONAL ARGUMENTS | ID of the response\_policy or fully qualified identifier for the response\_policy. |
| `gcloud dns response-policies rules list` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns response-policies rules list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dns response-policies rules list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dns response-policies rules list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dns response-policies rules list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dns response-policies rules list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud dns response-policies rules update` | `RESPONSE_POLICY_RULE` | POSITIONAL ARGUMENTS | ID of the response\_policy\_rule or fully qualified identifier for the response\_policy\_rule. |
| `gcloud dns response-policies rules update` | `--response-policy=RESPONSE_POLICY` | POSITIONAL ARGUMENTS | The Cloud DNS response policy name response\_policy\_rule. |
| `gcloud dns response-policies rules update` | `--behavior=BEHAVIOR` | FLAGS | The response policy rule query behavior. |
| `gcloud dns response-policies rules update` | `--dns-name=DNS_NAME` | FLAGS | DNS name (wildcard or exact) to apply this rule to. |
| `gcloud dns response-policies rules update` | `--local-data=[LOCAL_DATA,...]` | FLAGS | All resource record sets for this selector, one per resource record type. |
| `gcloud dns response-policies rules update` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns response-policies update` | `RESPONSE_POLICIES` | POSITIONAL ARGUMENTS | ID of the response\_policy or fully qualified identifier for the response\_policy. |
| `gcloud dns response-policies update` | `--description=DESCRIPTION` | FLAGS | A description of the response policy. |
| `gcloud dns response-policies update` | `--gkeclusters=[GKECLUSTERS,...]` | FLAGS | The comma-separated list of GKE cluster names to associate with the response policy. |
| `gcloud dns response-policies update` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns response-policies update` | `--networks=[NETWORKS,...]` | FLAGS | The comma-separated list of network names to associate with the response policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the GKE-scoped `create` example, introduced with "run (alpha/beta)", is written `gcloud dns response-policies create beta myresponsepolicy`; gcloud 593.0.0 rejects it ("unrecognized arguments: myresponsepolicy"). The GA SYNOPSIS lists `--gkeclusters` and `--location`, and the GA command parses without `beta`, so the runnable form drops `beta`.
- Corrected from the official docs (the first `rules update` example): the example in `gcloud help` has a `# pylint: disable=line-too-long` comment line between the continued lines, which is not part of the command and, in a shell, would turn the following `--project=PROJECT_ID` line into part of the comment; both the help text above and the runnable form omit the comment.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/response-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
