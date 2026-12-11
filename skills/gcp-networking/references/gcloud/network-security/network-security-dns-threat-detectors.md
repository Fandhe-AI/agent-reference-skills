---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/dns-threat-detectors
---

# gcloud network-security dns-threat-detectors

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-security dns-threat-detectors create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security dns-threat-detectors create - create a
        DnsThreatDetector resource

SYNOPSIS
    gcloud network-security dns-threat-detectors create
        (DNS_THREAT_DETECTOR : --location=LOCATION) --provider=PROVIDER
        [--excluded-networks=[EXCLUDED_NETWORKS,...]] [--labels=[LABELS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a DnsThreatDetector resource.

EXAMPLES
    To create DnsThreatDetector resource my-dns-threat-detector, and using the
    Infoblox threat detection engine, run:

        $ gcloud network-security dns-threat-detectors create \
            --location=global --provider=infoblox my-dns-threat-detector \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DnsThreatDetector resource - Identifier. Name of the DnsThreatDetector
     resource. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument dns_threat_detector on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DNS_THREAT_DETECTOR
          ID of the dnsThreatDetector or fully qualified identifier for the
          dnsThreatDetector.

          To set the dns_threat_detector attribute:
          + provide the argument dns_threat_detector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the dnsThreatDetector resource.

          To set the location attribute:
          + provide the argument dns_threat_detector on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --provider=PROVIDER
        The provider used for DNS threat analysis. PROVIDER must be (only one
        value is supported):

         infoblox
            The Infoblox DNS threat detector provider.

OPTIONAL FLAGS
     Network resource - A list of network resource names which aren't monitored
     by this DnsThreatDetector.

     Example: projects/PROJECT_ID/global/networks/NETWORK_NAME. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --excluded-networks on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --excluded-networks=[EXCLUDED_NETWORKS,...]
        IDs of the networks or fully qualified identifiers for the networks.

        To set the network attribute:
        * provide the argument --excluded-networks on the command line.

     --labels=[LABELS,...]
        Any labels associated with the DnsThreatDetector, listed as key value
        pairs.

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

        $ gcloud alpha network-security dns-threat-detectors create

        $ gcloud beta network-security dns-threat-detectors create
```

### gcloud network-security dns-threat-detectors delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resource with a placeholder (`DNS_THREAT_DETECTOR_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security dns-threat-detectors delete - delete a
        DnsThreatDetector resource

SYNOPSIS
    gcloud network-security dns-threat-detectors delete
        (DNS_THREAT_DETECTOR : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a DnsThreatDetector resource.

EXAMPLES
    To delete DnsThreatDetector resource DNS_THREAT_DETECTOR_ID, run:

        $ gcloud network-security dns-threat-detectors delete \
            --location=global DNS_THREAT_DETECTOR_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DnsThreatDetector resource - Name of the DnsThreatDetector resource. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument dns_threat_detector on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DNS_THREAT_DETECTOR
          ID of the dnsThreatDetector or fully qualified identifier for the
          dnsThreatDetector.

          To set the dns_threat_detector attribute:
          + provide the argument dns_threat_detector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the dnsThreatDetector resource.

          To set the location attribute:
          + provide the argument dns_threat_detector on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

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

        $ gcloud alpha network-security dns-threat-detectors delete

        $ gcloud beta network-security dns-threat-detectors delete
```

### gcloud network-security dns-threat-detectors describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resource with a placeholder (`DNS_THREAT_DETECTOR_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security dns-threat-detectors describe - describe a
        DnsThreatDetector resource

SYNOPSIS
    gcloud network-security dns-threat-detectors describe
        (DNS_THREAT_DETECTOR : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets details of a DnsThreatDetector resource.

EXAMPLES
    To get details of DnsThreatDetector resource DNS_THREAT_DETECTOR_ID, run:

        $ gcloud network-security dns-threat-detectors describe \
            --location=global DNS_THREAT_DETECTOR_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DnsThreatDetector resource - Name of the DnsThreatDetector resource. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument dns_threat_detector on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DNS_THREAT_DETECTOR
          ID of the dnsThreatDetector or fully qualified identifier for the
          dnsThreatDetector.

          To set the dns_threat_detector attribute:
          + provide the argument dns_threat_detector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the dnsThreatDetector resource.

          To set the location attribute:
          + provide the argument dns_threat_detector on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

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

        $ gcloud alpha network-security dns-threat-detectors describe

        $ gcloud beta network-security dns-threat-detectors describe
```

### gcloud network-security dns-threat-detectors list

```text
NAME
    gcloud network-security dns-threat-detectors list - list DnsThreatDetector
        resources

SYNOPSIS
    gcloud network-security dns-threat-detectors list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all DnsThreatDetector resources.

EXAMPLES
    To list all DnsThreatDetector resources, run:

        $ gcloud network-security dns-threat-detectors list --location=global

REQUIRED FLAGS
     Location resource - The parent value for ListDnsThreatDetectorsRequest.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security dns-threat-detectors list

        $ gcloud beta network-security dns-threat-detectors list
```

### gcloud network-security dns-threat-detectors update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ID`, `DNS_THREAT_DETECTOR_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security dns-threat-detectors update - update a
        DnsThreatDetector resource

SYNOPSIS
    gcloud network-security dns-threat-detectors update
        (DNS_THREAT_DETECTOR : --location=LOCATION) [--provider=PROVIDER]
        [--excluded-networks=[EXCLUDED_NETWORKS,...]
          | --add-excluded-networks=[ADD_EXCLUDED_NETWORKS,...]
          --clear-excluded-networks
          | --remove-excluded-networks=[REMOVE_EXCLUDED_NETWORKS,...]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a DnsThreatDetector resource.

EXAMPLES
    To update DnsThreatDetector resource DNS_THREAT_DETECTOR_ID with an
    additional excluded network, run:

        $ gcloud network-security dns-threat-detectors update \
            --location=global \
            --add-excluded-networks=projects/.../global/networks/NETWORK_ID DNS_THREAT_DETECTOR_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DnsThreatDetector resource - Identifier. Name of the DnsThreatDetector
     resource. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument dns_threat_detector on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DNS_THREAT_DETECTOR
          ID of the dnsThreatDetector or fully qualified identifier for the
          dnsThreatDetector.

          To set the dns_threat_detector attribute:
          + provide the argument dns_threat_detector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the dnsThreatDetector resource.

          To set the location attribute:
          + provide the argument dns_threat_detector on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --provider=PROVIDER
        The provider used for DNS threat analysis. PROVIDER must be (only one
        value is supported):

         infoblox
            The Infoblox DNS threat detector provider.

     Update excluded_networks.

     At most one of these can be specified:

       Network resource - Set excluded_networks to new value.

       A list of network resource names which aren't monitored by this
       DnsThreatDetector.

       Example: projects/PROJECT_ID/global/networks/NETWORK_NAME. This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --excluded-networks on the command line with a
          fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       --excluded-networks=[EXCLUDED_NETWORKS,...]
          IDs of the networks or fully qualified identifiers for the networks.

          To set the network attribute:
          + provide the argument --excluded-networks on the command line.

       Network resource - Add new value to excluded_networks list.

       A list of network resource names which aren't monitored by this
       DnsThreatDetector.

       Example: projects/PROJECT_ID/global/networks/NETWORK_NAME. This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --add-excluded-networks on the command line
          with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       --add-excluded-networks=[ADD_EXCLUDED_NETWORKS,...]
          IDs of the networks or fully qualified identifiers for the networks.

          To set the network attribute:
          + provide the argument --add-excluded-networks on the command line.

       At most one of these can be specified:

         --clear-excluded-networks
            Clear excluded_networks value and set to empty list.

         Or at least one of these can be specified:

           Network resource - Remove value from excluded_networks list.

           A list of network resource names which aren't monitored by this
           DnsThreatDetector.

           Example: projects/PROJECT_ID/global/networks/NETWORK_NAME. This
           represents a Cloud resource. (NOTE) Some attributes are not given
           arguments in this group but can be set in other ways.

           To set the project attribute:
            o provide the argument --remove-excluded-networks on the command
              line with a fully specified name;
            o provide the argument --project on the command line;
            o set the property core/project.

           --remove-excluded-networks=[REMOVE_EXCLUDED_NETWORKS,...]
              IDs of the networks or fully qualified identifiers for the
              networks.

              To set the network attribute:
              o provide the argument --remove-excluded-networks on the
                command line.

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Any labels associated with the
          DnsThreatDetector, listed as key value pairs.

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
            Update labels value or add key value pair. Any labels associated
            with the DnsThreatDetector, listed as key value pairs.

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
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security dns-threat-detectors update

        $ gcloud beta network-security dns-threat-detectors update
```

### gcloud beta network-security dns-threat-detectors create

```text
NAME
    gcloud beta network-security dns-threat-detectors create - create a
        DnsThreatDetector resource

SYNOPSIS
    gcloud beta network-security dns-threat-detectors create
        (DNS_THREAT_DETECTOR : --location=LOCATION) --provider=PROVIDER
        [--excluded-networks=[EXCLUDED_NETWORKS,...]] [--labels=[LABELS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security dns-threat-detectors delete

```text
NAME
    gcloud beta network-security dns-threat-detectors delete - delete a
        DnsThreatDetector resource

SYNOPSIS
    gcloud beta network-security dns-threat-detectors delete
        (DNS_THREAT_DETECTOR : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security dns-threat-detectors describe

```text
NAME
    gcloud beta network-security dns-threat-detectors describe - describe a
        DnsThreatDetector resource

SYNOPSIS
    gcloud beta network-security dns-threat-detectors describe
        (DNS_THREAT_DETECTOR : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security dns-threat-detectors list

```text
NAME
    gcloud beta network-security dns-threat-detectors list - list
        DnsThreatDetector resources

SYNOPSIS
    gcloud beta network-security dns-threat-detectors list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security dns-threat-detectors update

```text
NAME
    gcloud beta network-security dns-threat-detectors update - update a
        DnsThreatDetector resource

SYNOPSIS
    gcloud beta network-security dns-threat-detectors update
        (DNS_THREAT_DETECTOR : --location=LOCATION) [--provider=PROVIDER]
        [--excluded-networks=[EXCLUDED_NETWORKS,...]
          | --add-excluded-networks=[ADD_EXCLUDED_NETWORKS,...]
          --clear-excluded-networks
          | --remove-excluded-networks=[REMOVE_EXCLUDED_NETWORKS,...]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security dns-threat-detectors create

```text
NAME
    gcloud alpha network-security dns-threat-detectors create - create a
        DnsThreatDetector resource

SYNOPSIS
    gcloud alpha network-security dns-threat-detectors create
        (DNS_THREAT_DETECTOR : --location=LOCATION) --provider=PROVIDER
        [--excluded-networks=[EXCLUDED_NETWORKS,...]] [--labels=[LABELS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security dns-threat-detectors delete

```text
NAME
    gcloud alpha network-security dns-threat-detectors delete - delete a
        DnsThreatDetector resource

SYNOPSIS
    gcloud alpha network-security dns-threat-detectors delete
        (DNS_THREAT_DETECTOR : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security dns-threat-detectors describe

```text
NAME
    gcloud alpha network-security dns-threat-detectors describe - describe a
        DnsThreatDetector resource

SYNOPSIS
    gcloud alpha network-security dns-threat-detectors describe
        (DNS_THREAT_DETECTOR : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security dns-threat-detectors list

```text
NAME
    gcloud alpha network-security dns-threat-detectors list - list
        DnsThreatDetector resources

SYNOPSIS
    gcloud alpha network-security dns-threat-detectors list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security dns-threat-detectors update

```text
NAME
    gcloud alpha network-security dns-threat-detectors update - update a
        DnsThreatDetector resource

SYNOPSIS
    gcloud alpha network-security dns-threat-detectors update
        (DNS_THREAT_DETECTOR : --location=LOCATION) [--provider=PROVIDER]
        [--excluded-networks=[EXCLUDED_NETWORKS,...]
          | --add-excluded-networks=[ADD_EXCLUDED_NETWORKS,...]
          --clear-excluded-networks
          | --remove-excluded-networks=[REMOVE_EXCLUDED_NETWORKS,...]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-security dns-threat-detectors create` | `DNS_THREAT_DETECTOR` | POSITIONAL ARGUMENTS | ID of the dnsThreatDetector or fully qualified identifier for the dnsThreatDetector. |
| `gcloud network-security dns-threat-detectors create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dnsThreatDetector resource. |
| `gcloud network-security dns-threat-detectors create` | `--provider=PROVIDER` | REQUIRED FLAGS | The provider used for DNS threat analysis. |
| `gcloud network-security dns-threat-detectors create` | `--excluded-networks=[EXCLUDED_NETWORKS,...]` | OPTIONAL FLAGS | IDs of the networks or fully qualified identifiers for the networks. |
| `gcloud network-security dns-threat-detectors create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Any labels associated with the DnsThreatDetector, listed as key value pairs. |
| `gcloud network-security dns-threat-detectors delete` | `DNS_THREAT_DETECTOR` | POSITIONAL ARGUMENTS | ID of the dnsThreatDetector or fully qualified identifier for the dnsThreatDetector. |
| `gcloud network-security dns-threat-detectors delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dnsThreatDetector resource. |
| `gcloud network-security dns-threat-detectors describe` | `DNS_THREAT_DETECTOR` | POSITIONAL ARGUMENTS | ID of the dnsThreatDetector or fully qualified identifier for the dnsThreatDetector. |
| `gcloud network-security dns-threat-detectors describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dnsThreatDetector resource. |
| `gcloud network-security dns-threat-detectors list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-security dns-threat-detectors list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security dns-threat-detectors list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security dns-threat-detectors list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security dns-threat-detectors list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-security dns-threat-detectors list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-security dns-threat-detectors update` | `DNS_THREAT_DETECTOR` | POSITIONAL ARGUMENTS | ID of the dnsThreatDetector or fully qualified identifier for the dnsThreatDetector. |
| `gcloud network-security dns-threat-detectors update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dnsThreatDetector resource. |
| `gcloud network-security dns-threat-detectors update` | `--provider=PROVIDER` | FLAGS | The provider used for DNS threat analysis. |
| `gcloud network-security dns-threat-detectors update` | `--excluded-networks=[EXCLUDED_NETWORKS,...]` | FLAGS | IDs of the networks or fully qualified identifiers for the networks. |
| `gcloud network-security dns-threat-detectors update` | `--add-excluded-networks=[ADD_EXCLUDED_NETWORKS,...]` | FLAGS | IDs of the networks or fully qualified identifiers for the networks. |
| `gcloud network-security dns-threat-detectors update` | `--clear-excluded-networks` | FLAGS | Clear excluded\_networks value and set to empty list. |
| `gcloud network-security dns-threat-detectors update` | `--remove-excluded-networks=[REMOVE_EXCLUDED_NETWORKS,...]` | FLAGS | IDs of the networks or fully qualified identifiers for the networks. |
| `gcloud network-security dns-threat-detectors update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud network-security dns-threat-detectors update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud network-security dns-threat-detectors update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud network-security dns-threat-detectors update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NETWORK_ID`, `DNS_THREAT_DETECTOR_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/dns-threat-detectors (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
