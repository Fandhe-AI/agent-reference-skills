---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/mirroring-rules
---

# gcloud compute network-firewall-policies mirroring-rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute network-firewall-policies mirroring-rules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-firewall-policies mirroring-rules create - creates a
        Compute Engine network firewall policy packet mirroring rule

SYNOPSIS
    gcloud compute network-firewall-policies mirroring-rules create PRIORITY
        --action=ACTION --firewall-policy=FIREWALL_POLICY
        --global-firewall-policy --layer4-configs=[LAYER4_CONFIG,...]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--direction=DIRECTION] [--[no-]disabled]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-firewall-policies mirroring-rules create is used to
    create network firewall policy packet mirroring rules.

EXAMPLES
    To create a rule with priority PRIORITY_ID in a global network firewall policy with
    name FIREWALL_POLICY_ID and description example rule, run:

        $ gcloud compute network-firewall-policies mirroring-rules create \
          PRIORITY_ID --firewall-policy=FIREWALL_POLICY_ID --action=do_not_mirror \
          --description="example rule" --global-firewall-policy \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the rule to be inserted. Valid in [0, 2147483547].

REQUIRED FLAGS
     --action=ACTION
        Action to take if the request matches the match condition. ACTION must
        be one of: mirror, do_not_mirror, goto_next.

     --firewall-policy=FIREWALL_POLICY
        Name of the existing network firewall policy where the new mirroring
        rule is created (for example, my-policy). This flag requires a single
        text string identifying the target policy and does not accept a list,
        map, configuration object, or file path.

     --global-firewall-policy
        Indicate that the targeted network firewall policy operates at the
        global scope. When specified, this flag directs the command to create
        the mirroring rule within the global network firewall policy specified
        by --firewall-policy.

     --layer4-configs=[LAYER4_CONFIG,...]
        Comma-separated list of destination protocols and optional port ranges
        to which the firewall rule applies. Each entry specifies a network
        protocol (such as tcp, udp, or icmp) and an optional port or continuous
        port range separated by a colon (for example,
        tcp:80,udp,sctp:1000-2000).

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the rule.

     --dest-ip-ranges=[DEST_IP_RANGE,...]
        Destination IP ranges to match for this rule.

     --direction=DIRECTION
        Direction of the traffic the rule is applied. The default is to apply
        on incoming traffic. DIRECTION must be one of: INGRESS, EGRESS.

     --[no-]disabled
        Use this flag to disable the rule. Disabled rules will not affect
        traffic. Use --disabled to enable and --no-disabled to disable.

     --security-profile-group=SECURITY_PROFILE_GROUP
        Relative resource name or full URL of the security profile group to be
        used with the mirror action. This flag specifies the threat inspection
        or packet mirroring configuration that processes the mirrored traffic
        (for example,
        organizations/123456789/locations/global/securityProfileGroups/my-profile-group
        or
        //networksecurity.googleapis.com/organizations/123456789/locations/global/securityProfileGroups/my-profile-group).

     --src-ip-ranges=[SRC_IP_RANGE,...]
        A list of IP address blocks that are allowed to make inbound
        connections that match the firewall rule to the instances on the
        network. The IP address blocks must be specified in CIDR format:
        http://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing.Either
        --src-ip-ranges or --src-secure-tags must be specified for INGRESS
        traffic. If both --src-ip-ranges and --src-secure-tags are specified,
        the rule matches if either the range of the source matches
        --src-ip-ranges or the secure tag of the source matches
        --src-secure-tags.Multiple IP address blocks can be specified if they
        are separated by commas.

     --target-secure-tags=[TARGET_SECURE_TAGS,...]
        An optional, list of target secure tags with a name of the format
        tagValues/ or full namespaced name

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-firewall-policies mirroring-rules \
            create

        $ gcloud beta compute network-firewall-policies mirroring-rules \
            create
```

### gcloud compute network-firewall-policies mirroring-rules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-firewall-policies mirroring-rules delete - deletes a
        Compute Engine network firewall policy packet mirroirng rule

SYNOPSIS
    gcloud compute network-firewall-policies mirroring-rules delete PRIORITY
        --firewall-policy=FIREWALL_POLICY --global-firewall-policy
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-firewall-policies mirroring-rules delete is used to
    delete network firewall policy packet mirroring rules.

EXAMPLES
    To delete a rule with priority PRIORITY_ID in a global network firewall policy with
    name FIREWALL_POLICY_ID, run:

        $ gcloud compute network-firewall-policies mirroring-rules delete \
            PRIORITY_ID --firewall-policy=FIREWALL_POLICY_ID --global-firewall-policy \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the rule to be deleted. Valid in [0, 2147483547].

REQUIRED FLAGS
     --firewall-policy=FIREWALL_POLICY
        Name of the network firewall policy containing the mirroring rule to be
        deleted (for example, my-policy). This flag requires a single string
        value identifying the parent policy resource from which the target rule
        is removed.

     --global-firewall-policy
        Indicate that the target network firewall policy operates at the global
        scope. When specified, this flag directs the command to delete the
        mirroring rule from the global network firewall policy specified by
        --firewall-policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-firewall-policies mirroring-rules \
            delete

        $ gcloud beta compute network-firewall-policies mirroring-rules \
            delete
```

### gcloud compute network-firewall-policies mirroring-rules describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-firewall-policies mirroring-rules describe -
        describes a Compute Engine network firewall policy pakcet mirroring
        rule

SYNOPSIS
    gcloud compute network-firewall-policies mirroring-rules describe PRIORITY
        --firewall-policy=FIREWALL_POLICY --global-firewall-policy
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-firewall-policies mirroring-rules describe is used
    to describe network firewall policy packet mirroring rules.

EXAMPLES
    To describe a rule with priority PRIORITY_ID in a global network firewall policy
    with name FIREWALL_POLICY_ID, run:

        $ gcloud compute network-firewall-policies mirroring-rules \
            describe PRIORITY_ID --firewall-policy=FIREWALL_POLICY_ID --global-firewall-policy \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the rule to be described. Valid in [0, 2147483547].

REQUIRED FLAGS
     --firewall-policy=FIREWALL_POLICY
        Name of the network firewall policy containing the mirroring rule to
        describe (for example, policy-1). This parameter serves as the parent
        resource from which to retrieve the mirroring rule details and must
        match an existing global network firewall policy.

     --global-firewall-policy
        Indicate that the specified network firewall policy operates at the
        global scope. This required boolean flag takes no value and specifies
        that the targeted firewall policy is a global resource.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-firewall-policies mirroring-rules \
            describe

        $ gcloud beta compute network-firewall-policies mirroring-rules \
            describe
```

### gcloud compute network-firewall-policies mirroring-rules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-firewall-policies mirroring-rules update - updates a
        Compute Engine network firewall policy packet mirroring rule

SYNOPSIS
    gcloud compute network-firewall-policies mirroring-rules update PRIORITY
        --firewall-policy=FIREWALL_POLICY --global-firewall-policy
        [--action=ACTION] [--description=DESCRIPTION]
        [--dest-ip-ranges=[DEST_IP_RANGE,...]] [--direction=DIRECTION]
        [--[no-]disabled] [--layer4-configs=[LAYER4_CONFIG,...]]
        [--new-priority=NEW_PRIORITY]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-firewall-policies mirroring-rules update is used to
    update network firewall policy packet mirroring rules.

EXAMPLES
    To update a rule with priority PRIORITY_ID in a global network firewall policy with
    name FIREWALL_POLICY_ID to change the action to mirror and description to new
    example rule, run:

        $ gcloud compute network-firewall-policies mirroring-rules update \
            PRIORITY_ID --firewall-policy=FIREWALL_POLICY_ID --action=mirror \
            --description="new example rule" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     PRIORITY
        Priority of the rule to be updated. Valid in [0, 2147483547].

REQUIRED FLAGS
     --firewall-policy=FIREWALL_POLICY
        Name of the network firewall policy that contains the mirroring rule to
        be updated (for example, policy-1). This identifier specifies the
        parent policy as a single string value rather than a configuration
        file, map, or list.

     --global-firewall-policy
        Indicate that the specified network firewall policy operates at the
        global scope. This required boolean flag does not accept additional
        values, lists, or complex configuration structures, and specifies that
        the mirroring rule update applies to a global policy.

OPTIONAL FLAGS
     --action=ACTION
        Action to take if the request matches the match condition. ACTION must
        be one of: mirror, do_not_mirror, goto_next.

     --description=DESCRIPTION
        An optional, textual description for the rule.

     --dest-ip-ranges=[DEST_IP_RANGE,...]
        Destination IP ranges to match for this rule.

     --direction=DIRECTION
        Direction of the traffic the rule is applied. The default is to apply
        on incoming traffic. DIRECTION must be one of: INGRESS, EGRESS.

     --[no-]disabled
        Use this flag to disable the rule. Disabled rules will not affect
        traffic. Use --disabled to enable and --no-disabled to disable.

     --layer4-configs=[LAYER4_CONFIG,...]
        Comma-separated list of destination protocols and optional port ranges
        to which the mirroring rule applies. Each configuration entry must be
        formatted as PROTOCOL or PROTOCOL:PORT_RANGE, where PROTOCOL is a valid
        IP protocol (such as tcp, udp, or sctp). The PORT_RANGE can be an
        individual port (for example, 80) or a hyphenated continuous range of
        ports (for example, 8000-9000). If no port or port range is specified
        for a listed protocol, the rule applies to all ports associated with
        that protocol.

     --new-priority=NEW_PRIORITY
        New priority for the rule to update. Valid in [0, 65535].

     --security-profile-group=SECURITY_PROFILE_GROUP
        Resource URI of the security profile group to use with the mirror
        action. This flag accepts a partial or full resource path (for example,
        organizations/123456789/locations/global/securityProfileGroups/security-group-1
        or
        //networksecurity.googleapis.com/organizations/123456789/locations/global/securityProfileGroups/security-group-1)
        that defines the custom mirroring profile for mirroring matched
        traffic. Provide an empty string ("") to clear an existing security
        profile group.

     --src-ip-ranges=[SRC_IP_RANGE,...]
        A list of IP address blocks that are allowed to make inbound
        connections that match the firewall rule to the instances on the
        network. The IP address blocks must be specified in CIDR format:
        http://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing.Either
        --src-ip-ranges or --src-secure-tags must be specified for INGRESS
        traffic. If both --src-ip-ranges and --src-secure-tags are specified,
        the rule matches if either the range of the source matches
        --src-ip-ranges or the secure tag of the source matches
        --src-secure-tags.Multiple IP address blocks can be specified if they
        are separated by commas.

     --target-secure-tags=[TARGET_SECURE_TAGS,...]
        An optional, list of target secure tags with a name of the format
        tagValues/ or full namespaced name

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-firewall-policies mirroring-rules \
            update

        $ gcloud beta compute network-firewall-policies mirroring-rules \
            update
```

### gcloud beta compute network-firewall-policies mirroring-rules create

```text
NAME
    gcloud beta compute network-firewall-policies mirroring-rules create -
        creates a Compute Engine network firewall policy packet mirroring rule

SYNOPSIS
    gcloud beta compute network-firewall-policies mirroring-rules create
        PRIORITY --action=ACTION --firewall-policy=FIREWALL_POLICY
        --global-firewall-policy --layer4-configs=[LAYER4_CONFIG,...]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--direction=DIRECTION] [--[no-]disabled]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-firewall-policies mirroring-rules delete

```text
NAME
    gcloud beta compute network-firewall-policies mirroring-rules delete -
        deletes a Compute Engine network firewall policy packet mirroirng rule

SYNOPSIS
    gcloud beta compute network-firewall-policies mirroring-rules delete
        PRIORITY --firewall-policy=FIREWALL_POLICY --global-firewall-policy
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-firewall-policies mirroring-rules describe

```text
NAME
    gcloud beta compute network-firewall-policies mirroring-rules describe -
        describes a Compute Engine network firewall policy pakcet mirroring
        rule

SYNOPSIS
    gcloud beta compute network-firewall-policies mirroring-rules describe
        PRIORITY --firewall-policy=FIREWALL_POLICY --global-firewall-policy
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-firewall-policies mirroring-rules update

```text
NAME
    gcloud beta compute network-firewall-policies mirroring-rules update -
        updates a Compute Engine network firewall policy packet mirroring rule

SYNOPSIS
    gcloud beta compute network-firewall-policies mirroring-rules update
        PRIORITY --firewall-policy=FIREWALL_POLICY --global-firewall-policy
        [--action=ACTION] [--description=DESCRIPTION]
        [--dest-ip-ranges=[DEST_IP_RANGE,...]] [--direction=DIRECTION]
        [--[no-]disabled] [--layer4-configs=[LAYER4_CONFIG,...]]
        [--new-priority=NEW_PRIORITY]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-firewall-policies mirroring-rules create

```text
NAME
    gcloud alpha compute network-firewall-policies mirroring-rules create -
        creates a Compute Engine network firewall policy packet mirroring rule

SYNOPSIS
    gcloud alpha compute network-firewall-policies mirroring-rules create
        PRIORITY --action=ACTION --firewall-policy=FIREWALL_POLICY
        --global-firewall-policy --layer4-configs=[LAYER4_CONFIG,...]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--direction=DIRECTION] [--[no-]disabled]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-firewall-policies mirroring-rules delete

```text
NAME
    gcloud alpha compute network-firewall-policies mirroring-rules delete -
        deletes a Compute Engine network firewall policy packet mirroirng rule

SYNOPSIS
    gcloud alpha compute network-firewall-policies mirroring-rules delete
        PRIORITY --firewall-policy=FIREWALL_POLICY --global-firewall-policy
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-firewall-policies mirroring-rules describe

```text
NAME
    gcloud alpha compute network-firewall-policies mirroring-rules describe -
        describes a Compute Engine network firewall policy pakcet mirroring
        rule

SYNOPSIS
    gcloud alpha compute network-firewall-policies mirroring-rules describe
        PRIORITY --firewall-policy=FIREWALL_POLICY --global-firewall-policy
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-firewall-policies mirroring-rules update

```text
NAME
    gcloud alpha compute network-firewall-policies mirroring-rules update -
        updates a Compute Engine network firewall policy packet mirroring rule

SYNOPSIS
    gcloud alpha compute network-firewall-policies mirroring-rules update
        PRIORITY --firewall-policy=FIREWALL_POLICY --global-firewall-policy
        [--action=ACTION] [--description=DESCRIPTION]
        [--dest-ip-ranges=[DEST_IP_RANGE,...]] [--direction=DIRECTION]
        [--[no-]disabled] [--layer4-configs=[LAYER4_CONFIG,...]]
        [--new-priority=NEW_PRIORITY]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute network-firewall-policies mirroring-rules create` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the rule to be inserted. |
| `gcloud compute network-firewall-policies mirroring-rules create` | `--action=ACTION` | REQUIRED FLAGS | Action to take if the request matches the match condition. |
| `gcloud compute network-firewall-policies mirroring-rules create` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Name of the existing network firewall policy where the new mirroring rule is created (for example, my-policy). |
| `gcloud compute network-firewall-policies mirroring-rules create` | `--global-firewall-policy` | REQUIRED FLAGS | Indicate that the targeted network firewall policy operates at the global scope. |
| `gcloud compute network-firewall-policies mirroring-rules create` | `--layer4-configs=[LAYER4_CONFIG,...]` | REQUIRED FLAGS | Comma-separated list of destination protocols and optional port ranges to which the firewall rule applies. |
| `gcloud compute network-firewall-policies mirroring-rules create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the rule. |
| `gcloud compute network-firewall-policies mirroring-rules create` | `--dest-ip-ranges=[DEST_IP_RANGE,...]` | OPTIONAL FLAGS | Destination IP ranges to match for this rule. |
| `gcloud compute network-firewall-policies mirroring-rules create` | `--direction=DIRECTION` | OPTIONAL FLAGS | Direction of the traffic the rule is applied. |
| `gcloud compute network-firewall-policies mirroring-rules create` | `--[no-]disabled` | OPTIONAL FLAGS | Use this flag to disable the rule. |
| `gcloud compute network-firewall-policies mirroring-rules create` | `--security-profile-group=SECURITY_PROFILE_GROUP` | OPTIONAL FLAGS | Relative resource name or full URL of the security profile group to be used with the mirror action. |
| `gcloud compute network-firewall-policies mirroring-rules create` | `--src-ip-ranges=[SRC_IP_RANGE,...]` | OPTIONAL FLAGS | A list of IP address blocks that are allowed to make inbound connections that match the firewall rule to the instances on the network. |
| `gcloud compute network-firewall-policies mirroring-rules create` | `--target-secure-tags=[TARGET_SECURE_TAGS,...]` | OPTIONAL FLAGS | An optional, list of target secure tags with a name of the format tagValues/ or full namespaced name |
| `gcloud compute network-firewall-policies mirroring-rules delete` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the rule to be deleted. |
| `gcloud compute network-firewall-policies mirroring-rules delete` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Name of the network firewall policy containing the mirroring rule to be deleted (for example, my-policy). |
| `gcloud compute network-firewall-policies mirroring-rules delete` | `--global-firewall-policy` | REQUIRED FLAGS | Indicate that the target network firewall policy operates at the global scope. |
| `gcloud compute network-firewall-policies mirroring-rules describe` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the rule to be described. |
| `gcloud compute network-firewall-policies mirroring-rules describe` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Name of the network firewall policy containing the mirroring rule to describe (for example, policy-1). |
| `gcloud compute network-firewall-policies mirroring-rules describe` | `--global-firewall-policy` | REQUIRED FLAGS | Indicate that the specified network firewall policy operates at the global scope. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the rule to be updated. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Name of the network firewall policy that contains the mirroring rule to be updated (for example, policy-1). |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--global-firewall-policy` | REQUIRED FLAGS | Indicate that the specified network firewall policy operates at the global scope. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--action=ACTION` | OPTIONAL FLAGS | Action to take if the request matches the match condition. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the rule. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--dest-ip-ranges=[DEST_IP_RANGE,...]` | OPTIONAL FLAGS | Destination IP ranges to match for this rule. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--direction=DIRECTION` | OPTIONAL FLAGS | Direction of the traffic the rule is applied. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--[no-]disabled` | OPTIONAL FLAGS | Use this flag to disable the rule. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--layer4-configs=[LAYER4_CONFIG,...]` | OPTIONAL FLAGS | Comma-separated list of destination protocols and optional port ranges to which the mirroring rule applies. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--new-priority=NEW_PRIORITY` | OPTIONAL FLAGS | New priority for the rule to update. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--security-profile-group=SECURITY_PROFILE_GROUP` | OPTIONAL FLAGS | Resource URI of the security profile group to use with the mirror action. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--src-ip-ranges=[SRC_IP_RANGE,...]` | OPTIONAL FLAGS | A list of IP address blocks that are allowed to make inbound connections that match the firewall rule to the instances on the network. |
| `gcloud compute network-firewall-policies mirroring-rules update` | `--target-secure-tags=[TARGET_SECURE_TAGS,...]` | OPTIONAL FLAGS | An optional, list of target secure tags with a name of the format tagValues/ or full namespaced name |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (the help text above is verbatim): the `--src-ip-ranges` description says "Either --src-ip-ranges or --src-secure-tags must be specified for INGRESS traffic", but `--src-secure-tags` is not in the SYNOPSIS of the GA `mirroring-rules create` / `update`; among the source flags, only `--src-ip-ranges` is available there. The `--[no-]disabled` description in `create` and `update` ends with "Use --disabled to enable and --no-disabled to disable", which reads the opposite of its first sentence ("Use this flag to disable the rule"): `--disabled` disables the rule (it no longer affects traffic), and `--no-disabled` enables it.
- Incomplete example: the `gcloud compute network-firewall-policies mirroring-rules create` example omits `--layer4-configs`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --layer4-configs: Must be specified."); the `gcloud compute network-firewall-policies mirroring-rules update` example omits `--global-firewall-policy`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --global-firewall-policy: Must be specified."). Add the required flag (see FLAGS on this page).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/mirroring-rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
