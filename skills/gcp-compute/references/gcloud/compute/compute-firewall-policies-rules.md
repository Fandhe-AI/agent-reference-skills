---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/rules
---

# gcloud compute firewall-policies rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute firewall-policies rules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`), and adds `--layer4-configs=LAYER4_CONFIG`, which the SYNOPSIS requires (a placeholder: set the protocols and ports yourself, and also limit the sources and targets, because `--action=allow` applies to what you specify; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute firewall-policies rules create - creates a Compute Engine
        firewall policy rule

SYNOPSIS
    gcloud compute firewall-policies rules create PRIORITY --action=ACTION
        --firewall-policy=FIREWALL_POLICY --layer4-configs=[LAYER4_CONFIG,...]
        [--description=DESCRIPTION]
        [--dest-address-groups=[DEST_ADDRESS_GROUPS,...]]
        [--dest-fqdns=[DEST_FQDNS,...]] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--dest-network-context=DEST_NETWORK_CONTEXT]
        [--dest-region-codes=[DEST_REGION_CODES,...]]
        [--dest-threat-intelligence=[DEST_THREAT_INTELLIGENCE_LISTS,...]]
        [--direction=DIRECTION] [--[no-]disabled] [--[no-]enable-logging]
        [--organization=ORGANIZATION]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-address-groups=[SOURCE_ADDRESS_GROUPS,...]]
        [--src-fqdns=[SOURCE_FQDNS,...]] [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--src-network-context=SRC_NETWORK_CONTEXT]
        [--src-networks=[SRC_NETWORKS,...]]
        [--src-region-codes=[SOURCE_REGION_CODES,...]]
        [--src-secure-tags=[SOURCE_SECURE_TAGS,...]]
        [--src-threat-intelligence=[SOURCE_THREAT_INTELLIGENCE_LISTS,...]]
        [--target-resources=[TARGET_RESOURCES,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--[no-]tls-inspect] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute firewall-policies rules create is used to create
    organization firewall policy rules.

EXAMPLES
    To create a rule with priority ``PRIORITY_ID" in an organization firewall policy
    with ID ``FIREWALL_POLICY_ID", run:

        $ gcloud compute firewall-policies rules create PRIORITY_ID \
            --firewall-policy=FIREWALL_POLICY_ID --action=allow \
            --layer4-configs=LAYER4_CONFIG --description=example-rule \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the firewall policy rule to create.

REQUIRED FLAGS
     --action=ACTION
        Action to take if the request matches the match condition. ACTION must
        be one of: allow, deny, goto_next, apply_security_profile_group.

     --firewall-policy=FIREWALL_POLICY
        Short name of the firewall policy into which the rule should be
        inserted.

     --layer4-configs=[LAYER4_CONFIG,...]
        Comma-separated list of destination protocols and optional ports or
        port ranges to which the firewall rule applies (for example,
        tcp:80,tcp:443,udp:8080-8090). Each element in the list must specify a
        supported protocol (such as tcp, udp, sctp, or icmp), optionally
        followed by a colon and a specific destination port or continuous range
        of ports. If a protocol is specified without an explicit port or range,
        the rule applies to all ports for that protocol.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the rule.

     --dest-address-groups=[DEST_ADDRESS_GROUPS,...]
        Destination address groups to match for this rule. Can only be
        specified if DIRECTION is egress.

     --dest-fqdns=[DEST_FQDNS,...]
        Destination FQDNs to match for this rule. Can only be specified if
        DIRECTION is egress.

     --dest-ip-ranges=[DEST_IP_RANGE,...]
        Destination IP ranges to match for this rule.

     --dest-network-context=DEST_NETWORK_CONTEXT
        Use this flag to indicate that the rule should match internet or
        non-internet traffic. It applies to destination traffic for egress
        rules. Valid values are INTERNET and NON_INTERNET. Use empty string to
        clear the field.

     --dest-region-codes=[DEST_REGION_CODES,...]
        Destination Region Code to match for this rule. Can only be specified
        if DIRECTION is egress. Cannot be specified when the source network
        context is NON_INTERNET.

     --dest-threat-intelligence=[DEST_THREAT_INTELLIGENCE_LISTS,...]
        Destination Threat Intelligence lists to match for this rule. Can only
        be specified if DIRECTION is egress. Cannot be specified when source
        network context is NON_INTERNET. The available lists can be found here:
        https://cloud.google.com/vpc/docs/firewall-policies-rule-details#threat-intelligence-fw-policy.

     --direction=DIRECTION
        Direction of the traffic the rule is applied. The default is to apply
        on incoming traffic. DIRECTION must be one of: INGRESS, EGRESS.

     --[no-]disabled
        Use this flag to disable the rule. Disabled rules will not affect
        traffic. Use --disabled to disable and --no-disabled to enable.

     --[no-]enable-logging
        Use this flag to enable logging of connections that allowed or denied
        by this rule. Use --enable-logging to enable and --no-enable-logging to
        disable.

     --organization=ORGANIZATION
        Organization which the organization firewall policy belongs to. Must be
        set if FIREWALL_POLICY is short name.

     --security-profile-group=SECURITY_PROFILE_GROUP
        An org-based security profile group to be used with
        apply_security_profile_group action. Allowed formats are: a)
        http(s)://<namespace>/<api>/organizations/<org_id>/locations/global/securityProfileGroups/<profile>
        b)
        (//)<namespace>/organizations/<org_id>/locations/global/securityProfileGroups/<profile>
        c) <profile>. In case "c" gcloud CLI will create a reference matching
        format "a", but to make it work
        CLOUDSDK_API_ENDPOINT_OVERRIDES_NETWORKSECURITY property must be set.
        In order to set this property, please run the command gcloud config set
        api_endpoint_overrides/networksecurity https://<namespace>/.

     --src-address-groups=[SOURCE_ADDRESS_GROUPS,...]
        Source address groups to match for this rule. Can only be specified if
        DIRECTION is ingress.

     --src-fqdns=[SOURCE_FQDNS,...]
        Source FQDNs to match for this rule. Can only be specified if DIRECTION
        is ingress.

     --src-ip-ranges=[SRC_IP_RANGE,...]
        Source IP ranges to match for this rule.

     --src-network-context=SRC_NETWORK_CONTEXT
        Use this flag to indicate that the rule should match internet,
        non-internet traffic or traffic coming from the network specified by
        --src-network. It applies to ingress rules. Valid values are INTERNET,
        NON_INTERNET, VPC_NETWORKS and INTRA_VPC. Use empty string to clear the
        field.

     --src-networks=[SRC_NETWORKS,...]
        The source VPC networks to match for this rule. It can only be
        specified when --src-network-type is VPC_NETWORKS. It applies to
        ingress rules. It accepts full or partial URLs.

     --src-region-codes=[SOURCE_REGION_CODES,...]
        Source Region Code to match for this rule. Can only be specified if
        DIRECTION is ingress. Cannot be specified when the source network
        context is NON_INTERNET, VPC_NETWORK or INTRA_VPC.

     --src-secure-tags=[SOURCE_SECURE_TAGS,...]
        A list of instance secure tags indicating the set of instances on the
        network to which the rule applies if all other fields match. Either
        --src-ip-ranges or --src-secure-tags must be specified for ingress
        traffic. If both --src-ip-ranges and --src-secure-tags are specified,
        an inbound connection is allowed if either the range of the source
        matches --src-ip-ranges or the tag of the source matches
        --src-secure-tags. Secure Tags can be assigned to instances during
        instance creation.

     --src-threat-intelligence=[SOURCE_THREAT_INTELLIGENCE_LISTS,...]
        Source Threat Intelligence lists to match for this rule. Can only be
        specified if DIRECTION is ingress. Cannot be specified when the source
        network context is NON_INTERNET, VPC_NETWORK or INTRA_VPC. The
        available lists can be found here:
        https://cloud.google.com/vpc/docs/firewall-policies-rule-details#threat-intelligence-fw-policy.

     --target-resources=[TARGET_RESOURCES,...]
        List of URLs of target resources to which the rule is applied.

     --target-secure-tags=[TARGET_SECURE_TAGS,...]
        An optional, list of target secure tags with a name of the format
        tagValues/ or full namespaced name

     --target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]
        List of target service accounts for the rule.

     --[no-]tls-inspect
        Use this flag to indicate whether TLS traffic should be inspected using
        the TLS inspection policy when the security profile group is applied.
        Default: no TLS inspection. Use --tls-inspect to enable and
        --no-tls-inspect to disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-policies rules create

        $ gcloud beta compute firewall-policies rules create
