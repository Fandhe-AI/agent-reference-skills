---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/internal-ranges
---

# gcloud network-connectivity internal-ranges

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-connectivity internal-ranges create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ID`), and adds `--region=REGION`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity internal-ranges create - create a new internal
        range

SYNOPSIS
    gcloud network-connectivity internal-ranges create
        (INTERNAL_RANGE : --region=REGION) --network=NETWORK
        (--ip-cidr-range=IP_CIDR_RANGE | [--prefix-length=PREFIX_LENGTH
          : --allocation-strategy=ALLOCATION_STRATEGY
          --exclude-cidr-ranges=[EXCLUDE_CIDR_RANGES,...]
          --first-available-ranges-lookup-size=FIRST_AVAILABLE_RANGES_LOOKUP_SIZE --target-cidr-range=[TARGET_CIDR_RANGE,
          ...]]) [--async] [--description=DESCRIPTION] [--immutable]
        [--labels=[KEY=VALUE,...]] [--overlaps=[OVERLAPS,...]]
        [--peering=PEERING; default="for-self"] [--purpose=PURPOSE]
        [--usage=USAGE; default="for-vpc"]
        [--migration-source=MIGRATION_SOURCE
          --migration-target=MIGRATION_TARGET] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new internal range with the given name.

EXAMPLES
    Create an internal range with name my-range and ip-cidr-range
    192.168.0.0/25 in network
    https://www.googleapis.com/compute/v1/projects/PROJECT_ID/locations/global/networks/NETWORK_ID:

        $ gcloud network-connectivity internal-ranges create my-range \
            --ip-cidr-range="192.168.0.0/25" \
            --network="https://www.googleapis.com/compute/v1/projects/PROJECT_ID/locations/global/networks/NETWORK_ID" --project=PROJECT_ID \
            --region=REGION

    Create an internal range with name my-range and auto-allocated /25 block
    (prefix-length 25) in network my-network:

        $ gcloud network-connectivity internal-ranges create my-range \
            --prefix-length=25 --network="my-network" --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Internal range resource - Name of the internal range to be created. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument internal_range on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INTERNAL_RANGE
          ID of the internal range or fully qualified identifier for the
          internal range.

          To set the internal_range attribute:
          + provide the argument internal_range on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The location ID.

          To set the region attribute:
          + provide the argument internal_range on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + use default global location .

REQUIRED FLAGS
     --network=NETWORK
        The URL or resource ID of the network in which to reserve the internal
        range. Legacy network is not supported. This can only be specified for
        a global internal address.

        For example:
        * https://www.googleapis.com/compute/v1/projects/my-project/locations/global/networks/my-network
        * /projects/my-project/locations/global/networks/my-network
        * my-network

     Exactly one of these must be specified:

       --ip-cidr-range=IP_CIDR_RANGE
          IP range that this internal range defines.

       Or at least one of these can be specified:

         --prefix-length=PREFIX_LENGTH
            An alternative to ip-cidr-range. Can be set when trying to create a
            reservation that automatically finds a free range of the given
            size.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         Additional options for the internal range's address auto-allocation
         (allowed only when prefix-length is set):

         --allocation-strategy=ALLOCATION_STRATEGY
            Allocation strategy to be used when searching for a free range.
            ALLOCATION_STRATEGY must be one of:

             first-available
                Pick the first available address range. This strategy is
                deterministic and the result is easy to predict.

             first-smallest-fitting
                Pick the smallest but fitting available range. This
                deterministic strategy minimizes fragmentation of the address
                space.

             random
                Random strategy, the legacy algorithm, used for backwards
                compatibility. This allocation strategy remains efficient in
                the case of concurrent allocation requests in the same peered
                network space and doesn't require providing the level of
                concurrency in an explicit parameter, but it is prone to
                fragmenting available address space.

             random-first-n-available
                Pick an arbitrary range out of the first N available ones. The
                N will be set in the first_available_ranges_lookup_size flag.
                This strategy should be used when concurrent allocation
                requests are made in the same space of peered networks while
                the fragmentation of the addrress space is reduced.

         --exclude-cidr-ranges=[EXCLUDE_CIDR_RANGES,...]
            A list of CIDR ranges to exclude from the search for a free range.
            This can be used to exclude specific ranges that are already
            intended to have some other use.

         --first-available-ranges-lookup-size=FIRST_AVAILABLE_RANGES_LOOKUP_SIZE
            The number of ranges to be considered when using the
            RANDOM_FIRST_N_AVAILABLE allocation strategy. This is only allowed
            when allocation-strategy is set to RANDOM_FIRST_N_AVAILABLE.

         --target-cidr-range=[TARGET_CIDR_RANGE,...]
            Can be set to narrow down or pick a different address space while
            searching for a free range. If not set, defaults to the
            "10.0.0.0/8" address space. This can be used to search in other
            rfc-1918 address spaces like "172.16.0.0/12" and "192.168.0.0/16"
            or non-rfc-1918 address spaces used in the VPC.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the internal range to be created.

     --immutable
        Mark the internal range as immutable. Then only non-semantic fields
        like description and labels could be modified after creation.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

     --overlaps=[OVERLAPS,...]
        Overlap specifications for the range being created. OVERLAPS must be
        one of:

         overlap-existing-subnet-range
            Allows for creation of internal ranges that overlap with existing
            subnets.

         overlap-route-range
            Allows for creation or existence of routes that have a more
            specific destination than the created range.

     --peering=PEERING; default="for-self"
        The type of peering set for the internal range. PEERING must be one of:

         for-peer
            This behavior can be set when the internal range is being reserved
            for usage by the peers. This means that no resource within the VPC
            in which it is being created can use this to associate with a cloud
            resource, but one of the peers can. This represents "donating" a
            range for peers to use.

         for-self
            This beharior represents the case that the internal range is
            intended to be used in the VPC on which it is created and is
            accessible from its peers. This implies that peers or peer-of-peers
            cannot use this range.

         not-shared
            This behavior can be set when the internal range is being reserved
            for usage by the VPC on which it is created but not shared with the
            peers. In a sense it is local to the VPC. This can be used to
            create internal ranges for various purposes like
            HTTP_INTERNAL_LOAD_BALANCER or for interconnect routes that are not
            shared with peers. This also implies that peers cannot use this
            range in a way that is visible to this VPC, but can re-use this
            range as long as it is NOT_SHARED from the peer VPC too.

     --purpose=PURPOSE
        Purpose of the internal range. Defines the intended use of the range
        and any restrictions associated with it. If not specified, it defaults
        to vpc-subnet. PURPOSE must be one of:

         internal-address
            The internal range is used exclusively for allocating individual IP
            addresses (for example, for global PSC endpoints). Child ranges or
            subnetworks cannot be created from a range with this purpose.

         vpc-subnet
            The internal range is used for VPC subnetworks.

     --usage=USAGE; default="for-vpc"
        The type of usage set for the internal range. USAGE must be one of:

         external-to-vpc
            Ranges created with EXTERNAL_TO_VPC cannot be associated with cloud
            resources and are meant to block out address ranges for various use
            cases, like for example, usage on-prem, with dynamic route
            announcements via interconnect.

         for-migration
            Ranges created with FOR_MIGRATION are used as locks for migrating
            subnetworks between peered VPC networks.

         for-vpc
            A cloud resource can use the reserved CIDR block by associating it
            with the internal range resource if usage is set to FOR_VPC.

     Endpoints of a for-migration internal range. This is only applicable when
     --usage is set to for-migration. Both MIGRATION_SOURCE and
     MIGRATION_TARGET must either belong to the same VPC or their VPCs must be
     peered (they may then even belong to different projects). MIGRATION_SOURCE
     must belong to the VPC network specifed by the --network flag.
     MIGRATION_TARGET may name a subnetwork which does not exist yet; it must
     be a valid resource path, and parent resources (network and project) and
     their locations must exist.

     --migration-source=MIGRATION_SOURCE
        The migration source subnetwork (of a for-migration internal range)
        resource URI or resource ID.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --migration-target=MIGRATION_TARGET
        The migration target subnetwork (of a for-migration internal range)
        resource URI or resource ID.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud alpha network-connectivity internal-ranges create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud network-connectivity internal-ranges create my-range \
    --ip-cidr-range="192.168.0.0/25" \
    --network=NETWORK_ID \
    --project=PROJECT_ID \
    --region=REGION
```

