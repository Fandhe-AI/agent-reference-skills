---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-attachments
---

# gcloud compute network-attachments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute network-attachments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-attachments create - create a Google Compute Engine
        network attachment

SYNOPSIS
    gcloud compute network-attachments create NAME
        --subnets=SUBNETS,[SUBNETS,...]
        [--connection-preference=CONNECTION_PREFERENCE;
          default="ACCEPT_AUTOMATIC"] [--description=DESCRIPTION]
        [--producer-accept-list=[ACCEPT_LIST,...]]
        [--producer-reject-list=[REJECT_LIST,...]] [--region=REGION]
        [--subnets-region=SUBNETS_REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-attachments create is used to create network
    attachments. A service consumer creates network attachments and makes it
    available to producers. Service producers then use a multi-NIC VM to form a
    bi-directional, non-NAT'd communication channel.

EXAMPLES
        $ gcloud compute network-attachments create \
            NETWORK_ATTACHMENT_NAME --region=us-central1 \
            --subnets=MY_SUBNET --connection-preference=ACCEPT_MANUAL \
            --producer-accept-list=PROJECT1,PROJECT2 \
            --producer-reject-list=PROJECT3,PROJECT4 \
            --project=PROJECT_ID

    To create a network attachment with a textual description, run:

        $ gcloud compute network-attachments create \
            NETWORK_ATTACHMENT_NAME --region=us-central1 \
            --subnets=MY_SUBNET --connection-preference=ACCEPT_MANUAL \
            --producer-accept-list=PROJECT1,PROJECT2 \
            --producer-reject-list=PROJECT3,PROJECT4 \
            --description='default network attachment' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the network attachment to create.

REQUIRED FLAGS
     --subnets=SUBNETS,[SUBNETS,...]
        The subnetworks provided by the consumer for the producers

OPTIONAL FLAGS
     --connection-preference=CONNECTION_PREFERENCE; default="ACCEPT_AUTOMATIC"
        The connection preference of network attachment. The value can be set
        to ACCEPT_AUTOMATIC or ACCEPT_MANUAL. An ACCEPT_AUTOMATIC network
        attachment is one that always accepts the connection from producer NIC.
        An ACCEPT_MANUAL network attachment is one that requires an explicit
        addition of the producer project id or project number to the producer
        accept list. CONNECTION_PREFERENCE must be one of: ACCEPT_AUTOMATIC,
        ACCEPT_MANUAL.

     --description=DESCRIPTION
        An optional, textual description for the network attachment.

     --producer-accept-list=[ACCEPT_LIST,...]
        Comma-separated list of Google Cloud project IDs, project numbers, or
        service class IDs that are allowed to connect to this network
        attachment. Specify either project IDs or numbers (for example,
        trusted-project-1,trusted-project-2), or service class IDs formatted as
        serviceclasses/SERVICE_CLASS_ID (do not mix projects and service
        classes). Explicitly specifying this list restricts incoming
        connections so that only the provided producers are approved to attach
        their resources.

     --producer-reject-list=[REJECT_LIST,...]
        Comma-separated list of Google Cloud project IDs, project numbers, or
        service class IDs that are not allowed to connect to this network
        attachment. Specify either project IDs or numbers (for example,
        blocked-project-1,blocked-project-2), or service class IDs formatted as
        serviceclasses/SERVICE_CLASS_ID (do not mix projects and service
        classes). Connection requests originating from these specified
        producers are automatically rejected.

     --region=REGION
        Region of the network attachment to create. If not specified, you might
        be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --subnets-region=SUBNETS_REGION
        Region of the subnetworks to operate on. Overrides the default
        compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-attachments create

        $ gcloud beta compute network-attachments create
```

### gcloud compute network-attachments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-attachments delete - delete one or more Google
        Compute Engine network attachments

SYNOPSIS
    gcloud compute network-attachments delete NAME [NAME ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete one or more Google Compute Engine network attachments.

EXAMPLES
    To delete a network attachment, run:

        $ gcloud compute network-attachments delete \
          NETWORK_ATTACHMENT_NAME --region=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the network attachments to delete.

FLAGS
     --region=REGION
        Region of the network attachments to delete. If not specified, you
        might be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-attachments delete

        $ gcloud beta compute network-attachments delete
```

### gcloud compute network-attachments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-attachments describe - describes a Google Compute
        Engine network attachment

SYNOPSIS
    gcloud compute network-attachments describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a Google Compute Engine network attachment.

EXAMPLES
    To describe a network attachment, run:

        $ gcloud compute network-attachments describe \
          NETWORK_ATTACHMENT_NAME --region=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the network attachment to describe.

FLAGS
     --region=REGION
        Region of the network attachment to describe. If not specified, you
        might be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-attachments describe

        $ gcloud beta compute network-attachments describe
```

### gcloud compute network-attachments list

```text
NAME
    gcloud compute network-attachments list - list Google Compute Engine
        network attachments

SYNOPSIS
    gcloud compute network-attachments list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Google Compute Engine network attachments.

EXAMPLES
    To list all the network attachments, run:

        $ gcloud compute network-attachments list

    To list the network attachments in given region(s), run:

        $ gcloud compute network-attachments list --regions=region-1,region-2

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

     --regions=REGION,[REGION,...]
        If provided, only resources from the given regions are queried.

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

        $ gcloud alpha compute network-attachments list

        $ gcloud beta compute network-attachments list
```

### gcloud compute network-attachments set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-attachments set-iam-policy - set the IAM policy for
        a Compute Engine network attachment

SYNOPSIS
    gcloud compute network-attachments set-iam-policy
        (NETWORK_ATTACHMENT : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given network attachment as defined in a JSON
    or YAML file.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Network attachment resource - The network attachment to set the IAM policy
     for. The arguments in this group can be used to specify the attributes of
     this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument network_attachment on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_ATTACHMENT
          ID of the network attachment or fully qualified identifier for the
          network attachment.

          To set the network_attachment attribute:
          + provide the argument network_attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument network_attachment on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property compute/region.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute network-attachments set-iam-policy

        $ gcloud beta compute network-attachments set-iam-policy
```

### gcloud compute network-attachments test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-attachments test-iam-permissions - test IAM
        permissions for a Compute Engine network attachment

SYNOPSIS
    gcloud compute network-attachments test-iam-permissions
        (NETWORK_ATTACHMENT : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns permissions that a caller has on the specified network attachment.

EXAMPLES
    To test if the caller has 'compute.networkAttachments.get' permission on a
    network attachment, run:

        $ gcloud compute network-attachments test-iam-permissions \
            my-network-attachment --region=`_REGION_` \
            --permissions=compute.networkAttachments.get \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Network attachment resource - The network attachment for which to test
     permissions. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument network_attachment on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_ATTACHMENT
          ID of the network attachment or fully qualified identifier for the
          network attachment.

          To set the network_attachment attribute:
          + provide the argument network_attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument network_attachment on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property compute/region.

REQUIRED FLAGS
     --permissions=[PERMISSIONS,...]
        Permissions to be tested.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute network-attachments test-iam-permissions

        $ gcloud beta compute network-attachments test-iam-permissions
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute network-attachments test-iam-permissions my-network-attachment \
    --region='_REGION_' \
    --permissions=compute.networkAttachments.get \
    --project=PROJECT_ID
```

### gcloud compute network-attachments update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-attachments update - update a Google Compute Engine
        network attachment

SYNOPSIS
    gcloud compute network-attachments update NAME
        [--connection-preference=CONNECTION_PREFERENCE]
        [--description=DESCRIPTION] [--producer-accept-list=[ACCEPT_LIST,...]]
        [--producer-reject-list=[REJECT_LIST,...]] [--region=REGION]
        [--subnets=SUBNETS,[SUBNETS,...]] [--subnets-region=SUBNETS_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-attachments update is used to update network
    attachments. You can update the following fields: description, subnets,
    connection-preference, producer-accept-list and producer-reject-list. If
    you update the producer-accept-list or producer-reject-list, the full new
    list should be specified.

EXAMPLES
    To update all the parameters with the new list, run:

        $ gcloud compute network-attachments update \
            NETWORK_ATTACHMENT_NAME --region=us-central1 \
            --subnets=MY_SUBNET2 \
            --description='default network attachment' \
            --producer-accept-list=PROJECT5,PROJECT6 \
            --producer-reject-list=PROJECT7,PROJECT8 \
            --project=PROJECT_ID

    To update a network attachment to change only the subnet to MY_SUBNET3,
    run:

        $ gcloud compute network-attachments update \
            NETWORK_ATTACHMENT_NAME --region=us-central1 \
            --subnets=MY_SUBNET3 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the network attachment to update.

FLAGS
     --connection-preference=CONNECTION_PREFERENCE
        Connection preference of the network attachment. Changing connection
        preference from ACCEPT_MANUAL to ACCEPT_AUTOMATIC is not supported. An
        ACCEPT_AUTOMATIC network attachment is one that always accepts the
        connection from producer NIC. An ACCEPT_MANUAL network attachment is
        one that requires an explicit addition of the producer project id or
        project number to the producer accept list. CONNECTION_PREFERENCE must
        be one of: ACCEPT_AUTOMATIC, ACCEPT_MANUAL.

     --description=DESCRIPTION
        An optional, textual description for the network attachment.

     --producer-accept-list=[ACCEPT_LIST,...]
        Comma-separated list of Google Cloud project IDs, project numbers, or
        service class IDs allowed to connect to this network attachment.
        Specify either project IDs or numbers (for example,
        trusted-project-1,trusted-project-2), or service class IDs formatted as
        serviceclasses/SERVICE_CLASS_ID (do not mix projects and service
        classes). Specifying this flag updates the attachment's accept list to
        exactly match the provided producers, overwriting any previously
        configured accept list.

     --producer-reject-list=[REJECT_LIST,...]
        Comma-separated list of Google Cloud project IDs, project numbers, or
        service class IDs that are not allowed to connect to this network
        attachment. Specify either project IDs or numbers (for example,
        blocked-project-1,blocked-project-2), or service class IDs formatted as
        serviceclasses/SERVICE_CLASS_ID (do not mix projects and service
        classes). Specifying this flag updates the attachment's reject list to
        exactly match the provided producers, overwriting any previously
        configured reject list.

     --region=REGION
        Region of the network attachment to update. If not specified, you might
        be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --subnets=SUBNETS,[SUBNETS,...]
        The subnetworks provided by the consumer for the producers

     --subnets-region=SUBNETS_REGION
        Region of the subnetworks to operate on. Overrides the default
        compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-attachments update

        $ gcloud beta compute network-attachments update
```

### gcloud beta compute network-attachments create

```text
NAME
    gcloud beta compute network-attachments create - create a Google Compute
        Engine network attachment

SYNOPSIS
    gcloud beta compute network-attachments create NAME
        --subnets=SUBNETS,[SUBNETS,...]
        [--connection-preference=CONNECTION_PREFERENCE;
          default="ACCEPT_AUTOMATIC"] [--description=DESCRIPTION]
        [--producer-accept-list=[ACCEPT_LIST,...]]
        [--producer-reject-list=[REJECT_LIST,...]] [--region=REGION]
        [--subnets-region=SUBNETS_REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-attachments delete

```text
NAME
    gcloud beta compute network-attachments delete - delete one or more Google
        Compute Engine network attachments

SYNOPSIS
    gcloud beta compute network-attachments delete NAME [NAME ...]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-attachments describe

```text
NAME
    gcloud beta compute network-attachments describe - describes a Google
        Compute Engine network attachment

SYNOPSIS
    gcloud beta compute network-attachments describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-attachments list

```text
NAME
    gcloud beta compute network-attachments list - list Google Compute Engine
        network attachments

SYNOPSIS
    gcloud beta compute network-attachments list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-attachments set-iam-policy

```text
NAME
    gcloud beta compute network-attachments set-iam-policy - set the IAM policy
        for a Compute Engine network attachment

SYNOPSIS
    gcloud beta compute network-attachments set-iam-policy
        (NETWORK_ATTACHMENT : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-attachments test-iam-permissions

```text
NAME
    gcloud beta compute network-attachments test-iam-permissions - test IAM
        permissions for a Compute Engine network attachment

SYNOPSIS
    gcloud beta compute network-attachments test-iam-permissions
        (NETWORK_ATTACHMENT : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-attachments update

```text
NAME
    gcloud beta compute network-attachments update - update a Google Compute
        Engine network attachment

SYNOPSIS
    gcloud beta compute network-attachments update NAME
        [--connection-preference=CONNECTION_PREFERENCE]
        [--description=DESCRIPTION] [--producer-accept-list=[ACCEPT_LIST,...]]
        [--producer-reject-list=[REJECT_LIST,...]] [--region=REGION]
        [--subnets=SUBNETS,[SUBNETS,...]] [--subnets-region=SUBNETS_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-attachments create

```text
NAME
    gcloud alpha compute network-attachments create - create a Google Compute
        Engine network attachment

SYNOPSIS
    gcloud alpha compute network-attachments create NAME
        --subnets=SUBNETS,[SUBNETS,...]
        [--connection-preference=CONNECTION_PREFERENCE;
          default="ACCEPT_AUTOMATIC"] [--description=DESCRIPTION]
        [--producer-accept-list=[ACCEPT_LIST,...]]
        [--producer-reject-list=[REJECT_LIST,...]] [--region=REGION]
        [--subnets-region=SUBNETS_REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-attachments delete

```text
NAME
    gcloud alpha compute network-attachments delete - delete one or more Google
        Compute Engine network attachments

SYNOPSIS
    gcloud alpha compute network-attachments delete NAME [NAME ...]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-attachments describe

```text
NAME
    gcloud alpha compute network-attachments describe - describes a Google
        Compute Engine network attachment

SYNOPSIS
    gcloud alpha compute network-attachments describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-attachments list

```text
NAME
    gcloud alpha compute network-attachments list - list Google Compute Engine
        network attachments

SYNOPSIS
    gcloud alpha compute network-attachments list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-attachments set-iam-policy

```text
NAME
    gcloud alpha compute network-attachments set-iam-policy - set the IAM
        policy for a Compute Engine network attachment

SYNOPSIS
    gcloud alpha compute network-attachments set-iam-policy
        (NETWORK_ATTACHMENT : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-attachments test-iam-permissions

```text
NAME
    gcloud alpha compute network-attachments test-iam-permissions - test IAM
        permissions for a Compute Engine network attachment

SYNOPSIS
    gcloud alpha compute network-attachments test-iam-permissions
        (NETWORK_ATTACHMENT : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-attachments update

```text
NAME
    gcloud alpha compute network-attachments update - update a Google Compute
        Engine network attachment

SYNOPSIS
    gcloud alpha compute network-attachments update NAME
        [--connection-preference=CONNECTION_PREFERENCE]
        [--description=DESCRIPTION] [--producer-accept-list=[ACCEPT_LIST,...]]
        [--producer-reject-list=[REJECT_LIST,...]] [--region=REGION]
        [--subnets=SUBNETS,[SUBNETS,...]] [--subnets-region=SUBNETS_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute network-attachments create` | `NAME` | POSITIONAL ARGUMENTS | Name of the network attachment to create. |
| `gcloud compute network-attachments create` | `--subnets=SUBNETS,[SUBNETS,...]` | REQUIRED FLAGS | The subnetworks provided by the consumer for the producers |
| `gcloud compute network-attachments create` | `--connection-preference=CONNECTION_PREFERENCE` | OPTIONAL FLAGS | The connection preference of network attachment. Default: "ACCEPT\_AUTOMATIC". |
| `gcloud compute network-attachments create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the network attachment. |
| `gcloud compute network-attachments create` | `--producer-accept-list=[ACCEPT_LIST,...]` | OPTIONAL FLAGS | Comma-separated list of Google Cloud project IDs, project numbers, or service class IDs that are allowed to connect to this network attachment. |
| `gcloud compute network-attachments create` | `--producer-reject-list=[REJECT_LIST,...]` | OPTIONAL FLAGS | Comma-separated list of Google Cloud project IDs, project numbers, or service class IDs that are not allowed to connect to this network attachment. |
| `gcloud compute network-attachments create` | `--region=REGION` | OPTIONAL FLAGS | Region of the network attachment to create. |
| `gcloud compute network-attachments create` | `--subnets-region=SUBNETS_REGION` | OPTIONAL FLAGS | Region of the subnetworks to operate on. |
| `gcloud compute network-attachments delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the network attachments to delete. |
| `gcloud compute network-attachments delete` | `--region=REGION` | FLAGS | Region of the network attachments to delete. |
| `gcloud compute network-attachments describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the network attachment to describe. |
| `gcloud compute network-attachments describe` | `--region=REGION` | FLAGS | Region of the network attachment to describe. |
| `gcloud compute network-attachments list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute network-attachments list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute network-attachments list` | `--regions=REGION,[REGION,...]` | FLAGS | If provided, only resources from the given regions are queried. |
| `gcloud compute network-attachments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute network-attachments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute network-attachments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute network-attachments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute network-attachments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute network-attachments set-iam-policy` | `NETWORK_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the network attachment or fully qualified identifier for the network attachment. |
| `gcloud compute network-attachments set-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute network-attachments set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud compute network-attachments test-iam-permissions` | `NETWORK_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the network attachment or fully qualified identifier for the network attachment. |
| `gcloud compute network-attachments test-iam-permissions` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute network-attachments test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |
| `gcloud compute network-attachments update` | `NAME` | POSITIONAL ARGUMENTS | Name of the network attachment to update. |
| `gcloud compute network-attachments update` | `--connection-preference=CONNECTION_PREFERENCE` | FLAGS | Connection preference of the network attachment. |
| `gcloud compute network-attachments update` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the network attachment. |
| `gcloud compute network-attachments update` | `--producer-accept-list=[ACCEPT_LIST,...]` | FLAGS | Comma-separated list of Google Cloud project IDs, project numbers, or service class IDs allowed to connect to this network attachment. |
| `gcloud compute network-attachments update` | `--producer-reject-list=[REJECT_LIST,...]` | FLAGS | Comma-separated list of Google Cloud project IDs, project numbers, or service class IDs that are not allowed to connect to this network attachment. |
| `gcloud compute network-attachments update` | `--region=REGION` | FLAGS | Region of the network attachment to update. |
| `gcloud compute network-attachments update` | `--subnets=SUBNETS,[SUBNETS,...]` | FLAGS | The subnetworks provided by the consumer for the producers |
| `gcloud compute network-attachments update` | `--subnets-region=SUBNETS_REGION` | FLAGS | Region of the subnetworks to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute network-attachments list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute network-attachments list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- Corrected from the official docs (the help text above is verbatim here): the `create --producer-accept-list` description says that specifying the list "restricts incoming connections so that only the provided producers are approved". That holds only with `--connection-preference=ACCEPT_MANUAL`; with the default `ACCEPT_AUTOMATIC`, "new connections are automatically accepted" (https://docs.cloud.google.com/vpc/docs/about-network-attachments, retrieved 2026-12-24). To limit the producers, set `ACCEPT_MANUAL` when you create the attachment. The guide defines the reject list for `ACCEPT_MANUAL` attachments too. For an existing attachment the official docs differ: the `update` help lists `connection-preference` as an updatable field, while the guide says that only the subnet, accept list, reject list and description can be updated.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example wraps flag values in backticks (for example `` --instance=`my-instance` ``), which the shell runs as command substitutions; the runnable form passes the values in single quotes.
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-attachments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
