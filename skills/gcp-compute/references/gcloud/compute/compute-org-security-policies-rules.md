---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/rules
---

# gcloud compute org-security-policies rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute org-security-policies rules add-preconfig-waf-exclusion

Adapted (not in the official docs): in this help text, the `add-preconfig-waf-exclusion` example names the existing resources with placeholders (`PRIORITY_ID`, `SECURITY_POLICY_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies rules add-preconfig-waf-exclusion -
        add an exclusion configuration for preconfigured WAF evaluation into a
        security policy rule

SYNOPSIS
    gcloud compute org-security-policies rules add-preconfig-waf-exclusion
        PRIORITY --security-policy=SECURITY_POLICY
        --target-rule-set=TARGET_RULE_SET [--organization=ORGANIZATION]
        [--request-body-to-exclude=[op=OP],[val=VAL]]
        [--request-cookie-to-exclude=[op=OP],[val=VAL]]
        [--request-header-to-exclude=[op=OP],[val=VAL]]
        [--request-query-param-to-exclude=[op=OP],[val=VAL]]
        [--request-uri-to-exclude=[op=OP],[val=VAL]]
        [--target-rule-ids=[RULE_ID,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies rules add-preconfig-waf-exclusion is
    used to add an exclusion configuration for preconfigured WAF evaluation
    into a security policy rule.

    Note that request field exclusions are associated with a target, which can
    be a single rule set, or a rule set plus a list of rule IDs under the rule
    set.

EXAMPLES
    To add specific request field exclusions that are associated with the
    target of 'sqli-stable': ['owasp-crs-v030001-id942110-sqli',
    'owasp-crs-v030001-id942120-sqli'], run:

        $ gcloud compute org-security-policies rules \
            add-preconfig-waf-exclusion PRIORITY_ID --security-policy=SECURITY_POLICY_ID \
            --target-rule-set=sqli-stable \
            --target-rule-ids=owasp-crs-v030001-id942110-sqli,owasp-crs-v030001-id942120-sqli \
            --request-header-to-exclude='op=EQUALS,val=abc' \
            --request-header-to-exclude='op=STARTS_WITH,val=xyz' \
            --request-uri-to-exclude='op=EQUALS_ANY' \
            --request-body-to-exclude='op=CONTAINS,val=bad_data'

    To add specific request field exclusions that are associated with the
    target of 'sqli-stable': [], run:

        $ gcloud compute org-security-policies rules \
            add-preconfig-waf-exclusion PRIORITY_ID --security-policy=SECURITY_POLICY_ID \
            --target-rule-set=sqli-stable \
            --request-cookie-to-exclude='op=EQUALS_ANY'

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the security policy rule to add preconfig WAF exclusion.

REQUIRED FLAGS
     --security-policy=SECURITY_POLICY
        Short name or numeric ID of the organization security policy into which
        the preconfigured WAF exclusion configuration is added. Provide a
        single string representing either the numeric policy ID (for example,
        1234567890) or the short name (for example, my-org-policy, which
        requires --organization), rather than a full resource URI,
        configuration file, or map format.

     --target-rule-set=TARGET_RULE_SET
        Target WAF rule set where the request field exclusions being added
        would apply.

        This, together with the target rule IDs (if given), determines the
        target for associating request field exclusions. See --target-rule-ids.

OPTIONAL FLAGS
     --organization=ORGANIZATION
        Organization which the organization security policy belongs to. Must be
        set if SECURITY_POLICY is short name.

     --request-body-to-exclude=[op=OP],[val=VAL]
        Adds a request body to the request field exclusions associated with the
        rule set and rule IDs (if provided). This flag specifies a request body
        to exclude from inspection during preconfigured WAF evaluation.

        For syntax, see --request-cookie-to-exclude.

        You can repeat this flag to specify multiple request bodies.

     --request-cookie-to-exclude=[op=OP],[val=VAL]
        Adds a request cookie to the request field exclusions associated with
        the rule set and rule IDs (if given). This specifies a request cookie
        whose value will be excluded from inspection during preconfigured WAF
        evaluation.

        You can specify an exact match or a partial match by using a field
        operator and a field value. Available field operators are:
        * EQUALS: the operator matches if the field value equals the
          specified value.
        * STARTS_WITH: the operator matches if the field value starts with
          the specified value.
        * ENDS_WITH: the operator matches if the field value ends with the
          specified value.
        * CONTAINS: the operator matches if the field value contains the
          specified value.
        * EQUALS_ANY: the operator matches if the field value is any value.

        A field value must be given if the field operator is not EQUALS_ANY,
        and cannot be given if the field operator is EQUALS_ANY. For example,
        --request-header-to-exclude op=EQUALS,val=abc or
        --request-header-to-exclude op=EQUALS_ANY.

        This flag can be repeated to specify multiple request headers to
        exclude. For example, --request-header-to-exclude op=EQUALS,val=abc
        --request-header-to-exclude op=STARTS_WITH,val=xyz.

     --request-header-to-exclude=[op=OP],[val=VAL]
        Adds a request header to the request field exclusions associated with
        the rule set and rule IDs (if given). This specifies a request header
        whose value will be excluded from inspection during preconfigured WAF
        evaluation.

        Refer to the syntax under --request-cookie-to-exclude.

        This flag can be repeated to specify multiple request headers.

     --request-query-param-to-exclude=[op=OP],[val=VAL]
        Adds a request query parameter to the request field exclusions
        associated with the rule set and rule IDs (if given). This specifies a
        request query parameter in the query string or in the POST body whose
        value will be excluded from inspection during preconfigured WAF
        evaluation.

        Refer to the syntax under --request-cookie-to-exclude.

        This flag can be repeated to specify multiple request query parameters.

     --request-uri-to-exclude=[op=OP],[val=VAL]
        Adds a request URI to the request field exclusions associated with the
        rule set and rule IDs (if given). This specifies a request URI from the
        request line to be excluded from inspection during preconfigured WAF
        evaluation.

        Refer to the syntax under --request-cookie-to-exclude.

        This flag can be repeated to specify multiple request URIs.

     --target-rule-ids=[RULE_ID,...]
        A comma-separated list of target rule IDs under the WAF rule set where
        the request field exclusions being added would apply. If omitted, the
        added request field exclusions will be associated with the rule set
        only, which would apply to all the rule IDs under the rule set.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies rules \
            add-preconfig-waf-exclusion

        $ gcloud beta compute org-security-policies rules \
            add-preconfig-waf-exclusion
```

### gcloud compute org-security-policies rules create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`PRIORITY_ID`, `SECURITY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies rules create - create a Compute Engine
        organizationsecurity policy rule

SYNOPSIS
    gcloud compute org-security-policies rules create PRIORITY --action=ACTION
        --security-policy=SECURITY_POLICY [--cloud-armor]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--direction=DIRECTION] [--[no-]enable-logging]
        [--layer4-configs=[LAYER4_CONFIG,...]] [--organization=ORGANIZATION]
        [--preview] [--target-resources=[TARGET_RESOURCES,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--expression=EXPRESSION | --src-ip-ranges=[SRC_IP_RANGE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies rules create is used to create
    organization security policy rules.

EXAMPLES
    To create a rule with priority PRIORITY_ID in an organization security policy with
    ID SECURITY_POLICY_ID, run:

        $ gcloud compute org-security-policies rules create PRIORITY_ID \
            --security-policy=SECURITY_POLICY_ID --action=allow \
            --description=example-rule --cloud-armor

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the security policy rule to create.

REQUIRED FLAGS
     --action=ACTION
        Action to take if the request matches the match condition. ACTION must
        be one of:

         allow
            Allows the request from HTTP(S) Load Balancing.
         deny
            (DEPRECATED) Only used for Hierarchical Firewalls.
         deny-403
            Denies the request from HTTP(S) Load Balancing, with an HTTP
            response status code of 403.
         deny-404
            Denies the request from HTTP(S) Load Balancing, with an HTTP
            response status code of 404.
         deny-502
            Denies the request from HTTP(S) Load Balancing, with an HTTP
            response status code of 502.
         goto-next
            Defers enforcement to the next policy in the hierarchy.
         redirect
            Redirects the request from HTTP(S) Load Balancing, based on
            redirect options.

     --security-policy=SECURITY_POLICY
        Short name or numeric ID of the existing organization security policy
        into which the rule is inserted. This value must be provided as a plain
        text string representing either the numeric policy ID (for example,
        123456789) or the policy short name (for example, my-org-policy, which
        requires --organization), rather than a file path, YAML file, JSON
        configuration, or full resource URI.

OPTIONAL FLAGS
     --cloud-armor
        Configure the newly created organization security policy rule as a
        Hierarchical Cloud Armor rule rather than a standard hierarchical
        firewall rule. Include this boolean flag when adding rules to an
        organization security policy of type CLOUD_ARMOR.

     --description=DESCRIPTION
        An optional, textual description for the rule.

     --dest-ip-ranges=[DEST_IP_RANGE,...]
        Destination IP ranges to match for this rule. Can only be specified if
        DIRECTION is egress.

     --direction=DIRECTION
        Direction of the traffic the rule is applied. The default is to apply
        on incoming traffic. DIRECTION must be one of: INGRESS, EGRESS.

     --[no-]enable-logging
        Use this flag to enable logging of connections that allowed or denied
        by this rule. Use --enable-logging to enable and --no-enable-logging to
        disable.

     --layer4-configs=[LAYER4_CONFIG,...]
        Comma-separated list of destination protocols and ports to which the
        firewall rule applies. Each entry consists of a protocol name
        optionally followed by a colon and a single port or port range (for
        example, tcp:80,udp:67-68). If a protocol is specified without a port
        range (for example, icmp), the rule applies to all ports for that
        protocol.

     --organization=ORGANIZATION
        Organization which the organization security policy belongs to. Must be
        set if SECURITY_POLICY is short name.

     --preview
        If specified, the action will not be enforced.

     --target-resources=[TARGET_RESOURCES,...]
        List of URLs of target resources to which the rule is applied.

     --target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]
        List of target service accounts for the rule.

     Security policy rule matcher.

     At most one of these can be specified:

       --expression=EXPRESSION
          The Cloud Armor rules language expression to match for this rule.

       --src-ip-ranges=[SRC_IP_RANGE,...]
          The source IPs/IP ranges to match for this rule. To match all IPs
          specify *.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies rules create

        $ gcloud beta compute org-security-policies rules create
```

### gcloud compute org-security-policies rules delete

Adapted (not in the official docs): in this help text, the `delete` example names the existing resources with placeholders (`PRIORITY_ID`, `SECURITY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies rules delete - delete a Compute Engine
        organization security policy rule

SYNOPSIS
    gcloud compute org-security-policies rules delete PRIORITY
        --security-policy=SECURITY_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies rules delete is used to delete
    organization security policy rule.

EXAMPLES
    To delete a rule with priority PRIORITY_ID in an organization security policy with
    ID SECURITY_POLICY_ID, run:

        $ gcloud compute org-security-policies rules delete PRIORITY_ID \
            --security-policy=SECURITY_POLICY_ID

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the security policy rule to delete.

REQUIRED FLAGS
     --security-policy=SECURITY_POLICY
        Short name or numeric ID of the organization security policy from which
        the specified rule is deleted. This value must be provided as a plain
        text string representing either the numeric policy ID (for example,
        123456789) or the user-defined short name (for example, my-org-policy,
        which requires --organization), rather than a full resource URL.

OPTIONAL FLAGS
     --organization=ORGANIZATION
        Organization which the organization security policy belongs to. Must be
        set if SECURITY_POLICY is short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies rules delete

        $ gcloud beta compute org-security-policies rules delete
```

### gcloud compute org-security-policies rules describe

Adapted (not in the official docs): in this help text, the `describe` example names the existing resources with placeholders (`PRIORITY_ID`, `SECURITY_POLICY_ID`), also in its description, for checking a resource before a change (give it the same ID and organization as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies rules describe - describe a Compute
        Engine organization security policy rule

SYNOPSIS
    gcloud compute org-security-policies rules describe PRIORITY
        --security-policy=SECURITY_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies rules describe is used to describe
    organization security policy rule.

EXAMPLES
    To describe a rule with priority PRIORITY_ID in an organization security policy with
    ID SECURITY_POLICY_ID, run:

        $ gcloud compute org-security-policies rules describe PRIORITY_ID \
            --security-policy=SECURITY_POLICY_ID

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the security policy rule to describe.

REQUIRED FLAGS
     --security-policy=SECURITY_POLICY
        Short name or numeric ID of the organization security policy that
        contains the rule to describe. This value is specified as a string
        identifier (for example, 123456789, or my-org-policy with
        --organization) to locate the parent policy from which the rule's
        configuration details are retrieved.

OPTIONAL FLAGS
     --organization=ORGANIZATION
        Organization which the organization security policy belongs to. Must be
        set if SECURITY_POLICY is short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies rules describe

        $ gcloud beta compute org-security-policies rules describe
```

### gcloud compute org-security-policies rules remove-preconfig-waf-exclusion

Adapted (not in the official docs): in this help text, the `remove-preconfig-waf-exclusion` example names the existing resources with placeholders (`PRIORITY_ID`, `SECURITY_POLICY_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies rules remove-preconfig-waf-exclusion -
        remove an exclusion configuration for preconfigured WAF evaluation from
        a security policy rule

SYNOPSIS
    gcloud compute org-security-policies rules remove-preconfig-waf-exclusion
        PRIORITY --security-policy=SECURITY_POLICY
        --target-rule-set=TARGET_RULE_SET [--organization=ORGANIZATION]
        [--request-body-to-exclude=[op=OP],[val=VAL]]
        [--request-cookie-to-exclude=[op=OP],[val=VAL]]
        [--request-header-to-exclude=[op=OP],[val=VAL]]
        [--request-query-param-to-exclude=[op=OP],[val=VAL]]
        [--request-uri-to-exclude=[op=OP],[val=VAL]]
        [--target-rule-ids=[RULE_ID,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies rules remove-preconfig-waf-exclusion
    is used to remove an exclusion configuration for preconfigured WAF
    evaluation from a security policy rule.

    Note that request field exclusions are associated with a target, which can
    be a single rule set, or a rule set plus a list of rule IDs under the rule
    set.

    It is possible to remove request field exclusions at 3 levels:
      o Remove specific request field exclusions that are associated with a
        matching target.
      o Remove all the request field exclusions that are associated with a
        matching target.
      o Remove all the request field exclusions that are configured under the
        security policy rule, regardless of the target.

EXAMPLES
    To remove specific request field exclusions that are associated with the
    target of 'sqli-stable': ['owasp-crs-v030001-id942110-sqli',
    'owasp-crs-v030001-id942120-sqli'], run:

        $ gcloud compute org-security-policies rules \
            remove-preconfig-waf-exclusion PRIORITY_ID \
            --security-policy=SECURITY_POLICY_ID --target-rule-set=sqli-stable \
            --target-rule-ids='owasp-crs-v030001-id942110-sqli','owasp-crs-v030001-id942120-sqli' \
            --request-header-to-exclude='op=EQUALS,val=abc' \
            --request-header-to-exclude='op=STARTS_WITH,val=xyz' \
            --request-uri-to-exclude='op=EQUALS_ANY' \
            --request-body-to-exclude='op=CONTAINS,val=bad_data'

    To remove all the request field exclusions that are associated with the
    target of 'sqli-stable': ['owasp-crs-v030001-id942110-sqli',
    'owasp-crs-v030001-id942120-sqli'], run:

        $ gcloud compute org-security-policies rules \
            remove-preconfig-waf-exclusion PRIORITY_ID \
            --security-policy=SECURITY_POLICY_ID --target-rule-set=sqli-stable \
            --target-rule-ids='owasp-crs-v030001-id942110-sqli','owasp-crs-v030001-id942120-sqli'

    To remove all the request field exclusions that are associated with the
    target of 'sqli-stable': [], run:

        $ gcloud compute org-security-policies rules \
            remove-preconfig-waf-exclusion PRIORITY_ID \
            --security-policy=SECURITY_POLICY_ID --target-rule-set=sqli-stable

    To remove all the request field exclusions that are configured under the
    security policy rule, regardless of the target, run:

        $ gcloud compute org-security-policies rules \
            remove-preconfig-waf-exclusion PRIORITY_ID \
            --security-policy=SECURITY_POLICY_ID --target-rule-set=*

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the security policy rule to remove preconfig WAF exclusion.

REQUIRED FLAGS
     --security-policy=SECURITY_POLICY
        Short name or numeric ID of the organization security policy containing
        the WAF exclusion rule to update. This value must be a plain text
        string representing either the numeric policy ID (for example,
        1234567890) or the short name (for example, corp-defense-policy, which
        requires --organization), rather than a full resource URI, file path,
        or complex configuration object.

     --target-rule-set=TARGET_RULE_SET
        Target WAF rule set from where to remove the request field exclusions.

        This, together with the target rule IDs (if given), determines the
        target for associating request field exclusions. See --target-rule-ids.

        Note that the removal of request field exclusions is restricted to
        those associated with a matching target. Set this flag to * if you want
        to remove request field exclusions regardless of the target.

OPTIONAL FLAGS
     --organization=ORGANIZATION
        Organization which the organization security policy belongs to. Must be
        set if SECURITY_POLICY is short name.

     --request-body-to-exclude=[op=OP],[val=VAL]
        Removes a request body from the existing request field exclusions
        associated with the rule set and rule IDs (if provided).

        For syntax, see --request-cookie-to-exclude.

        You can repeat this flag to specify multiple request bodies.

     --request-cookie-to-exclude=[op=OP],[val=VAL]
        Removes a request cookie from the existing request field exclusions
        associated with the rule set and rule IDs (if given).

        You can specify an exact match or a partial match by using a field
        operator and a field value. Available field operators are:
        * EQUALS: the operator matches if the field value equals the
          specified value.
        * STARTS_WITH: the operator matches if the field value starts with
          the specified value.
        * ENDS_WITH: the operator matches if the field value ends with the
          specified value.
        * CONTAINS: the operator matches if the field value contains the
          specified value.
        * EQUALS_ANY: the operator matches if the field value is any value.

        A field value must be given if the field operator is not EQUALS_ANY,
        and cannot be given if the field operator is EQUALS_ANY. For example,
        --request-header-to-exclude op=EQUALS,val=abc or
        --request-header-to-exclude op=EQUALS_ANY.

        This flag can be repeated to specify multiple request headers to
        exclude. For example, --request-header-to-exclude op=EQUALS,val=abc
        --request-header-to-exclude op=STARTS_WITH,val=xyz.

     --request-header-to-exclude=[op=OP],[val=VAL]
        Removes a request header from the existing request field exclusions
        associated with the rule set and rule IDs (if given).

        Refer to the syntax under --request-cookie-to-exclude.

        This flag can be repeated to specify multiple request headers.

     --request-query-param-to-exclude=[op=OP],[val=VAL]
        Removes a request query parameter from the existing request field
        exclusions associated with the rule set and rule IDs (if given).

        Refer to the syntax under --request-cookie-to-exclude.

        This flag can be repeated to specify multiple request query parameters.

     --request-uri-to-exclude=[op=OP],[val=VAL]
        Removes a request URI from the existing request field exclusions
        associated with the rule set and rule IDs (if given).

        Refer to the syntax under --request-cookie-to-exclude.

        This flag can be repeated to specify multiple request URIs.

     --target-rule-ids=[RULE_ID,...]
        A comma-separated list of target rule IDs under the WAF rule set from
        where to remove the request field exclusions. If omitted, the removal
        of request field exclusions is restricted to those associated with the
        rule set only, without specific rule IDs.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies rules \
            remove-preconfig-waf-exclusion

        $ gcloud beta compute org-security-policies rules \
            remove-preconfig-waf-exclusion
```

### gcloud compute org-security-policies rules update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources with placeholders (`PRIORITY_ID`, `SECURITY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies rules update - update a Compute Engine
        security policy rule

SYNOPSIS
    gcloud compute org-security-policies rules update PRIORITY
        --security-policy=SECURITY_POLICY [--action=ACTION] [--cloud-armor]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--direction=DIRECTION] [--[no-]enable-logging]
        [--layer4-configs=[LAYER4_CONFIG,...]] [--new-priority=NEW_PRIORITY]
        [--organization=ORGANIZATION] [--[no-]preview]
        [--target-resources=[TARGET_RESOURCES,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--expression=EXPRESSION | --src-ip-ranges=[SRC_IP_RANGE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies rules update is used to update
    organization security policy rules.

EXAMPLES
    To update a rule with priority PRIORITY_ID in an organization security policy with
    ID SECURITY_POLICY_ID to change the action to allow and description to
    new-example-rule, run:

        $ gcloud compute org-security-policies rules update PRIORITY_ID \
            --security-policy=SECURITY_POLICY_ID --action=allow \
            --description=new-example-rule

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the security policy rule to update.

REQUIRED FLAGS
     --security-policy=SECURITY_POLICY
        Short name or numeric ID of the organization security policy containing
        the rule to update. This value must be a plain text string identifying
        an existing policy (for example, 123456789, or corporate-defense-policy
        with --organization), rather than a configuration file path, list, or
        structured payload.

OPTIONAL FLAGS
     --action=ACTION
        Action to take if the request matches the match condition. ACTION must
        be one of:

         allow
            Allows the request from HTTP(S) Load Balancing.
         deny
            (DEPRECATED) Only used for Hierarchical Firewalls.
         deny-403
            Denies the request from HTTP(S) Load Balancing, with an HTTP
            response status code of 403.
         deny-404
            Denies the request from HTTP(S) Load Balancing, with an HTTP
            response status code of 404.
         deny-502
            Denies the request from HTTP(S) Load Balancing, with an HTTP
            response status code of 502.
         goto-next
            Defers enforcement to the next policy in the hierarchy.
         redirect
            Redirects the request from HTTP(S) Load Balancing, based on
            redirect options.

     --cloud-armor
        Indicate that the rule being updated belongs to a Hierarchical Cloud
        Armor security policy rather than a standard hierarchical firewall
        policy. Include this boolean flag when modifying match conditions on a
        rule in an organization security policy of type CLOUD_ARMOR.

     --description=DESCRIPTION
        An optional, textual description for the rule.

     --dest-ip-ranges=[DEST_IP_RANGE,...]
        Destination IP ranges to match for this rule. Can only be specified if
        DIRECTION is egress.

     --direction=DIRECTION
        Direction of the traffic the rule is applied. The default is to apply
        on incoming traffic. DIRECTION must be one of: INGRESS, EGRESS.

     --[no-]enable-logging
        Use this flag to enable logging of connections that allowed or denied
        by this rule. Use --enable-logging to enable and --no-enable-logging to
        disable.

     --layer4-configs=[LAYER4_CONFIG,...]
        Comma-separated list of destination Layer 4 protocols and ports to
        which the organizational firewall rule applies. Each configuration in
        the list must specify a protocol (such as tcp, udp, or sctp),
        optionally followed by a colon and a single port or a dash-separated
        port range. For example, tcp:80, tcp:8080-8090, or icmp. If a protocol
        is specified without a port, the rule applies to all available ports
        for that protocol.

     --new-priority=NEW_PRIORITY
        New priority for the rule to update. Valid in [0, 65535].

     --organization=ORGANIZATION
        Organization which the organization security policy belongs to. Must be
        set if SECURITY_POLICY is short name.

     --[no-]preview
        If specified, the action will not be enforced. Use --preview to enable
        and --no-preview to disable.

     --target-resources=[TARGET_RESOURCES,...]
        List of URLs of target resources to which the rule is applied.

     --target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]
        List of target service accounts for the rule.

     Security policy rule matcher.

     At most one of these can be specified:

       --expression=EXPRESSION
          The Cloud Armor rules language expression to match for this rule.

       --src-ip-ranges=[SRC_IP_RANGE,...]
          The source IPs/IP ranges to match for this rule. To match all IPs
          specify *.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies rules update

        $ gcloud beta compute org-security-policies rules update
```

### gcloud beta compute org-security-policies rules add-preconfig-waf-exclusion

```text
NAME
    gcloud beta compute org-security-policies rules add-preconfig-waf-exclusion
        - add an exclusion configuration for preconfigured WAF evaluation into
        a security policy rule

SYNOPSIS
    gcloud beta compute org-security-policies rules add-preconfig-waf-exclusion
        PRIORITY --security-policy=SECURITY_POLICY
        --target-rule-set=TARGET_RULE_SET [--organization=ORGANIZATION]
        [--request-body-to-exclude=[op=OP],[val=VAL]]
        [--request-cookie-to-exclude=[op=OP],[val=VAL]]
        [--request-header-to-exclude=[op=OP],[val=VAL]]
        [--request-query-param-to-exclude=[op=OP],[val=VAL]]
        [--request-uri-to-exclude=[op=OP],[val=VAL]]
        [--target-rule-ids=[RULE_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute org-security-policies rules create

```text
NAME
    gcloud beta compute org-security-policies rules create - create a Compute
        Engine organizationsecurity policy rule

SYNOPSIS
    gcloud beta compute org-security-policies rules create PRIORITY
        --action=ACTION --security-policy=SECURITY_POLICY [--cloud-armor]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--direction=DIRECTION] [--[no-]enable-logging]
        [--layer4-configs=[LAYER4_CONFIG,...]] [--organization=ORGANIZATION]
        [--preview] [--target-resources=[TARGET_RESOURCES,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--expression=EXPRESSION | --src-ip-ranges=[SRC_IP_RANGE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute org-security-policies rules delete

```text
NAME
    gcloud beta compute org-security-policies rules delete - delete a Compute
        Engine organization security policy rule

SYNOPSIS
    gcloud beta compute org-security-policies rules delete PRIORITY
        --security-policy=SECURITY_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute org-security-policies rules describe

```text
NAME
    gcloud beta compute org-security-policies rules describe - describe a
        Compute Engine organization security policy rule

SYNOPSIS
    gcloud beta compute org-security-policies rules describe PRIORITY
        --security-policy=SECURITY_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute org-security-policies rules remove-preconfig-waf-exclusion

```text
NAME
    gcloud beta compute org-security-policies rules
        remove-preconfig-waf-exclusion - remove an exclusion configuration for
        preconfigured WAF evaluation from a security policy rule

SYNOPSIS
    gcloud beta compute org-security-policies rules
        remove-preconfig-waf-exclusion PRIORITY
        --security-policy=SECURITY_POLICY --target-rule-set=TARGET_RULE_SET
        [--organization=ORGANIZATION]
        [--request-body-to-exclude=[op=OP],[val=VAL]]
        [--request-cookie-to-exclude=[op=OP],[val=VAL]]
        [--request-header-to-exclude=[op=OP],[val=VAL]]
        [--request-query-param-to-exclude=[op=OP],[val=VAL]]
        [--request-uri-to-exclude=[op=OP],[val=VAL]]
        [--target-rule-ids=[RULE_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute org-security-policies rules update

```text
NAME
    gcloud beta compute org-security-policies rules update - update a Compute
        Engine security policy rule

SYNOPSIS
    gcloud beta compute org-security-policies rules update PRIORITY
        --security-policy=SECURITY_POLICY [--action=ACTION] [--cloud-armor]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--direction=DIRECTION] [--[no-]enable-logging]
        [--layer4-configs=[LAYER4_CONFIG,...]] [--new-priority=NEW_PRIORITY]
        [--organization=ORGANIZATION] [--[no-]preview]
        [--target-resources=[TARGET_RESOURCES,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--expression=EXPRESSION | --src-ip-ranges=[SRC_IP_RANGE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies rules add-preconfig-waf-exclusion

```text
NAME
    gcloud alpha compute org-security-policies rules
        add-preconfig-waf-exclusion - add an exclusion configuration for
        preconfigured WAF evaluation into a security policy rule

SYNOPSIS
    gcloud alpha compute org-security-policies rules
        add-preconfig-waf-exclusion PRIORITY --security-policy=SECURITY_POLICY
        --target-rule-set=TARGET_RULE_SET [--organization=ORGANIZATION]
        [--request-body-to-exclude=[op=OP],[val=VAL]]
        [--request-cookie-to-exclude=[op=OP],[val=VAL]]
        [--request-header-to-exclude=[op=OP],[val=VAL]]
        [--request-query-param-to-exclude=[op=OP],[val=VAL]]
        [--request-uri-to-exclude=[op=OP],[val=VAL]]
        [--target-rule-ids=[RULE_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies rules create

```text
NAME
    gcloud alpha compute org-security-policies rules create - create a Compute
        Engine security policy rule

SYNOPSIS
    gcloud alpha compute org-security-policies rules create PRIORITY
        --action=ACTION --security-policy=SECURITY_POLICY [--cloud-armor]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--dest-ports=[DEST_PORTS,...]] [--direction=DIRECTION]
        [--[no-]enable-logging] [--layer4-configs=[LAYER4_CONFIG,...]]
        [--organization=ORGANIZATION] [--preview]
        [--target-resources=[TARGET_RESOURCES,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--expression=EXPRESSION | --src-ip-ranges=[SRC_IP_RANGE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies rules delete

```text
NAME
    gcloud alpha compute org-security-policies rules delete - delete a Compute
        Engine organization security policy rule

SYNOPSIS
    gcloud alpha compute org-security-policies rules delete PRIORITY
        --security-policy=SECURITY_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies rules describe

```text
NAME
    gcloud alpha compute org-security-policies rules describe - describe a
        Compute Engine organization security policy rule

SYNOPSIS
    gcloud alpha compute org-security-policies rules describe PRIORITY
        --security-policy=SECURITY_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies rules remove-preconfig-waf-exclusion

```text
NAME
    gcloud alpha compute org-security-policies rules
        remove-preconfig-waf-exclusion -

SYNOPSIS
    gcloud alpha compute org-security-policies rules
        remove-preconfig-waf-exclusion PRIORITY
        --security-policy=SECURITY_POLICY --target-rule-set=TARGET_RULE_SET
        [--organization=ORGANIZATION]
        [--request-body-to-exclude=[op=OP],[val=VAL]]
        [--request-cookie-to-exclude=[op=OP],[val=VAL]]
        [--request-header-to-exclude=[op=OP],[val=VAL]]
        [--request-query-param-to-exclude=[op=OP],[val=VAL]]
        [--request-uri-to-exclude=[op=OP],[val=VAL]]
        [--target-rule-ids=[RULE_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies rules update

```text
NAME
    gcloud alpha compute org-security-policies rules update - update a Compute
        Engine security policy rule

SYNOPSIS
    gcloud alpha compute org-security-policies rules update PRIORITY
        --security-policy=SECURITY_POLICY [--action=ACTION] [--cloud-armor]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--dest-ports=[DEST_PORTS,...]] [--direction=DIRECTION]
        [--[no-]enable-logging] [--layer4-configs=[LAYER4_CONFIG,...]]
        [--new-priority=NEW_PRIORITY] [--organization=ORGANIZATION]
        [--[no-]preview] [--target-resources=[TARGET_RESOURCES,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--expression=EXPRESSION | --src-ip-ranges=[SRC_IP_RANGE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute org-security-policies rules add-preconfig-waf-exclusion` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the security policy rule to add preconfig WAF exclusion. |
| `gcloud compute org-security-policies rules add-preconfig-waf-exclusion` | `--security-policy=SECURITY_POLICY` | REQUIRED FLAGS | Short name or numeric ID of the organization security policy into which the preconfigured WAF exclusion configuration is added. |
| `gcloud compute org-security-policies rules add-preconfig-waf-exclusion` | `--target-rule-set=TARGET_RULE_SET` | REQUIRED FLAGS | Target WAF rule set where the request field exclusions being added would apply. |
| `gcloud compute org-security-policies rules add-preconfig-waf-exclusion` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization security policy belongs to. |
| `gcloud compute org-security-policies rules add-preconfig-waf-exclusion` | `--request-body-to-exclude=[op=OP],[val=VAL]` | OPTIONAL FLAGS | Adds a request body to the request field exclusions associated with the rule set and rule IDs (if provided). |
| `gcloud compute org-security-policies rules add-preconfig-waf-exclusion` | `--request-cookie-to-exclude=[op=OP],[val=VAL]` | OPTIONAL FLAGS | Adds a request cookie to the request field exclusions associated with the rule set and rule IDs (if given). |
| `gcloud compute org-security-policies rules add-preconfig-waf-exclusion` | `--request-header-to-exclude=[op=OP],[val=VAL]` | OPTIONAL FLAGS | Adds a request header to the request field exclusions associated with the rule set and rule IDs (if given). |
| `gcloud compute org-security-policies rules add-preconfig-waf-exclusion` | `--request-query-param-to-exclude=[op=OP],[val=VAL]` | OPTIONAL FLAGS | Adds a request query parameter to the request field exclusions associated with the rule set and rule IDs (if given). |
| `gcloud compute org-security-policies rules add-preconfig-waf-exclusion` | `--request-uri-to-exclude=[op=OP],[val=VAL]` | OPTIONAL FLAGS | Adds a request URI to the request field exclusions associated with the rule set and rule IDs (if given). |
| `gcloud compute org-security-policies rules add-preconfig-waf-exclusion` | `--target-rule-ids=[RULE_ID,...]` | OPTIONAL FLAGS | A comma-separated list of target rule IDs under the WAF rule set where the request field exclusions being added would apply. |
| `gcloud compute org-security-policies rules create` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the security policy rule to create. |
| `gcloud compute org-security-policies rules create` | `--action=ACTION` | REQUIRED FLAGS | Action to take if the request matches the match condition. |
| `gcloud compute org-security-policies rules create` | `--security-policy=SECURITY_POLICY` | REQUIRED FLAGS | Short name or numeric ID of the existing organization security policy into which the rule is inserted. |
| `gcloud compute org-security-policies rules create` | `--cloud-armor` | OPTIONAL FLAGS | Configure the newly created organization security policy rule as a Hierarchical Cloud Armor rule rather than a standard hierarchical firewall rule. |
| `gcloud compute org-security-policies rules create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the rule. |
| `gcloud compute org-security-policies rules create` | `--dest-ip-ranges=[DEST_IP_RANGE,...]` | OPTIONAL FLAGS | Destination IP ranges to match for this rule. |
| `gcloud compute org-security-policies rules create` | `--direction=DIRECTION` | OPTIONAL FLAGS | Direction of the traffic the rule is applied. |
| `gcloud compute org-security-policies rules create` | `--[no-]enable-logging` | OPTIONAL FLAGS | Use this flag to enable logging of connections that allowed or denied by this rule. |
| `gcloud compute org-security-policies rules create` | `--layer4-configs=[LAYER4_CONFIG,...]` | OPTIONAL FLAGS | Comma-separated list of destination protocols and ports to which the firewall rule applies. |
| `gcloud compute org-security-policies rules create` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization security policy belongs to. |
| `gcloud compute org-security-policies rules create` | `--preview` | OPTIONAL FLAGS | If specified, the action will not be enforced. |
| `gcloud compute org-security-policies rules create` | `--target-resources=[TARGET_RESOURCES,...]` | OPTIONAL FLAGS | List of URLs of target resources to which the rule is applied. |
| `gcloud compute org-security-policies rules create` | `--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]` | OPTIONAL FLAGS | List of target service accounts for the rule. |
| `gcloud compute org-security-policies rules create` | `--expression=EXPRESSION` | OPTIONAL FLAGS | The Cloud Armor rules language expression to match for this rule. |
| `gcloud compute org-security-policies rules create` | `--src-ip-ranges=[SRC_IP_RANGE,...]` | OPTIONAL FLAGS | The source IPs/IP ranges to match for this rule. |
| `gcloud compute org-security-policies rules delete` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the security policy rule to delete. |
| `gcloud compute org-security-policies rules delete` | `--security-policy=SECURITY_POLICY` | REQUIRED FLAGS | Short name or numeric ID of the organization security policy from which the specified rule is deleted. |
| `gcloud compute org-security-policies rules delete` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization security policy belongs to. |
| `gcloud compute org-security-policies rules describe` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the security policy rule to describe. |
| `gcloud compute org-security-policies rules describe` | `--security-policy=SECURITY_POLICY` | REQUIRED FLAGS | Short name or numeric ID of the organization security policy that contains the rule to describe. |
| `gcloud compute org-security-policies rules describe` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization security policy belongs to. |
| `gcloud compute org-security-policies rules remove-preconfig-waf-exclusion` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the security policy rule to remove preconfig WAF exclusion. |
| `gcloud compute org-security-policies rules remove-preconfig-waf-exclusion` | `--security-policy=SECURITY_POLICY` | REQUIRED FLAGS | Short name or numeric ID of the organization security policy containing the WAF exclusion rule to update. |
| `gcloud compute org-security-policies rules remove-preconfig-waf-exclusion` | `--target-rule-set=TARGET_RULE_SET` | REQUIRED FLAGS | Target WAF rule set from where to remove the request field exclusions. |
| `gcloud compute org-security-policies rules remove-preconfig-waf-exclusion` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization security policy belongs to. |
| `gcloud compute org-security-policies rules remove-preconfig-waf-exclusion` | `--request-body-to-exclude=[op=OP],[val=VAL]` | OPTIONAL FLAGS | Removes a request body from the existing request field exclusions associated with the rule set and rule IDs (if provided). |
| `gcloud compute org-security-policies rules remove-preconfig-waf-exclusion` | `--request-cookie-to-exclude=[op=OP],[val=VAL]` | OPTIONAL FLAGS | Removes a request cookie from the existing request field exclusions associated with the rule set and rule IDs (if given). |
| `gcloud compute org-security-policies rules remove-preconfig-waf-exclusion` | `--request-header-to-exclude=[op=OP],[val=VAL]` | OPTIONAL FLAGS | Removes a request header from the existing request field exclusions associated with the rule set and rule IDs (if given). |
| `gcloud compute org-security-policies rules remove-preconfig-waf-exclusion` | `--request-query-param-to-exclude=[op=OP],[val=VAL]` | OPTIONAL FLAGS | Removes a request query parameter from the existing request field exclusions associated with the rule set and rule IDs (if given). |
| `gcloud compute org-security-policies rules remove-preconfig-waf-exclusion` | `--request-uri-to-exclude=[op=OP],[val=VAL]` | OPTIONAL FLAGS | Removes a request URI from the existing request field exclusions associated with the rule set and rule IDs (if given). |
| `gcloud compute org-security-policies rules remove-preconfig-waf-exclusion` | `--target-rule-ids=[RULE_ID,...]` | OPTIONAL FLAGS | A comma-separated list of target rule IDs under the WAF rule set from where to remove the request field exclusions. |
| `gcloud compute org-security-policies rules update` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the security policy rule to update. |
| `gcloud compute org-security-policies rules update` | `--security-policy=SECURITY_POLICY` | REQUIRED FLAGS | Short name or numeric ID of the organization security policy containing the rule to update. |
| `gcloud compute org-security-policies rules update` | `--action=ACTION` | OPTIONAL FLAGS | Action to take if the request matches the match condition. |
| `gcloud compute org-security-policies rules update` | `--cloud-armor` | OPTIONAL FLAGS | Indicate that the rule being updated belongs to a Hierarchical Cloud Armor security policy rather than a standard hierarchical firewall policy. |
| `gcloud compute org-security-policies rules update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the rule. |
| `gcloud compute org-security-policies rules update` | `--dest-ip-ranges=[DEST_IP_RANGE,...]` | OPTIONAL FLAGS | Destination IP ranges to match for this rule. |
| `gcloud compute org-security-policies rules update` | `--direction=DIRECTION` | OPTIONAL FLAGS | Direction of the traffic the rule is applied. |
| `gcloud compute org-security-policies rules update` | `--[no-]enable-logging` | OPTIONAL FLAGS | Use this flag to enable logging of connections that allowed or denied by this rule. |
| `gcloud compute org-security-policies rules update` | `--layer4-configs=[LAYER4_CONFIG,...]` | OPTIONAL FLAGS | Comma-separated list of destination Layer 4 protocols and ports to which the organizational firewall rule applies. |
| `gcloud compute org-security-policies rules update` | `--new-priority=NEW_PRIORITY` | OPTIONAL FLAGS | New priority for the rule to update. |
| `gcloud compute org-security-policies rules update` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization security policy belongs to. |
| `gcloud compute org-security-policies rules update` | `--[no-]preview` | OPTIONAL FLAGS | If specified, the action will not be enforced. |
| `gcloud compute org-security-policies rules update` | `--target-resources=[TARGET_RESOURCES,...]` | OPTIONAL FLAGS | List of URLs of target resources to which the rule is applied. |
| `gcloud compute org-security-policies rules update` | `--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]` | OPTIONAL FLAGS | List of target service accounts for the rule. |
| `gcloud compute org-security-policies rules update` | `--expression=EXPRESSION` | OPTIONAL FLAGS | The Cloud Armor rules language expression to match for this rule. |
| `gcloud compute org-security-policies rules update` | `--src-ip-ranges=[SRC_IP_RANGE,...]` | OPTIONAL FLAGS | The source IPs/IP ranges to match for this rule. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-preconfig-waf-exclusion` / `create` / `delete` / `remove-preconfig-waf-exclusion` / `update` examples in `gcloud help` name existing resources with fixed IDs, so a copied command could act on a same-named resource. These commands are scoped by the policy ID or `--organization`, not by `--project`, so no `--project` is added. Replace the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same ID and organization as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`PRIORITY_ID`, `SECURITY_POLICY_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use placeholders for resource IDs, for checking a resource before a change. Organization security policies are scoped by the policy ID or `--organization`, so no `--project` is added. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same ID and organization as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute org-security-policies rules create --action deny`: "(DEPRECATED) Only used for Hierarchical Firewalls."; `gcloud compute org-security-policies rules update --action deny`: "(DEPRECATED) Only used for Hierarchical Firewalls.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
