---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/org-address-groups
---

# gcloud network-security org-address-groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-security org-address-groups add-items

```text
NAME
    gcloud network-security org-address-groups add-items - add items to an
        address group of organization

SYNOPSIS
    gcloud network-security org-address-groups add-items
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--items=[ITEMS,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add items to an existing address group of organization.

EXAMPLES
    Add an item to an address group named my-address-group of organization
    1234.

        $ gcloud network-security org-address-groups add-items \
            my-address-group --items=192.168.1.1 --organization=1234

POSITIONAL ARGUMENTS
     Address group resource - Name of the address group to be updated. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       ADDRESS_GROUP
          ID of the address group or fully qualified identifier for the address
          group.

          To set the address_group attribute:
          + provide the argument address_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization number.

          To set the organization attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --items=[ITEMS,...]
        Items to be added to the address group.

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

        $ gcloud alpha network-security org-address-groups add-items

        $ gcloud beta network-security org-address-groups add-items
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-security org-address-groups add-items ADDRESS_GROUP_ID \
    --location=global \
    --items=192.168.1.1 \
    --organization=ORGANIZATION_ID
```

### gcloud network-security org-address-groups clone-items

```text
NAME
    gcloud network-security org-address-groups clone-items - clone items from
        source address group of organization

SYNOPSIS
    gcloud network-security org-address-groups clone-items
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Clone items from source address group of organization.

EXAMPLES
    Clone items from source address group named other-address-group of
    organization 1234.

        $ gcloud network-security org-address-groups clone-items \
            my-address-group --organization=1234 \
            --source=other-address-group

POSITIONAL ARGUMENTS
     Address group resource - Name of the address group to be updated. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       ADDRESS_GROUP
          ID of the address group or fully qualified identifier for the address
          group.

          To set the address_group attribute:
          + provide the argument address_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization number.

          To set the organization attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --source=SOURCE
        Source address group to be cloned from.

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

        $ gcloud alpha network-security org-address-groups clone-items

        $ gcloud beta network-security org-address-groups clone-items
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-security org-address-groups clone-items ADDRESS_GROUP_ID \
    --location=global \
    --organization=ORGANIZATION_ID \
    --source=other-address-group
```

### gcloud network-security org-address-groups create

```text
NAME
    gcloud network-security org-address-groups create - create an address group

SYNOPSIS
    gcloud network-security org-address-groups create
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        --capacity=CAPACITY --type=TYPE [--async] [--description=DESCRIPTION]
        [--items=[ITEMS,...]] [--labels=[KEY=VALUE,...]]
        [--purpose=[PURPOSE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new address group with the given name.

EXAMPLES
    Create an address group with the name my-address-group, type IPV4, capacity
    100 and the description optional description.

        $ gcloud network-security org-address-groups create \
            my-address-group --type=IPV4 --capacity=100 \
            --description="optional description" --organization=1234

POSITIONAL ARGUMENTS
     Address group resource - Name of the address group to be created. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       ADDRESS_GROUP
          ID of the address group or fully qualified identifier for the address
          group.

          To set the address_group attribute:
          + provide the argument address_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization number.

          To set the organization attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

REQUIRED FLAGS
     --capacity=CAPACITY
        Capacity of the address group.

     --type=TYPE
        Type of the address group. TYPE must be one of: ipv4, ipv6.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the address group.

     --items=[ITEMS,...]
        Items of the address group.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

     --purpose=[PURPOSE,...]
        List of Address Group purposes. PURPOSE must be one of: cloud-armor,
        default.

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

        $ gcloud alpha network-security org-address-groups create

        $ gcloud beta network-security org-address-groups create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-security org-address-groups create my-address-group \
    --location=global \
    --type=IPV4 \
    --capacity=100 \
    --description="optional description" \
    --organization=ORGANIZATION_ID
```

### gcloud network-security org-address-groups delete

