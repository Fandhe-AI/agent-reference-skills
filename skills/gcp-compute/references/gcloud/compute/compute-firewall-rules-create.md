---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create
---

# gcloud compute firewall-rules create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute firewall-rules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute firewall-rules create - create a Compute Engine firewall
        rule

SYNOPSIS
    gcloud compute firewall-rules create NAME
        (--action=ACTION | --allow=PROTOCOL[:PORT[-PORT]],[...])
        [--description=DESCRIPTION]
        [--destination-ranges=CIDR_RANGE,[CIDR_RANGE,...]]
        [--direction=DIRECTION] [--disabled] [--[no-]enable-logging]
        [--logging-metadata=LOGGING_METADATA]
        [--network=NETWORK; default="default"] [--priority=PRIORITY]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--rules=PROTOCOL[:PORT[-PORT]],[...]]
        [--source-ranges=CIDR_RANGE,[CIDR_RANGE,...]]
        [--source-service-accounts=EMAIL,[EMAIL,...]]
        [--source-tags=TAG,[TAG,...]]
        [--target-service-accounts=EMAIL,[EMAIL,...]]
        [--target-tags=TAG,[TAG,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute firewall-rules create is used to create firewall rules to
    allow/deny incoming/outgoing traffic.

EXAMPLES
    To create a firewall rule allowing incoming TCP traffic on port 8080, run:

        $ gcloud compute firewall-rules create example-service \
            --allow=tcp:8080 \
            --description="Allow incoming traffic on TCP port 8080" \
            --direction=INGRESS \
            --project=PROJECT_ID

    To create a firewall rule that allows TCP traffic through port 80 and
    determines a list of specific IP address blocks that are allowed to make
    inbound connections, run:

        $ gcloud compute firewall-rules create tcp-rule --allow=tcp:80 \
            --source-ranges="10.0.0.0/22,10.0.0.0/14" \
            --description="Narrowing TCP traffic" \
            --project=PROJECT_ID

    To list existing firewall rules, run:

        $ gcloud compute firewall-rules list \
            --project=PROJECT_ID

    For more detailed examples see
    https://cloud.google.com/vpc/docs/using-firewalls

POSITIONAL ARGUMENTS
     NAME
        Name of the firewall rule to create.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --action=ACTION
          The action for the firewall rule: whether to allow or deny matching
          traffic. If specified, the flag --rules must also be specified.
          ACTION must be one of: ALLOW, DENY.

       --allow=PROTOCOL[:PORT[-PORT]],[...]
          A list of protocols and ports whose traffic will be allowed.

          The protocols allowed over this connection. This can be the
          (case-sensitive) string values tcp, udp, icmp, esp, ah, sctp, or any
          IP protocol number. An IP-based protocol must be specified for each
          rule. The rule applies only to specified protocol.

          For port-based protocols - tcp, udp, and sctp - a list of destination
          ports or port ranges to which the rule applies may optionally be
          specified. If no port or port range is specified, the rule applies to
          all destination ports.

          The ICMP protocol is supported, but there is no support for
          configuring ICMP packet filtering by ICMP code.

          For example, to create a rule that allows TCP traffic through port 80
          and ICMP traffic:

              $ gcloud compute firewall-rules create MY-RULE --allow tcp:80,icmp

          To create a rule that allows TCP traffic from port 20000 to 25000:

              $ gcloud compute firewall-rules create MY-RULE \
                  --allow tcp:20000-25000

          To create a rule that allows all TCP traffic:

              $ gcloud compute firewall-rules create MY-RULE --allow tcp

OPTIONAL FLAGS
     --description=DESCRIPTION
        A textual description for the firewall rule.

     --destination-ranges=CIDR_RANGE,[CIDR_RANGE,...]
        The firewall rule will apply to traffic that has destination IP address
        in these IP address block list. The IP address blocks must be specified
        in CIDR format:
        http://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing.

        If --destination-ranges is NOT provided, then this flag will default to
        0.0.0.0/0, allowing all IPv4 destinations. Multiple IP address blocks
        can be specified if they are separated by commas.

     --direction=DIRECTION
        If direction is NOT specified, then default is to apply on incoming
        traffic. For outbound traffic, it is NOT supported to specify
        source-tags.

        For convenience, 'IN' can be used to represent ingress direction and
        'OUT' can be used to represent egress direction.

        DIRECTION must be one of: INGRESS, EGRESS, IN, OUT.

     --disabled
        Disable a firewall rule and stop it from being enforced in the network.
        If a firewall rule is disabled, the associated network behaves as if
        the rule did not exist. To enable a disabled rule, use:

            $ gcloud compute firewall-rules update MY-RULE --no-disabled

        Firewall rules are enabled by default.

     --[no-]enable-logging
        Enable logging for the firewall rule. Logs will be exported to
        StackDriver. Firewall logging is disabled by default. To enable logging
        for an existing rule, run:

            $ gcloud compute firewall-rules create MY-RULE --enable-logging

        To disable logging on an existing rule, run:

            $ gcloud compute firewall-rules create MY-RULE --no-enable-logging

        Use --enable-logging to enable and --no-enable-logging to disable.

     --logging-metadata=LOGGING_METADATA
        Adds or removes metadata fields to or from the reported firewall logs.
        Can only be specified if --enable-logging is true. LOGGING_METADATA
        must be one of: exclude-all, include-all.

     --network=NETWORK; default="default"
        The network to which this rule is attached. If omitted, the rule is
        attached to the default network.

     --priority=PRIORITY
        This is an integer between 0 and 65535, both inclusive. When NOT
        specified, the value assumed is 1000. Relative priority determines
        precedence of conflicting rules: lower priority values imply higher
        precedence. DENY rules take precedence over ALLOW rules having equal
        priority.

     --resource-manager-tags=[KEY=VALUE,...]
        A comma-separated list of Resource Manager tags to apply to the
        firewall.

     --rules=PROTOCOL[:PORT[-PORT]],[...]
        A list of protocols and ports to which the firewall rule will apply.

        PROTOCOL is the IP protocol whose traffic will be checked. PROTOCOL can
        be either the name of a well-known protocol (e.g., tcp or icmp) or the
        IP protocol number. A list of IP protocols can be found at
        http://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml

        A port or port range can be specified after PROTOCOL to which the
        firewall rule apply on traffic through specific ports. If no port or
        port range is specified, connections through all ranges are applied.
        TCP and UDP rules must include a port or port range.

        If specified, the flag --action must also be specified.

        For example, the following will create a rule that blocks TCP traffic
        through port 80 and ICMP traffic:

            $ gcloud compute firewall-rules create MY-RULE --action deny \
                --rules tcp:80,icmp

     --source-ranges=CIDR_RANGE,[CIDR_RANGE,...]
        A list of IP address blocks that are allowed to make inbound
        connections that match the firewall rule to the instances on the
        network. The IP address blocks must be specified in CIDR format:
        http://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing.

        If neither --source-ranges nor --source-tags are specified,
        --source-ranges defaults to 0.0.0.0/0, which means that the rule
        applies to all incoming IPv4 connections from inside or outside the
        network. If both --source-ranges and --source-tags are specified, the
        rule matches if either the range of the source matches --source-ranges
        or the tag of the source matches --source-tags.

        Multiple IP address blocks can be specified if they are separated by
        commas.

     --source-service-accounts=EMAIL,[EMAIL,...]
        The email of a service account indicating the set of instances on the
        network which match a traffic source in the firewall rule.

        If a source service account is specified then neither source tags nor
        target tags can also be specified.

     --source-tags=TAG,[TAG,...]
        A list of instance tags indicating the set of instances on the network
        to which the rule applies if all other fields match. If neither
        --source-ranges nor --source-tags are specified, --source-ranges
        defaults to 0.0.0.0/0, which means that the rule applies to all
        incoming IPv4 connections from inside or outside the network.

        If both --source-ranges and --source-tags are specified, an inbound
        connection is allowed if either the range of the source matches
        --source-ranges or the tag of the source matches --source-tags.

        Tags can be assigned to instances during instance creation.

        If source tags are specified then neither a source nor target service
        account can also be specified.

     --target-service-accounts=EMAIL,[EMAIL,...]
        The email of a service account indicating the set of instances to which
        firewall rules apply. If both target tags and target service account
        are omitted, the firewall rule is applied to all instances on the
        network.

        If a target service account is specified then neither source tag nor
        target tags can also be specified.

     --target-tags=TAG,[TAG,...]
        List of instance tags indicating the set of instances on the network
        which may accept connections that match the firewall rule. Note that
        tags can be assigned to instances during instance creation.

        If target tags are specified, then neither a source nor target service
        account can also be specified.

        If both target tags and target service account are omitted, all
        instances on the network can receive connections that match the rule.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-rules create

        $ gcloud beta compute firewall-rules create
```

### gcloud beta compute firewall-rules create

```text
NAME
    gcloud beta compute firewall-rules create - create a Compute Engine
        firewall rule

SYNOPSIS
    gcloud beta compute firewall-rules create NAME
        (--action=ACTION | --allow=PROTOCOL[:PORT[-PORT]],[...])
        [--description=DESCRIPTION]
        [--destination-ranges=CIDR_RANGE,[CIDR_RANGE,...]]
        [--direction=DIRECTION] [--disabled] [--[no-]enable-logging]
        [--logging-metadata=LOGGING_METADATA]
        [--network=NETWORK; default="default"] [--priority=PRIORITY]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--rules=PROTOCOL[:PORT[-PORT]],[...]]
        [--source-ranges=CIDR_RANGE,[CIDR_RANGE,...]]
        [--source-service-accounts=EMAIL,[EMAIL,...]]
        [--source-tags=TAG,[TAG,...]]
        [--target-service-accounts=EMAIL,[EMAIL,...]]
        [--target-tags=TAG,[TAG,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-rules create

```text
NAME
    gcloud alpha compute firewall-rules create - create a Compute Engine
        firewall rule

SYNOPSIS
    gcloud alpha compute firewall-rules create NAME
        (--action=ACTION | --allow=PROTOCOL[:PORT[-PORT]],[...])
        [--description=DESCRIPTION]
        [--destination-ranges=CIDR_RANGE,[CIDR_RANGE,...]]
        [--direction=DIRECTION] [--disabled] [--[no-]enable-logging]
        [--logging-metadata=LOGGING_METADATA]
        [--network=NETWORK; default="default"] [--priority=PRIORITY]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--rules=PROTOCOL[:PORT[-PORT]],[...]]
        [--source-ranges=CIDR_RANGE,[CIDR_RANGE,...]]
        [--source-service-accounts=EMAIL,[EMAIL,...]]
        [--source-tags=TAG,[TAG,...]]
        [--target-service-accounts=EMAIL,[EMAIL,...]]
        [--target-tags=TAG,[TAG,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute firewall-rules create` | `NAME` | POSITIONAL ARGUMENTS | Name of the firewall rule to create. |
| `gcloud compute firewall-rules create` | `--action=ACTION` | REQUIRED FLAGS | The action for the firewall rule: whether to allow or deny matching traffic. |
| `gcloud compute firewall-rules create` | `--allow=PROTOCOL[:PORT[-PORT]],[...]` | REQUIRED FLAGS | A list of protocols and ports whose traffic will be allowed. |
| `gcloud compute firewall-rules create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A textual description for the firewall rule. |
| `gcloud compute firewall-rules create` | `--destination-ranges=CIDR_RANGE,[CIDR_RANGE,...]` | OPTIONAL FLAGS | The firewall rule will apply to traffic that has destination IP address in these IP address block list. |
| `gcloud compute firewall-rules create` | `--direction=DIRECTION` | OPTIONAL FLAGS | If direction is NOT specified, then default is to apply on incoming traffic. |
| `gcloud compute firewall-rules create` | `--disabled` | OPTIONAL FLAGS | Disable a firewall rule and stop it from being enforced in the network. |
| `gcloud compute firewall-rules create` | `--[no-]enable-logging` | OPTIONAL FLAGS | Enable logging for the firewall rule. |
| `gcloud compute firewall-rules create` | `--logging-metadata=LOGGING_METADATA` | OPTIONAL FLAGS | Adds or removes metadata fields to or from the reported firewall logs. |
| `gcloud compute firewall-rules create` | `--network=NETWORK` | OPTIONAL FLAGS | The network to which this rule is attached. Default: "default". |
| `gcloud compute firewall-rules create` | `--priority=PRIORITY` | OPTIONAL FLAGS | This is an integer between 0 and 65535, both inclusive. |
| `gcloud compute firewall-rules create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma-separated list of Resource Manager tags to apply to the firewall. |
| `gcloud compute firewall-rules create` | `--rules=PROTOCOL[:PORT[-PORT]],[...]` | OPTIONAL FLAGS | A list of protocols and ports to which the firewall rule will apply. |
| `gcloud compute firewall-rules create` | `--source-ranges=CIDR_RANGE,[CIDR_RANGE,...]` | OPTIONAL FLAGS | A list of IP address blocks that are allowed to make inbound connections that match the firewall rule to the instances on the network. |
| `gcloud compute firewall-rules create` | `--source-service-accounts=EMAIL,[EMAIL,...]` | OPTIONAL FLAGS | The email of a service account indicating the set of instances on the network which match a traffic source in the firewall rule. |
| `gcloud compute firewall-rules create` | `--source-tags=TAG,[TAG,...]` | OPTIONAL FLAGS | A list of instance tags indicating the set of instances on the network to which the rule applies if all other fields match. |
| `gcloud compute firewall-rules create` | `--target-service-accounts=EMAIL,[EMAIL,...]` | OPTIONAL FLAGS | The email of a service account indicating the set of instances to which firewall rules apply. |
| `gcloud compute firewall-rules create` | `--target-tags=TAG,[TAG,...]` | OPTIONAL FLAGS | List of instance tags indicating the set of instances on the network which may accept connections that match the firewall rule. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The `$ gcloud` examples inside the flag descriptions and the command descriptions of the help text do not name the project (this page does not add `--project` to them); add `--project` with the ID of the target project (and your resource IDs) when you run one.
- Corrected from the official docs (the help text above is verbatim): the `--[no-]enable-logging` description shows `gcloud compute firewall-rules create MY-RULE --enable-logging` (and `--no-enable-logging`) "for an existing rule"; `create` does not change an existing rule and also needs `--action` or `--allow`. To change logging on an existing rule, use `gcloud compute firewall-rules update MY-RULE --enable-logging` (or `--no-enable-logging`); `update` documents the same `--[no-]enable-logging` flag.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