```

### gcloud compute firewall-policies rules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute firewall-policies rules delete - deletes a Compute Engine
        organization firewall policy rule

SYNOPSIS
    gcloud compute firewall-policies rules delete PRIORITY
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute firewall-policies rules delete is used to delete
    organization firewall policy rules.

EXAMPLES
    To delete a rule with priority ``PRIORITY_ID" in an organization firewall policy
    with ID ``FIREWALL_POLICY_ID", run:

        $ gcloud compute firewall-policies rules delete PRIORITY_ID \
            --firewall-policy=FIREWALL_POLICY_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the firewall policy rule to delete.

REQUIRED FLAGS
     --firewall-policy=FIREWALL_POLICY
        Short name of the firewall policy into which the rule should be
        deleted.

OPTIONAL FLAGS
     --organization=ORGANIZATION
        Organization which the organization firewall policy belongs to. Must be
        set if FIREWALL_POLICY is short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-policies rules delete

        $ gcloud beta compute firewall-policies rules delete
```

### gcloud compute firewall-policies rules describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute firewall-policies rules describe - describes a Compute
        Engine organization firewall policy rule

SYNOPSIS
    gcloud compute firewall-policies rules describe PRIORITY
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute firewall-policies rules describe is used to describe
    organization firewall policy rules.

