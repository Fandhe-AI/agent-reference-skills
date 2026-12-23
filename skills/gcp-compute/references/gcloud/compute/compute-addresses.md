---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses
---

# gcloud compute addresses

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute addresses create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute addresses create - reserve IP addresses

SYNOPSIS
    gcloud compute addresses create [NAME ...] [--description=DESCRIPTION]
        [--endpoint-type=ENDPOINT_TYPE] [--network=NETWORK]
        [--network-tier=NETWORK_TIER] [--prefix-length=PREFIX_LENGTH]
        [--purpose=PURPOSE] [--subnet=SUBNET]
        [--addresses=ADDRESS,[ADDRESS,...] | --ip-version=IP_VERSION]
        [--global | --region=REGION]
        [--internal-range=INTERNAL_RANGE | --ip-collection=IP_COLLECTION]
        [--network-attachment=NETWORK_ATTACHMENT
          : --service-class-id=SERVICE_CLASS_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute addresses create is used to reserve one or more IP
    addresses. Once an IP address is reserved, it will be associated with the
    project until it is released using 'gcloud compute addresses delete'.
    Ephemeral IP addresses that are in use by resources in the project can be
    reserved using the '--addresses' flag.

EXAMPLES
    To reserve three IP addresses in the 'us-central1' region, run:

        $ gcloud compute addresses create address-1 address-2 address-3 \
            --region=us-central1 \
            --project=PROJECT_ID

    To reserve ephemeral IP addresses '162.222.181.198' and '23.251.146.189'
    which are being used by virtual machine instances in the 'us-central1'
    region, run:

        $ gcloud compute addresses create \
            --addresses=162.222.181.198,23.251.146.189 --region=us-central1 \
            --project=PROJECT_ID

    In the above invocation, the two addresses will be assigned random names.

    To reserve an IP address named subnet-address-1 from the subnet 'default'
    in the 'us-central1' region, run:

        $ gcloud compute addresses create subnet-address-1 \
            --region=us-central1 --subnet=default \
            --project=PROJECT_ID

    To reserve an IP range '10.110.0.0/16' from the network 'default' for
    'VPC_PEERING', run:

        $ gcloud compute addresses create ip-range-1 --global \
            --addresses=10.110.0.0 --prefix-length=16 \
            --purpose=VPC_PEERING --network=default \
            --project=PROJECT_ID

    To reserve any IP range with prefix length '16' from the network 'default'
    for 'VPC_PEERING', run:

        $ gcloud compute addresses create ip-range-1 --global \
            --prefix-length=16 --purpose=VPC_PEERING --network=default \
            --project=PROJECT_ID

    To reserve an address from network 'default' for PRIVATE_SERVICE_CONNECT,
    run:

        $ gcloud compute addresses create psc-address-1 --global \
            --addresses=10.110.0.10 --purpose=PRIVATE_SERVICE_CONNECT \
            --network=default \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [NAME ...]
        Names of the addresses to create.

FLAGS
     --description=DESCRIPTION
        An optional textual description for the addresses.

     --endpoint-type=ENDPOINT_TYPE
        The endpoint type of the external IPv6 address to be reserved.
        ENDPOINT_TYPE must be one of: VM, NETLB.

     --network=NETWORK
        If specified, the network resource in which the address(es) should be
        reserved.

        This is only available for global internal address, which represents an
        internal IP range reservation from within the network.

     --network-tier=NETWORK_TIER
        The network tier to assign to the reserved IP addresses. NETWORK_TIER
        must be one of: PREMIUM, STANDARD. The default value is PREMIUM.

        While regional external addresses (--region specified, --subnet
        omitted) can use either PREMIUM or STANDARD, global external addresses
        (--global specified, --subnet omitted) can only use PREMIUM. Internal
        addresses can only use PREMIUM.

     --prefix-length=PREFIX_LENGTH
        The prefix length of the IP range. If the address is an IPv4 address,
        it must be a value between 8 and 30 inclusive. If the address is an
        IPv6 address, the only allowed value is 96. If not present, it means
        the address field is a single IP address.

        This field is not applicable to external IPv4 addresses or global IPv6
        addresses.

     --purpose=PURPOSE
        The purpose of the address resource. VPC_PEERING,
        SHARED_LOADBALANCER_VIP, GCE_ENDPOINT, IPSEC_INTERCONNECT, and
        PRIVATE_SERVICE_CONNECT are only applicable to internal addresses.
        PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0 and
        PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1 are only applicable to
        global external addresses. PURPOSE must be one of: VPC_PEERING,
        SHARED_LOADBALANCER_VIP, GCE_ENDPOINT, IPSEC_INTERCONNECT,
        PRIVATE_SERVICE_CONNECT, PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0,
        PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1.

     --subnet=SUBNET
        If specified, the subnet name in which the address(es) should be
        reserved. The subnet must be in the same region as the address.

        The address will represent an internal IP reservation from within the
        subnet. If --address is specified, it must be within the subnet's IP
        range.

        May not be specified with --global.

     At most one of these can be specified:

       --addresses=ADDRESS,[ADDRESS,...]
          Ephemeral IP addresses to promote to reserved status. Only addresses
          that are being used by resources in the project can be promoted. When
          providing this flag, a parallel list of names for the addresses can
          be provided. For example,

              $ gcloud compute addresses create ADDRESS-1 ADDRESS-2             \
                --addresses 162.222.181.197,162.222.181.198             \
                --region us-central1

          will result in 162.222.181.197 being reserved as 'ADDRESS-1' and
          162.222.181.198 as 'ADDRESS-2'. If no names are given,
          server-generated names will be assigned to the IP addresses.

       --ip-version=IP_VERSION
          Version of the IP address to be allocated and reserved. The default
          is IPV4.

          IP version can only be specified for global addresses that are
          generated automatically (i.e., along with the --global flag, given
          --addresses is not specified) and if the --network-tier is PREMIUM.

          IP_VERSION must be one of: IPV4, IPV6.

     At most one of these can be specified:

       --global
          If set, the addresses are global.

       --region=REGION
          Region of the addresses to create. Overrides the default
          compute/region property value for this command invocation.

     At most one of these can be specified:

       --internal-range=INTERNAL_RANGE
          If specified, the internal range from which to allocate the global
          internal IP address.

       --ip-collection=IP_COLLECTION
          If specified, the public delegated prefix (PDP) from which to
          allocate the BYOIP IP address. If an IPv4 PDP is used, the PDP must
          support enhanced IPv4 allocations. If an IPv6 PDP is used, the PDP
          must be in EXTERNAL_IPV6_FORWARDING_RULE_CREATION mode. If not
          specified, the address will be allocated from the Google-owned IP
          pool.

     Flags for reserving an address with a network attachment.

     --network-attachment=NETWORK_ATTACHMENT
        Regional network attachment resource in which the address(es) should be
        reserved.

        This is used to reserve an internal IP address for a PSC interface.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --service-class-id=SERVICE_CLASS_ID
        Regional Service Class ID of the producer service associated with the
        address.

        This is used in conjunction with --network-attachment to authorize
        address reservation based on the service class. Can only be specified
        if --network-attachment is also specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute addresses create

        $ gcloud beta compute addresses create
```

### gcloud compute addresses delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute addresses delete - release reserved IP addresses

SYNOPSIS
    gcloud compute addresses delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute addresses delete releases one or more Compute Engine IP
    addresses.

EXAMPLES
    To release an address with the name 'address-name', run:

        $ gcloud compute addresses delete address-name \
            --project=PROJECT_ID

    To release two addresses with the names 'address-name1' and
    'address-name2', run:

        $ gcloud compute addresses delete address-name1 address-name2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the addresses to delete.

FLAGS
     At most one of these can be specified:

       --global
          If set, the addresses are global.

       --region=REGION
          Region of the addresses to delete. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute addresses delete

        $ gcloud beta compute addresses delete
```

### gcloud compute addresses describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute addresses describe - display detailed information about a
        reserved static address

SYNOPSIS
    gcloud compute addresses describe NAME [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute addresses describe displays all data associated with a
    reserved static address in a project.

EXAMPLES
    To get details about a global address, run:

        $ gcloud compute addresses describe NAME_ID --global \
            --project=PROJECT_ID

    To get details about a regional address, run:

        $ gcloud compute addresses describe NAME_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the address to describe.

FLAGS
     At most one of these can be specified:

       --global
          If set, the address is global.

       --region=REGION
          Region of the address to describe. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute addresses describe

        $ gcloud beta compute addresses describe
```

### gcloud compute addresses list

```text
NAME
    gcloud compute addresses list - list addresses

SYNOPSIS
    gcloud compute addresses list [NAME ...] [--regexp=REGEXP, -r REGEXP]
        [--global | --regions=[REGION,...]] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute addresses list lists summary information of addresses in a
    project. The --uri option can be used to display URIs instead. Users who
    want to see more data should use gcloud compute addresses describe.

    By default, global addresses and addresses from all regions are listed. The
    results can be narrowed down by providing the --regions or --global flag.

EXAMPLES
    To list all addresses in a project in table form, run:

        $ gcloud compute addresses list

    To list the URIs of all addresses in a project, run:

        $ gcloud compute addresses list --uri

    To list all of the global addresses in a project, run:

        $ gcloud compute addresses list --global

    To list all of the addresses from the us-central1 region, run:

        $ gcloud compute addresses list --filter=region:us-central1

POSITIONAL ARGUMENTS
     [NAME ...]
        (DEPRECATED) If provided, show details for the specified names and/or
        URIs of resources.

        Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )"
        instead.

FLAGS
     --regexp=REGEXP, -r REGEXP
        (DEPRECATED) Regular expression to filter the names of the results on.
        Any names that do not match the entire regular expression will be
        filtered out.

        Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.

     At most one of these can be specified:

       --global
          If provided, only global resources are shown.

       --regions=[REGION,...]
          If provided, only regional resources are shown. If arguments are
          provided, only resources from the given regions are shown.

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

        $ gcloud alpha compute addresses list

        $ gcloud beta compute addresses list
```

### gcloud compute addresses move

Adapted (not in the official docs): in this help text, the `move` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute addresses move - move an address to another project

SYNOPSIS
    gcloud compute addresses move NAME --target-project=TARGET_PROJECT
        [--description=DESCRIPTION] [--new-name=NEW_NAME]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command moves address external-ip1 in region us-central1 to
    project test-playground with new address name test-ip1:

        $ gcloud compute addresses move external-ip1 --new-name=test-ip1 \
           --target-project=test-playground --region=us-central1 \
           --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the address to operate on.

REQUIRED FLAGS
     --target-project=TARGET_PROJECT
        The target project to move address to. It can be either a project name
        or a project numerical ID. It must not be the same as the current
        project.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of moved new address.

     --new-name=NEW_NAME
        Name of moved new address. If not specified, current address's name is
        used.

     At most one of these can be specified:

       --global
          If set, the address is global.

       --region=REGION
          Region of the address to operate on. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute addresses move

        $ gcloud beta compute addresses move
```

### gcloud compute addresses update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`NAME --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute addresses update - update an address's labels

SYNOPSIS
    gcloud compute addresses update NAME [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute addresses update updates labels for a Compute Engine
    address.

EXAMPLES
    To add/update labels 'k0' and 'k1' and remove labels with key 'k3' for
    address 'example-address', run:

        $ gcloud compute addresses update example-address \
            --region=us-central1 --update-labels=k0=value1,k1=value2 \
            --remove-labels=k3 \
            --project=PROJECT_ID

    Labels can be used to identify the address and to filter them as in:

        $ gcloud compute addresses list --filter='labels.k1:value2' \
            --project=PROJECT_ID

    To list existing labels for address 'example-address', run:

        $ gcloud compute addresses describe example-address \
            --format="default(labels)" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the address to operate on.

FLAGS
     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud compute addresses update NAME --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud compute addresses update NAME --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --global
          If set, the address is global.

       --region=REGION
          Region of the address to operate on. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute addresses update

        $ gcloud beta compute addresses update
```

### gcloud beta compute addresses create

```text
NAME
    gcloud beta compute addresses create - reserve IP addresses

SYNOPSIS
    gcloud beta compute addresses create [NAME ...] [--description=DESCRIPTION]
        [--endpoint-type=ENDPOINT_TYPE] [--network=NETWORK]
        [--network-tier=NETWORK_TIER] [--prefix-length=PREFIX_LENGTH]
        [--purpose=PURPOSE] [--subnet=SUBNET]
        [--addresses=ADDRESS,[ADDRESS,...] | --ip-version=IP_VERSION]
        [--global | --region=REGION]
        [--internal-range=INTERNAL_RANGE | --ip-collection=IP_COLLECTION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute addresses delete

```text
NAME
    gcloud beta compute addresses delete - release reserved IP addresses

SYNOPSIS
    gcloud beta compute addresses delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute addresses describe

```text
NAME
    gcloud beta compute addresses describe - display detailed information about
        a reserved static address

SYNOPSIS
    gcloud beta compute addresses describe NAME [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute addresses list

```text
NAME
    gcloud beta compute addresses list - list addresses

SYNOPSIS
    gcloud beta compute addresses list [NAME ...] [--regexp=REGEXP, -r REGEXP]
        [--global | --regions=[REGION,...]] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute addresses move

```text
NAME
    gcloud beta compute addresses move - move an address to another project

SYNOPSIS
    gcloud beta compute addresses move NAME --target-project=TARGET_PROJECT
        [--description=DESCRIPTION] [--new-name=NEW_NAME]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute addresses update

```text
NAME
    gcloud beta compute addresses update - update an address's labels

SYNOPSIS
    gcloud beta compute addresses update NAME [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute addresses config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute addresses config export - export the configuration for
        a Compute Engine address

SYNOPSIS
    gcloud alpha compute addresses config export
        ([ADDRESS : --region=REGION] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for an address, run:

        $ gcloud alpha compute addresses config export my-address \
            --project=PROJECT_ID \
            --region=REGION

    To export the configuration for an address to a file, run:

        $ gcloud alpha compute addresses config export my-address \
            --path=/path/to/dir/ \
            --project=PROJECT_ID \
            --region=REGION

    To export the configuration for an address in Terraform HCL format, run:

        $ gcloud alpha compute addresses config export my-address \
            --resource-format=terraform \
            --project=PROJECT_ID \
            --region=REGION

    To export the configurations for all addresses within a project, run:

        $ gcloud alpha compute addresses config export --all \
            --project=PROJECT_ID
```

### gcloud alpha compute addresses create

```text
NAME
    gcloud alpha compute addresses create - reserve IP addresses

SYNOPSIS
    gcloud alpha compute addresses create [NAME ...]
        [--description=DESCRIPTION] [--endpoint-type=ENDPOINT_TYPE]
        [--network=NETWORK] [--network-tier=NETWORK_TIER]
        [--prefix-length=PREFIX_LENGTH] [--purpose=PURPOSE] [--subnet=SUBNET]
        [--addresses=ADDRESS,[ADDRESS,...] | --ip-version=IP_VERSION]
        [--global | --region=REGION]
        [--internal-range=INTERNAL_RANGE | --ip-collection=IP_COLLECTION]
        [--network-attachment=NETWORK_ATTACHMENT
          : --service-class-id=SERVICE_CLASS_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute addresses delete

```text
NAME
    gcloud alpha compute addresses delete - release reserved IP addresses

SYNOPSIS
    gcloud alpha compute addresses delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute addresses describe

```text
NAME
    gcloud alpha compute addresses describe - display detailed information
        about a reserved static address

SYNOPSIS
    gcloud alpha compute addresses describe NAME [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute addresses get-owner-instance

```text
NAME
    gcloud alpha compute addresses get-owner-instance - get the owner instance
        of a Google Compute Engine global address

SYNOPSIS
    gcloud alpha compute addresses get-owner-instance IP_ADDRESS
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the owner instance of IP address 1.2.3.4, run:

        $ gcloud alpha compute addresses get-owner-instance 1.2.3.4
```

### gcloud alpha compute addresses list

```text
NAME
    gcloud alpha compute addresses list - list addresses

SYNOPSIS
    gcloud alpha compute addresses list [NAME ...] [--regexp=REGEXP, -r REGEXP]
        [--global | --regions=[REGION,...]] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute addresses move

```text
NAME
    gcloud alpha compute addresses move - move an address to another project

SYNOPSIS
    gcloud alpha compute addresses move NAME --target-project=TARGET_PROJECT
        [--description=DESCRIPTION] [--new-name=NEW_NAME]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute addresses test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute addresses test-iam-permissions - test IAM permissions
        for a Compute Engine address

SYNOPSIS
    gcloud alpha compute addresses test-iam-permissions NAME
        --permissions=[PERMISSION,...] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has the compute.addresses.get permission on the
    regional address my-address in region us-central1, run:

        $ gcloud alpha compute addresses test-iam-permissions my-address \
            --region=us-central1 --permissions=compute.addresses.get \
            --project=PROJECT_ID

    To test if the caller has the compute.globalAddresses.get permission on the
    global address my-address, run:

        $ gcloud alpha compute addresses test-iam-permissions my-address \
            --global --permissions=compute.globalAddresses.get \
            --project=PROJECT_ID
```

### gcloud alpha compute addresses update

```text
NAME
    gcloud alpha compute addresses update - update an address's labels

SYNOPSIS
    gcloud alpha compute addresses update NAME
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute addresses create` | `[NAME ...]` | POSITIONAL ARGUMENTS | Names of the addresses to create. |
| `gcloud compute addresses create` | `--description=DESCRIPTION` | FLAGS | An optional textual description for the addresses. |
| `gcloud compute addresses create` | `--endpoint-type=ENDPOINT_TYPE` | FLAGS | The endpoint type of the external IPv6 address to be reserved. |
| `gcloud compute addresses create` | `--network=NETWORK` | FLAGS | If specified, the network resource in which the address(es) should be reserved. |
| `gcloud compute addresses create` | `--network-tier=NETWORK_TIER` | FLAGS | The network tier to assign to the reserved IP addresses. |
| `gcloud compute addresses create` | `--prefix-length=PREFIX_LENGTH` | FLAGS | The prefix length of the IP range. |
| `gcloud compute addresses create` | `--purpose=PURPOSE` | FLAGS | The purpose of the address resource. |
| `gcloud compute addresses create` | `--subnet=SUBNET` | FLAGS | If specified, the subnet name in which the address(es) should be reserved. |
| `gcloud compute addresses create` | `--addresses=ADDRESS,[ADDRESS,...]` | FLAGS | Ephemeral IP addresses to promote to reserved status. |
| `gcloud compute addresses create` | `--ip-version=IP_VERSION` | FLAGS | Version of the IP address to be allocated and reserved. |
| `gcloud compute addresses create` | `--global` | FLAGS | If set, the addresses are global. |
| `gcloud compute addresses create` | `--region=REGION` | FLAGS | Region of the addresses to create. |
| `gcloud compute addresses create` | `--internal-range=INTERNAL_RANGE` | FLAGS | If specified, the internal range from which to allocate the global internal IP address. |
| `gcloud compute addresses create` | `--ip-collection=IP_COLLECTION` | FLAGS | If specified, the public delegated prefix (PDP) from which to allocate the BYOIP IP address. |
| `gcloud compute addresses create` | `--network-attachment=NETWORK_ATTACHMENT` | FLAGS | Regional network attachment resource in which the address(es) should be reserved. |
| `gcloud compute addresses create` | `--service-class-id=SERVICE_CLASS_ID` | FLAGS | Regional Service Class ID of the producer service associated with the address. |
| `gcloud compute addresses delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the addresses to delete. |
| `gcloud compute addresses delete` | `--global` | FLAGS | If set, the addresses are global. |
| `gcloud compute addresses delete` | `--region=REGION` | FLAGS | Region of the addresses to delete. |
| `gcloud compute addresses describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the address to describe. |
| `gcloud compute addresses describe` | `--global` | FLAGS | If set, the address is global. |
| `gcloud compute addresses describe` | `--region=REGION` | FLAGS | Region of the address to describe. |
| `gcloud compute addresses list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute addresses list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute addresses list` | `--global` | FLAGS | If provided, only global resources are shown. |
| `gcloud compute addresses list` | `--regions=[REGION,...]` | FLAGS | If provided, only regional resources are shown. |
| `gcloud compute addresses list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute addresses list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute addresses list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute addresses list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute addresses list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute addresses move` | `NAME` | POSITIONAL ARGUMENTS | Name of the address to operate on. |
| `gcloud compute addresses move` | `--target-project=TARGET_PROJECT` | REQUIRED FLAGS | The target project to move address to. |
| `gcloud compute addresses move` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of moved new address. |
| `gcloud compute addresses move` | `--new-name=NEW_NAME` | OPTIONAL FLAGS | Name of moved new address. |
| `gcloud compute addresses move` | `--global` | OPTIONAL FLAGS | If set, the address is global. |
| `gcloud compute addresses move` | `--region=REGION` | OPTIONAL FLAGS | Region of the address to operate on. |
| `gcloud compute addresses update` | `NAME` | POSITIONAL ARGUMENTS | Name of the address to operate on. |
| `gcloud compute addresses update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud compute addresses update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud compute addresses update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud compute addresses update` | `--global` | FLAGS | If set, the address is global. |
| `gcloud compute addresses update` | `--region=REGION` | FLAGS | Region of the address to operate on. |
| `gcloud alpha compute addresses config export` | `ADDRESS` | POSITIONAL ARGUMENTS | ID of the address or fully qualified identifier for the address. |
| `gcloud alpha compute addresses config export` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud alpha compute addresses config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha compute addresses config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha compute addresses config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |
| `gcloud alpha compute addresses get-owner-instance` | `IP_ADDRESS` | POSITIONAL ARGUMENTS | IP address to get the owner instance for. |
| `gcloud alpha compute addresses test-iam-permissions` | `NAME` | POSITIONAL ARGUMENTS | Name of the address to test-iam-permissions. |
| `gcloud alpha compute addresses test-iam-permissions` | `--permissions=[PERMISSION,...]` | REQUIRED FLAGS | The set of permissions to check for the resource. |
| `gcloud alpha compute addresses test-iam-permissions` | `--global` | OPTIONAL FLAGS | If set, the address is global. |
| `gcloud alpha compute addresses test-iam-permissions` | `--region=REGION` | OPTIONAL FLAGS | Region of the address to test-iam-permissions. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `move` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`. Apart from the `--clear-labels` examples (see the labels line below), the `$ gcloud` examples inside the flag descriptions and the command descriptions of the help text do not name the project (this page does not add `--project` to them); add `--project` with the ID of the target project (and your resource IDs) when you run one.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud compute addresses update` (added: `NAME --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute addresses list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute addresses list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples and flag descriptions marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