### gcloud network-connectivity internal-ranges delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INTERNAL_RANGE_ID`), and adds `--region=REGION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity internal-ranges delete - delete an internal
        range

SYNOPSIS
    gcloud network-connectivity internal-ranges delete
        (INTERNAL_RANGE : --region=REGION) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified internal range.

EXAMPLES
    Delete an internal range named INTERNAL_RANGE_ID:

        $ gcloud network-connectivity internal-ranges delete INTERNAL_RANGE_ID \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Internal range resource - Name of the internal range to be deleted. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument internal_range on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INTERNAL_RANGE
          ID of the internal range or fully qualified identifier for the
          internal range.

          To set the internal_range attribute:
          + provide the argument internal_range on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The location ID.

          To set the region attribute:
          + provide the argument internal_range on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + use default global location .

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
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud alpha network-connectivity internal-ranges delete
```

### gcloud network-connectivity internal-ranges describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INTERNAL_RANGE_ID`), and adds `--region=REGION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity internal-ranges describe - describe an internal
        range

SYNOPSIS
    gcloud network-connectivity internal-ranges describe
        (INTERNAL_RANGE : --region=REGION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve and display details about an internal range.

EXAMPLES
    Display details about an internal range named INTERNAL_RANGE_ID:

        $ gcloud network-connectivity internal-ranges describe INTERNAL_RANGE_ID \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Internal range resource - Name of the internal range to be described. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument internal_range on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INTERNAL_RANGE
          ID of the internal range or fully qualified identifier for the
          internal range.

          To set the internal_range attribute:
          + provide the argument internal_range on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The location ID.

          To set the region attribute:
          + provide the argument internal_range on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + use default global location .

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud alpha network-connectivity internal-ranges describe
```

