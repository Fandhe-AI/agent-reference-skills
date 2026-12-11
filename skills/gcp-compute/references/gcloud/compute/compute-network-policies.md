---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/network-policies
---

# gcloud compute network-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute network-policies associations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and passes `--network-policy=my-region-policy`, the policy its description names; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute network-policies associations create - create a new
        association between a network policy and a network

SYNOPSIS
    gcloud beta compute network-policies associations create --network=NETWORK
        --network-policy=NETWORK_POLICY [--name=NAME]
        [--network-policy-region=NETWORK_POLICY_REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To associate a network policy with name my-region-policy in region region-a
    to network my-network with an association named my-association, run:

        $ gcloud beta compute network-policies associations create \
            --network-policy=my-region-policy --network-policy-region=region-a \
            --network=my-network --name=my-association \
            --project=PROJECT_ID
```

### gcloud beta compute network-policies associations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute network-policies associations delete - delete an
        association between a network policy and a network

SYNOPSIS
    gcloud beta compute network-policies associations delete --name=NAME
        --network-policy=NETWORK_POLICY
        [--network-policy-region=NETWORK_POLICY_REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an association named my-association from a network policy with
    name my-policy in region region-a, run:

        $ gcloud beta compute network-policies associations delete \
            --network-policy=my-policy --name=my-association \
            --network-policy-region=region-a \
            --project=PROJECT_ID
```

### gcloud beta compute network-policies associations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute network-policies associations describe - describe an
        association between a network policy and a network

SYNOPSIS
    gcloud beta compute network-policies associations describe --name=NAME
        --network-policy=NETWORK_POLICY
        [--network-policy-region=NETWORK_POLICY_REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an association named my-association on a network policy with
    name my-policy in region region-a, run:

        $ gcloud beta compute network-policies associations describe \
            --network-policy=my-policy --name=my-association \
            --network-policy-region=region-a \
            --project=PROJECT_ID
```

### gcloud beta compute network-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute network-policies create - create a Compute Engine
        network policy

SYNOPSIS
    gcloud beta compute network-policies create NETWORK_POLICY
        [--description=DESCRIPTION] [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a regional network policy named my-region-policy under project
    with ID PROJECT_ID, in region my-region, run:

        $ gcloud beta compute network-policies create my-region-policy \
            --project=PROJECT_ID --region=my-region
```

### gcloud beta compute network-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute network-policies delete - delete a Compute Engine
        network policy

SYNOPSIS
    gcloud beta compute network-policies delete NETWORK_POLICY
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a network policy with name NETWORK_POLICY_ID, in region my-region, run:

        $ gcloud beta compute network-policies delete NETWORK_POLICY_ID \
            --region=my-region \
            --project=PROJECT_ID
```

### gcloud beta compute network-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_POLICY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute network-policies describe - describe a Compute Engine
        network policy

SYNOPSIS
    gcloud beta compute network-policies describe NETWORK_POLICY
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a network policy with name NETWORK_POLICY_ID, in region my-region, run:

        $ gcloud beta compute network-policies describe NETWORK_POLICY_ID \
            --region=my-region \
            --project=PROJECT_ID
```

### gcloud beta compute network-policies list

```text
NAME
    gcloud beta compute network-policies list - list Compute Engine network
        policies

SYNOPSIS
    gcloud beta compute network-policies list [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list regional network policies under project my-project, specify a list
    of regions with --regions:

        $ gcloud beta compute network-policies list --project=my-project \
            --regions="region-a, region-b"

    To list all network policies under project my-project, omit --regions:

        $ gcloud beta compute network-policies list --project=my-project
```

### gcloud beta compute network-policies traffic-classification-rules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute network-policies traffic-classification-rules create -
        creates a Compute Engine network policy rule

SYNOPSIS
    gcloud beta compute network-policies traffic-classification-rules create
        --action=ACTION --dscp-mode=DSCP_MODE
        --layer4-configs=[LAYER4_CONFIG,...] --network-policy=NETWORK_POLICY
        --priority=PRIORITY --traffic-class=TRAFFIC_CLASS
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--[no-]disabled] [--dscp-value=DSCP_VALUE] [--name=NAME]
        [--network-policy-region=NETWORK_POLICY_REGION]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a traffic classification rule with priority 10 in a network
    policy with name my-policy and description example rule, in region
    region-a, run:

        $ gcloud beta compute network-policies \
          traffic-classification-rules create --priority=10 \
          --action=apply_traffic_classification \
          --network-policy=my-policy --network-policy-region=region-a \
          --dest-ip-ranges=11.0.0.0/8 --description="example rule" \
          --traffic-class tc1 --dscp-mode custom --dscp-value 3 \
          --layer4-configs=tcp:80,udp \
          --project=PROJECT_ID
```

### gcloud beta compute network-policies traffic-classification-rules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute network-policies traffic-classification-rules delete -
        deletes a Compute Engine network policy rule

SYNOPSIS
    gcloud beta compute network-policies traffic-classification-rules delete
        --network-policy=NETWORK_POLICY --priority=PRIORITY
        [--network-policy-region=NETWORK_POLICY_REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a rule with priority 10 in a network policy with name my-policy,
    in region region-a, run:

        $ gcloud beta compute network-policies \
            traffic-classification-rules delete --priority=10 \
            --network-policy=my-policy --network-policy-region=region-a \
            --project=PROJECT_ID
```

### gcloud beta compute network-policies traffic-classification-rules describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute network-policies traffic-classification-rules describe
        - describes a Compute Engine network policy rule

SYNOPSIS
    gcloud beta compute network-policies traffic-classification-rules describe
        --network-policy=NETWORK_POLICY --priority=PRIORITY
        [--network-policy-region=NETWORK_POLICY_REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a rule with priority 10 in a network policy with name
    my-policy, in region region-a, run:

        $ gcloud beta compute network-policies \
            traffic-classification-rules describe --priority=10 \
            --network-policy=my-policy --network-policy-region=region-a \
            --project=PROJECT_ID
```

### gcloud beta compute network-policies traffic-classification-rules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute network-policies traffic-classification-rules update -
        updates a Compute Engine network policy rule

SYNOPSIS
    gcloud beta compute network-policies traffic-classification-rules update
        --network-policy=NETWORK_POLICY --priority=PRIORITY [--action=ACTION]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--[no-]disabled] [--dscp-mode=DSCP_MODE] [--dscp-value=DSCP_VALUE]
        [--layer4-configs=[LAYER4_CONFIG,...]]
        [--network-policy-region=NETWORK_POLICY_REGION]
        [--new-priority=NEW_PRIORITY] [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--traffic-class=TRAFFIC_CLASS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a rule with priority 10 in a network policy with name my-policy
    to change the description to new example rule, run:

        $ gcloud beta compute network-policies \
            traffic-classification-rules update --priority=10 \
            --network-policy=my-policy --description="new example rule" \
            --project=PROJECT_ID
```

### gcloud beta compute network-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute network-policies update - update a Compute Engine
        network policy

SYNOPSIS
    gcloud beta compute network-policies update NETWORK_POLICY
        [--description=DESCRIPTION] [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a network policy with name NETWORK_POLICY_ID, to change the description
    to New description, run:

        $ gcloud beta compute network-policies update NETWORK_POLICY_ID \
            --description='New description' --region=my-region \
            --project=PROJECT_ID
```

### gcloud alpha compute network-policies associations create

```text
NAME
    gcloud alpha compute network-policies associations create - create a new
        association between a network policy and a network

SYNOPSIS
    gcloud alpha compute network-policies associations create --network=NETWORK
        --network-policy=NETWORK_POLICY [--name=NAME]
        [--network-policy-region=NETWORK_POLICY_REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-policies associations delete

```text
NAME
    gcloud alpha compute network-policies associations delete - delete an
        association between a network policy and a network

SYNOPSIS
    gcloud alpha compute network-policies associations delete --name=NAME
        --network-policy=NETWORK_POLICY
        [--network-policy-region=NETWORK_POLICY_REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-policies associations describe

```text
NAME
    gcloud alpha compute network-policies associations describe - describe an
        association between a network policy and a network

SYNOPSIS
    gcloud alpha compute network-policies associations describe --name=NAME
        --network-policy=NETWORK_POLICY
        [--network-policy-region=NETWORK_POLICY_REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-policies create

```text
NAME
    gcloud alpha compute network-policies create - create a Compute Engine
        network policy

SYNOPSIS
    gcloud alpha compute network-policies create NETWORK_POLICY
        [--description=DESCRIPTION] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-policies delete

```text
NAME
    gcloud alpha compute network-policies delete - delete a Compute Engine
        network policy

SYNOPSIS
    gcloud alpha compute network-policies delete NETWORK_POLICY
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-policies describe

```text
NAME
    gcloud alpha compute network-policies describe - describe a Compute Engine
        network policy

SYNOPSIS
    gcloud alpha compute network-policies describe NETWORK_POLICY
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-policies list

```text
NAME
    gcloud alpha compute network-policies list - list Compute Engine network
        policies

SYNOPSIS
    gcloud alpha compute network-policies list [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-policies traffic-classification-rules create

```text
NAME
    gcloud alpha compute network-policies traffic-classification-rules create -
        creates a Compute Engine network policy rule

SYNOPSIS
    gcloud alpha compute network-policies traffic-classification-rules create
        --action=ACTION --dscp-mode=DSCP_MODE
        --layer4-configs=[LAYER4_CONFIG,...] --network-policy=NETWORK_POLICY
        --priority=PRIORITY --traffic-class=TRAFFIC_CLASS
        [--description=DESCRIPTION]
        [--dest-address-groups=[DEST_ADDRESS_GROUP,...]]
        [--dest-ip-ranges=[DEST_IP_RANGE,...]] [--[no-]disabled]
        [--dscp-value=DSCP_VALUE] [--name=NAME]
        [--network-policy-region=NETWORK_POLICY_REGION]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-policies traffic-classification-rules delete

```text
NAME
    gcloud alpha compute network-policies traffic-classification-rules delete -
        deletes a Compute Engine network policy rule

SYNOPSIS
    gcloud alpha compute network-policies traffic-classification-rules delete
        --network-policy=NETWORK_POLICY --priority=PRIORITY
        [--network-policy-region=NETWORK_POLICY_REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-policies traffic-classification-rules describe

```text
NAME
    gcloud alpha compute network-policies traffic-classification-rules describe
        - describes a Compute Engine network policy rule

SYNOPSIS
    gcloud alpha compute network-policies traffic-classification-rules describe
        --network-policy=NETWORK_POLICY --priority=PRIORITY
        [--network-policy-region=NETWORK_POLICY_REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-policies traffic-classification-rules update

```text
NAME
    gcloud alpha compute network-policies traffic-classification-rules update -
        updates a Compute Engine network policy rule

SYNOPSIS
    gcloud alpha compute network-policies traffic-classification-rules update
        --network-policy=NETWORK_POLICY --priority=PRIORITY [--action=ACTION]
        [--description=DESCRIPTION]
        [--dest-address-groups=[DEST_ADDRESS_GROUP,...]]
        [--dest-ip-ranges=[DEST_IP_RANGE,...]] [--[no-]disabled]
        [--dscp-mode=DSCP_MODE] [--dscp-value=DSCP_VALUE]
        [--layer4-configs=[LAYER4_CONFIG,...]]
        [--network-policy-region=NETWORK_POLICY_REGION]
        [--new-priority=NEW_PRIORITY] [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-secure-tags=[TARGET_SECURE_TAGS,...]]
        [--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]]
        [--traffic-class=TRAFFIC_CLASS] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-policies update

```text
NAME
    gcloud alpha compute network-policies update - update a Compute Engine
        network policy

SYNOPSIS
    gcloud alpha compute network-policies update NETWORK_POLICY
        [--description=DESCRIPTION] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute network-policies associations create` | `--network=NETWORK` | REQUIRED FLAGS | Name of the network with which the association is created. |
| `gcloud beta compute network-policies associations create` | `--network-policy=NETWORK_POLICY` | REQUIRED FLAGS | Network Policy ID with which to create association for association. |
| `gcloud beta compute network-policies associations create` | `--name=NAME` | OPTIONAL FLAGS | Name of the new association. |
| `gcloud beta compute network-policies associations create` | `--network-policy-region=NETWORK_POLICY_REGION` | OPTIONAL FLAGS | Region of the network policy to create. |
| `gcloud beta compute network-policies associations delete` | `--name=NAME` | REQUIRED FLAGS | Name of the association to remove. |
| `gcloud beta compute network-policies associations delete` | `--network-policy=NETWORK_POLICY` | REQUIRED FLAGS | Network Policy ID with which to delete association. |
| `gcloud beta compute network-policies associations delete` | `--network-policy-region=NETWORK_POLICY_REGION` | OPTIONAL FLAGS | Region of the network policy to delete. |
| `gcloud beta compute network-policies associations describe` | `--name=NAME` | REQUIRED FLAGS | Name of the association to describe. |
| `gcloud beta compute network-policies associations describe` | `--network-policy=NETWORK_POLICY` | REQUIRED FLAGS | Network Policy ID with which to describe association. |
| `gcloud beta compute network-policies associations describe` | `--network-policy-region=NETWORK_POLICY_REGION` | OPTIONAL FLAGS | Region of the network policy to describe. |
| `gcloud beta compute network-policies create` | `NETWORK_POLICY` | POSITIONAL ARGUMENTS | name of the network policy to create. |
| `gcloud beta compute network-policies create` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the network policy. |
| `gcloud beta compute network-policies create` | `--region=REGION` | FLAGS | Region of the network policy to create. |
| `gcloud beta compute network-policies delete` | `NETWORK_POLICY` | POSITIONAL ARGUMENTS | name of the network policy to delete. |
| `gcloud beta compute network-policies delete` | `--region=REGION` | FLAGS | Region of the network policy to delete. |
| `gcloud beta compute network-policies describe` | `NETWORK_POLICY` | POSITIONAL ARGUMENTS | name of the network policy to describe. |
| `gcloud beta compute network-policies describe` | `--region=REGION` | FLAGS | Region of the network policy to describe. |
| `gcloud beta compute network-policies list` | `--regions=REGION,[REGION,...]` | FLAGS | If provided, only resources from the given regions are queried. |
| `gcloud beta compute network-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta compute network-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta compute network-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta compute network-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta compute network-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--action=ACTION` | REQUIRED FLAGS | Action to take if the request matches the match condition. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--dscp-mode=DSCP_MODE` | REQUIRED FLAGS | When set to AUTO, the DSCP value will be picked automatically based on selected traffic class. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--layer4-configs=[LAYER4_CONFIG,...]` | REQUIRED FLAGS | A list of destination protocols and ports to which the network policy rule will apply. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--network-policy=NETWORK_POLICY` | REQUIRED FLAGS | Network policy ID with which to create rule. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--priority=PRIORITY` | REQUIRED FLAGS | Priority of the rule to be added. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--traffic-class=TRAFFIC_CLASS` | REQUIRED FLAGS | The traffic class that be applied to matching packet. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the rule. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--dest-ip-ranges=[DEST_IP_RANGE,...]` | OPTIONAL FLAGS | Destination IP ranges to match for this rule. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--[no-]disabled` | OPTIONAL FLAGS | Use this flag to disable the rule. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--dscp-value=DSCP_VALUE` | OPTIONAL FLAGS | Custom DSCP value from 0-63 range. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--name=NAME` | OPTIONAL FLAGS | An optional name for the network policy rule. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--network-policy-region=NETWORK_POLICY_REGION` | OPTIONAL FLAGS | Region of the network policy to create. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--src-ip-ranges=[SRC_IP_RANGE,...]` | OPTIONAL FLAGS | CIDR IP address range. |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--target-secure-tags=[TARGET_SECURE_TAGS,...]` | OPTIONAL FLAGS | An optional, list of target secure tags with a name of the format tagValues/ or full namespaced name |
| `gcloud beta compute network-policies traffic-classification-rules create` | `--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]` | OPTIONAL FLAGS | List of target service accounts for the rule. |
| `gcloud beta compute network-policies traffic-classification-rules delete` | `--network-policy=NETWORK_POLICY` | REQUIRED FLAGS | Network policy ID with which to delete rule. |
| `gcloud beta compute network-policies traffic-classification-rules delete` | `--priority=PRIORITY` | REQUIRED FLAGS | Priority of the rule to be removed. |
| `gcloud beta compute network-policies traffic-classification-rules delete` | `--network-policy-region=NETWORK_POLICY_REGION` | OPTIONAL FLAGS | Region of the network policy to delete. |
| `gcloud beta compute network-policies traffic-classification-rules describe` | `--network-policy=NETWORK_POLICY` | REQUIRED FLAGS | Network policy ID with which to describe rule. |
| `gcloud beta compute network-policies traffic-classification-rules describe` | `--priority=PRIORITY` | REQUIRED FLAGS | Priority of the rule to be described. |
| `gcloud beta compute network-policies traffic-classification-rules describe` | `--network-policy-region=NETWORK_POLICY_REGION` | OPTIONAL FLAGS | Region of the network policy to describe. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--network-policy=NETWORK_POLICY` | REQUIRED FLAGS | Network policy ID with which to update rule. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--priority=PRIORITY` | REQUIRED FLAGS | Priority of the rule to be updated. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--action=ACTION` | OPTIONAL FLAGS | Action to take if the request matches the match condition. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the rule. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--dest-ip-ranges=[DEST_IP_RANGE,...]` | OPTIONAL FLAGS | Destination IP ranges to match for this rule. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--[no-]disabled` | OPTIONAL FLAGS | Use this flag to disable the rule. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--dscp-mode=DSCP_MODE` | OPTIONAL FLAGS | When set to AUTO, the DSCP value will be picked automatically based on selected traffic class. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--dscp-value=DSCP_VALUE` | OPTIONAL FLAGS | Custom DSCP value from 0-63 range. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--layer4-configs=[LAYER4_CONFIG,...]` | OPTIONAL FLAGS | A list of destination protocols and ports to which the network policy rule will apply. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--network-policy-region=NETWORK_POLICY_REGION` | OPTIONAL FLAGS | Region of the network policy to operate on. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--new-priority=NEW_PRIORITY` | OPTIONAL FLAGS | New priority for the rule to update. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--src-ip-ranges=[SRC_IP_RANGE,...]` | OPTIONAL FLAGS | CIDR IP address range. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--target-secure-tags=[TARGET_SECURE_TAGS,...]` | OPTIONAL FLAGS | An optional, list of target secure tags with a name of the format tagValues/ or full namespaced name |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--target-service-accounts=[TARGET_SERVICE_ACCOUNTS,...]` | OPTIONAL FLAGS | List of target service accounts for the rule. |
| `gcloud beta compute network-policies traffic-classification-rules update` | `--traffic-class=TRAFFIC_CLASS` | OPTIONAL FLAGS | The traffic class that be applied to matching packet. |
| `gcloud beta compute network-policies update` | `NETWORK_POLICY` | POSITIONAL ARGUMENTS | name of the network policy to update. |
| `gcloud beta compute network-policies update` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the network policy. |
| `gcloud beta compute network-policies update` | `--region=REGION` | FLAGS | Region of the network policy to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NETWORK_POLICY_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (`associations create` example): the help text says it associates the network policy `my-region-policy`, but its command passes `--network-policy=my-policy`; the example here passes `--network-policy=my-region-policy`, the name the description gives (and the name that the `network-policies create` example on this page creates).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/network-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