EXAMPLES
    To describe a rule with priority ``PRIORITY_ID" in an organization firewall policy
    with ID ``FIREWALL_POLICY_ID", run:

        $ gcloud compute firewall-policies rules describe PRIORITY_ID \
            --firewall-policy=FIREWALL_POLICY_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the firewall policy rule to describe.

REQUIRED FLAGS
     --firewall-policy=FIREWALL_POLICY
        Short name of the firewall policy into which the rule should be
        described.

OPTIONAL FLAGS
     --organization=ORGANIZATION
        Organization which the organization firewall policy belongs to. Must be
        set if FIREWALL_POLICY is short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-policies rules describe

        $ gcloud beta compute firewall-policies rules describe
```

### gcloud compute firewall-policies rules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute firewall-policies rules update - updates a Compute Engine
        firewall policy rule

SYNOPSIS
    gcloud compute firewall-policies rules update PRIORITY
        --firewall-policy=FIREWALL_POLICY [--action=ACTION]
        [--description=DESCRIPTION]
        [--dest-address-groups=[DEST_ADDRESS_GROUPS,...]]
        [--dest-fqdns=[DEST_FQDNS,...]] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--dest-network-context=DEST_NETWORK_CONTEXT]
        [--dest-region-codes=[DEST_REGION_CODES,...]]
        [--dest-threat-intelligence=[DEST_THREAT_INTELLIGENCE_LISTS,...]]
        [--direction=DIRECTION] [--[no-]disabled] [--[no-]enable-logging]
        [--layer4-configs=[LAYER4_CONFIG,...]] [--new-priority=NEW_PRIORITY]
        [--organization=ORGANIZATION]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-address-groups=[SOURCE_ADDRESS_GROUPS,...]]
        [--src-fqdns=[SOURCE_FQDNS,...]] [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--src-network-context=SRC_NETWORK_CONTEXT]
        [--src-networks=[SRC_NETWORKS,...]]
        [--src-region-codes=[SOURCE_REGION_CODES,...]]
        [--src-secure-tags=[SOURCE_SECURE_TAGS,...]]
        [--src-threat-intelligence=[SOURCE_THREAT_INTELLIGENCE_LISTS,...]]
        [--target-resources=[TARGET_RESOURCES,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--[no-]tls-inspect] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute firewall-policies rules update is used to update
    organization firewall policy rules.

EXAMPLES
    To update a rule with priority ``PRIORITY_ID" in an organization firewall policy
    with ID ``FIREWALL_POLICY_ID" to change the action to ``allow" and description to
    ``new-example-rule", run:

        $ gcloud compute firewall-policies rules update PRIORITY_ID \
            --firewall-policy=FIREWALL_POLICY_ID --action=allow \
            --description=new-example-rule \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the firewall policy rule to update.

REQUIRED FLAGS
     --firewall-policy=FIREWALL_POLICY
        Short name of the firewall policy into which the rule should be
        updated.

OPTIONAL FLAGS
     --action=ACTION
        Action to take if the request matches the match condition. ACTION must
        be one of: allow, deny, goto_next, apply_security_profile_group.

     --description=DESCRIPTION
        An optional, textual description for the rule.

     --dest-address-groups=[DEST_ADDRESS_GROUPS,...]
        Destination address groups to match for this rule. Can only be
        specified if DIRECTION is egress.

     --dest-fqdns=[DEST_FQDNS,...]
        Destination FQDNs to match for this rule. Can only be specified if
        DIRECTION is egress.

     --dest-ip-ranges=[DEST_IP_RANGE,...]
        Destination IP ranges to match for this rule.

     --dest-network-context=DEST_NETWORK_CONTEXT
        Use this flag to indicate that the rule should match internet or
        non-internet traffic. It applies to destination traffic for egress
        rules. Valid values are INTERNET and NON_INTERNET. Use empty string to
        clear the field.

     --dest-region-codes=[DEST_REGION_CODES,...]
        Destination Region Code to match for this rule. Can only be specified
        if DIRECTION is egress. Cannot be specified when the source network
        context is NON_INTERNET.

     --dest-threat-intelligence=[DEST_THREAT_INTELLIGENCE_LISTS,...]
        Destination Threat Intelligence lists to match for this rule. Can only
        be specified if DIRECTION is egress. Cannot be specified when source
        network context is NON_INTERNET. The available lists can be found here:
        https://cloud.google.com/vpc/docs/firewall-policies-rule-details#threat-intelligence-fw-policy.

     --direction=DIRECTION
        Direction of the traffic the rule is applied. The default is to apply
        on incoming traffic. DIRECTION must be one of: INGRESS, EGRESS.

     --[no-]disabled
        Use this flag to disable the rule. Disabled rules will not affect
        traffic. Use --disabled to disable and --no-disabled to enable.

     --[no-]enable-logging
        Use this flag to enable logging of connections that allowed or denied
        by this rule. Use --enable-logging to enable and --no-enable-logging to
        disable.

     --layer4-configs=[LAYER4_CONFIG,...]
        Comma-separated list of destination protocols and optional ports or
        port ranges to which the firewall rule applies (for example,
        tcp:80,tcp:443,udp:8080-8090). Each element in the list must specify a
        supported protocol (such as tcp, udp, sctp, or icmp), optionally
        followed by a colon and a specific destination port or continuous range
        of ports. If a protocol is specified without an explicit port or range,
        the rule applies to all ports for that protocol.

     --new-priority=NEW_PRIORITY
        New priority for the rule to update. Valid in [0, 65535].

     --organization=ORGANIZATION
        Organization which the organization firewall policy belongs to. Must be
        set if FIREWALL_POLICY is short name.

     --security-profile-group=SECURITY_PROFILE_GROUP
        An org-based security profile group to be used with
        apply_security_profile_group action. Allowed formats are: a)
        http(s)://<namespace>/<api>/organizations/<org_id>/locations/global/securityProfileGroups/<profile>
        b)
        (//)<namespace>/organizations/<org_id>/locations/global/securityProfileGroups/<profile>
        c) <profile>. In case "c" gcloud CLI will create a reference matching
        format "a", but to make it work
        CLOUDSDK_API_ENDPOINT_OVERRIDES_NETWORKSECURITY property must be set.
        In order to set this property, please run the command gcloud config set
        api_endpoint_overrides/networksecurity https://<namespace>/.

     --src-address-groups=[SOURCE_ADDRESS_GROUPS,...]
        Source address groups to match for this rule. Can only be specified if
        DIRECTION is ingress.

     --src-fqdns=[SOURCE_FQDNS,...]
        Source FQDNs to match for this rule. Can only be specified if DIRECTION
        is ingress.

     --src-ip-ranges=[SRC_IP_RANGE,...]
        Source IP ranges to match for this rule.

     --src-network-context=SRC_NETWORK_CONTEXT
        Use this flag to indicate that the rule should match internet,
        non-internet traffic or traffic coming from the network specified by
        --src-network. It applies to ingress rules. Valid values are INTERNET,
        NON_INTERNET, VPC_NETWORKS and INTRA_VPC. Use empty string to clear the
        field.

     --src-networks=[SRC_NETWORKS,...]
        The source VPC networks to match for this rule. It can only be
        specified when --src-network-type is VPC_NETWORKS. It applies to
        ingress rules. It accepts full or partial URLs.

     --src-region-codes=[SOURCE_REGION_CODES,...]
        Source Region Code to match for this rule. Can only be specified if
        DIRECTION is ingress. Cannot be specified when the source network
        context is NON_INTERNET, VPC_NETWORK or INTRA_VPC.

     --src-secure-tags=[SOURCE_SECURE_TAGS,...]
        A list of instance secure tags indicating the set of instances on the
        network to which the rule applies if all other fields match. Either
        --src-ip-ranges or --src-secure-tags must be specified for ingress
        traffic. If both --src-ip-ranges and --src-secure-tags are specified,
        an inbound connection is allowed if either the range of the source
        matches --src-ip-ranges or the tag of the source matches
        --src-secure-tags. Secure Tags can be assigned to instances during
        instance creation.

     --src-threat-intelligence=[SOURCE_THREAT_INTELLIGENCE_LISTS,...]
        Source Threat Intelligence lists to match for this rule. Can only be
        specified if DIRECTION is ingress. Cannot be specified when the source
        network context is NON_INTERNET, VPC_NETWORK or INTRA_VPC. The
        available lists can be found here:
        https://cloud.google.com/vpc/docs/firewall-policies-rule-details#threat-intelligence-fw-policy.

     --target-resources=[TARGET_RESOURCES,...]
        List of URLs of target resources to which the rule is applied.

     --target-secure-tags=[TARGET_SECURE_TAGS,...]
        An optional, list of target secure tags with a name of the format
        tagValues/ or full namespaced name

     --target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]
        List of target service accounts for the rule.

     --[no-]tls-inspect
        Use this flag to indicate whether TLS traffic should be inspected using
        the TLS inspection policy when the security profile group is applied.
        Default: no TLS inspection. Use --tls-inspect to enable and
        --no-tls-inspect to disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-policies rules update

        $ gcloud beta compute firewall-policies rules update
```