### gcloud network-connectivity internal-ranges list

```text
NAME
    gcloud network-connectivity internal-ranges list - list internal ranges

SYNOPSIS
    gcloud network-connectivity internal-ranges list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve and display a list of all internal ranges in the specified
    project.

EXAMPLES
    List all internal ranges:

        $ gcloud network-connectivity internal-ranges list

FLAGS
     Region resource - Location of the internal ranges to display. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * use default global location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * use default global location .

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud alpha network-connectivity internal-ranges list
```

### gcloud network-connectivity internal-ranges update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INTERNAL_RANGE_ID`), and adds `--region=REGION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity internal-ranges update - update an internal
        range

SYNOPSIS
    gcloud network-connectivity internal-ranges update
        (INTERNAL_RANGE : --region=REGION) [--async]
        [--description=DESCRIPTION] [--clear-labels | --labels=[KEY=VALUE,...]]
        [--clear-overlaps | --overlaps=[OVERLAPS,...]]
        [--ip-cidr-range=IP_CIDR_RANGE | --prefix-length=PREFIX_LENGTH]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the details of an internal range.

EXAMPLES
    Update ip-cidr-range of an internal range named INTERNAL_RANGE_ID:

        $ gcloud network-connectivity internal-ranges update INTERNAL_RANGE_ID \
            --ip-cidr-range="192.168.0.0/24" \
            --project=PROJECT_ID \
            --region=REGION

    Extend an internal range named INTERNAL_RANGE_ID to an address block of /24:

        $ gcloud network-connectivity internal-ranges update INTERNAL_RANGE_ID \
            --prefix-length=24 \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Internal range resource - Name of the internal range to be created. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument internal_range on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INTERNAL_RANGE
          ID of the internal range or fully qualified identifier for the
          internal range.

          To set the internal_range attribute:
          + provide the argument internal_range on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The location ID.

          To set the region attribute:
          + provide the argument internal_range on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + use default global location .

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the Internal Range

     At most one of these can be specified:

       --clear-labels
          Clear existing labels for the range.

       --labels=[KEY=VALUE,...]
          List of label KEY=VALUE pairs for the range being updated.

     At most one of these can be specified:

       --clear-overlaps
          Clear existing overlap fields for the range.

       --overlaps=[OVERLAPS,...]
          Overlap specifications for the range being updated. OVERLAPS must be
          one of:

           overlap-existing-subnet-range
              Allows for creation of internal ranges that overlap with existing
              subnets.

           overlap-route-range
              Allows for creation or existence of routes that have a more
              specific destination than the created range.

     At most one of these can be specified:

       --ip-cidr-range=IP_CIDR_RANGE
          IP range that this internal range defines.

       --prefix-length=PREFIX_LENGTH
          An alternative to ip-cidr-range. Can be set when trying to create a
          reservation that automatically finds a free range of the given size.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud alpha network-connectivity internal-ranges update