```text
NAME
    gcloud network-security org-address-groups delete - delete address group

SYNOPSIS
    gcloud network-security org-address-groups delete
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified address group.

EXAMPLES
    To delete an address group called 'my-address-group', run:

        $ gcloud network-security org-address-groups delete \
            my-address-group --location=global --organization=1234

POSITIONAL ARGUMENTS
     Address group resource - Name of the address group you want to delete. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       ADDRESS_GROUP
          ID of the address group or fully qualified identifier for the address
          group.

          To set the address_group attribute:
          + provide the argument address_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization number.

          To set the organization attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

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

        $ gcloud alpha network-security org-address-groups delete

        $ gcloud beta network-security org-address-groups delete
```

### gcloud network-security org-address-groups describe

```text
NAME
    gcloud network-security org-address-groups describe - describe an address
        group

SYNOPSIS
    gcloud network-security org-address-groups describe
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details of an address group.

EXAMPLES
    Show details about an address group named my-address-group.

        $ gcloud network-security org-address-groups describe \
            my-address-group --organization=1234

POSITIONAL ARGUMENTS
     Address group resource - Name of the address group to be described. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       ADDRESS_GROUP
          ID of the address group or fully qualified identifier for the address
          group.

          To set the address_group attribute:
          + provide the argument address_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization number.

          To set the organization attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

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

        $ gcloud alpha network-security org-address-groups describe

        $ gcloud beta network-security org-address-groups describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-security org-address-groups describe ADDRESS_GROUP_ID \
    --location=global \
    --organization=ORGANIZATION_ID
```

### gcloud network-security org-address-groups list

```text
NAME
    gcloud network-security org-address-groups list - list address groups

SYNOPSIS
    gcloud network-security org-address-groups list
        (--location=LOCATION : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all address groups in the specified location of an organization.

EXAMPLES
    To list address groups in an organization, run:

        $ gcloud network-security org-address-groups list \
            --location=global --organization=1234

REQUIRED FLAGS
     Location resource - The organization of the address groups to display. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --organization=ORGANIZATION
          Organization number.

          To set the organization attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --organization on the command line.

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

        $ gcloud alpha network-security org-address-groups list

        $ gcloud beta network-security org-address-groups list
```

### gcloud network-security org-address-groups list-references

```text
NAME
    gcloud network-security org-address-groups list-references - lists
        References of an Organization Address Group

SYNOPSIS
    gcloud network-security org-address-groups list-references
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists References of an Organization Address Group.

EXAMPLES
    To list References of address group named my-address-group.

        $ gcloud network-security org-address-groups list-references \
            my-address-group

POSITIONAL ARGUMENTS
     Address group resource - address group group help. The arguments in this
     group can be used to specify the attributes of this resource.

     This must be specified.

       ADDRESS_GROUP
          ID of the address group or fully qualified identifier for the address
          group.

          To set the address_group attribute:
          + provide the argument ADDRESS_GROUP on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument ADDRESS_GROUP on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization number.

          To set the organization attribute:
          + provide the argument ADDRESS_GROUP on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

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

        $ gcloud alpha network-security org-address-groups list-references

        $ gcloud beta network-security org-address-groups list-references
```

### gcloud network-security org-address-groups remove-items

```text
NAME
    gcloud network-security org-address-groups remove-items - remove items from
        an address group of organization

SYNOPSIS
    gcloud network-security org-address-groups remove-items
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--items=[ITEMS,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove items from an existing address group of organization.

EXAMPLES
    Remove an item from an address group named my-address-group of organization
    1234.

        $ gcloud network-security org-address-groups remove-items \
            my-address-group --items=192.168.1.1 --organization=1234

POSITIONAL ARGUMENTS
     Address group resource - Name of the address group to be updated. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       ADDRESS_GROUP
          ID of the address group or fully qualified identifier for the address
          group.

          To set the address_group attribute:
          + provide the argument address_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization number.

          To set the organization attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --items=[ITEMS,...]
        Items to be removed from the address group.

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

        $ gcloud alpha network-security org-address-groups remove-items

        $ gcloud beta network-security org-address-groups remove-items
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-security org-address-groups remove-items ADDRESS_GROUP_ID \
    --location=global \
    --items=192.168.1.1 \
    --organization=ORGANIZATION_ID
```

