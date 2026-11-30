---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/management-dns-zone-bindings
---

# gcloud vmware private-clouds management-dns-zone-bindings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vmware private-clouds management-dns-zone-bindings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds management-dns-zone-bindings create - create a
        management DNS zone binding

SYNOPSIS
    gcloud vmware private-clouds management-dns-zone-bindings create
        (MANAGEMENT_DNS_ZONE_BINDING
          : --location=LOCATION --private-cloud=PRIVATE_CLOUD)
        (--vmware-engine-network=VMWARE_ENGINE_NETWORK
          | --vpc-network=VPC_NETWORK) [--async] [--description=DESCRIPTION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a management DNS zone binding.

EXAMPLES
    To create a management DNS zone binding called my-mgmt-dns-zone-binding
    that corresponds to the vmware engine network
    projects/PROJECT_ID/locations/global/vmwareEngineNetworks/sample-vmware-engine-network
    in private cloud PRIVATE_CLOUD_ID, in location us-east2-b, run:

        $ gcloud vmware private-clouds management-dns-zone-bindings create \
            my-mgmt-dns-zone-binding --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID --location=us-east2-b \
            --vmware-engine-network=projects/PROJECT_ID/locations/global/vmwareEngineNetworks/sample-vmware-engine-network

    Or:

        $ gcloud vmware private-clouds management-dns-zone-bindings create \
            my-mgmt-dns-zone-binding --private-cloud=PRIVATE_CLOUD_ID \
            --vmware-engine-network=projects/PROJECT_ID/locations/global/vmwareEngineNetworks/sample-vmware-engine-network \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone respectively.

    To create a management DNS zone binding called my-mgmt-dns-zone-binding
    that corresponds to the VPC network
    projects/PROJECT_ID/global/networks/sample-vpc-network in private cloud
    PRIVATE_CLOUD_ID, in location us-east2-b, run:

        $ gcloud vmware private-clouds management-dns-zone-bindings create \
            my-mgmt-dns-zone-binding --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID --location=us-east2-b \
            --vpc-network=projects/PROJECT_ID/global/networks/sample-vpc-network

POSITIONAL ARGUMENTS
     Management DNS zone binding resource - management_dns_zone_binding. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument management_dns_zone_binding on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MANAGEMENT_DNS_ZONE_BINDING
          ID of the management DNS zone binding or fully qualified identifier
          for the management DNS zone binding.

          To set the management-dns-zone-binding attribute:
          + provide the argument management_dns_zone_binding on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument management_dns_zone_binding on the command
            line with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument management_dns_zone_binding on the command
            line with a fully specified name;
          + provide the argument --private-cloud on the command line.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --vmware-engine-network=VMWARE_ENGINE_NETWORK
          Resource name of VMware Engine network to bind to the management DNS
          zone of the private cloud.

       --vpc-network=VPC_NETWORK
          Resource name of the Google Cloud VPC network to bind to the
          management DNS zone of the private cloud.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Text describing the binding resource that represents the network
        getting bound to the management DNS zone.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware private-clouds management-dns-zone-bindings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MANAGEMENT_DNS_ZONE_BINDING_ID`, `PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds management-dns-zone-bindings delete - delete a
        management DNS zone binding

SYNOPSIS
    gcloud vmware private-clouds management-dns-zone-bindings delete
        (MANAGEMENT_DNS_ZONE_BINDING
          : --location=LOCATION --private-cloud=PRIVATE_CLOUD) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a management DNS zone binding.

EXAMPLES
    To delete a management DNS zone binding called MANAGEMENT_DNS_ZONE_BINDING_ID in
    private cloud PRIVATE_CLOUD_ID, in location us-east2-b, run:

        $ gcloud vmware private-clouds management-dns-zone-bindings delete \
            MANAGEMENT_DNS_ZONE_BINDING_ID --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID --location=us-east2-b

    Or:

        $ gcloud vmware private-clouds management-dns-zone-bindings delete \
            MANAGEMENT_DNS_ZONE_BINDING_ID --private-cloud=PRIVATE_CLOUD_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone respectively.

POSITIONAL ARGUMENTS
     Management DNS zone binding resource - management_dns_zone_binding. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument management_dns_zone_binding on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MANAGEMENT_DNS_ZONE_BINDING
          ID of the management DNS zone binding or fully qualified identifier
          for the management DNS zone binding.

          To set the management-dns-zone-binding attribute:
          + provide the argument management_dns_zone_binding on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument management_dns_zone_binding on the command
            line with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument management_dns_zone_binding on the command
            line with a fully specified name;
          + provide the argument --private-cloud on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware private-clouds management-dns-zone-bindings describe

Adapted (not in the official docs): in this help text, the description of the `describe` example names the --project / --location flags that the example passes (Notes); the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MANAGEMENT_DNS_ZONE_BINDING_ID`, `PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds management-dns-zone-bindings describe -
        describe a management DNS zone binding

SYNOPSIS
    gcloud vmware private-clouds management-dns-zone-bindings describe
        (MANAGEMENT_DNS_ZONE_BINDING
          : --location=LOCATION --private-cloud=PRIVATE_CLOUD)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a management DNS zone binding.

EXAMPLES
    To get a description of a management DNS zone binding called
    MANAGEMENT_DNS_ZONE_BINDING_ID that corresponds to the vmware engine network
    sample-vmware-engine-network in private cloud PRIVATE_CLOUD_ID, in location
    us-east2-b, run:

        $ gcloud vmware private-clouds management-dns-zone-bindings \
            describe MANAGEMENT_DNS_ZONE_BINDING_ID --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID --location=us-east2-b

    Or:

        $ gcloud vmware private-clouds management-dns-zone-bindings \
            describe MANAGEMENT_DNS_ZONE_BINDING_ID \
            --private-cloud=PRIVATE_CLOUD_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone respectively.

POSITIONAL ARGUMENTS
     Management DNS zone binding resource - management_dns_zone_binding. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument management_dns_zone_binding on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MANAGEMENT_DNS_ZONE_BINDING
          ID of the management DNS zone binding or fully qualified identifier
          for the management DNS zone binding.

          To set the management-dns-zone-binding attribute:
          + provide the argument management_dns_zone_binding on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument management_dns_zone_binding on the command
            line with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument management_dns_zone_binding on the command
            line with a fully specified name;
          + provide the argument --private-cloud on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware private-clouds management-dns-zone-bindings list

```text
NAME
    gcloud vmware private-clouds management-dns-zone-bindings list - list
        management DNS zone bindings in a VMware Engine private cloud

SYNOPSIS
    gcloud vmware private-clouds management-dns-zone-bindings list
        (--private-cloud=PRIVATE_CLOUD : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List management DNS zone bindings in a VMware Engine private cloud.

EXAMPLES
    To list management DNS zone bindings in the my-private-cloud private cloud,
    run:

        $ gcloud vmware private-clouds management-dns-zone-bindings list \
            --private-cloud=my-private-cloud --project=my-project \
            --location=us-east2-b

REQUIRED FLAGS
     Private cloud resource - private_cloud. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --private-cloud on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --private-cloud=PRIVATE_CLOUD
          ID of the private cloud or fully qualified identifier for the private
          cloud.

          To set the private-cloud attribute:
          + provide the argument --private-cloud on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument --private-cloud on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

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
```

### gcloud vmware private-clouds management-dns-zone-bindings repair

Adapted (not in the official docs): in this help text, the `repair` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MANAGEMENT_DNS_ZONE_BINDING_ID`, `PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds management-dns-zone-bindings repair - repair a
        management DNS zone binding

SYNOPSIS
    gcloud vmware private-clouds management-dns-zone-bindings repair
        (MANAGEMENT_DNS_ZONE_BINDING
          : --location=LOCATION --private-cloud=PRIVATE_CLOUD) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Repair a management DNS zone binding.

EXAMPLES
    To repair a management DNS zone binding called MANAGEMENT_DNS_ZONE_BINDING_ID in
    private cloud PRIVATE_CLOUD_ID, in project PROJECT_ID, in location
    us-east2-b, run:

        $ gcloud vmware private-clouds management-dns-zone-bindings repair \
            MANAGEMENT_DNS_ZONE_BINDING_ID --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID --location=us-east2-b

    Or:

        $ gcloud vmware private-clouds management-dns-zone-bindings repair \
            MANAGEMENT_DNS_ZONE_BINDING_ID --private-cloud=PRIVATE_CLOUD_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone respectively.

POSITIONAL ARGUMENTS
     Management DNS zone binding resource - management_dns_zone_binding. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument management_dns_zone_binding on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MANAGEMENT_DNS_ZONE_BINDING
          ID of the management DNS zone binding or fully qualified identifier
          for the management DNS zone binding.

          To set the management-dns-zone-binding attribute:
          + provide the argument management_dns_zone_binding on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument management_dns_zone_binding on the command
            line with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument management_dns_zone_binding on the command
            line with a fully specified name;
          + provide the argument --private-cloud on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware private-clouds management-dns-zone-bindings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MANAGEMENT_DNS_ZONE_BINDING_ID`, `PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the description of the `update` example names `us-east2-b`, the location that the example passes (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds management-dns-zone-bindings update - update a
        management DNS zone binding

SYNOPSIS
    gcloud vmware private-clouds management-dns-zone-bindings update
        (MANAGEMENT_DNS_ZONE_BINDING
          : --location=LOCATION --private-cloud=PRIVATE_CLOUD)
        --description=DESCRIPTION [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a management DNS zone binding.

EXAMPLES
    To update a management DNS zone binding called MANAGEMENT_DNS_ZONE_BINDING_ID in
    private cloud PRIVATE_CLOUD_ID and zone us-east2-b with description New
    Description, run:

        $ gcloud vmware private-clouds management-dns-zone-bindings update \
            MANAGEMENT_DNS_ZONE_BINDING_ID --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID --location=us-east2-b \
            --description="New Description"

        Or:

        $ gcloud vmware private-clouds management-dns-zone-bindings update \
            MANAGEMENT_DNS_ZONE_BINDING_ID --private-cloud=PRIVATE_CLOUD_ID \
            --description="New Description" \
            --project=PROJECT_ID \
            --location=LOCATION

        In the second example, the project and the location are passed with
        --project and --location. When a flag is omitted, the project and
        location are taken from gcloud properties `core/project` and
        compute/zone.

POSITIONAL ARGUMENTS
     Management DNS zone binding resource - management_dns_zone_binding. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument management_dns_zone_binding on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MANAGEMENT_DNS_ZONE_BINDING
          ID of the management DNS zone binding or fully qualified identifier
          for the management DNS zone binding.

          To set the management-dns-zone-binding attribute:
          + provide the argument management_dns_zone_binding on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument management_dns_zone_binding on the command
            line with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument management_dns_zone_binding on the command
            line with a fully specified name;
          + provide the argument --private-cloud on the command line.

REQUIRED FLAGS
     --description=DESCRIPTION
        Text describing the binding resource that represents the network
        getting bound to the management DNS zone.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vmware private-clouds management-dns-zone-bindings create` | `MANAGEMENT_DNS_ZONE_BINDING` | POSITIONAL ARGUMENTS | ID of the management DNS zone binding or fully qualified identifier for the management DNS zone binding. |
| `gcloud vmware private-clouds management-dns-zone-bindings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds management-dns-zone-bindings create` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds management-dns-zone-bindings create` | `--vmware-engine-network=VMWARE_ENGINE_NETWORK` | REQUIRED FLAGS | Resource name of VMware Engine network to bind to the management DNS zone of the private cloud. |
| `gcloud vmware private-clouds management-dns-zone-bindings create` | `--vpc-network=VPC_NETWORK` | REQUIRED FLAGS | Resource name of the Google Cloud VPC network to bind to the management DNS zone of the private cloud. |
| `gcloud vmware private-clouds management-dns-zone-bindings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-clouds management-dns-zone-bindings create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Text describing the binding resource that represents the network getting bound to the management DNS zone. |
| `gcloud vmware private-clouds management-dns-zone-bindings delete` | `MANAGEMENT_DNS_ZONE_BINDING` | POSITIONAL ARGUMENTS | ID of the management DNS zone binding or fully qualified identifier for the management DNS zone binding. |
| `gcloud vmware private-clouds management-dns-zone-bindings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds management-dns-zone-bindings delete` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds management-dns-zone-bindings delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-clouds management-dns-zone-bindings describe` | `MANAGEMENT_DNS_ZONE_BINDING` | POSITIONAL ARGUMENTS | ID of the management DNS zone binding or fully qualified identifier for the management DNS zone binding. |
| `gcloud vmware private-clouds management-dns-zone-bindings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds management-dns-zone-bindings describe` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds management-dns-zone-bindings list` | `--private-cloud=PRIVATE_CLOUD` | REQUIRED FLAGS | ID of the private cloud or fully qualified identifier for the private cloud. |
| `gcloud vmware private-clouds management-dns-zone-bindings list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds management-dns-zone-bindings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware private-clouds management-dns-zone-bindings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware private-clouds management-dns-zone-bindings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware private-clouds management-dns-zone-bindings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware private-clouds management-dns-zone-bindings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vmware private-clouds management-dns-zone-bindings repair` | `MANAGEMENT_DNS_ZONE_BINDING` | POSITIONAL ARGUMENTS | ID of the management DNS zone binding or fully qualified identifier for the management DNS zone binding. |
| `gcloud vmware private-clouds management-dns-zone-bindings repair` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds management-dns-zone-bindings repair` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds management-dns-zone-bindings repair` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-clouds management-dns-zone-bindings update` | `MANAGEMENT_DNS_ZONE_BINDING` | POSITIONAL ARGUMENTS | ID of the management DNS zone binding or fully qualified identifier for the management DNS zone binding. |
| `gcloud vmware private-clouds management-dns-zone-bindings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds management-dns-zone-bindings update` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds management-dns-zone-bindings update` | `--description=DESCRIPTION` | REQUIRED FLAGS | Text describing the binding resource that represents the network getting bound to the management DNS zone. |
| `gcloud vmware private-clouds management-dns-zone-bindings update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `repair` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MANAGEMENT_DNS_ZONE_BINDING_ID`, `PRIVATE_CLOUD_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given.
- Corrected from the official docs: the description of the `update` example of `gcloud vmware private-clouds management-dns-zone-bindings update` in `gcloud help` names "zone us-west2-a", but the example passes `--location=us-east2-b`, the location that the other examples of the group (`create`, `describe`, `delete`, `list` and `repair`) also pass. This page changes the description to `us-east2-b` and leaves the example as it is (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/management-dns-zone-bindings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