```

### gcloud alpha network-connectivity internal-ranges create

```text
NAME
    gcloud alpha network-connectivity internal-ranges create - create a new
        internal range

SYNOPSIS
    gcloud alpha network-connectivity internal-ranges create
        (INTERNAL_RANGE : --region=REGION) --network=NETWORK
        (--ip-cidr-range=IP_CIDR_RANGE | [--prefix-length=PREFIX_LENGTH
          : --allocation-strategy=ALLOCATION_STRATEGY
          --exclude-cidr-ranges=[EXCLUDE_CIDR_RANGES,...]
          --first-available-ranges-lookup-size=FIRST_AVAILABLE_RANGES_LOOKUP_SIZE --target-cidr-range=[TARGET_CIDR_RANGE,
          ...]]) [--async] [--description=DESCRIPTION] [--immutable]
        [--labels=[KEY=VALUE,...]] [--overlaps=[OVERLAPS,...]]
        [--peering=PEERING; default="for-self"] [--purpose=PURPOSE]
        [--usage=USAGE; default="for-vpc"]
        [--migration-source=MIGRATION_SOURCE
          --migration-target=MIGRATION_TARGET] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-connectivity internal-ranges delete

```text
NAME
    gcloud alpha network-connectivity internal-ranges delete - delete an
        internal range

SYNOPSIS
    gcloud alpha network-connectivity internal-ranges delete
        (INTERNAL_RANGE : --region=REGION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-connectivity internal-ranges describe

```text
NAME
    gcloud alpha network-connectivity internal-ranges describe - describe an
        internal range

