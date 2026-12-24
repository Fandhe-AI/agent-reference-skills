---
source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/odb-networks
---

# gcloud oracle-database odb-networks (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud oracle-database odb-networks create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ATTACHMENT_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks create - create a new OdbNetwork

SYNOPSIS
    gcloud oracle-database odb-networks create
        (ODB_NETWORK : --location=LOCATION) --network=NETWORK [--async]
        [--gcp-oracle-zone=GCP_ORACLE_ZONE] [--labels=[LABELS,...]]
        [--request-id=REQUEST_ID]
        [--psc-interface-config-network-attachment=PSC_INTERFACE_CONFIG_NETWORK_ATTACHMENT : --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new OdbNetwork.

EXAMPLES
    To create OdbNetwork with id my-odbnetwork with network
    projects/PROJECT_ID/locations/global/networks/default in the location
    us-east4. run:

        $ gcloud oracle-database odb-networks create my-odbnetwork \
            --location=us-east4 \
            --network=projects/PROJECT_ID/locations/global/networks/default \
            --project=PROJECT_ID

    To create an OdbNetwork with id my-odbnetwork with network
    projects/PROJECT_ID/locations/global/networks/default and network
    attachment
    projects/PROJECT_ID/regions/us-east4/networkAttachments/NETWORK_ATTACHMENT_ID
    in the location us-east4, run:

        $ gcloud oracle-database odb-networks create my-odbnetwork \
            --location=us-east4 \
            --network=projects/PROJECT_ID/locations/global/networks/default \
            --psc-interface-config-network-attachment=projects/PROJECT_ID/regions/us-east4/networkAttachments/NETWORK_ATTACHMENT_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbNetwork resource - Identifier. The name of the OdbNetwork resource in
     the following format:
     projects/{project}/locations/{region}/odbNetworks/{odb_network} The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_NETWORK
          ID of the odbNetwork or fully qualified identifier for the
          odbNetwork.

          To set the odb_network attribute:
          + provide the argument odb_network on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbNetwork resource.

          To set the location attribute:
          + provide the argument odb_network on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     Network resource - The name of the VPC network in the following format:
     projects/{project}/global/networks/{network} This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --network=NETWORK
          ID of the network or fully qualified identifier for the network.

          To set the network attribute:
          + provide the argument --network on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --gcp-oracle-zone=GCP_ORACLE_ZONE
        The GCP Oracle zone where OdbNetwork is hosted. Example: us-east4-b-r2.
        If not specified, the system will pick a zone based on availability.

     --labels=[LABELS,...]
        Labels or tags associated with the resource.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     Configuration to enable the service (Oracledatabase@Google Cloud) to
     establish connectivity to the database.

     This should be specified if you intend to associate this OdbNetwork with a
     DatabaseConnection resource to ExecuteSQL on the database, or to create a
     ServiceIntegration with the Database.

     Please don't specify it otherwise to avoid complicating the network setup.

     Configuration for a Private Service Connect (PSC) interface used by
     Oracledatabase@Google Cloud to establish private connectivity to the
     database.

     NetworkAttachment resource - The resource name of the Network Attachment
     that Oracledatabase@Google Cloud will use to establish private
     connectivity to the database via a Private Service Connect Interface
     (PSC-I). Format:
     projects/{project}/regions/{region}/networkAttachments/{network_attachment}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --psc-interface-config-network-attachment on the
        command line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --psc-interface-config-network-attachment=PSC_INTERFACE_CONFIG_NETWORK_ATTACHMENT
        ID of the networkAttachment or fully qualified identifier for the
        networkAttachment.

        To set the network-attachment attribute:
        * provide the argument --psc-interface-config-network-attachment on
          the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --region=REGION
        The region id of the networkAttachment resource.

        To set the region attribute:
        * provide the argument --psc-interface-config-network-attachment on
          the command line with a fully specified name;
        * provide the argument --region on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud oracle-database odb-networks create my-odbnetwork \
    --location=us-east4 \
    --network=projects/PROJECT_ID/global/networks/default \
    --project=PROJECT_ID

gcloud oracle-database odb-networks create my-odbnetwork \
    --location=us-east4 \
    --network=projects/PROJECT_ID/global/networks/default \
    --psc-interface-config-network-attachment=projects/PROJECT_ID/regions/us-east4/networkAttachments/NETWORK_ATTACHMENT_ID \
    --project=PROJECT_ID
```

### gcloud oracle-database odb-networks delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ODB_NETWORK_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks delete - delete an OdbNetwork

SYNOPSIS
    gcloud oracle-database odb-networks delete
        (ODB_NETWORK : --location=LOCATION) [--async] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an OdbNetwork.

EXAMPLES
    To delete an OdbNetwork with id ODB_NETWORK_ID in the location us-east4,
    run:

        $ gcloud oracle-database odb-networks delete ODB_NETWORK_ID \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbNetwork resource - The name of the resource in the following format:
     projects/{project}/locations/{location}/odbNetworks/{odb_network}. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_NETWORK
          ID of the odbNetwork or fully qualified identifier for the
          odbNetwork.

          To set the odb_network attribute:
          + provide the argument odb_network on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbNetwork resource.

          To set the location attribute:
          + provide the argument odb_network on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database odb-networks describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ODB_NETWORK_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks describe - get details of an OdbNetwork

SYNOPSIS
    gcloud oracle-database odb-networks describe
        (ODB_NETWORK : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of an OdbNetwork.

EXAMPLES
    To get an OdbNetwork with id ODB_NETWORK_ID in the location us-east4, run:

        $ gcloud oracle-database odb-networks describe ODB_NETWORK_ID \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbNetwork resource - The name of the OdbNetwork in the following format:
     projects/{project}/locations/{location}/odbNetworks/{odb_network}. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_NETWORK
          ID of the odbNetwork or fully qualified identifier for the
          odbNetwork.

          To set the odb_network attribute:
          + provide the argument odb_network on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbNetwork resource.

          To set the location attribute:
          + provide the argument odb_network on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database odb-networks list

```text
NAME
    gcloud oracle-database odb-networks list - list all OdbNetworks

SYNOPSIS
    gcloud oracle-database odb-networks list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all OdbNetworks.

EXAMPLES
    To list all OdbNetworks in the location us-east4, run:

        $ gcloud oracle-database odb-networks list --location=us-east4

REQUIRED FLAGS
     Location resource - The parent value for the ODB Network in the following
     format: projects/{project}/locations/{location}. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database odb-networks odb-dns-zones create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ODB_NETWORK_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks odb-dns-zones create - create a new
        OdbDnsZone

SYNOPSIS
    gcloud oracle-database odb-networks odb-dns-zones create
        (ODB_DNS_ZONE : --location=LOCATION --odb-network=ODB_NETWORK)
        --domain=DOMAIN [--async] [--labels=[LABELS,...]]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new OdbDnsZone.

EXAMPLES
    To create OdbDnsZone with id my-odb-dns-zone with domain abc.example.com.
    in the location us-east4 for a given OdbNetwork with id ODB_NETWORK_ID, run:

        $ gcloud oracle-database odb-networks odb-dns-zones create \
            my-odb-dns-zone --odb-network=ODB_NETWORK_ID \
            --domain=abc.example.com. --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbDnsZone resource - Identifier. The name of the OdbDnsZone resource in
     the following format:
     projects/{project}/locations/{location}/odbNetworks/{odb_network}/odbDnsZones/{odb_dns_zone}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_dns_zone on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_DNS_ZONE
          ID of the odbDnsZone or fully qualified identifier for the
          odbDnsZone.

          To set the odb_dns_zone attribute:
          + provide the argument odb_dns_zone on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbDnsZone resource.

          To set the location attribute:
          + provide the argument odb_dns_zone on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --odb-network=ODB_NETWORK
          The odbNetwork id of the odbDnsZone resource.

          To set the odb-network attribute:
          + provide the argument odb_dns_zone on the command line with a
            fully specified name;
          + provide the argument --odb-network on the command line.

REQUIRED FLAGS
     --domain=DOMAIN
        The DNS suffix for the zone. Ex: abc.example.com.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --labels=[LABELS,...]
        Labels or tags associated with the resource.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database odb-networks odb-dns-zones delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ODB_DNS_ZONE_ID`, `ODB_NETWORK_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks odb-dns-zones delete - delete an
        OdbDnsZone

SYNOPSIS
    gcloud oracle-database odb-networks odb-dns-zones delete
        (ODB_DNS_ZONE : --location=LOCATION --odb-network=ODB_NETWORK)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an OdbDnsZone.

EXAMPLES
    To delete an OdbDnsZone with id ODB_DNS_ZONE_ID in the location us-east4
    for a given OdbNetwork with id ODB_NETWORK_ID, run:

        $ gcloud oracle-database odb-networks odb-dns-zones delete \
            ODB_DNS_ZONE_ID --odb-network=ODB_NETWORK_ID --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbDnsZone resource - The name of the resource in the following format:
     projects/{project}/locations/{location}/odbNetworks/{odb_network}/odbDnsZones/{odb_dns_zone}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_dns_zone on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_DNS_ZONE
          ID of the odbDnsZone or fully qualified identifier for the
          odbDnsZone.

          To set the odb_dns_zone attribute:
          + provide the argument odb_dns_zone on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbDnsZone resource.

          To set the location attribute:
          + provide the argument odb_dns_zone on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --odb-network=ODB_NETWORK
          The odbNetwork id of the odbDnsZone resource.

          To set the odb-network attribute:
          + provide the argument odb_dns_zone on the command line with a
            fully specified name;
          + provide the argument --odb-network on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database odb-networks odb-dns-zones describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ODB_DNS_ZONE_ID`, `ODB_NETWORK_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks odb-dns-zones describe - get details of
        an OdbDnsZone

SYNOPSIS
    gcloud oracle-database odb-networks odb-dns-zones describe
        (ODB_DNS_ZONE : --location=LOCATION --odb-network=ODB_NETWORK)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of an OdbDnsZone.

EXAMPLES
    To get an OdbDnsZone with id ODB_DNS_ZONE_ID in the location us-east4 for a
    given OdbNetwork with id ODB_NETWORK_ID, run:

        $ gcloud oracle-database odb-networks odb-dns-zones describe \
            ODB_DNS_ZONE_ID --odb-network=ODB_NETWORK_ID --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbDnsZone resource - The name of the OdbDnsZone in the following format:
     projects/{project}/locations/{location}/odbNetworks/{odb_network}/odbDnsZones/{odb_dns_zone}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_dns_zone on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_DNS_ZONE
          ID of the odbDnsZone or fully qualified identifier for the
          odbDnsZone.

          To set the odb_dns_zone attribute:
          + provide the argument odb_dns_zone on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbDnsZone resource.

          To set the location attribute:
          + provide the argument odb_dns_zone on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --odb-network=ODB_NETWORK
          The odbNetwork id of the odbDnsZone resource.

          To set the odb-network attribute:
          + provide the argument odb_dns_zone on the command line with a
            fully specified name;
          + provide the argument --odb-network on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database odb-networks odb-dns-zones list

```text
NAME
    gcloud oracle-database odb-networks odb-dns-zones list - list all
        OdbDnsZones

SYNOPSIS
    gcloud oracle-database odb-networks odb-dns-zones list
        (--odb-network=ODB_NETWORK : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all OdbDnsZones.

EXAMPLES
    To list all OdbDnsZones in the location us-east4 for a given OdbNetwork
    with id my-odbnetwork, run:

        $ gcloud oracle-database odb-networks odb-dns-zones list \
            --odb-network=my-odbnetwork --location=us-east4

REQUIRED FLAGS
     OdbNetwork resource - The parent value for the OdbDnsZone in the following
     format: projects/{project}/locations/{location}/odbNetworks/{odb_network}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --odb-network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --odb-network=ODB_NETWORK
          ID of the odbNetwork or fully qualified identifier for the
          odbNetwork.

          To set the odb-network attribute:
          + provide the argument --odb-network on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the odbNetwork resource.

          To set the location attribute:
          + provide the argument --odb-network on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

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
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database odb-networks odb-dns-zones update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ODB_DNS_ZONE_ID`, `ODB_NETWORK_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks odb-dns-zones update - update labels of
        an OdbDnsZone

SYNOPSIS
    gcloud oracle-database odb-networks odb-dns-zones update
        (ODB_DNS_ZONE : --location=LOCATION --odb-network=ODB_NETWORK)
        [--async] [--request-id=REQUEST_ID]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update labels of an OdbDnsZone. Only labels can be updated on this
    resource; use --update-labels, --remove-labels, or --clear-labels to manage
    them.

EXAMPLES
    To add or update labels on an OdbDnsZone with id ODB_DNS_ZONE_ID in the
    location us-east4 for a given OdbNetwork with id ODB_NETWORK_ID, run:

        $ gcloud oracle-database odb-networks odb-dns-zones update \
            ODB_DNS_ZONE_ID --odb-network=ODB_NETWORK_ID \
            --location=us-east4 --update-labels=env=prod,team=oasis \
            --project=PROJECT_ID

    To remove the label team from the OdbDnsZone, run:

        $ gcloud oracle-database odb-networks odb-dns-zones update \
            ODB_DNS_ZONE_ID --odb-network=ODB_NETWORK_ID \
            --location=us-east4 --remove-labels=team \
            --project=PROJECT_ID

    To clear all labels from the OdbDnsZone, run:

        $ gcloud oracle-database odb-networks odb-dns-zones update \
            ODB_DNS_ZONE_ID --odb-network=ODB_NETWORK_ID \
            --location=us-east4 --clear-labels \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbDnsZone resource - Identifier. The name of the OdbDnsZone resource in
     the following format:
     projects/{project}/locations/{location}/odbNetworks/{odb_network}/odbDnsZones/{odb_dns_zone}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_dns_zone on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_DNS_ZONE
          ID of the odbDnsZone or fully qualified identifier for the
          odbDnsZone.

          To set the odb_dns_zone attribute:
          + provide the argument odb_dns_zone on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbDnsZone resource.

          To set the location attribute:
          + provide the argument odb_dns_zone on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --odb-network=ODB_NETWORK
          The odbNetwork id of the odbDnsZone resource.

          To set the odb-network attribute:
          + provide the argument odb_dns_zone on the command line with a
            fully specified name;
          + provide the argument --odb-network on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Labels or tags associated with the resource.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. Labels or tags
            associated with the resource.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database odb-networks odb-subnets create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ODB_NETWORK_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks odb-subnets create - create a new
        OdbSubnet

SYNOPSIS
    gcloud oracle-database odb-networks odb-subnets create
        (ODB_SUBNET : --location=LOCATION --odb-network=ODB_NETWORK)
        --cidr-range=CIDR_RANGE --purpose=PURPOSE [--async]
        [--labels=[LABELS,...]] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new OdbSubnet.

EXAMPLES
    To create OdbSubnet with id my-odbsubnet with cidr-range 10.0.10.0/24 and
    the purpose of subnet is for client connections CLIENT_SUBNET in the
    location us-east4 for a given OdbNetwork with id ODB_NETWORK_ID. run:

        $ gcloud oracle-database odb-networks odb-subnets create \
            my-odbsubnet --odb-network=ODB_NETWORK_ID \
            --cidr-range=10.0.10.0/24 --purpose=CLIENT_SUBNET \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbSubnet resource - Identifier. The name of the OdbSubnet resource in the
     following format:
     projects/{project}/locations/{location}/odbNetworks/{odb_network}/odbSubnets/{odb_subnet}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_subnet on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_SUBNET
          ID of the odbSubnet or fully qualified identifier for the odbSubnet.

          To set the odb_subnet attribute:
          + provide the argument odb_subnet on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbSubnet resource.

          To set the location attribute:
          + provide the argument odb_subnet on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --odb-network=ODB_NETWORK
          The odbNetwork id of the odbSubnet resource.

          To set the odb-network attribute:
          + provide the argument odb_subnet on the command line with a fully
            specified name;
          + provide the argument --odb-network on the command line.

REQUIRED FLAGS
     --cidr-range=CIDR_RANGE
        The CIDR range of the subnet.

     --purpose=PURPOSE
        Purpose of the subnet. PURPOSE must be one of:

         backup-subnet
            Subnet to be used for backup.
         client-subnet
            Subnet to be used for client connections.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --labels=[LABELS,...]
        Labels or tags associated with the resource.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud oracle-database odb-networks odb-subnets create my-odbsubnet \
    --odb-network=ODB_NETWORK_ID \
    --cidr-range=10.0.10.0/24 \
    --purpose=client-subnet \
    --location=us-east4 \
    --project=PROJECT_ID
```

### gcloud oracle-database odb-networks odb-subnets delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ODB_NETWORK_ID`, `ODB_SUBNET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks odb-subnets delete - delete an
        OdbSubnet

SYNOPSIS
    gcloud oracle-database odb-networks odb-subnets delete
        (ODB_SUBNET : --location=LOCATION --odb-network=ODB_NETWORK) [--async]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an OdbSubnet.

EXAMPLES
    To delete an OdbSubnet with id ODB_SUBNET_ID in the location us-east4 for a
    given OdbNetwork with id ODB_NETWORK_ID, run:

        $ gcloud oracle-database odb-networks odb-subnets delete \
            ODB_SUBNET_ID --odb-network=ODB_NETWORK_ID --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbSubnet resource - The name of the resource in the following format:
     projects/{project}/locations/{region}/odbNetworks/{odb_network}/odbSubnets/{odb_subnet}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_subnet on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_SUBNET
          ID of the odbSubnet or fully qualified identifier for the odbSubnet.

          To set the odb_subnet attribute:
          + provide the argument odb_subnet on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbSubnet resource.

          To set the location attribute:
          + provide the argument odb_subnet on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --odb-network=ODB_NETWORK
          The odbNetwork id of the odbSubnet resource.

          To set the odb-network attribute:
          + provide the argument odb_subnet on the command line with a fully
            specified name;
          + provide the argument --odb-network on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database odb-networks odb-subnets describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ODB_NETWORK_ID`, `ODB_SUBNET_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database odb-networks odb-subnets describe - get details of
        an OdbSubnet

SYNOPSIS
    gcloud oracle-database odb-networks odb-subnets describe
        (ODB_SUBNET : --location=LOCATION --odb-network=ODB_NETWORK)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of an OdbSubnet.

EXAMPLES
    To get an OdbSubnet with id ODB_SUBNET_ID in the location us-east4 for a
    given OdbNetwork with id ODB_NETWORK_ID, run:

        $ gcloud oracle-database odb-networks odb-subnets describe \
            ODB_SUBNET_ID --odb-network=ODB_NETWORK_ID --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OdbSubnet resource - The name of the OdbSubnet in the following format:
     projects/{project}/locations/{location}/odbNetworks/{odb_network}/odbSubnets/{odb_subnet}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument odb_subnet on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ODB_SUBNET
          ID of the odbSubnet or fully qualified identifier for the odbSubnet.

          To set the odb_subnet attribute:
          + provide the argument odb_subnet on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the odbSubnet resource.

          To set the location attribute:
          + provide the argument odb_subnet on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --odb-network=ODB_NETWORK
          The odbNetwork id of the odbSubnet resource.

          To set the odb-network attribute:
          + provide the argument odb_subnet on the command line with a fully
            specified name;
          + provide the argument --odb-network on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database odb-networks odb-subnets list

```text
NAME
    gcloud oracle-database odb-networks odb-subnets list - list all OdbSubnets

SYNOPSIS
    gcloud oracle-database odb-networks odb-subnets list
        (--odb-network=ODB_NETWORK : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all OdbSubnets.

EXAMPLES
    To list all OdbSubnets in the location us-east4 for a given OdbNetwork with
    id my-odbnetwork, run:

        $ gcloud oracle-database odb-networks odb-subnets list \
            --odb-network=my-odbnetwork --location=us-east4

REQUIRED FLAGS
     OdbNetwork resource - The parent value for the OdbSubnet in the following
     format: projects/{project}/locations/{location}/odbNetworks/{odb_network}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --odb-network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --odb-network=ODB_NETWORK
          ID of the odbNetwork or fully qualified identifier for the
          odbNetwork.

          To set the odb-network attribute:
          + provide the argument --odb-network on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the odbNetwork resource.

          To set the location attribute:
          + provide the argument --odb-network on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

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
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud oracle-database odb-networks create` | `ODB_NETWORK` | POSITIONAL ARGUMENTS | ID of the odbNetwork or fully qualified identifier for the odbNetwork. |
| `gcloud oracle-database odb-networks create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbNetwork resource. |
| `gcloud oracle-database odb-networks create` | `--network=NETWORK` | REQUIRED FLAGS | ID of the network or fully qualified identifier for the network. |
| `gcloud oracle-database odb-networks create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database odb-networks create` | `--gcp-oracle-zone=GCP_ORACLE_ZONE` | OPTIONAL FLAGS | The GCP Oracle zone where OdbNetwork is hosted. |
| `gcloud oracle-database odb-networks create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels or tags associated with the resource. |
| `gcloud oracle-database odb-networks create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database odb-networks create` | `--psc-interface-config-network-attachment=PSC_INTERFACE_CONFIG_NETWORK_ATTACHMENT` | OPTIONAL FLAGS | ID of the networkAttachment or fully qualified identifier for the networkAttachment. |
| `gcloud oracle-database odb-networks create` | `--region=REGION` | OPTIONAL FLAGS | The region id of the networkAttachment resource. |
| `gcloud oracle-database odb-networks delete` | `ODB_NETWORK` | POSITIONAL ARGUMENTS | ID of the odbNetwork or fully qualified identifier for the odbNetwork. |
| `gcloud oracle-database odb-networks delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbNetwork resource. |
| `gcloud oracle-database odb-networks delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database odb-networks delete` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database odb-networks describe` | `ODB_NETWORK` | POSITIONAL ARGUMENTS | ID of the odbNetwork or fully qualified identifier for the odbNetwork. |
| `gcloud oracle-database odb-networks describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbNetwork resource. |
| `gcloud oracle-database odb-networks list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud oracle-database odb-networks list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud oracle-database odb-networks list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud oracle-database odb-networks list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud oracle-database odb-networks list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud oracle-database odb-networks list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud oracle-database odb-networks odb-dns-zones create` | `ODB_DNS_ZONE` | POSITIONAL ARGUMENTS | ID of the odbDnsZone or fully qualified identifier for the odbDnsZone. |
| `gcloud oracle-database odb-networks odb-dns-zones create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbDnsZone resource. |
| `gcloud oracle-database odb-networks odb-dns-zones create` | `--odb-network=ODB_NETWORK` | POSITIONAL ARGUMENTS | The odbNetwork id of the odbDnsZone resource. |
| `gcloud oracle-database odb-networks odb-dns-zones create` | `--domain=DOMAIN` | REQUIRED FLAGS | The DNS suffix for the zone. |
| `gcloud oracle-database odb-networks odb-dns-zones create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database odb-networks odb-dns-zones create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels or tags associated with the resource. |
| `gcloud oracle-database odb-networks odb-dns-zones create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database odb-networks odb-dns-zones delete` | `ODB_DNS_ZONE` | POSITIONAL ARGUMENTS | ID of the odbDnsZone or fully qualified identifier for the odbDnsZone. |
| `gcloud oracle-database odb-networks odb-dns-zones delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbDnsZone resource. |
| `gcloud oracle-database odb-networks odb-dns-zones delete` | `--odb-network=ODB_NETWORK` | POSITIONAL ARGUMENTS | The odbNetwork id of the odbDnsZone resource. |
| `gcloud oracle-database odb-networks odb-dns-zones delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database odb-networks odb-dns-zones delete` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database odb-networks odb-dns-zones describe` | `ODB_DNS_ZONE` | POSITIONAL ARGUMENTS | ID of the odbDnsZone or fully qualified identifier for the odbDnsZone. |
| `gcloud oracle-database odb-networks odb-dns-zones describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbDnsZone resource. |
| `gcloud oracle-database odb-networks odb-dns-zones describe` | `--odb-network=ODB_NETWORK` | POSITIONAL ARGUMENTS | The odbNetwork id of the odbDnsZone resource. |
| `gcloud oracle-database odb-networks odb-dns-zones list` | `--odb-network=ODB_NETWORK` | REQUIRED FLAGS | ID of the odbNetwork or fully qualified identifier for the odbNetwork. |
| `gcloud oracle-database odb-networks odb-dns-zones list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the odbNetwork resource. |
| `gcloud oracle-database odb-networks odb-dns-zones list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud oracle-database odb-networks odb-dns-zones list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud oracle-database odb-networks odb-dns-zones list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud oracle-database odb-networks odb-dns-zones list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud oracle-database odb-networks odb-dns-zones list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud oracle-database odb-networks odb-dns-zones update` | `ODB_DNS_ZONE` | POSITIONAL ARGUMENTS | ID of the odbDnsZone or fully qualified identifier for the odbDnsZone. |
| `gcloud oracle-database odb-networks odb-dns-zones update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbDnsZone resource. |
| `gcloud oracle-database odb-networks odb-dns-zones update` | `--odb-network=ODB_NETWORK` | POSITIONAL ARGUMENTS | The odbNetwork id of the odbDnsZone resource. |
| `gcloud oracle-database odb-networks odb-dns-zones update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database odb-networks odb-dns-zones update` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database odb-networks odb-dns-zones update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud oracle-database odb-networks odb-dns-zones update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud oracle-database odb-networks odb-dns-zones update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud oracle-database odb-networks odb-dns-zones update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud oracle-database odb-networks odb-subnets create` | `ODB_SUBNET` | POSITIONAL ARGUMENTS | ID of the odbSubnet or fully qualified identifier for the odbSubnet. |
| `gcloud oracle-database odb-networks odb-subnets create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbSubnet resource. |
| `gcloud oracle-database odb-networks odb-subnets create` | `--odb-network=ODB_NETWORK` | POSITIONAL ARGUMENTS | The odbNetwork id of the odbSubnet resource. |
| `gcloud oracle-database odb-networks odb-subnets create` | `--cidr-range=CIDR_RANGE` | REQUIRED FLAGS | The CIDR range of the subnet. |
| `gcloud oracle-database odb-networks odb-subnets create` | `--purpose=PURPOSE` | REQUIRED FLAGS | Purpose of the subnet. |
| `gcloud oracle-database odb-networks odb-subnets create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database odb-networks odb-subnets create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels or tags associated with the resource. |
| `gcloud oracle-database odb-networks odb-subnets create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database odb-networks odb-subnets delete` | `ODB_SUBNET` | POSITIONAL ARGUMENTS | ID of the odbSubnet or fully qualified identifier for the odbSubnet. |
| `gcloud oracle-database odb-networks odb-subnets delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbSubnet resource. |
| `gcloud oracle-database odb-networks odb-subnets delete` | `--odb-network=ODB_NETWORK` | POSITIONAL ARGUMENTS | The odbNetwork id of the odbSubnet resource. |
| `gcloud oracle-database odb-networks odb-subnets delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database odb-networks odb-subnets delete` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database odb-networks odb-subnets describe` | `ODB_SUBNET` | POSITIONAL ARGUMENTS | ID of the odbSubnet or fully qualified identifier for the odbSubnet. |
| `gcloud oracle-database odb-networks odb-subnets describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the odbSubnet resource. |
| `gcloud oracle-database odb-networks odb-subnets describe` | `--odb-network=ODB_NETWORK` | POSITIONAL ARGUMENTS | The odbNetwork id of the odbSubnet resource. |
| `gcloud oracle-database odb-networks odb-subnets list` | `--odb-network=ODB_NETWORK` | REQUIRED FLAGS | ID of the odbNetwork or fully qualified identifier for the odbNetwork. |
| `gcloud oracle-database odb-networks odb-subnets list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the odbNetwork resource. |
| `gcloud oracle-database odb-networks odb-subnets list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud oracle-database odb-networks odb-subnets list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud oracle-database odb-networks odb-subnets list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud oracle-database odb-networks odb-subnets list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud oracle-database odb-networks odb-subnets list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NETWORK_ATTACHMENT_ID`, `ODB_DNS_ZONE_ID`, `ODB_NETWORK_ID`, `ODB_SUBNET_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example gives the VPC network as `projects/my-project/locations/global/networks/default`, but the `--network` resource format in the same help is `projects/{project}/global/networks/{network}`; the runnable form uses `projects/PROJECT_ID/global/networks/default` (the project as the `PROJECT_ID` placeholder, like the other examples on this page).
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example passes enum choices as uppercase API names (for example `LICENSE_INCLUDED`, `MONDAY`, `CLIENT_SUBNET`), while the flag descriptions list the choices in lowercase with hyphens (`license-included`, `monday`, `client-subnet`); the runnable form uses the documented lowercase choices (gcloud 593.0.0 also accepts the uppercase names). Flags whose description gives no fixed list of choices (such as `--properties-deployment-type` and `--properties-environment-type`) keep the official values.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/odb-networks (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
