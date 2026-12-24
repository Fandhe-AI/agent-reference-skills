---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/public-delegated-prefixes
---

# gcloud compute public-delegated-prefixes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute public-delegated-prefixes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute public-delegated-prefixes create - creates a Compute Engine
        public delegated prefix

SYNOPSIS
    gcloud compute public-delegated-prefixes create NAME --range=RANGE
        (--public-advertised-prefix=PUBLIC_ADVERTISED_PREFIX
          | --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX)
        [--allocatable-prefix-length=ALLOCATABLE_PREFIX_LENGTH]
        [--description=DESCRIPTION] [--enable-live-migration] [--mode=MODE]
        [--purpose=PURPOSE] [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a public delegated prefix:

        $ gcloud compute public-delegated-prefixes create \
            NAME_ID --public-advertised-prefix=my-pap \
            --range=120.120.10.128/27 --global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the public delegated prefix to operate on.

REQUIRED FLAGS
     --range=RANGE
        IP range from this public delegated prefix that should be delegated, in
        CIDR format. It must be smaller than parent public advertised prefix
        range.

     Exactly one of these must be specified:

       --public-advertised-prefix=PUBLIC_ADVERTISED_PREFIX
          Public advertised prefix that this delegated prefix is created from.

       --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX
          Regional Public delegated prefix that this delegated prefix is
          created from.

OPTIONAL FLAGS
     --allocatable-prefix-length=ALLOCATABLE_PREFIX_LENGTH
        The allocatable prefix length supported by this PDP.

     --description=DESCRIPTION
        Description of this public delegated prefix.

     --enable-live-migration
        Specify if this public delegated prefix is meant to be live migrated.

     --mode=MODE
        Specifies the mode of this IPv6 PDP. MODE must be one of: delegation,
        external-ipv6-forwarding-rule-creation,
        external-ipv6-subnetwork-creation, internal-ipv6-subnetwork-creation.

     --purpose=PURPOSE
        The purpose of the public delegated prefix. This field can only be set
        for the top-level global public delegated prefix. PURPOSE must be one
        of: APPLICATION_AND_PROXY_LOAD_BALANCERS,
        PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0,
        PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1.

     At most one of these can be specified:

       --global
          If set, the public delegated prefix is global.

       --region=REGION
          Region of the public delegated prefix to operate on. Overrides the
          default compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute public-delegated-prefixes create

        $ gcloud beta compute public-delegated-prefixes create
```

### gcloud compute public-delegated-prefixes delegated-sub-prefixes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute public-delegated-prefixes delegated-sub-prefixes create -
        creates a Compute Engine delegated sub prefix

SYNOPSIS
    gcloud compute public-delegated-prefixes delegated-sub-prefixes create NAME
        --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX
        [--allocatable-prefix-length=ALLOCATABLE_PREFIX_LENGTH]
        [--create-addresses] [--delegatee-project=DELEGATEE_PROJECT]
        [--description=DESCRIPTION] [--mode=MODE] [--range=RANGE]
        [--global-public-delegated-prefix
          | --public-delegated-prefix-region=PUBLIC_DELEGATED_PREFIX_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a Compute Engine delegated sub prefix.

EXAMPLES
    To create a delegated sub prefix for a global public delegated prefix:

        $ gcloud compute public-delegated-prefixes delegated-sub-prefixes \
            create NAME_ID --range=120.120.10.128/28 \
            --public-delegated-prefix=my-pdp \
            --global-public-delegated-prefix \
            --project=PROJECT_ID

    To create a delegated sub prefix for a regional public delegated prefix:

        $ gcloud compute public-delegated-prefixes delegated-sub-prefixes \
            create NAME_ID --range=120.120.10.128/30 \
            --create-addresses --public-delegated-prefix=my-pdp \
            --public-delegated-prefix-region=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the delegated sub prefix to create.

REQUIRED FLAGS
     --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX
        Name of the public delegated prefix to create the delegate sub prefix
        for.

OPTIONAL FLAGS
     --allocatable-prefix-length=ALLOCATABLE_PREFIX_LENGTH
        Specify allocatable prefix length supported by this sub prefix.

     --create-addresses
        Specify if the sub prefix is delegated to create address resources in
        the delegatee project. Default is false.

     --delegatee-project=DELEGATEE_PROJECT
        Project to delegate the IPv4 range specified in --range to. If empty,
        the sub-range is delegated to the same/existing project.

     --description=DESCRIPTION
        Description of the delegated sub prefix to create.

     --mode=MODE
        Specifies the mode of this IPv6 PDP. MODE must be one of: delegation,
        external-ipv6-forwarding-rule-creation,
        external-ipv6-subnetwork-creation, internal-ipv6-subnetwork-creation.

     --range=RANGE
        IPv4 range from this public delegated prefix that should be delegated,
        in CIDR format. If not specified, the entire range ofthe public
        advertised prefix is delegated.

     At most one of these can be specified:

       --global-public-delegated-prefix
          If set, the public delegated prefix is global.

       --public-delegated-prefix-region=PUBLIC_DELEGATED_PREFIX_REGION
          Region of the public delegated prefix to create the delegate sub
          prefix for. If not specified, you might be prompted to select a
          region (interactive mode only).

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

        $ gcloud alpha compute public-delegated-prefixes \
            delegated-sub-prefixes create

        $ gcloud beta compute public-delegated-prefixes \
            delegated-sub-prefixes create
```

### gcloud compute public-delegated-prefixes delegated-sub-prefixes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute public-delegated-prefixes delegated-sub-prefixes delete -
        deletes a Compute Engine delegated sub prefix

SYNOPSIS
    gcloud compute public-delegated-prefixes delegated-sub-prefixes delete NAME
        --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX
        [--global-public-delegated-prefix
          | --public-delegated-prefix-region=PUBLIC_DELEGATED_PREFIX_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a Compute Engine delegated sub prefix.

EXAMPLES
    To delete a delegated sub prefix for a global public delegated prefix:

        $ gcloud compute public-delegated-prefixes delegated-sub-prefixes \
            delete NAME_ID --public-delegated-prefix=my-pdp \
            --global-public-delegated-prefix \
            --project=PROJECT_ID

    To delete a delegated sub prefix for a regional public delegated prefix:

        $ gcloud compute public-delegated-prefixes delegated-sub-prefixes \
            delete NAME_ID --public-delegated-prefix=my-pdp \
            --public-delegated-prefix-region=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the delegated sub prefix to delete.

REQUIRED FLAGS
     --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX
        Name of the public delegated prefix to delete the delegate sub prefix
        for.

OPTIONAL FLAGS
     At most one of these can be specified:

       --global-public-delegated-prefix
          If set, the public delegated prefix is global.

       --public-delegated-prefix-region=PUBLIC_DELEGATED_PREFIX_REGION
          Region of the public delegated prefix to delete the delegate sub
          prefix for. If not specified, you might be prompted to select a
          region (interactive mode only).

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

        $ gcloud alpha compute public-delegated-prefixes \
            delegated-sub-prefixes delete

        $ gcloud beta compute public-delegated-prefixes \
            delegated-sub-prefixes delete
```

### gcloud compute public-delegated-prefixes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute public-delegated-prefixes delete - deletes a Compute Engine
        public delegated prefix

SYNOPSIS
    gcloud compute public-delegated-prefixes delete NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a public delegated prefix:

        $ gcloud compute public-delegated-prefixes delete \
            NAME_ID --global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the public delegated prefix to operate on.

FLAGS
     At most one of these can be specified:

       --global
          If set, the public delegated prefix is global.

       --region=REGION
          Region of the public delegated prefix to operate on. Overrides the
          default compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute public-delegated-prefixes delete

        $ gcloud beta compute public-delegated-prefixes delete
```

### gcloud compute public-delegated-prefixes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute public-delegated-prefixes describe - describes a Compute
        Engine public delegated prefix

SYNOPSIS
    gcloud compute public-delegated-prefixes describe NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a public delegated prefix:

        $ gcloud compute public-delegated-prefixes describe \
            NAME_ID --global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the public delegated prefix to operate on.

FLAGS
     At most one of these can be specified:

       --global
          If set, the public delegated prefix is global.

       --region=REGION
          Region of the public delegated prefix to operate on. Overrides the
          default compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute public-delegated-prefixes describe

        $ gcloud beta compute public-delegated-prefixes describe
```

### gcloud compute public-delegated-prefixes list

```text
NAME
    gcloud compute public-delegated-prefixes list - list Google Compute Engine
        public delegated prefixes

SYNOPSIS
    gcloud compute public-delegated-prefixes list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute public-delegated-prefixes list displays all Google Compute
    Engine public delegated prefixes in a project.

EXAMPLES
    To list all public delegated prefixes in a project in table form, run:

        $ gcloud compute public-delegated-prefixes list

    To list the URIs of all public delegated prefixes in a project, run:

        $ gcloud compute public-delegated-prefixes list --uri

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

        $ gcloud alpha compute public-delegated-prefixes list

        $ gcloud beta compute public-delegated-prefixes list
```

### gcloud compute public-delegated-prefixes update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute public-delegated-prefixes update - updates a Compute Engine
        public delegated prefix

SYNOPSIS
    gcloud compute public-delegated-prefixes update NAME
        (--announce-prefix | --withdraw-prefix) [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To announce a regional v2 public delegated prefix:

        $ gcloud compute public-delegated-prefixes update NAME_ID \
            --announce-prefix --region=us-central1 \
            --project=PROJECT_ID

    To withdraw a regional v2 public delegated prefix:

        $ gcloud compute public-delegated-prefixes update NAME_ID \
            --withdraw-prefix --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the public delegated prefix to operate on.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --announce-prefix
          Specify if the prefix will be announced. Default is false.

       --withdraw-prefix
          Specify if the prefix will be withdrawn. Default is false.

OPTIONAL FLAGS
     --region=REGION
        Region of the public delegated prefix to operate on. Overrides the
        default compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute public-delegated-prefixes update

        $ gcloud beta compute public-delegated-prefixes update
```

### gcloud beta compute public-delegated-prefixes create

```text
NAME
    gcloud beta compute public-delegated-prefixes create - creates a Compute
        Engine public delegated prefix

SYNOPSIS
    gcloud beta compute public-delegated-prefixes create NAME --range=RANGE
        (--public-advertised-prefix=PUBLIC_ADVERTISED_PREFIX
          | --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX)
        [--allocatable-prefix-length=ALLOCATABLE_PREFIX_LENGTH]
        [--description=DESCRIPTION] [--enable-live-migration] [--mode=MODE]
        [--purpose=PURPOSE] [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute public-delegated-prefixes delegated-sub-prefixes create

```text
NAME
    gcloud beta compute public-delegated-prefixes delegated-sub-prefixes create
        - creates a Compute Engine delegated sub prefix

SYNOPSIS
    gcloud beta compute public-delegated-prefixes delegated-sub-prefixes create
        NAME --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX
        [--allocatable-prefix-length=ALLOCATABLE_PREFIX_LENGTH]
        [--create-addresses] [--delegatee-project=DELEGATEE_PROJECT]
        [--description=DESCRIPTION] [--mode=MODE] [--range=RANGE]
        [--global-public-delegated-prefix
          | --public-delegated-prefix-region=PUBLIC_DELEGATED_PREFIX_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute public-delegated-prefixes delegated-sub-prefixes delete

```text
NAME
    gcloud beta compute public-delegated-prefixes delegated-sub-prefixes delete
        - deletes a Compute Engine delegated sub prefix

SYNOPSIS
    gcloud beta compute public-delegated-prefixes delegated-sub-prefixes delete
        NAME --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX
        [--global-public-delegated-prefix
          | --public-delegated-prefix-region=PUBLIC_DELEGATED_PREFIX_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute public-delegated-prefixes delete

```text
NAME
    gcloud beta compute public-delegated-prefixes delete - deletes a Compute
        Engine public delegated prefix

SYNOPSIS
    gcloud beta compute public-delegated-prefixes delete NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute public-delegated-prefixes describe

```text
NAME
    gcloud beta compute public-delegated-prefixes describe - describes a
        Compute Engine public delegated prefix

SYNOPSIS
    gcloud beta compute public-delegated-prefixes describe NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute public-delegated-prefixes list

```text
NAME
    gcloud beta compute public-delegated-prefixes list - list Google Compute
        Engine public delegated prefixes

SYNOPSIS
    gcloud beta compute public-delegated-prefixes list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute public-delegated-prefixes update

```text
NAME
    gcloud beta compute public-delegated-prefixes update - updates a Compute
        Engine public delegated prefix

SYNOPSIS
    gcloud beta compute public-delegated-prefixes update NAME
        (--announce-prefix | --withdraw-prefix) [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-delegated-prefixes create

```text
NAME
    gcloud alpha compute public-delegated-prefixes create - creates a Compute
        Engine public delegated prefix

SYNOPSIS
    gcloud alpha compute public-delegated-prefixes create NAME --range=RANGE
        (--public-advertised-prefix=PUBLIC_ADVERTISED_PREFIX
          | --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX)
        [--allocatable-prefix-length=ALLOCATABLE_PREFIX_LENGTH]
        [--description=DESCRIPTION] [--enable-live-migration] [--mode=MODE]
        [--purpose=PURPOSE] [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-delegated-prefixes delegated-sub-prefixes create

```text
NAME
    gcloud alpha compute public-delegated-prefixes delegated-sub-prefixes
        create - creates a Compute Engine delegated sub prefix

SYNOPSIS
    gcloud alpha compute public-delegated-prefixes delegated-sub-prefixes
        create NAME --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX
        [--allocatable-prefix-length=ALLOCATABLE_PREFIX_LENGTH]
        [--create-addresses] [--delegatee-project=DELEGATEE_PROJECT]
        [--description=DESCRIPTION] [--mode=MODE] [--range=RANGE]
        [--global-public-delegated-prefix
          | --public-delegated-prefix-region=PUBLIC_DELEGATED_PREFIX_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-delegated-prefixes delegated-sub-prefixes delete

```text
NAME
    gcloud alpha compute public-delegated-prefixes delegated-sub-prefixes
        delete - deletes a Compute Engine delegated sub prefix

SYNOPSIS
    gcloud alpha compute public-delegated-prefixes delegated-sub-prefixes
        delete NAME --public-delegated-prefix=PUBLIC_DELEGATED_PREFIX
        [--global-public-delegated-prefix
          | --public-delegated-prefix-region=PUBLIC_DELEGATED_PREFIX_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-delegated-prefixes delete

```text
NAME
    gcloud alpha compute public-delegated-prefixes delete - deletes a Compute
        Engine public delegated prefix

SYNOPSIS
    gcloud alpha compute public-delegated-prefixes delete NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-delegated-prefixes describe

```text
NAME
    gcloud alpha compute public-delegated-prefixes describe - describes a
        Compute Engine public delegated prefix

SYNOPSIS
    gcloud alpha compute public-delegated-prefixes describe NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-delegated-prefixes list

```text
NAME
    gcloud alpha compute public-delegated-prefixes list - list Google Compute
        Engine public delegated prefixes

SYNOPSIS
    gcloud alpha compute public-delegated-prefixes list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-delegated-prefixes update

```text
NAME
    gcloud alpha compute public-delegated-prefixes update - updates a Compute
        Engine public delegated prefix

SYNOPSIS
    gcloud alpha compute public-delegated-prefixes update NAME
        (--announce-prefix | --withdraw-prefix) [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute public-delegated-prefixes create` | `NAME` | POSITIONAL ARGUMENTS | Name of the public delegated prefix to operate on. |
| `gcloud compute public-delegated-prefixes create` | `--range=RANGE` | REQUIRED FLAGS | IP range from this public delegated prefix that should be delegated, in CIDR format. |
| `gcloud compute public-delegated-prefixes create` | `--public-advertised-prefix=PUBLIC_ADVERTISED_PREFIX` | REQUIRED FLAGS | Public advertised prefix that this delegated prefix is created from. |
| `gcloud compute public-delegated-prefixes create` | `--public-delegated-prefix=PUBLIC_DELEGATED_PREFIX` | REQUIRED FLAGS | Regional Public delegated prefix that this delegated prefix is created from. |
| `gcloud compute public-delegated-prefixes create` | `--allocatable-prefix-length=ALLOCATABLE_PREFIX_LENGTH` | OPTIONAL FLAGS | The allocatable prefix length supported by this PDP. |
| `gcloud compute public-delegated-prefixes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of this public delegated prefix. |
| `gcloud compute public-delegated-prefixes create` | `--enable-live-migration` | OPTIONAL FLAGS | Specify if this public delegated prefix is meant to be live migrated. |
| `gcloud compute public-delegated-prefixes create` | `--mode=MODE` | OPTIONAL FLAGS | Specifies the mode of this IPv6 PDP. |
| `gcloud compute public-delegated-prefixes create` | `--purpose=PURPOSE` | OPTIONAL FLAGS | The purpose of the public delegated prefix. |
| `gcloud compute public-delegated-prefixes create` | `--global` | OPTIONAL FLAGS | If set, the public delegated prefix is global. |
| `gcloud compute public-delegated-prefixes create` | `--region=REGION` | OPTIONAL FLAGS | Region of the public delegated prefix to operate on. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes create` | `NAME` | POSITIONAL ARGUMENTS | Name of the delegated sub prefix to create. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes create` | `--public-delegated-prefix=PUBLIC_DELEGATED_PREFIX` | REQUIRED FLAGS | Name of the public delegated prefix to create the delegate sub prefix for. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes create` | `--allocatable-prefix-length=ALLOCATABLE_PREFIX_LENGTH` | OPTIONAL FLAGS | Specify allocatable prefix length supported by this sub prefix. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes create` | `--create-addresses` | OPTIONAL FLAGS | Specify if the sub prefix is delegated to create address resources in the delegatee project. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes create` | `--delegatee-project=DELEGATEE_PROJECT` | OPTIONAL FLAGS | Project to delegate the IPv4 range specified in --range to. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the delegated sub prefix to create. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes create` | `--mode=MODE` | OPTIONAL FLAGS | Specifies the mode of this IPv6 PDP. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes create` | `--range=RANGE` | OPTIONAL FLAGS | IPv4 range from this public delegated prefix that should be delegated, in CIDR format. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes create` | `--global-public-delegated-prefix` | OPTIONAL FLAGS | If set, the public delegated prefix is global. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes create` | `--public-delegated-prefix-region=PUBLIC_DELEGATED_PREFIX_REGION` | OPTIONAL FLAGS | Region of the public delegated prefix to create the delegate sub prefix for. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes delete` | `NAME` | POSITIONAL ARGUMENTS | Name of the delegated sub prefix to delete. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes delete` | `--public-delegated-prefix=PUBLIC_DELEGATED_PREFIX` | REQUIRED FLAGS | Name of the public delegated prefix to delete the delegate sub prefix for. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes delete` | `--global-public-delegated-prefix` | OPTIONAL FLAGS | If set, the public delegated prefix is global. |
| `gcloud compute public-delegated-prefixes delegated-sub-prefixes delete` | `--public-delegated-prefix-region=PUBLIC_DELEGATED_PREFIX_REGION` | OPTIONAL FLAGS | Region of the public delegated prefix to delete the delegate sub prefix for. |
| `gcloud compute public-delegated-prefixes delete` | `NAME` | POSITIONAL ARGUMENTS | Name of the public delegated prefix to operate on. |
| `gcloud compute public-delegated-prefixes delete` | `--global` | FLAGS | If set, the public delegated prefix is global. |
| `gcloud compute public-delegated-prefixes delete` | `--region=REGION` | FLAGS | Region of the public delegated prefix to operate on. |
| `gcloud compute public-delegated-prefixes describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the public delegated prefix to operate on. |
| `gcloud compute public-delegated-prefixes describe` | `--global` | FLAGS | If set, the public delegated prefix is global. |
| `gcloud compute public-delegated-prefixes describe` | `--region=REGION` | FLAGS | Region of the public delegated prefix to operate on. |
| `gcloud compute public-delegated-prefixes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute public-delegated-prefixes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute public-delegated-prefixes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute public-delegated-prefixes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute public-delegated-prefixes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute public-delegated-prefixes update` | `NAME` | POSITIONAL ARGUMENTS | Name of the public delegated prefix to operate on. |
| `gcloud compute public-delegated-prefixes update` | `--announce-prefix` | REQUIRED FLAGS | Specify if the prefix will be announced. |
| `gcloud compute public-delegated-prefixes update` | `--withdraw-prefix` | REQUIRED FLAGS | Specify if the prefix will be withdrawn. |
| `gcloud compute public-delegated-prefixes update` | `--region=REGION` | OPTIONAL FLAGS | Region of the public delegated prefix to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; the name that a `create` example gives to the new resource is also written as a placeholder) are written as placeholders (`NAME_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/public-delegated-prefixes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