SYNOPSIS
    gcloud alpha network-connectivity internal-ranges describe
        (INTERNAL_RANGE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-connectivity internal-ranges list

```text
NAME
    gcloud alpha network-connectivity internal-ranges list - list internal
        ranges

SYNOPSIS
    gcloud alpha network-connectivity internal-ranges list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-connectivity internal-ranges update

```text
NAME
    gcloud alpha network-connectivity internal-ranges update - update an
        internal range

SYNOPSIS
    gcloud alpha network-connectivity internal-ranges update
        (INTERNAL_RANGE : --region=REGION) [--async]
        [--description=DESCRIPTION] [--clear-labels | --labels=[KEY=VALUE,...]]
        [--clear-overlaps | --overlaps=[OVERLAPS,...]]
        [--ip-cidr-range=IP_CIDR_RANGE | --prefix-length=PREFIX_LENGTH]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-connectivity internal-ranges create` | `INTERNAL_RANGE` | POSITIONAL ARGUMENTS | ID of the internal range or fully qualified identifier for the internal range. |
| `gcloud network-connectivity internal-ranges create` | `--region=REGION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud network-connectivity internal-ranges create` | `--network=NETWORK` | REQUIRED FLAGS | The URL or resource ID of the network in which to reserve the internal range. |
| `gcloud network-connectivity internal-ranges create` | `--ip-cidr-range=IP_CIDR_RANGE` | REQUIRED FLAGS | IP range that this internal range defines. |
| `gcloud network-connectivity internal-ranges create` | `--prefix-length=PREFIX_LENGTH` | REQUIRED FLAGS | An alternative to ip-cidr-range. |
| `gcloud network-connectivity internal-ranges create` | `--allocation-strategy=ALLOCATION_STRATEGY` | REQUIRED FLAGS | Allocation strategy to be used when searching for a free range. |
| `gcloud network-connectivity internal-ranges create` | `--exclude-cidr-ranges=[EXCLUDE_CIDR_RANGES,...]` | REQUIRED FLAGS | A list of CIDR ranges to exclude from the search for a free range. |
| `gcloud network-connectivity internal-ranges create` | `--first-available-ranges-lookup-size=FIRST_AVAILABLE_RANGES_LOOKUP_SIZE` | REQUIRED FLAGS | The number of ranges to be considered when using the RANDOM\_FIRST\_N\_AVAILABLE allocation strategy. |
| `gcloud network-connectivity internal-ranges create` | `--target-cidr-range=[TARGET_CIDR_RANGE,...]` | REQUIRED FLAGS | Can be set to narrow down or pick a different address space while searching for a free range. |
| `gcloud network-connectivity internal-ranges create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity internal-ranges create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the internal range to be created. |
| `gcloud network-connectivity internal-ranges create` | `--immutable` | OPTIONAL FLAGS | Mark the internal range as immutable. |
| `gcloud network-connectivity internal-ranges create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-connectivity internal-ranges create` | `--overlaps=[OVERLAPS,...]` | OPTIONAL FLAGS | Overlap specifications for the range being created. |
| `gcloud network-connectivity internal-ranges create` | `--peering=PEERING` | OPTIONAL FLAGS | The type of peering set for the internal range. Default: "for-self". |
| `gcloud network-connectivity internal-ranges create` | `--purpose=PURPOSE` | OPTIONAL FLAGS | Purpose of the internal range. |
| `gcloud network-connectivity internal-ranges create` | `--usage=USAGE` | OPTIONAL FLAGS | The type of usage set for the internal range. Default: "for-vpc". |
| `gcloud network-connectivity internal-ranges create` | `--migration-source=MIGRATION_SOURCE` | OPTIONAL FLAGS | The migration source subnetwork (of a for-migration internal range) resource URI or resource ID. |
| `gcloud network-connectivity internal-ranges create` | `--migration-target=MIGRATION_TARGET` | OPTIONAL FLAGS | The migration target subnetwork (of a for-migration internal range) resource URI or resource ID. |
| `gcloud network-connectivity internal-ranges delete` | `INTERNAL_RANGE` | POSITIONAL ARGUMENTS | ID of the internal range or fully qualified identifier for the internal range. |
| `gcloud network-connectivity internal-ranges delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud network-connectivity internal-ranges delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity internal-ranges describe` | `INTERNAL_RANGE` | POSITIONAL ARGUMENTS | ID of the internal range or fully qualified identifier for the internal range. |
| `gcloud network-connectivity internal-ranges describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud network-connectivity internal-ranges list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud network-connectivity internal-ranges list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-connectivity internal-ranges list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-connectivity internal-ranges list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-connectivity internal-ranges list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-connectivity internal-ranges update` | `INTERNAL_RANGE` | POSITIONAL ARGUMENTS | ID of the internal range or fully qualified identifier for the internal range. |
| `gcloud network-connectivity internal-ranges update` | `--region=REGION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud network-connectivity internal-ranges update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity internal-ranges update` | `--description=DESCRIPTION` | FLAGS | Description of the Internal Range |
| `gcloud network-connectivity internal-ranges update` | `--clear-labels` | FLAGS | Clear existing labels for the range. |
| `gcloud network-connectivity internal-ranges update` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs for the range being updated. |
| `gcloud network-connectivity internal-ranges update` | `--clear-overlaps` | FLAGS | Clear existing overlap fields for the range. |
| `gcloud network-connectivity internal-ranges update` | `--overlaps=[OVERLAPS,...]` | FLAGS | Overlap specifications for the range being updated. |
| `gcloud network-connectivity internal-ranges update` | `--ip-cidr-range=IP_CIDR_RANGE` | FLAGS | IP range that this internal range defines. |
| `gcloud network-connectivity internal-ranges update` | `--prefix-length=PREFIX_LENGTH` | FLAGS | An alternative to ip-cidr-range. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INTERNAL_RANGE_ID`, `NETWORK_ID`, `PROJECT_ID`), also in their descriptions. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--region` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` example (and the `--network` flag description, which matches the Discovery document) writes the network as `https://www.googleapis.com/compute/v1/projects/my-project/locations/global/networks/my-network`, but a Compute Engine network URL has no `locations/` segment (`https://www.googleapis.com/compute/v1/projects/PROJECT/global/networks/NETWORK`); the runnable form passes `NETWORK_ID`, the network ID form the flag description also lists.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/internal-ranges (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