### gcloud beta compute firewall-policies rules create

```text
NAME
    gcloud beta compute firewall-policies rules create - creates a Compute
        Engine firewall policy rule

SYNOPSIS
    gcloud beta compute firewall-policies rules create PRIORITY --action=ACTION
        --firewall-policy=FIREWALL_POLICY --layer4-configs=[LAYER4_CONFIG,...]
        [--description=DESCRIPTION]
        [--dest-address-groups=[DEST_ADDRESS_GROUPS,...]]
        [--dest-fqdns=[DEST_FQDNS,...]] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--dest-network-context=DEST_NETWORK_CONTEXT]
        [--dest-network-type=DEST_NETWORK_TYPE]
        [--dest-region-codes=[DEST_REGION_CODES,...]]
        [--dest-threat-intelligence=[DEST_THREAT_INTELLIGENCE_LISTS,...]]
        [--direction=DIRECTION] [--[no-]disabled] [--[no-]enable-logging]
        [--organization=ORGANIZATION]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-address-groups=[SOURCE_ADDRESS_GROUPS,...]]
        [--src-fqdns=[SOURCE_FQDNS,...]] [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--src-network-context=SRC_NETWORK_CONTEXT]
        [--src-network-type=SRC_NETWORK_TYPE]
        [--src-networks=[SRC_NETWORKS,...]]
        [--src-region-codes=[SOURCE_REGION_CODES,...]]
        [--src-secure-tags=[SOURCE_SECURE_TAGS,...]]
        [--src-threat-intelligence=[SOURCE_THREAT_INTELLIGENCE_LISTS,...]]
        [--target-resources=[TARGET_RESOURCES,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--[no-]tls-inspect] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute firewall-policies rules delete

```text
NAME
    gcloud beta compute firewall-policies rules delete - deletes a Compute
        Engine organization firewall policy rule