### gcloud network-security org-address-groups update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires (`ADDRESS_GROUP_ID --location=LOCATION --organization=ORGANIZATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security org-address-groups update - update an address group

SYNOPSIS
    gcloud network-security org-address-groups update
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--description=DESCRIPTION] [--items=[ITEMS,...]]
        [--purpose=[PURPOSE,...]] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the details of an address group.

EXAMPLES
    Update description of an address group named my-address-group.

        $ gcloud network-security org-address-groups update \
            my-address-group --description="New description" \
            --organization=1234

POSITIONAL ARGUMENTS
     Address group resource - Name of the address group to be updated. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       ADDRESS_GROUP
          ID of the address group or fully qualified identifier for the address
          group.

          To set the address_group attribute:
          + provide the argument address_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization number.

          To set the organization attribute:
          + provide the argument address_group on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        New description of the address group.

     --items=[ITEMS,...]
        Items of the address group.

     --purpose=[PURPOSE,...]
        List of Address Group purposes. PURPOSE must be one of: cloud-armor,
        default.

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

              $ gcloud network-security org-address-groups update ADDRESS_GROUP_ID --location=LOCATION --organization=ORGANIZATION --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud network-security org-address-groups update ADDRESS_GROUP_ID --location=LOCATION --organization=ORGANIZATION --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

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

        $ gcloud alpha network-security org-address-groups update

        $ gcloud beta network-security org-address-groups update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-security org-address-groups update ADDRESS_GROUP_ID \
    --location=global \
    --description="New description" \
    --organization=ORGANIZATION_ID
```

### gcloud beta network-security org-address-groups add-items

```text
NAME
    gcloud beta network-security org-address-groups add-items - add items to an
        address group of organization

