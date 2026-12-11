---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/managed-zones
---

# gcloud dns managed-zones

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dns managed-zones create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ZONE_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns managed-zones create - create a Cloud DNS managed-zone

SYNOPSIS
    gcloud dns managed-zones create ZONE_NAME --dns-name=DNS_NAME
        [--denial-of-existence=DENIAL_OF_EXISTENCE] [--description=DESCRIPTION]
        [--dnssec-state=DNSSEC_STATE] [--forwarding-targets=[IP_ADDRESSES,...]]
        [--gkeclusters=[GKECLUSTERS,...]] [--ksk-algorithm=KSK_ALGORITHM]
        [--ksk-key-length=KSK_KEY_LENGTH] [--labels=[KEY=VALUE,...]]
        [--location=LOCATION] [--[no-]log-dns-queries]
        [--managed-reverse-lookup] [--networks=[NETWORK,...]]
        [--private-forwarding-targets=[IP_ADDRESSES,...]]
        [--service-directory-namespace=SERVICE_DIRECTORY_NAMESPACE]
        [--visibility=VISIBILITY; default="public"]
        [--zsk-algorithm=ZSK_ALGORITHM] [--zsk-key-length=ZSK_KEY_LENGTH]
        [--target-network=TARGET_NETWORK --target-project=TARGET_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a Cloud DNS managed-zone.

EXAMPLES
    To create a managed-zone, run:

        $ gcloud dns managed-zones create ZONE_NAME_ID --dns-name=my.zone.com. \
            --description="My zone!" \
            --project=PROJECT_ID

    To create a managed-zone with DNSSEC, run:

        $ gcloud dns managed-zones create ZONE_NAME_ID \
            --description="Signed Zone" --dns-name=myzone.example \
            --dnssec-state=on \
            --project=PROJECT_ID

        To create a zonal managed-zone scoped to a GKE Cluster in us-east1-a, run:

        $ gcloud dns managed-zones create ZONE_NAME_ID \
            --description="Signed Zone" --dns-name=cluster.local \
            --visibility=private --gkeclusters=cluster1 \
            --location=us-east1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ZONE_NAME
        The name of the managed-zone to be created.

REQUIRED FLAGS
     --dns-name=DNS_NAME
        The DNS name suffix that will be managed with the created zone.

OPTIONAL FLAGS
     --denial-of-existence=DENIAL_OF_EXISTENCE
        Requires DNSSEC enabled. DENIAL_OF_EXISTENCE must be one of: nsec,
        nsec3.

     --description=DESCRIPTION
        Short description for the managed zone.

     --dnssec-state=DNSSEC_STATE
        The DNSSEC state for this managed zone. DNSSEC_STATE must be one of:

         off
            Disable DNSSEC for the managed zone.
         on
            Enable DNSSEC for the managed zone.
         transfer
            Enable DNSSEC and allow transferring a signed zone in or out.

     --forwarding-targets=[IP_ADDRESSES,...]
        List of IPv4/IPv6 addresses or one domain name of the target name
        server that the zone will forward queries to. Ignored for public
        visibility. Non-RFC1918 addresses will forward to the target through
        the Internet. RFC1918 addresses will forward through the VPC.

     --gkeclusters=[GKECLUSTERS,...]
        List of GKE clusters that the zone should be visible in if the zone
        visibility is [private].

     --ksk-algorithm=KSK_ALGORITHM
        String mnemonic specifying the DNSSEC algorithm of the key-signing key.
        Requires DNSSEC enabled. KSK_ALGORITHM must be one of: ecdsap256sha256,
        ecdsap384sha384, rsasha1, rsasha256, rsasha512.

     --ksk-key-length=KSK_KEY_LENGTH
        Length of the key-signing key in bits. Requires DNSSEC enabled.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

     --[no-]log-dns-queries
        Specifies whether to enable query logging. Defaults to False. Use
        --log-dns-queries to enable and --no-log-dns-queries to disable.

     --managed-reverse-lookup
        Specifies whether this zone is a managed reverse lookup zone, required
        for Cloud DNS to correctly resolve Non-RFC1918 PTR records.

     --networks=[NETWORK,...]
        List of networks that the zone should be visible in if the zone
        visibility is [private].

     --private-forwarding-targets=[IP_ADDRESSES,...]
        List of IPv4/IPv6 addresses or one domain name of the target name
        server that the zone will forward queries to. Ignored for public
        visibility. All addresses specified for this parameter will be reached
        through the VPC.

     --service-directory-namespace=SERVICE_DIRECTORY_NAMESPACE
        The fully qualified URL of the service directory namespace that should
        be associated with the zone. Ignored for public visibility zones.

     --visibility=VISIBILITY; default="public"
        Visibility of the zone. Public zones are visible to the public
        internet. Private zones are only visible in your internal networks
        denoted by the --networks flag. VISIBILITY must be one of: public,
        private.

     --zsk-algorithm=ZSK_ALGORITHM
        String mnemonic specifying the DNSSEC algorithm of the key-signing key.
        Requires DNSSEC enabled. ZSK_ALGORITHM must be one of: ecdsap256sha256,
        ecdsap384sha384, rsasha1, rsasha256, rsasha512.

     --zsk-key-length=ZSK_KEY_LENGTH
        Length of the zone-signing key in bits. Requires DNSSEC enabled.

     --target-network=TARGET_NETWORK
        Network ID of the Google Compute Engine private network to forward
        queries to.

     --target-project=TARGET_PROJECT
        Project ID of the Google Compute Engine private network to forward
        queries to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns managed-zones create

        $ gcloud beta dns managed-zones create
```

### gcloud dns managed-zones delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ZONE_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns managed-zones delete - delete an empty Cloud DNS managed-zone

SYNOPSIS
    gcloud dns managed-zones delete ZONE_NAME [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command deletes an empty Cloud DNS managed-zone. An empty managed-zone
    has only SOA and NS record-sets.

EXAMPLES
    To delete an empty managed-zone, run:

        $ gcloud dns managed-zones delete ZONE_NAME_ID \
            --project=PROJECT_ID

    To delete an empty zonal managed-zone in us-east1-c, run:

        $ gcloud dns managed-zones delete ZONE_NAME_ID --location=us-east1-c \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ZONE_NAME
        The name of the empty managed-zone to be deleted.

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

        $ gcloud alpha dns managed-zones delete

        $ gcloud beta dns managed-zones delete
```

### gcloud dns managed-zones describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ZONE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns managed-zones describe - view the details of a Cloud DNS
        managed-zone

SYNOPSIS
    gcloud dns managed-zones describe ZONE [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command displays the details of the specified managed-zone.

EXAMPLES
    To display the details of your managed-zone, run:

        $ gcloud dns managed-zones describe ZONE_ID \
            --project=PROJECT_ID

    To display the details of a zonal managed-zone in Zonal Cloud DNS service
    in us-east1-c, run:

        $ gcloud dns managed-zones describe ZONE_ID --location=us-east1-c \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Zone resource - The name of the managed-zone to be described. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument zone on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ZONE
          ID of the zone or fully qualified identifier for the zone.

          To set the zone attribute:
          + provide the argument zone on the command line.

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

        $ gcloud alpha dns managed-zones describe

        $ gcloud beta dns managed-zones describe
```

### gcloud dns managed-zones get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ZONE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns managed-zones get-iam-policy - get the IAM policy for a Cloud
        DNS managed-zone

SYNOPSIS
    gcloud dns managed-zones get-iam-policy ZONE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command displays the IAM policy of the specified managed-zone.

EXAMPLES
    To view the details of your managed-zone IAM policy , run:

        $ gcloud dns managed-zones get-iam-policy ZONE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Zone resource - The name of the managed-zone to get the IAM policy for.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument zone on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ZONE
          ID of the zone or fully qualified identifier for the zone.

          To set the zone attribute:
          + provide the argument zone on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns managed-zones get-iam-policy

        $ gcloud beta dns managed-zones get-iam-policy
```

### gcloud dns managed-zones list

```text
NAME
    gcloud dns managed-zones list - view the list of all your managed-zones

SYNOPSIS
    gcloud dns managed-zones list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command displays the list of your managed-zones.

EXAMPLES
    To see the list of all managed-zones, run:

        $ gcloud dns managed-zones list

    To see the list of first 10 managed-zones, run:

        $ gcloud dns managed-zones list --limit=10

    To see the list of all managed-zones in a Zonal Cloud DNS service in
    us-east1-c, run:

        $ gcloud dns managed-zones list --location=us-east1-c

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

        $ gcloud alpha dns managed-zones list

        $ gcloud beta dns managed-zones list
```

### gcloud dns managed-zones set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns managed-zones set-iam-policy - set the IAM policy for a Cloud
        DNS managed-zone

SYNOPSIS
    gcloud dns managed-zones set-iam-policy ZONE --policy-file=POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command sets the IAM policy of the specified managed-zone.

POSITIONAL ARGUMENTS
     Zone resource - The name of the managed-zone to set the IAM policy for.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument zone on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ZONE
          ID of the zone or fully qualified identifier for the zone.

          To set the zone attribute:
          + provide the argument zone on the command line.

REQUIRED FLAGS
     --policy-file=POLICY_FILE
        JSON or YAML file with the IAM policy

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns managed-zones set-iam-policy

        $ gcloud beta dns managed-zones set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud dns managed-zones get-iam-policy ZONE_ID \
    --project=PROJECT_ID
```

### gcloud dns managed-zones update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`ZONE --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ZONE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns managed-zones update - update an existing Cloud DNS managed-zone

SYNOPSIS
    gcloud dns managed-zones update ZONE [--async]
        [--denial-of-existence=DENIAL_OF_EXISTENCE] [--description=DESCRIPTION]
        [--dnssec-state=DNSSEC_STATE] [--forwarding-targets=[IP_ADDRESSES,...]]
        [--gkeclusters=[GKECLUSTERS,...]] [--ksk-algorithm=KSK_ALGORITHM]
        [--ksk-key-length=KSK_KEY_LENGTH] [--location=LOCATION]
        [--[no-]log-dns-queries] [--managed-reverse-lookup]
        [--networks=[NETWORK,...]]
        [--private-forwarding-targets=[IP_ADDRESSES,...]]
        [--update-labels=[KEY=VALUE,...]] [--zsk-algorithm=ZSK_ALGORITHM]
        [--zsk-key-length=ZSK_KEY_LENGTH]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--target-network=TARGET_NETWORK --target-project=TARGET_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing Cloud DNS managed-zone.

EXAMPLES
    To change the description of a managed-zone, run:

        $ gcloud dns managed-zones update ZONE_ID \
            --description="Hello, world!" \
            --project=PROJECT_ID

    To change the description of a zonal managed-zone in us-east1-a, run:

        $ gcloud dns managed-zones update ZONE_ID \
            --description="Hello, world!" --location=us-east1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Zone resource - The name of the managed-zone to be updated. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument zone on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ZONE
          ID of the zone or fully qualified identifier for the zone.

          To set the zone attribute:
          + provide the argument zone on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --denial-of-existence=DENIAL_OF_EXISTENCE
        Requires DNSSEC enabled. DENIAL_OF_EXISTENCE must be one of: nsec,
        nsec3.

     --description=DESCRIPTION
        Short description for the managed zone.

     --dnssec-state=DNSSEC_STATE
        The DNSSEC state for this managed zone. DNSSEC_STATE must be one of:

         off
            Disable DNSSEC for the managed zone.
         on
            Enable DNSSEC for the managed zone.
         transfer
            Enable DNSSEC and allow transferring a signed zone in or out.

     --forwarding-targets=[IP_ADDRESSES,...]
        List of IPv4/IPv6 addresses or one domain name of the target name
        server that the zone will forward queries to. Ignored for public
        visibility. Non-RFC1918 addresses will forward to the target through
        the Internet. RFC1918 addresses will forward through the VPC.

     --gkeclusters=[GKECLUSTERS,...]
        List of GKE clusters that the zone should be visible in if the zone
        visibility is [private].

     --ksk-algorithm=KSK_ALGORITHM
        String mnemonic specifying the DNSSEC algorithm of the key-signing key.
        Requires DNSSEC enabled. KSK_ALGORITHM must be one of: ecdsap256sha256,
        ecdsap384sha384, rsasha1, rsasha256, rsasha512.

     --ksk-key-length=KSK_KEY_LENGTH
        Length of the key-signing key in bits. Requires DNSSEC enabled.

     --location=LOCATION
        Specifies the desired service location the request is sent to. Defaults
        to Cloud DNS global service. Use --location=global if you want to
        target the global service.

     --[no-]log-dns-queries
        Specifies whether to enable query logging. Defaults to False. Use
        --log-dns-queries to enable and --no-log-dns-queries to disable.

     --managed-reverse-lookup
        Specifies whether this zone is a managed reverse lookup zone, required
        for Cloud DNS to correctly resolve Non-RFC1918 PTR records.

     --networks=[NETWORK,...]
        List of networks that the zone should be visible in if the zone
        visibility is [private].

     --private-forwarding-targets=[IP_ADDRESSES,...]
        List of IPv4/IPv6 addresses or one domain name of the target name
        server that the zone will forward queries to. Ignored for public
        visibility. All addresses specified for this parameter will be reached
        through the VPC.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --zsk-algorithm=ZSK_ALGORITHM
        String mnemonic specifying the DNSSEC algorithm of the key-signing key.
        Requires DNSSEC enabled. ZSK_ALGORITHM must be one of: ecdsap256sha256,
        ecdsap384sha384, rsasha1, rsasha256, rsasha512.

     --zsk-key-length=ZSK_KEY_LENGTH
        Length of the zone-signing key in bits. Requires DNSSEC enabled.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud dns managed-zones update ZONE --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud dns managed-zones update ZONE --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     --target-network=TARGET_NETWORK
        Network ID of the Google Compute Engine private network to forward
        queries to.

     --target-project=TARGET_PROJECT
        Project ID of the Google Compute Engine private network to forward
        queries to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns managed-zones update

        $ gcloud beta dns managed-zones update
```

### gcloud beta dns managed-zones create

```text
NAME
    gcloud beta dns managed-zones create - create a Cloud DNS managed-zone

SYNOPSIS
    gcloud beta dns managed-zones create ZONE_NAME --dns-name=DNS_NAME
        [--denial-of-existence=DENIAL_OF_EXISTENCE] [--description=DESCRIPTION]
        [--dnssec-state=DNSSEC_STATE] [--forwarding-targets=[IP_ADDRESSES,...]]
        [--gkeclusters=[GKECLUSTERS,...]] [--ksk-algorithm=KSK_ALGORITHM]
        [--ksk-key-length=KSK_KEY_LENGTH] [--labels=[KEY=VALUE,...]]
        [--location=LOCATION] [--[no-]log-dns-queries]
        [--managed-reverse-lookup] [--networks=[NETWORK,...]]
        [--outbound-endpoints=[OUTBOUND_ENDPOINTS,...]]
        [--private-forwarding-targets=[IP_ADDRESSES,...]]
        [--service-directory-namespace=SERVICE_DIRECTORY_NAMESPACE]
        [--visibility=VISIBILITY; default="public"]
        [--zsk-algorithm=ZSK_ALGORITHM] [--zsk-key-length=ZSK_KEY_LENGTH]
        [--target-network=TARGET_NETWORK --target-project=TARGET_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns managed-zones delete

```text
NAME
    gcloud beta dns managed-zones delete - delete an empty Cloud DNS
        managed-zone

SYNOPSIS
    gcloud beta dns managed-zones delete ZONE_NAME [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns managed-zones describe

```text
NAME
    gcloud beta dns managed-zones describe - view the details of a Cloud DNS
        managed-zone

SYNOPSIS
    gcloud beta dns managed-zones describe ZONE [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns managed-zones get-iam-policy

```text
NAME
    gcloud beta dns managed-zones get-iam-policy - get the IAM policy for a
        Cloud DNS managed-zone

SYNOPSIS
    gcloud beta dns managed-zones get-iam-policy ZONE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns managed-zones list

```text
NAME
    gcloud beta dns managed-zones list - view the list of all your
        managed-zones

SYNOPSIS
    gcloud beta dns managed-zones list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns managed-zones set-iam-policy

```text
NAME
    gcloud beta dns managed-zones set-iam-policy - set the IAM policy for a
        Cloud DNS managed-zone

SYNOPSIS
    gcloud beta dns managed-zones set-iam-policy ZONE --policy-file=POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns managed-zones update

```text
NAME
    gcloud beta dns managed-zones update - update an existing Cloud DNS
        managed-zone

SYNOPSIS
    gcloud beta dns managed-zones update ZONE [--async]
        [--denial-of-existence=DENIAL_OF_EXISTENCE] [--description=DESCRIPTION]
        [--dnssec-state=DNSSEC_STATE] [--forwarding-targets=[IP_ADDRESSES,...]]
        [--gkeclusters=[GKECLUSTERS,...]] [--ksk-algorithm=KSK_ALGORITHM]
        [--ksk-key-length=KSK_KEY_LENGTH] [--location=LOCATION]
        [--[no-]log-dns-queries] [--managed-reverse-lookup]
        [--networks=[NETWORK,...]]
        [--outbound-endpoints=[OUTBOUND_ENDPOINTS,...]]
        [--private-forwarding-targets=[IP_ADDRESSES,...]]
        [--update-labels=[KEY=VALUE,...]] [--zsk-algorithm=ZSK_ALGORITHM]
        [--zsk-key-length=ZSK_KEY_LENGTH]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--target-network=TARGET_NETWORK --target-project=TARGET_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns managed-zones config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dns managed-zones config export - export the configuration for
        a Dns managed zone

SYNOPSIS
    gcloud alpha dns managed-zones config export ([MANAGED_ZONE]] --all)
        [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a managed zone, run:

        $ gcloud alpha dns managed-zones config export my-managed-zone \
            --project=PROJECT_ID

    To export the configuration for a managed zone to a file, run:

        $ gcloud alpha dns managed-zones config export my-managed-zone \
            --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for a managed zone in Terraform HCL format,
    run:

        $ gcloud alpha dns managed-zones config export my-managed-zone \
            --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all managed zones within a project, run:

        $ gcloud alpha dns managed-zones config export --all \
            --project=PROJECT_ID
```

### gcloud alpha dns managed-zones create

```text
NAME
    gcloud alpha dns managed-zones create - create a Cloud DNS managed-zone

SYNOPSIS
    gcloud alpha dns managed-zones create ZONE_NAME --dns-name=DNS_NAME
        [--denial-of-existence=DENIAL_OF_EXISTENCE] [--description=DESCRIPTION]
        [--dnssec-state=DNSSEC_STATE] [--forwarding-targets=[IP_ADDRESSES,...]]
        [--gkeclusters=[GKECLUSTERS,...]] [--ksk-algorithm=KSK_ALGORITHM]
        [--ksk-key-length=KSK_KEY_LENGTH] [--labels=[KEY=VALUE,...]]
        [--location=LOCATION] [--[no-]log-dns-queries]
        [--managed-reverse-lookup] [--networks=[NETWORK,...]]
        [--outbound-endpoints=[OUTBOUND_ENDPOINTS,...]]
        [--private-forwarding-targets=[IP_ADDRESSES,...]]
        [--service-directory-namespace=SERVICE_DIRECTORY_NAMESPACE]
        [--visibility=VISIBILITY; default="public"]
        [--zsk-algorithm=ZSK_ALGORITHM] [--zsk-key-length=ZSK_KEY_LENGTH]
        [--target-network=TARGET_NETWORK --target-project=TARGET_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns managed-zones delete

```text
NAME
    gcloud alpha dns managed-zones delete - delete an empty Cloud DNS
        managed-zone

SYNOPSIS
    gcloud alpha dns managed-zones delete ZONE_NAME [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns managed-zones describe

```text
NAME
    gcloud alpha dns managed-zones describe - view the details of a Cloud DNS
        managed-zone

SYNOPSIS
    gcloud alpha dns managed-zones describe ZONE [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns managed-zones get-iam-policy

```text
NAME
    gcloud alpha dns managed-zones get-iam-policy - get the IAM policy for a
        Cloud DNS managed-zone

SYNOPSIS
    gcloud alpha dns managed-zones get-iam-policy ZONE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns managed-zones list

```text
NAME
    gcloud alpha dns managed-zones list - view the list of all your
        managed-zones

SYNOPSIS
    gcloud alpha dns managed-zones list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns managed-zones set-iam-policy

```text
NAME
    gcloud alpha dns managed-zones set-iam-policy - set the IAM policy for a
        Cloud DNS managed-zone

SYNOPSIS
    gcloud alpha dns managed-zones set-iam-policy ZONE
        --policy-file=POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns managed-zones update

```text
NAME
    gcloud alpha dns managed-zones update - update an existing Cloud DNS
        managed-zone

SYNOPSIS
    gcloud alpha dns managed-zones update ZONE [--async]
        [--denial-of-existence=DENIAL_OF_EXISTENCE] [--description=DESCRIPTION]
        [--dnssec-state=DNSSEC_STATE] [--forwarding-targets=[IP_ADDRESSES,...]]
        [--gkeclusters=[GKECLUSTERS,...]] [--ksk-algorithm=KSK_ALGORITHM]
        [--ksk-key-length=KSK_KEY_LENGTH] [--location=LOCATION]
        [--[no-]log-dns-queries] [--managed-reverse-lookup]
        [--networks=[NETWORK,...]]
        [--outbound-endpoints=[OUTBOUND_ENDPOINTS,...]]
        [--private-forwarding-targets=[IP_ADDRESSES,...]]
        [--update-labels=[KEY=VALUE,...]] [--zsk-algorithm=ZSK_ALGORITHM]
        [--zsk-key-length=ZSK_KEY_LENGTH]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--target-network=TARGET_NETWORK --target-project=TARGET_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dns managed-zones create` | `ZONE_NAME` | POSITIONAL ARGUMENTS | The name of the managed-zone to be created. |
| `gcloud dns managed-zones create` | `--dns-name=DNS_NAME` | REQUIRED FLAGS | The DNS name suffix that will be managed with the created zone. |
| `gcloud dns managed-zones create` | `--denial-of-existence=DENIAL_OF_EXISTENCE` | OPTIONAL FLAGS | Requires DNSSEC enabled. |
| `gcloud dns managed-zones create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Short description for the managed zone. |
| `gcloud dns managed-zones create` | `--dnssec-state=DNSSEC_STATE` | OPTIONAL FLAGS | The DNSSEC state for this managed zone. |
| `gcloud dns managed-zones create` | `--forwarding-targets=[IP_ADDRESSES,...]` | OPTIONAL FLAGS | List of IPv4/IPv6 addresses or one domain name of the target name server that the zone will forward queries to. |
| `gcloud dns managed-zones create` | `--gkeclusters=[GKECLUSTERS,...]` | OPTIONAL FLAGS | List of GKE clusters that the zone should be visible in if the zone visibility is \[private\]. |
| `gcloud dns managed-zones create` | `--ksk-algorithm=KSK_ALGORITHM` | OPTIONAL FLAGS | String mnemonic specifying the DNSSEC algorithm of the key-signing key. |
| `gcloud dns managed-zones create` | `--ksk-key-length=KSK_KEY_LENGTH` | OPTIONAL FLAGS | Length of the key-signing key in bits. |
| `gcloud dns managed-zones create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dns managed-zones create` | `--location=LOCATION` | OPTIONAL FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns managed-zones create` | `--[no-]log-dns-queries` | OPTIONAL FLAGS | Specifies whether to enable query logging. |
| `gcloud dns managed-zones create` | `--managed-reverse-lookup` | OPTIONAL FLAGS | Specifies whether this zone is a managed reverse lookup zone, required for Cloud DNS to correctly resolve Non-RFC1918 PTR records. |
| `gcloud dns managed-zones create` | `--networks=[NETWORK,...]` | OPTIONAL FLAGS | List of networks that the zone should be visible in if the zone visibility is \[private\]. |
| `gcloud dns managed-zones create` | `--private-forwarding-targets=[IP_ADDRESSES,...]` | OPTIONAL FLAGS | List of IPv4/IPv6 addresses or one domain name of the target name server that the zone will forward queries to. |
| `gcloud dns managed-zones create` | `--service-directory-namespace=SERVICE_DIRECTORY_NAMESPACE` | OPTIONAL FLAGS | The fully qualified URL of the service directory namespace that should be associated with the zone. |
| `gcloud dns managed-zones create` | `--visibility=VISIBILITY` | OPTIONAL FLAGS | Visibility of the zone. Default: "public". |
| `gcloud dns managed-zones create` | `--zsk-algorithm=ZSK_ALGORITHM` | OPTIONAL FLAGS | String mnemonic specifying the DNSSEC algorithm of the key-signing key. |
| `gcloud dns managed-zones create` | `--zsk-key-length=ZSK_KEY_LENGTH` | OPTIONAL FLAGS | Length of the zone-signing key in bits. |
| `gcloud dns managed-zones create` | `--target-network=TARGET_NETWORK` | OPTIONAL FLAGS | Network ID of the Google Compute Engine private network to forward queries to. |
| `gcloud dns managed-zones create` | `--target-project=TARGET_PROJECT` | OPTIONAL FLAGS | Project ID of the Google Compute Engine private network to forward queries to. |
| `gcloud dns managed-zones delete` | `ZONE_NAME` | POSITIONAL ARGUMENTS | The name of the empty managed-zone to be deleted. |
| `gcloud dns managed-zones delete` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns managed-zones describe` | `ZONE` | POSITIONAL ARGUMENTS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud dns managed-zones describe` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns managed-zones get-iam-policy` | `ZONE` | POSITIONAL ARGUMENTS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud dns managed-zones list` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns managed-zones list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dns managed-zones list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dns managed-zones list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dns managed-zones list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dns managed-zones list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud dns managed-zones set-iam-policy` | `ZONE` | POSITIONAL ARGUMENTS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud dns managed-zones set-iam-policy` | `--policy-file=POLICY_FILE` | REQUIRED FLAGS | JSON or YAML file with the IAM policy |
| `gcloud dns managed-zones update` | `ZONE` | POSITIONAL ARGUMENTS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud dns managed-zones update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dns managed-zones update` | `--denial-of-existence=DENIAL_OF_EXISTENCE` | FLAGS | Requires DNSSEC enabled. |
| `gcloud dns managed-zones update` | `--description=DESCRIPTION` | FLAGS | Short description for the managed zone. |
| `gcloud dns managed-zones update` | `--dnssec-state=DNSSEC_STATE` | FLAGS | The DNSSEC state for this managed zone. |
| `gcloud dns managed-zones update` | `--forwarding-targets=[IP_ADDRESSES,...]` | FLAGS | List of IPv4/IPv6 addresses or one domain name of the target name server that the zone will forward queries to. |
| `gcloud dns managed-zones update` | `--gkeclusters=[GKECLUSTERS,...]` | FLAGS | List of GKE clusters that the zone should be visible in if the zone visibility is \[private\]. |
| `gcloud dns managed-zones update` | `--ksk-algorithm=KSK_ALGORITHM` | FLAGS | String mnemonic specifying the DNSSEC algorithm of the key-signing key. |
| `gcloud dns managed-zones update` | `--ksk-key-length=KSK_KEY_LENGTH` | FLAGS | Length of the key-signing key in bits. |
| `gcloud dns managed-zones update` | `--location=LOCATION` | FLAGS | Specifies the desired service location the request is sent to. |
| `gcloud dns managed-zones update` | `--[no-]log-dns-queries` | FLAGS | Specifies whether to enable query logging. |
| `gcloud dns managed-zones update` | `--managed-reverse-lookup` | FLAGS | Specifies whether this zone is a managed reverse lookup zone, required for Cloud DNS to correctly resolve Non-RFC1918 PTR records. |
| `gcloud dns managed-zones update` | `--networks=[NETWORK,...]` | FLAGS | List of networks that the zone should be visible in if the zone visibility is \[private\]. |
| `gcloud dns managed-zones update` | `--private-forwarding-targets=[IP_ADDRESSES,...]` | FLAGS | List of IPv4/IPv6 addresses or one domain name of the target name server that the zone will forward queries to. |
| `gcloud dns managed-zones update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud dns managed-zones update` | `--zsk-algorithm=ZSK_ALGORITHM` | FLAGS | String mnemonic specifying the DNSSEC algorithm of the key-signing key. |
| `gcloud dns managed-zones update` | `--zsk-key-length=ZSK_KEY_LENGTH` | FLAGS | Length of the zone-signing key in bits. |
| `gcloud dns managed-zones update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud dns managed-zones update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud dns managed-zones update` | `--target-network=TARGET_NETWORK` | FLAGS | Network ID of the Google Compute Engine private network to forward queries to. |
| `gcloud dns managed-zones update` | `--target-project=TARGET_PROJECT` | FLAGS | Project ID of the Google Compute Engine private network to forward queries to. |
| `gcloud alpha dns managed-zones config export` | `MANAGED_ZONE` | POSITIONAL ARGUMENTS | ID of the managed\_zone or fully qualified identifier for the managed\_zone. |
| `gcloud alpha dns managed-zones config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha dns managed-zones config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha dns managed-zones config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ZONE_ID`, `ZONE_NAME_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud dns managed-zones update` (added: `ZONE --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/managed-zones (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
