---
source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/networking/interconnects
---

# gcloud edge-cloud networking interconnects

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud edge-cloud networking interconnects attachments dedicated create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INTERCONNECT_ATTACHMENT_ID`, `VLAN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud networking interconnects attachments dedicated create -
        create a Distributed Cloud Edge Network interconnect attachment

SYNOPSIS
    gcloud edge-cloud networking interconnects attachments dedicated create
        (INTERCONNECT_ATTACHMENT : --location=LOCATION --zone=ZONE)
        --interconnect=INTERCONNECT [--async] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [--mtu=MTU; default=1500]
        [--network=NETWORK] [--vlan-id=VLAN_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new dedicated Distributed Cloud Edge Network interconnect
    attachment.

EXAMPLES
    To create a dedicated interconnect attachment called 'INTERCONNECT_ATTACHMENT_ID' in
    edge zone 'us-central1-edge-den1', run:

        $ gcloud edge-cloud networking interconnects attachments dedicated \
            create INTERCONNECT_ATTACHMENT_ID --location=us-central1 \
            --zone=us-central1-edge-den1 --interconnect=INTERCONNECT-LINK1 \
            --network=my-edge-network --vlan-id=VLAN_ID --mtu=1500 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Interconnect attachment resource - Distributed Cloud Edge Network
     interconnectAttachment to create. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument interconnect_attachment on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INTERCONNECT_ATTACHMENT
          ID of the interconnect attachment or fully qualified identifier for
          the interconnect attachment.

          To set the interconnect_attachment attribute:
          + provide the argument interconnect_attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The global location name.

          To set the location attribute:
          + provide the argument interconnect_attachment on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

       --zone=ZONE
          The name of the Google Distributed Cloud Edge zone.

          To set the zone attribute:
          + provide the argument interconnect_attachment on the command line
            with a fully specified name;
          + provide the argument --zone on the command line.

REQUIRED FLAGS
     --interconnect=INTERCONNECT
        The underlying interconnect object that this attachment's traffic will
        traverse through.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        An optional, textual description for the interconnect attachment.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --mtu=MTU; default=1500
        Maximum transmission unit (MTU) is the size of the largest IP packet
        that can be transmitted on this attachment. Default value is 1500
        bytes, and the valid values are 1500 and 9000.

     --network=NETWORK
        The network to use for dynamic routing.

     --vlan-id=VLAN_ID
        The ID of the vlan to tag the subnetwork. Default value is 0.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgenetwork/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/distributed-cloud-edge/docs

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud networking interconnects attachments \
            dedicated create
```

### gcloud edge-cloud networking interconnects attachments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INTERCONNECT_ATTACHMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud networking interconnects attachments delete - delete a
        Distributed Cloud Edge Network interconnect attachment

SYNOPSIS
    gcloud edge-cloud networking interconnects attachments delete
        (INTERCONNECT_ATTACHMENT : --location=LOCATION --zone=ZONE) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Distributed Cloud Edge Network interconnect attachment.

EXAMPLES
    To delete an interconnect attachment called 'INTERCONNECT_ATTACHMENT_ID' in edge zone
    'us-central1-edge-den1', run:

        $ gcloud edge-cloud networking interconnects attachments delete \
            INTERCONNECT_ATTACHMENT_ID --location=us-central1 \
            --zone=us-central1-edge-den1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Interconnect attachment resource - Distributed Cloud Edge Network
     interconnectAttachment to delete. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument interconnect_attachment on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INTERCONNECT_ATTACHMENT
          ID of the interconnect attachment or fully qualified identifier for
          the interconnect attachment.

          To set the interconnect_attachment attribute:
          + provide the argument interconnect_attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The global location name.

          To set the location attribute:
          + provide the argument interconnect_attachment on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

       --zone=ZONE
          The name of the Google Distributed Cloud Edge zone.

          To set the zone attribute:
          + provide the argument interconnect_attachment on the command line
            with a fully specified name;
          + provide the argument --zone on the command line.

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
    This command uses the edgenetwork/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/distributed-cloud-edge/docs

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud networking interconnects attachments delete
```

### gcloud edge-cloud networking interconnects attachments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INTERCONNECT_ATTACHMENT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud networking interconnects attachments describe - show
        details about a Distributed Cloud Edge Network interconnect attachment

SYNOPSIS
    gcloud edge-cloud networking interconnects attachments describe
        (INTERCONNECT_ATTACHMENT : --location=LOCATION --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a Distributed Cloud Edge Network interconnect
    attachment.

EXAMPLES
    To show details about an interconnect attachment called 'INTERCONNECT_ATTACHMENT_ID' in
    edge zone 'us-central1-edge-den1', run:

        $ gcloud edge-cloud networking interconnects attachments describe \
            INTERCONNECT_ATTACHMENT_ID --location=us-central1 \
            --zone=us-central1-edge-den1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Interconnect attachment resource - The interconnect attachment you want to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument interconnect_attachment on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INTERCONNECT_ATTACHMENT
          ID of the interconnect attachment or fully qualified identifier for
          the interconnect attachment.

          To set the interconnect_attachment attribute:
          + provide the argument interconnect_attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The global location name.

          To set the location attribute:
          + provide the argument interconnect_attachment on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

       --zone=ZONE
          The name of the Google Distributed Cloud Edge zone.

          To set the zone attribute:
          + provide the argument interconnect_attachment on the command line
            with a fully specified name;
          + provide the argument --zone on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgenetwork/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/distributed-cloud-edge/docs

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud networking interconnects attachments \
            describe
```

### gcloud edge-cloud networking interconnects attachments list

```text
NAME
    gcloud edge-cloud networking interconnects attachments list - list
        Distributed Cloud Edge Network interconnect attachments

SYNOPSIS
    gcloud edge-cloud networking interconnects attachments list
        (--zone=ZONE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Distributed Cloud Edge Network interconnect attachments.

EXAMPLES
    To list the interconnect attachments in edge zone 'us-central1-edge-den1',
    run:

        $ gcloud edge-cloud networking interconnects attachments list \
            --location=us-central1 --zone=us-central1-edge-den1

REQUIRED FLAGS
     Zone resource - Parent Distributed Cloud Edge Network zone to list all
     contained Distributed Cloud Edge Network interconnect attachments. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --zone on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --zone=ZONE
          ID of the zone or fully qualified identifier for the zone.

          To set the zone attribute:
          + provide the argument --zone on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The global location name.

          To set the location attribute:
          + provide the argument --zone on the command line with a fully
            specified name;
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
    This command uses the edgenetwork/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/distributed-cloud-edge/docs

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud networking interconnects attachments list
```

### gcloud edge-cloud networking interconnects describe

```text
NAME
    gcloud edge-cloud networking interconnects describe - show details about
        the Distributed Cloud Edge Network interconnect

SYNOPSIS
    gcloud edge-cloud networking interconnects describe
        (INTERCONNECT : --location=LOCATION --zone=ZONE) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about the Distributed Cloud Edge Network interconnect.

EXAMPLES
    To show details about an interconnect called 'my-interconnect1' in edge
    zone 'us-central1-edge-den1', run:

        $ gcloud edge-cloud networking interconnects describe \
            my-interconnect1 --location=us-central1 \
            --zone=us-central1-edge-den1

POSITIONAL ARGUMENTS
     Interconnect resource - The interconnect you want to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument interconnect on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INTERCONNECT
          ID of the interconnect or fully qualified identifier for the
          interconnect.

          To set the interconnect attribute:
          + provide the argument interconnect on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The global location name.

          To set the location attribute:
          + provide the argument interconnect on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --zone=ZONE
          The name of the Google Distributed Cloud Edge zone.

          To set the zone attribute:
          + provide the argument interconnect on the command line with a
            fully specified name;
          + provide the argument --zone on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgenetwork/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/distributed-cloud-edge/docs

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud networking interconnects describe
```

### gcloud edge-cloud networking interconnects get-diagnostics

```text
NAME
    gcloud edge-cloud networking interconnects get-diagnostics - get the
        diagnostics of a specified Distributed Cloud Edge Network interconnect

SYNOPSIS
    gcloud edge-cloud networking interconnects get-diagnostics
        (INTERCONNECT : --location=LOCATION --zone=ZONE) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the diagnostics of a specified Distributed Cloud Edge Network
    interconnect.

EXAMPLES
    To get the diagnostics of the Distributed Cloud Edge Network interconnect
    'my-interconnect' in edge zone 'us-central1-edge-den1' , run:

        $ gcloud edge-cloud networking interconnects get-diagnostics \
          my-interconnect --location=us-central1 \
          --zone=us-central1-edge-den1

POSITIONAL ARGUMENTS
     Interconnect resource - The interconnect to get diagnostics. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument interconnect on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INTERCONNECT
          ID of the interconnect or fully qualified identifier for the
          interconnect.

          To set the interconnect attribute:
          + provide the argument interconnect on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the interconnect.

          To set the location attribute:
          + provide the argument interconnect on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --zone=ZONE
          The zone of the interconnect.

          To set the zone attribute:
          + provide the argument interconnect on the command line with a
            fully specified name;
          + provide the argument --zone on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud networking interconnects get-diagnostics
```

### gcloud edge-cloud networking interconnects list

```text
NAME
    gcloud edge-cloud networking interconnects list - list Distributed Cloud
        Edge Network interconnects

SYNOPSIS
    gcloud edge-cloud networking interconnects list
        (--zone=ZONE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Distributed Cloud Edge Network interconnects.

EXAMPLES
    To list the Distributed Cloud Edge Network interconnects in edge zone
    'us-central1-edge-den1', run:

        $ gcloud edge-cloud networking interconnects list \
            --location=us-central1 --zone=us-central1-edge-den1

REQUIRED FLAGS
     Zone resource - Parent Distributed Cloud Edge Network zone to list all
     contained Distributed Cloud Edge Network interconnects. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --zone on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --zone=ZONE
          ID of the zone or fully qualified identifier for the zone.

          To set the zone attribute:
          + provide the argument --zone on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The global location name.

          To set the location attribute:
          + provide the argument --zone on the command line with a fully
            specified name;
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
    This command uses the edgenetwork/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/distributed-cloud-edge/docs

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud networking interconnects list
```

### gcloud alpha edge-cloud networking interconnects attachments dedicated create

```text
NAME
    gcloud alpha edge-cloud networking interconnects attachments dedicated
        create - create a Distributed Cloud Edge Network interconnect
        attachment

SYNOPSIS
    gcloud alpha edge-cloud networking interconnects attachments dedicated
        create (INTERCONNECT_ATTACHMENT : --location=LOCATION --zone=ZONE)
        --interconnect=INTERCONNECT [--async] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [--mtu=MTU; default=1500]
        [--network=NETWORK] [--vlan-id=VLAN_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud networking interconnects attachments delete

```text
NAME
    gcloud alpha edge-cloud networking interconnects attachments delete -
        delete a Distributed Cloud Edge Network interconnect attachment

SYNOPSIS
    gcloud alpha edge-cloud networking interconnects attachments delete
        (INTERCONNECT_ATTACHMENT : --location=LOCATION --zone=ZONE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud networking interconnects attachments describe

```text
NAME
    gcloud alpha edge-cloud networking interconnects attachments describe -
        show details about a Distributed Cloud Edge Network interconnect
        attachment

SYNOPSIS
    gcloud alpha edge-cloud networking interconnects attachments describe
        (INTERCONNECT_ATTACHMENT : --location=LOCATION --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud networking interconnects attachments list

```text
NAME
    gcloud alpha edge-cloud networking interconnects attachments list - list
        Distributed Cloud Edge Network interconnect attachments

SYNOPSIS
    gcloud alpha edge-cloud networking interconnects attachments list
        (--zone=ZONE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud networking interconnects describe

```text
NAME
    gcloud alpha edge-cloud networking interconnects describe - show details
        about the Distributed Cloud Edge Network interconnect

SYNOPSIS
    gcloud alpha edge-cloud networking interconnects describe
        (INTERCONNECT : --location=LOCATION --zone=ZONE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud networking interconnects get-diagnostics

```text
NAME
    gcloud alpha edge-cloud networking interconnects get-diagnostics - get the
        diagnostics of a specified Distributed Cloud Edge Network interconnect

SYNOPSIS
    gcloud alpha edge-cloud networking interconnects get-diagnostics
        (INTERCONNECT : --location=LOCATION --zone=ZONE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud networking interconnects list

```text
NAME
    gcloud alpha edge-cloud networking interconnects list - list Distributed
        Cloud Edge Network interconnects

SYNOPSIS
    gcloud alpha edge-cloud networking interconnects list
        (--zone=ZONE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud edge-cloud networking interconnects attachments dedicated create` | `INTERCONNECT_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the interconnect attachment or fully qualified identifier for the interconnect attachment. |
| `gcloud edge-cloud networking interconnects attachments dedicated create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The global location name. |
| `gcloud edge-cloud networking interconnects attachments dedicated create` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Distributed Cloud Edge zone. |
| `gcloud edge-cloud networking interconnects attachments dedicated create` | `--interconnect=INTERCONNECT` | REQUIRED FLAGS | The underlying interconnect object that this attachment's traffic will traverse through. |
| `gcloud edge-cloud networking interconnects attachments dedicated create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cloud networking interconnects attachments dedicated create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the interconnect attachment. |
| `gcloud edge-cloud networking interconnects attachments dedicated create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud edge-cloud networking interconnects attachments dedicated create` | `--mtu=MTU` | OPTIONAL FLAGS | Maximum transmission unit (MTU) is the size of the largest IP packet that can be transmitted on this attachment. Default: 1500. |
| `gcloud edge-cloud networking interconnects attachments dedicated create` | `--network=NETWORK` | OPTIONAL FLAGS | The network to use for dynamic routing. |
| `gcloud edge-cloud networking interconnects attachments dedicated create` | `--vlan-id=VLAN_ID` | OPTIONAL FLAGS | The ID of the vlan to tag the subnetwork. |
| `gcloud edge-cloud networking interconnects attachments delete` | `INTERCONNECT_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the interconnect attachment or fully qualified identifier for the interconnect attachment. |
| `gcloud edge-cloud networking interconnects attachments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The global location name. |
| `gcloud edge-cloud networking interconnects attachments delete` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Distributed Cloud Edge zone. |
| `gcloud edge-cloud networking interconnects attachments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cloud networking interconnects attachments describe` | `INTERCONNECT_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the interconnect attachment or fully qualified identifier for the interconnect attachment. |
| `gcloud edge-cloud networking interconnects attachments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The global location name. |
| `gcloud edge-cloud networking interconnects attachments describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Distributed Cloud Edge zone. |
| `gcloud edge-cloud networking interconnects attachments list` | `--zone=ZONE` | REQUIRED FLAGS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud edge-cloud networking interconnects attachments list` | `--location=LOCATION` | REQUIRED FLAGS | The global location name. |
| `gcloud edge-cloud networking interconnects attachments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud edge-cloud networking interconnects attachments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud edge-cloud networking interconnects attachments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud edge-cloud networking interconnects attachments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud edge-cloud networking interconnects attachments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud edge-cloud networking interconnects describe` | `INTERCONNECT` | POSITIONAL ARGUMENTS | ID of the interconnect or fully qualified identifier for the interconnect. |
| `gcloud edge-cloud networking interconnects describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The global location name. |
| `gcloud edge-cloud networking interconnects describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Distributed Cloud Edge zone. |
| `gcloud edge-cloud networking interconnects get-diagnostics` | `INTERCONNECT` | POSITIONAL ARGUMENTS | ID of the interconnect or fully qualified identifier for the interconnect. |
| `gcloud edge-cloud networking interconnects get-diagnostics` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the interconnect. |
| `gcloud edge-cloud networking interconnects get-diagnostics` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The zone of the interconnect. |
| `gcloud edge-cloud networking interconnects list` | `--zone=ZONE` | REQUIRED FLAGS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud edge-cloud networking interconnects list` | `--location=LOCATION` | REQUIRED FLAGS | The global location name. |
| `gcloud edge-cloud networking interconnects list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud edge-cloud networking interconnects list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud edge-cloud networking interconnects list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud edge-cloud networking interconnects list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud edge-cloud networking interconnects list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INTERCONNECT_ATTACHMENT_ID`, `VLAN_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/networking/interconnects (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