SYNOPSIS
    gcloud beta network-security org-address-groups add-items
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--items=[ITEMS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security org-address-groups clone-items

```text
NAME
    gcloud beta network-security org-address-groups clone-items - clone items
        from source address group of organization

SYNOPSIS
    gcloud beta network-security org-address-groups clone-items
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security org-address-groups create

```text
NAME
    gcloud beta network-security org-address-groups create - create an address
        group

SYNOPSIS
    gcloud beta network-security org-address-groups create
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        --capacity=CAPACITY --type=TYPE [--async] [--description=DESCRIPTION]
        [--items=[ITEMS,...]] [--labels=[KEY=VALUE,...]]
        [--purpose=[PURPOSE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security org-address-groups delete

```text
NAME
    gcloud beta network-security org-address-groups delete - delete address
        group

SYNOPSIS
    gcloud beta network-security org-address-groups delete
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security org-address-groups describe

```text
NAME
    gcloud beta network-security org-address-groups describe - describe an
        address group

SYNOPSIS
    gcloud beta network-security org-address-groups describe
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security org-address-groups list

```text
NAME
    gcloud beta network-security org-address-groups list - list address groups

SYNOPSIS
    gcloud beta network-security org-address-groups list
        (--location=LOCATION : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security org-address-groups list-references

```text
NAME
    gcloud beta network-security org-address-groups list-references - lists
        References of an Organization Address Group

SYNOPSIS
    gcloud beta network-security org-address-groups list-references
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security org-address-groups remove-items

```text
NAME
    gcloud beta network-security org-address-groups remove-items - remove items
        from an address group of organization

SYNOPSIS
    gcloud beta network-security org-address-groups remove-items
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--items=[ITEMS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security org-address-groups update

```text
NAME
    gcloud beta network-security org-address-groups update - update an address
        group

SYNOPSIS
    gcloud beta network-security org-address-groups update
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--description=DESCRIPTION] [--items=[ITEMS,...]]
        [--purpose=[PURPOSE,...]] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security org-address-groups add-items

```text
NAME
    gcloud alpha network-security org-address-groups add-items - add items to
        an address group of organization

SYNOPSIS
    gcloud alpha network-security org-address-groups add-items
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--items=[ITEMS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security org-address-groups clone-items

```text
NAME
    gcloud alpha network-security org-address-groups clone-items - clone items
        from source address group of organization

SYNOPSIS
    gcloud alpha network-security org-address-groups clone-items
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security org-address-groups create

```text
NAME
    gcloud alpha network-security org-address-groups create - create an address
        group

SYNOPSIS
    gcloud alpha network-security org-address-groups create
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        --capacity=CAPACITY --type=TYPE [--async] [--description=DESCRIPTION]
        [--items=[ITEMS,...]] [--labels=[KEY=VALUE,...]]
        [--purpose=[PURPOSE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security org-address-groups delete

```text
NAME
    gcloud alpha network-security org-address-groups delete - delete address
        group

SYNOPSIS
    gcloud alpha network-security org-address-groups delete
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security org-address-groups describe

```text
NAME
    gcloud alpha network-security org-address-groups describe - describe an
        address group

SYNOPSIS
    gcloud alpha network-security org-address-groups describe
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security org-address-groups force-start-progressive-rollout

```text
NAME
    gcloud alpha network-security org-address-groups
        force-start-progressive-rollout - force start progressive rollout of an
        Organization Address Group

SYNOPSIS
    gcloud alpha network-security org-address-groups
        force-start-progressive-rollout
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To force start progressive rollout of address group named my-address-group.

        $ gcloud alpha network-security org-address-groups \
            force-start-progressive-rollout my-address-group \
            --organization=1234
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud alpha network-security org-address-groups force-start-progressive-rollout ADDRESS_GROUP_ID \
    --location=global \
    --organization=ORGANIZATION_ID
```

### gcloud alpha network-security org-address-groups list

```text
NAME
    gcloud alpha network-security org-address-groups list - list address groups

SYNOPSIS
    gcloud alpha network-security org-address-groups list
        (--location=LOCATION : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security org-address-groups list-references

```text
NAME
    gcloud alpha network-security org-address-groups list-references - lists
        References of an Organization Address Group

SYNOPSIS
    gcloud alpha network-security org-address-groups list-references
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security org-address-groups remove-items

```text
NAME
    gcloud alpha network-security org-address-groups remove-items - remove
        items from an address group of organization

SYNOPSIS
    gcloud alpha network-security org-address-groups remove-items
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--items=[ITEMS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security org-address-groups update

```text
NAME
    gcloud alpha network-security org-address-groups update - update an address
        group

SYNOPSIS
    gcloud alpha network-security org-address-groups update
        (ADDRESS_GROUP : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--description=DESCRIPTION] [--items=[ITEMS,...]]
        [--purpose=[PURPOSE,...]] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-security org-address-groups add-items` | `ADDRESS_GROUP` | POSITIONAL ARGUMENTS | ID of the address group or fully qualified identifier for the address group. |
| `gcloud network-security org-address-groups add-items` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security org-address-groups add-items` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization number. |
| `gcloud network-security org-address-groups add-items` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security org-address-groups add-items` | `--items=[ITEMS,...]` | FLAGS | Items to be added to the address group. |
| `gcloud network-security org-address-groups clone-items` | `ADDRESS_GROUP` | POSITIONAL ARGUMENTS | ID of the address group or fully qualified identifier for the address group. |
| `gcloud network-security org-address-groups clone-items` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security org-address-groups clone-items` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization number. |
| `gcloud network-security org-address-groups clone-items` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security org-address-groups clone-items` | `--source=SOURCE` | FLAGS | Source address group to be cloned from. |
| `gcloud network-security org-address-groups create` | `ADDRESS_GROUP` | POSITIONAL ARGUMENTS | ID of the address group or fully qualified identifier for the address group. |
| `gcloud network-security org-address-groups create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security org-address-groups create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization number. |
| `gcloud network-security org-address-groups create` | `--capacity=CAPACITY` | REQUIRED FLAGS | Capacity of the address group. |
| `gcloud network-security org-address-groups create` | `--type=TYPE` | REQUIRED FLAGS | Type of the address group. |
| `gcloud network-security org-address-groups create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security org-address-groups create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the address group. |
| `gcloud network-security org-address-groups create` | `--items=[ITEMS,...]` | OPTIONAL FLAGS | Items of the address group. |
| `gcloud network-security org-address-groups create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-security org-address-groups create` | `--purpose=[PURPOSE,...]` | OPTIONAL FLAGS | List of Address Group purposes. |
| `gcloud network-security org-address-groups delete` | `ADDRESS_GROUP` | POSITIONAL ARGUMENTS | ID of the address group or fully qualified identifier for the address group. |
| `gcloud network-security org-address-groups delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security org-address-groups delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization number. |
| `gcloud network-security org-address-groups delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security org-address-groups describe` | `ADDRESS_GROUP` | POSITIONAL ARGUMENTS | ID of the address group or fully qualified identifier for the address group. |
| `gcloud network-security org-address-groups describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security org-address-groups describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization number. |
| `gcloud network-security org-address-groups list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-security org-address-groups list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization number. |
| `gcloud network-security org-address-groups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security org-address-groups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security org-address-groups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security org-address-groups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-security org-address-groups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-security org-address-groups list-references` | `ADDRESS_GROUP` | POSITIONAL ARGUMENTS | ID of the address group or fully qualified identifier for the address group. |
| `gcloud network-security org-address-groups list-references` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security org-address-groups list-references` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization number. |
| `gcloud network-security org-address-groups list-references` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security org-address-groups list-references` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security org-address-groups list-references` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security org-address-groups list-references` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-security org-address-groups list-references` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-security org-address-groups remove-items` | `ADDRESS_GROUP` | POSITIONAL ARGUMENTS | ID of the address group or fully qualified identifier for the address group. |
| `gcloud network-security org-address-groups remove-items` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security org-address-groups remove-items` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization number. |
| `gcloud network-security org-address-groups remove-items` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security org-address-groups remove-items` | `--items=[ITEMS,...]` | FLAGS | Items to be removed from the address group. |
| `gcloud network-security org-address-groups update` | `ADDRESS_GROUP` | POSITIONAL ARGUMENTS | ID of the address group or fully qualified identifier for the address group. |
| `gcloud network-security org-address-groups update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security org-address-groups update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization number. |
| `gcloud network-security org-address-groups update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security org-address-groups update` | `--description=DESCRIPTION` | FLAGS | New description of the address group. |
| `gcloud network-security org-address-groups update` | `--items=[ITEMS,...]` | FLAGS | Items of the address group. |
| `gcloud network-security org-address-groups update` | `--purpose=[PURPOSE,...]` | FLAGS | List of Address Group purposes. |
| `gcloud network-security org-address-groups update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud network-security org-address-groups update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud network-security org-address-groups update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud alpha network-security org-address-groups force-start-progressive-rollout` | `ADDRESS_GROUP` | POSITIONAL ARGUMENTS | ID of the address group or fully qualified identifier for the address group. |
| `gcloud alpha network-security org-address-groups force-start-progressive-rollout` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud alpha network-security org-address-groups force-start-progressive-rollout` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization number. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ADDRESS_GROUP_ID`, `ORGANIZATION_ID`), also in their descriptions; replace them with your values.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud network-security org-address-groups update` (added: `ADDRESS_GROUP_ID --location=LOCATION --organization=ORGANIZATION`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` example here uses `--organization=ORGANIZATION_ID` (and placeholders for the address group ID and `--location`), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same organization, location and ID as the change. Other read-only examples keep the organization as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `add-items`, `clone-items`, `create`, `describe`, `force-start-progressive-rollout`, `remove-items` and `update` example omits `--location`, which the SYNOPSIS requires for the resource (no property sets it); gcloud 593.0.0 fails with "Failed to find attribute [location]" without it, so the runnable form adds `--location=global`, the location of the `delete` and `list` examples on this page.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/org-address-groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