SYNOPSIS
    gcloud beta compute firewall-policies rules delete PRIORITY
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute firewall-policies rules describe

```text
NAME
    gcloud beta compute firewall-policies rules describe - describes a Compute
        Engine organization firewall policy rule

SYNOPSIS
    gcloud beta compute firewall-policies rules describe PRIORITY
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute firewall-policies rules update

```text
NAME
    gcloud beta compute firewall-policies rules update - updates a Compute
        Engine firewall policy rule

SYNOPSIS
    gcloud beta compute firewall-policies rules update PRIORITY
        --firewall-policy=FIREWALL_POLICY [--action=ACTION]
        [--description=DESCRIPTION]
        [--dest-address-groups=[DEST_ADDRESS_GROUPS,...]]
        [--dest-fqdns=[DEST_FQDNS,...]] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--dest-network-context=DEST_NETWORK_CONTEXT]
        [--dest-network-type=DEST_NETWORK_TYPE]
        [--dest-region-codes=[DEST_REGION_CODES,...]]
        [--dest-threat-intelligence=[DEST_THREAT_INTELLIGENCE_LISTS,...]]
        [--direction=DIRECTION] [--[no-]disabled] [--[no-]enable-logging]
        [--layer4-configs=[LAYER4_CONFIG,...]] [--new-priority=NEW_PRIORITY]
        [--organization=ORGANIZATION]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-address-groups=[SOURCE_ADDRESS_GROUPS,...]]
        [--src-fqdns=[SOURCE_FQDNS,...]] [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--src-network-context=SRC_NETWORK_CONTEXT]
        [--src-network-type=SRC_NETWORK_TYPE]
        [--src-networks=[SRC_NETWORKS,...]]
        [--src-region-codes=[SOURCE_REGION_CODES,...]]
        [--src-secure-tags=[SOURCE_SECURE_TAGS,...]]
        [--src-threat-intelligence=[SOURCE_THREAT_INTELLIGENCE_LISTS,...]]
        [--target-resources=[TARGET_RESOURCES,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--[no-]tls-inspect] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies rules create

```text
NAME
    gcloud alpha compute firewall-policies rules create - creates a Compute
        Engine firewall policy rule

SYNOPSIS
    gcloud alpha compute firewall-policies rules create PRIORITY
        --action=ACTION --firewall-policy=FIREWALL_POLICY
        --layer4-configs=[LAYER4_CONFIG,...] [--description=DESCRIPTION]
        [--dest-address-groups=[DEST_ADDRESS_GROUPS,...]]
        [--dest-fqdns=[DEST_FQDNS,...]] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--dest-network-context=DEST_NETWORK_CONTEXT]
        [--dest-network-type=DEST_NETWORK_TYPE]
        [--dest-region-codes=[DEST_REGION_CODES,...]]
        [--dest-threat-intelligence=[DEST_THREAT_INTELLIGENCE_LISTS,...]]
        [--direction=DIRECTION] [--[no-]disabled] [--[no-]enable-logging]
        [--organization=ORGANIZATION]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-address-groups=[SOURCE_ADDRESS_GROUPS,...]]
        [--src-fqdns=[SOURCE_FQDNS,...]] [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--src-network-context=SRC_NETWORK_CONTEXT]
        [--src-network-type=SRC_NETWORK_TYPE]
        [--src-networks=[SRC_NETWORKS,...]]
        [--src-region-codes=[SOURCE_REGION_CODES,...]]
        [--src-secure-tags=[SOURCE_SECURE_TAGS,...]]
        [--src-threat-intelligence=[SOURCE_THREAT_INTELLIGENCE_LISTS,...]]
        [--target-resources=[TARGET_RESOURCES,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--[no-]tls-inspect] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies rules delete

```text
NAME
    gcloud alpha compute firewall-policies rules delete - deletes a Compute
        Engine organization firewall policy rule

SYNOPSIS
    gcloud alpha compute firewall-policies rules delete PRIORITY
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies rules describe

```text
NAME
    gcloud alpha compute firewall-policies rules describe - describes a Compute
        Engine organization firewall policy rule

SYNOPSIS
    gcloud alpha compute firewall-policies rules describe PRIORITY
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies rules update

```text
NAME
    gcloud alpha compute firewall-policies rules update - updates a Compute
        Engine firewall policy rule

SYNOPSIS
    gcloud alpha compute firewall-policies rules update PRIORITY
        --firewall-policy=FIREWALL_POLICY [--action=ACTION]
        [--description=DESCRIPTION]
        [--dest-address-groups=[DEST_ADDRESS_GROUPS,...]]
        [--dest-fqdns=[DEST_FQDNS,...]] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--dest-network-context=DEST_NETWORK_CONTEXT]
        [--dest-network-type=DEST_NETWORK_TYPE]
        [--dest-region-codes=[DEST_REGION_CODES,...]]
        [--dest-threat-intelligence=[DEST_THREAT_INTELLIGENCE_LISTS,...]]
        [--direction=DIRECTION] [--[no-]disabled] [--[no-]enable-logging]
        [--layer4-configs=[LAYER4_CONFIG,...]] [--new-priority=NEW_PRIORITY]
        [--organization=ORGANIZATION]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-address-groups=[SOURCE_ADDRESS_GROUPS,...]]
        [--src-fqdns=[SOURCE_FQDNS,...]] [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--src-network-context=SRC_NETWORK_CONTEXT]
        [--src-network-type=SRC_NETWORK_TYPE]
        [--src-networks=[SRC_NETWORKS,...]]
        [--src-region-codes=[SOURCE_REGION_CODES,...]]
        [--src-secure-tags=[SOURCE_SECURE_TAGS,...]]
        [--src-threat-intelligence=[SOURCE_THREAT_INTELLIGENCE_LISTS,...]]
        [--target-resources=[TARGET_RESOURCES,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--[no-]tls-inspect] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute firewall-policies rules create` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the firewall policy rule to create. |
| `gcloud compute firewall-policies rules create` | `--action=ACTION` | REQUIRED FLAGS | Action to take if the request matches the match condition. |
| `gcloud compute firewall-policies rules create` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Short name of the firewall policy into which the rule should be inserted. |
| `gcloud compute firewall-policies rules create` | `--layer4-configs=[LAYER4_CONFIG,...]` | REQUIRED FLAGS | Comma-separated list of destination protocols and optional ports or port ranges to which the firewall rule applies (for example, tcp:80,tcp:443,udp:8080-8090). |
| `gcloud compute firewall-policies rules create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the rule. |
| `gcloud compute firewall-policies rules create` | `--dest-address-groups=[DEST_ADDRESS_GROUPS,...]` | OPTIONAL FLAGS | Destination address groups to match for this rule. |
| `gcloud compute firewall-policies rules create` | `--dest-fqdns=[DEST_FQDNS,...]` | OPTIONAL FLAGS | Destination FQDNs to match for this rule. |
| `gcloud compute firewall-policies rules create` | `--dest-ip-ranges=[DEST_IP_RANGE,...]` | OPTIONAL FLAGS | Destination IP ranges to match for this rule. |
| `gcloud compute firewall-policies rules create` | `--dest-network-context=DEST_NETWORK_CONTEXT` | OPTIONAL FLAGS | Use this flag to indicate that the rule should match internet or non-internet traffic. |
| `gcloud compute firewall-policies rules create` | `--dest-region-codes=[DEST_REGION_CODES,...]` | OPTIONAL FLAGS | Destination Region Code to match for this rule. |
| `gcloud compute firewall-policies rules create` | `--dest-threat-intelligence=[DEST_THREAT_INTELLIGENCE_LISTS,...]` | OPTIONAL FLAGS | Destination Threat Intelligence lists to match for this rule. |
| `gcloud compute firewall-policies rules create` | `--direction=DIRECTION` | OPTIONAL FLAGS | Direction of the traffic the rule is applied. |
| `gcloud compute firewall-policies rules create` | `--[no-]disabled` | OPTIONAL FLAGS | Use this flag to disable the rule. |
| `gcloud compute firewall-policies rules create` | `--[no-]enable-logging` | OPTIONAL FLAGS | Use this flag to enable logging of connections that allowed or denied by this rule. |
| `gcloud compute firewall-policies rules create` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization firewall policy belongs to. |
| `gcloud compute firewall-policies rules create` | `--security-profile-group=SECURITY_PROFILE_GROUP` | OPTIONAL FLAGS | An org-based security profile group to be used with apply\_security\_profile\_group action. |
| `gcloud compute firewall-policies rules create` | `--src-address-groups=[SOURCE_ADDRESS_GROUPS,...]` | OPTIONAL FLAGS | Source address groups to match for this rule. |
| `gcloud compute firewall-policies rules create` | `--src-fqdns=[SOURCE_FQDNS,...]` | OPTIONAL FLAGS | Source FQDNs to match for this rule. |
| `gcloud compute firewall-policies rules create` | `--src-ip-ranges=[SRC_IP_RANGE,...]` | OPTIONAL FLAGS | Source IP ranges to match for this rule. |
| `gcloud compute firewall-policies rules create` | `--src-network-context=SRC_NETWORK_CONTEXT` | OPTIONAL FLAGS | Use this flag to indicate that the rule should match internet, non-internet traffic or traffic coming from the network specified by --src-network. |
| `gcloud compute firewall-policies rules create` | `--src-networks=[SRC_NETWORKS,...]` | OPTIONAL FLAGS | The source VPC networks to match for this rule. |
| `gcloud compute firewall-policies rules create` | `--src-region-codes=[SOURCE_REGION_CODES,...]` | OPTIONAL FLAGS | Source Region Code to match for this rule. |
| `gcloud compute firewall-policies rules create` | `--src-secure-tags=[SOURCE_SECURE_TAGS,...]` | OPTIONAL FLAGS | A list of instance secure tags indicating the set of instances on the network to which the rule applies if all other fields match. |
| `gcloud compute firewall-policies rules create` | `--src-threat-intelligence=[SOURCE_THREAT_INTELLIGENCE_LISTS,...]` | OPTIONAL FLAGS | Source Threat Intelligence lists to match for this rule. |
| `gcloud compute firewall-policies rules create` | `--target-resources=[TARGET_RESOURCES,...]` | OPTIONAL FLAGS | List of URLs of target resources to which the rule is applied. |
| `gcloud compute firewall-policies rules create` | `--target-secure-tags=[TARGET_SECURE_TAGS,...]` | OPTIONAL FLAGS | An optional, list of target secure tags with a name of the format tagValues/ or full namespaced name |
| `gcloud compute firewall-policies rules create` | `--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]` | OPTIONAL FLAGS | List of target service accounts for the rule. |
| `gcloud compute firewall-policies rules create` | `--[no-]tls-inspect` | OPTIONAL FLAGS | Use this flag to indicate whether TLS traffic should be inspected using the TLS inspection policy when the security profile group is applied. |
| `gcloud compute firewall-policies rules delete` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the firewall policy rule to delete. |
| `gcloud compute firewall-policies rules delete` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Short name of the firewall policy into which the rule should be deleted. |
| `gcloud compute firewall-policies rules delete` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization firewall policy belongs to. |
| `gcloud compute firewall-policies rules describe` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the firewall policy rule to describe. |
| `gcloud compute firewall-policies rules describe` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Short name of the firewall policy into which the rule should be described. |
| `gcloud compute firewall-policies rules describe` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization firewall policy belongs to. |
| `gcloud compute firewall-policies rules update` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the firewall policy rule to update. |
| `gcloud compute firewall-policies rules update` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Short name of the firewall policy into which the rule should be updated. |
| `gcloud compute firewall-policies rules update` | `--action=ACTION` | OPTIONAL FLAGS | Action to take if the request matches the match condition. |
| `gcloud compute firewall-policies rules update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the rule. |
| `gcloud compute firewall-policies rules update` | `--dest-address-groups=[DEST_ADDRESS_GROUPS,...]` | OPTIONAL FLAGS | Destination address groups to match for this rule. |
| `gcloud compute firewall-policies rules update` | `--dest-fqdns=[DEST_FQDNS,...]` | OPTIONAL FLAGS | Destination FQDNs to match for this rule. |
| `gcloud compute firewall-policies rules update` | `--dest-ip-ranges=[DEST_IP_RANGE,...]` | OPTIONAL FLAGS | Destination IP ranges to match for this rule. |
| `gcloud compute firewall-policies rules update` | `--dest-network-context=DEST_NETWORK_CONTEXT` | OPTIONAL FLAGS | Use this flag to indicate that the rule should match internet or non-internet traffic. |
| `gcloud compute firewall-policies rules update` | `--dest-region-codes=[DEST_REGION_CODES,...]` | OPTIONAL FLAGS | Destination Region Code to match for this rule. |
| `gcloud compute firewall-policies rules update` | `--dest-threat-intelligence=[DEST_THREAT_INTELLIGENCE_LISTS,...]` | OPTIONAL FLAGS | Destination Threat Intelligence lists to match for this rule. |
| `gcloud compute firewall-policies rules update` | `--direction=DIRECTION` | OPTIONAL FLAGS | Direction of the traffic the rule is applied. |
| `gcloud compute firewall-policies rules update` | `--[no-]disabled` | OPTIONAL FLAGS | Use this flag to disable the rule. |
| `gcloud compute firewall-policies rules update` | `--[no-]enable-logging` | OPTIONAL FLAGS | Use this flag to enable logging of connections that allowed or denied by this rule. |
| `gcloud compute firewall-policies rules update` | `--layer4-configs=[LAYER4_CONFIG,...]` | OPTIONAL FLAGS | Comma-separated list of destination protocols and optional ports or port ranges to which the firewall rule applies (for example, tcp:80,tcp:443,udp:8080-8090). |
| `gcloud compute firewall-policies rules update` | `--new-priority=NEW_PRIORITY` | OPTIONAL FLAGS | New priority for the rule to update. |
| `gcloud compute firewall-policies rules update` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization firewall policy belongs to. |
| `gcloud compute firewall-policies rules update` | `--security-profile-group=SECURITY_PROFILE_GROUP` | OPTIONAL FLAGS | An org-based security profile group to be used with apply\_security\_profile\_group action. |
| `gcloud compute firewall-policies rules update` | `--src-address-groups=[SOURCE_ADDRESS_GROUPS,...]` | OPTIONAL FLAGS | Source address groups to match for this rule. |
| `gcloud compute firewall-policies rules update` | `--src-fqdns=[SOURCE_FQDNS,...]` | OPTIONAL FLAGS | Source FQDNs to match for this rule. |
| `gcloud compute firewall-policies rules update` | `--src-ip-ranges=[SRC_IP_RANGE,...]` | OPTIONAL FLAGS | Source IP ranges to match for this rule. |
| `gcloud compute firewall-policies rules update` | `--src-network-context=SRC_NETWORK_CONTEXT` | OPTIONAL FLAGS | Use this flag to indicate that the rule should match internet, non-internet traffic or traffic coming from the network specified by --src-network. |
| `gcloud compute firewall-policies rules update` | `--src-networks=[SRC_NETWORKS,...]` | OPTIONAL FLAGS | The source VPC networks to match for this rule. |
| `gcloud compute firewall-policies rules update` | `--src-region-codes=[SOURCE_REGION_CODES,...]` | OPTIONAL FLAGS | Source Region Code to match for this rule. |
| `gcloud compute firewall-policies rules update` | `--src-secure-tags=[SOURCE_SECURE_TAGS,...]` | OPTIONAL FLAGS | A list of instance secure tags indicating the set of instances on the network to which the rule applies if all other fields match. |
| `gcloud compute firewall-policies rules update` | `--src-threat-intelligence=[SOURCE_THREAT_INTELLIGENCE_LISTS,...]` | OPTIONAL FLAGS | Source Threat Intelligence lists to match for this rule. |
| `gcloud compute firewall-policies rules update` | `--target-resources=[TARGET_RESOURCES,...]` | OPTIONAL FLAGS | List of URLs of target resources to which the rule is applied. |
| `gcloud compute firewall-policies rules update` | `--target-secure-tags=[TARGET_SECURE_TAGS,...]` | OPTIONAL FLAGS | An optional, list of target secure tags with a name of the format tagValues/ or full namespaced name |
| `gcloud compute firewall-policies rules update` | `--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]` | OPTIONAL FLAGS | List of target service accounts for the rule. |
| `gcloud compute firewall-policies rules update` | `--[no-]tls-inspect` | OPTIONAL FLAGS | Use this flag to indicate whether TLS traffic should be inspected using the TLS inspection policy when the security profile group is applied. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`), also in their descriptions.
- Corrected from the official docs: the `create` example in `gcloud help` omits `--layer4-configs`, which the SYNOPSIS requires. The example here passes `--layer4-configs=LAYER4_CONFIG` as a placeholder (not a value such as `all`, which would allow every protocol and port with `--action=allow`): replace it with the protocols and ports you intend, and also restrict the source and target flags (for example `--src-ip-ranges`, `--target-resources`) before running it.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (the help text above is verbatim): the `--src-networks` description says it "can only be specified when --src-network-type is VPC_NETWORKS", but `--src-network-type` is not in the GA SYNOPSIS (it appears only in the alpha and beta SYNOPSIS; checked with gcloud 593.0.0, which rejected it on the GA command: "--src-network-type flag is available in one or more alternate release tracks"). In GA, the flag whose valid values include `VPC_NETWORKS` is `--src-network-context`, so pass `--src-network-context=VPC_NETWORKS` with `--src-networks`.
- Corrected from the official docs (required flag): the `gcloud compute firewall-policies rules create` example in `gcloud help` omits `--layer4-configs`, which the SYNOPSIS requires (checked with gcloud 593.0.0: "argument --layer4-configs: Must be specified."); the example here adds `--layer4-configs=LAYER4_CONFIG` (a placeholder, see the Corrected line above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
