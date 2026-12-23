---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/firewall-policies/mirroring-rules
---

# gcloud compute firewall-policies mirroring-rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute firewall-policies mirroring-rules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`, `ORGANIZATION_ID`), and adds `--layer4-configs=LAYER4_CONFIG`, which the SYNOPSIS requires (a placeholder: set the protocols and ports yourself; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute firewall-policies mirroring-rules create - creates a
        Compute Engine firewall policy packet mirroring rule

SYNOPSIS
    gcloud beta compute firewall-policies mirroring-rules create PRIORITY
        --action=ACTION --firewall-policy=FIREWALL_POLICY
        --layer4-configs=[LAYER4_CONFIG,...] [--description=DESCRIPTION]
        [--dest-ip-ranges=[DEST_IP_RANGE,...]] [--direction=DIRECTION]
        [--[no-]disabled] [--organization=ORGANIZATION]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-resources=[TARGET_RESOURCES,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a packet mirroring rule with priority ``PRIORITY_ID" in an organization
    firewall policy with ID ``FIREWALL_POLICY_ID", run:

        $ gcloud beta compute firewall-policies mirroring-rules create PRIORITY_ID \
            --firewall-policy=FIREWALL_POLICY_ID --action=mirror \
            --layer4-configs=LAYER4_CONFIG \
            --security-profile-group=organizations/ORGANIZATION_ID/locations/global/securityProfileGroups/custom-security-profile-group \
            --description=example-rule \
            --project=PROJECT_ID
```

### gcloud beta compute firewall-policies mirroring-rules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute firewall-policies mirroring-rules delete - deletes a
        Compute Engine organization firewall policy packet mirroring rule

SYNOPSIS
    gcloud beta compute firewall-policies mirroring-rules delete PRIORITY
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a rule with priority ``PRIORITY_ID" in an organization firewall policy
    with ID ``FIREWALL_POLICY_ID", run:

        $ gcloud beta compute firewall-policies mirroring-rules delete PRIORITY_ID \
            --firewall-policy=FIREWALL_POLICY_ID \
            --project=PROJECT_ID
```

### gcloud beta compute firewall-policies mirroring-rules describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute firewall-policies mirroring-rules describe - describes
        a Compute Engine organization firewall policy packet mirroring rule

SYNOPSIS
    gcloud beta compute firewall-policies mirroring-rules describe PRIORITY
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a packet mirroring rule with priority ``PRIORITY_ID" in an organization
    firewall policy with ID ``FIREWALL_POLICY_ID", run:

        $ gcloud beta compute firewall-policies mirroring-rules describe \
            PRIORITY_ID --firewall-policy=FIREWALL_POLICY_ID \
            --project=PROJECT_ID
```

### gcloud beta compute firewall-policies mirroring-rules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`), and its description says the action is changed to `do_not_mirror` to match the command (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute firewall-policies mirroring-rules update - updates a
        Compute Engine firewall policy packet mirroring rule

SYNOPSIS
    gcloud beta compute firewall-policies mirroring-rules update PRIORITY
        --firewall-policy=FIREWALL_POLICY [--action=ACTION]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--direction=DIRECTION] [--[no-]disabled]
        [--layer4-configs=[LAYER4_CONFIG,...]] [--new-priority=NEW_PRIORITY]
        [--organization=ORGANIZATION]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-resources=[TARGET_RESOURCES,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a rule with priority ``PRIORITY_ID" in an organization firewall policy
    with ID ``FIREWALL_POLICY_ID" to change the action to ``do_not_mirror" and description to
    ``new-example-rule", run:

        $ gcloud beta compute firewall-policies mirroring-rules update PRIORITY_ID \
            --firewall-policy=FIREWALL_POLICY_ID --action=do_not_mirror \
            --description=new-example-rule \
            --project=PROJECT_ID
```

### gcloud alpha compute firewall-policies mirroring-rules create

```text
NAME
    gcloud alpha compute firewall-policies mirroring-rules create - creates a
        Compute Engine firewall policy packet mirroring rule

SYNOPSIS
    gcloud alpha compute firewall-policies mirroring-rules create PRIORITY
        --action=ACTION --firewall-policy=FIREWALL_POLICY
        --layer4-configs=[LAYER4_CONFIG,...] [--description=DESCRIPTION]
        [--dest-ip-ranges=[DEST_IP_RANGE,...]] [--direction=DIRECTION]
        [--[no-]disabled] [--organization=ORGANIZATION]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-resources=[TARGET_RESOURCES,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies mirroring-rules delete

```text
NAME
    gcloud alpha compute firewall-policies mirroring-rules delete - deletes a
        Compute Engine organization firewall policy packet mirroring rule

SYNOPSIS
    gcloud alpha compute firewall-policies mirroring-rules delete PRIORITY
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies mirroring-rules describe

```text
NAME
    gcloud alpha compute firewall-policies mirroring-rules describe - describes
        a Compute Engine organization firewall policy packet mirroring rule

SYNOPSIS
    gcloud alpha compute firewall-policies mirroring-rules describe PRIORITY
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies mirroring-rules update

```text
NAME
    gcloud alpha compute firewall-policies mirroring-rules update - updates a
        Compute Engine firewall policy packet mirroring rule

SYNOPSIS
    gcloud alpha compute firewall-policies mirroring-rules update PRIORITY
        --firewall-policy=FIREWALL_POLICY [--action=ACTION]
        [--description=DESCRIPTION] [--dest-ip-ranges=[DEST_IP_RANGE,...]]
        [--direction=DIRECTION] [--[no-]disabled]
        [--layer4-configs=[LAYER4_CONFIG,...]] [--new-priority=NEW_PRIORITY]
        [--organization=ORGANIZATION]
        [--security-profile-group=SECURITY_PROFILE_GROUP]
        [--src-ip-ranges=[SRC_IP_RANGE,...]]
        [--target-resources=[TARGET_RESOURCES,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute firewall-policies mirroring-rules create` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the firewall policy rule to create. |
| `gcloud beta compute firewall-policies mirroring-rules create` | `--action=ACTION` | REQUIRED FLAGS | Action to take if the request matches the match condition. |
| `gcloud beta compute firewall-policies mirroring-rules create` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Short name of the firewall policy into which the rule should be inserted. |
| `gcloud beta compute firewall-policies mirroring-rules create` | `--layer4-configs=[LAYER4_CONFIG,...]` | REQUIRED FLAGS | Comma-separated list of destination protocols and optional ports or port ranges to which the firewall rule applies (for example, tcp:80,tcp:443,udp:8080-8090). |
| `gcloud beta compute firewall-policies mirroring-rules create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the rule. |
| `gcloud beta compute firewall-policies mirroring-rules create` | `--dest-ip-ranges=[DEST_IP_RANGE,...]` | OPTIONAL FLAGS | Destination IP ranges to match for this rule. |
| `gcloud beta compute firewall-policies mirroring-rules create` | `--direction=DIRECTION` | OPTIONAL FLAGS | Direction of the traffic the rule is applied. |
| `gcloud beta compute firewall-policies mirroring-rules create` | `--[no-]disabled` | OPTIONAL FLAGS | Use this flag to disable the rule. |
| `gcloud beta compute firewall-policies mirroring-rules create` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization firewall policy belongs to. |
| `gcloud beta compute firewall-policies mirroring-rules create` | `--security-profile-group=SECURITY_PROFILE_GROUP` | OPTIONAL FLAGS | An org-based security profile group to be used with mirror action. |
| `gcloud beta compute firewall-policies mirroring-rules create` | `--src-ip-ranges=[SRC_IP_RANGE,...]` | OPTIONAL FLAGS | Source IP ranges to match for this rule. |
| `gcloud beta compute firewall-policies mirroring-rules create` | `--target-resources=[TARGET_RESOURCES,...]` | OPTIONAL FLAGS | List of URLs of target resources to which the rule is applied. |
| `gcloud beta compute firewall-policies mirroring-rules delete` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the firewall policy rule to delete. |
| `gcloud beta compute firewall-policies mirroring-rules delete` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Short name of the firewall policy into which the rule should be deleted. |
| `gcloud beta compute firewall-policies mirroring-rules delete` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization firewall policy belongs to. |
| `gcloud beta compute firewall-policies mirroring-rules describe` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the firewall policy rule to describe. |
| `gcloud beta compute firewall-policies mirroring-rules describe` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Short name of the firewall policy into which the rule should be described. |
| `gcloud beta compute firewall-policies mirroring-rules describe` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization firewall policy belongs to. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `PRIORITY` | POSITIONAL ARGUMENTS | Priority of the firewall policy rule to update. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Short name of the firewall policy into which the rule should be updated. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--action=ACTION` | OPTIONAL FLAGS | Action to take if the request matches the match condition. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the rule. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--dest-ip-ranges=[DEST_IP_RANGE,...]` | OPTIONAL FLAGS | Destination IP ranges to match for this rule. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--direction=DIRECTION` | OPTIONAL FLAGS | Direction of the traffic the rule is applied. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--[no-]disabled` | OPTIONAL FLAGS | Use this flag to disable the rule. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--layer4-configs=[LAYER4_CONFIG,...]` | OPTIONAL FLAGS | Comma-separated list of destination protocols and optional ports or port ranges to which the firewall rule applies (for example, tcp:80,tcp:443,udp:8080-8090). |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--new-priority=NEW_PRIORITY` | OPTIONAL FLAGS | New priority for the rule to update. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization which the organization firewall policy belongs to. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--security-profile-group=SECURITY_PROFILE_GROUP` | OPTIONAL FLAGS | An org-based security profile group to be used with mirror action. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--src-ip-ranges=[SRC_IP_RANGE,...]` | OPTIONAL FLAGS | Source IP ranges to match for this rule. |
| `gcloud beta compute firewall-policies mirroring-rules update` | `--target-resources=[TARGET_RESOURCES,...]` | OPTIONAL FLAGS | List of URLs of target resources to which the rule is applied. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`FIREWALL_POLICY_ID`, `PRIORITY_ID`, `ORGANIZATION_ID`), also in their descriptions.
- Corrected from the official docs: the `create` example in `gcloud beta ... --help` omits `--layer4-configs`, which the SYNOPSIS requires. The example here passes `--layer4-configs=LAYER4_CONFIG` as a placeholder: replace it with the protocols and ports whose traffic you intend to mirror.
- Corrected from the official docs: the `update` example text in `gcloud beta compute firewall-policies mirroring-rules update --help` says to change the action to "allow", but its command passes `--action=do_not_mirror`; stopping the mirroring (`do_not_mirror`) is not the same as allowing the traffic (`allow`). The description here says `do_not_mirror` to match the command (Adapted); follow the command and the SYNOPSIS.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/firewall-policies/mirroring-rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
