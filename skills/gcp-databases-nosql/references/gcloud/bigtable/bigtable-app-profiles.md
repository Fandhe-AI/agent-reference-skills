---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/app-profiles
---

# gcloud bigtable app-profiles

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable app-profiles create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `ROUTE_TO_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable app-profiles create - create a new Bigtable app profile

SYNOPSIS
    gcloud bigtable app-profiles create (APP_PROFILE : --instance=INSTANCE)
        ([--route-any : --restrict-to=[RESTRICT_TO,...] --row-affinity]
          | [--route-to=ROUTE_TO : --transactional-writes])
        [--description=DESCRIPTION] [--force]
        [--data-boost
          --data-boost-compute-billing-owner=DATA_BOOST_COMPUTE_BILLING_OWNER
          | --priority=PRIORITY --standard --use-memory-layer]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Bigtable app profile.

EXAMPLES
    To create an app profile with a multi-cluster routing policy, run:

        $ gcloud bigtable app-profiles create my-app-profile-id \
            --instance=INSTANCE_ID --route-any \
            --project=PROJECT_ID

    To create an app profile with a single-cluster routing policy which routes
    all requests to ROUTE_TO_ID, run:

        $ gcloud bigtable app-profiles create \
            my-single-cluster-app-profile --instance=INSTANCE_ID \
            --route-to=ROUTE_TO_ID \
            --project=PROJECT_ID

    To create an app profile with a friendly description, run:

        $ gcloud bigtable app-profiles create my-app-profile-id \
            --instance=INSTANCE_ID --route-any \
            --description="Routes requests for my use case" \
            --project=PROJECT_ID

    To create an app profile with a request priority of PRIORITY_MEDIUM, run:

        $ gcloud bigtable app-profiles create my-app-profile-id \
            --instance=INSTANCE_ID --route-any --priority=PRIORITY_MEDIUM \
            --project=PROJECT_ID

    To create an app profile with row-affinity routing enabled, run:

        $ gcloud bigtable app-profiles create my-app-profile-id \
            --instance=INSTANCE_ID --route-any --row-affinity \
            --project=PROJECT_ID

    To create an app profile with Data Boost enabled which bills usage to the
    host project, run:

        $ gcloud bigtable app-profiles create my-app-profile-id \
            --instance=INSTANCE_ID --data-boost \
            --data-boost-compute-billing-owner=HOST_PAYS \
            --project=PROJECT_ID

    To create an app profile with the memory layer enabled, run:

        $ gcloud bigtable app-profiles create my-app-profile-id \
            --instance=INSTANCE_ID --route-to=ROUTE_TO_ID \
            --use-memory-layer \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     App profile resource - The app profile to create. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument app_profile on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       APP_PROFILE
          ID of the app profile or fully qualified identifier for the app
          profile.

          To set the name attribute:
          + provide the argument app_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Bigtable instance for the app profile.

          To set the instance attribute:
          + provide the argument app_profile on the command line with a fully
            specified name;
          + provide the argument --instance on the command line.

REQUIRED FLAGS
     Exactly one of these must be specified:

       Multi Cluster Routing Policy

       --route-any
          Use Multi Cluster Routing policy.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --restrict-to=[RESTRICT_TO,...]
          Cluster IDs to route to using the Multi Cluster Routing Policy. If
          unset, all clusters in the instance are eligible.

       --row-affinity
          Use row-affinity routing for this app profile.

       Single Cluster Routing Policy

       --route-to=ROUTE_TO
          Cluster ID to route to using Single Cluster Routing policy.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --transactional-writes
          Allow transactional writes with a Single Cluster Routing policy.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Friendly name of the app profile.

     --force
        Ignore warnings and force create.

     At most one of these can be specified:

       Data Boost Read-only Isolation

       --data-boost
          Use Data Boost serverless compute option, rather than standard
          provisioned node compute. If specified,
          --data-boost-compute-billing-owner is required. Specifying Data Boost
          compute on an app profile that uses standard provisioned node compute
          may cause unexpected behavior for running applications.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --data-boost-compute-billing-owner=DATA_BOOST_COMPUTE_BILLING_OWNER
          Specify the Data Boost compute billing owner, required if
          --data-boost is passed. DATA_BOOST_COMPUTE_BILLING_OWNER must be
          (only one value is supported):

           HOST_PAYS
              Compute billing should be accounted towards the host Cloud
              project (containing the targeted Bigtable instance / table).

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Standard Isolation

       --priority=PRIORITY
          Specify the request priority under standard provisioned node compute
          capabilities. Passing this option implies standard provisioned node
          compute, e.g. the --standard option. If not specified, the app
          profile uses standard provisioned node compute with PRIORITY_HIGH by
          default. Specifying request priority on an app profile that has Data
          Boost serverless compute enabled changes the compute option to
          standard and uses the specified priority, which might cause
          unexpected behavior for running applications. PRIORITY must be one
          of:

           PRIORITY_HIGH
              Requests are treated with high priority.
           PRIORITY_LOW
              Requests are treated with low priority.
           PRIORITY_MEDIUM
              Requests are treated with medium priority.

       --standard
          Use standard provisioned node compute option, rather than Data Boost
          compute option. If specified, --priority or --use-memory-layer is
          required.

       --use-memory-layer
          Enables the in-memory layer for standard provisioned node compute.
          This option sets the compute option to --standard with the in-memory
          layer enabled. Use --no-use-memory-layer to disable the in-memory
          layer.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha bigtable app-profiles create

        $ gcloud beta bigtable app-profiles create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud bigtable app-profiles create my-app-profile-id \
    --instance=INSTANCE_ID \
    --route-to=ROUTE_TO_ID \
    --data-boost \
    --data-boost-compute-billing-owner=HOST_PAYS \
    --project=PROJECT_ID
```

### gcloud bigtable app-profiles delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APP_PROFILE_ID`, `INSTANCE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable app-profiles delete - delete a Bigtable app profile

SYNOPSIS
    gcloud bigtable app-profiles delete (APP_PROFILE : --instance=INSTANCE)
        [--force] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Bigtable app profile.

EXAMPLES
    To delete an app profile, run:

        $ gcloud bigtable app-profiles delete APP_PROFILE_ID \
            --instance=INSTANCE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     App profile resource - The app profile to delete. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument app_profile on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       APP_PROFILE
          ID of the app profile or fully qualified identifier for the app
          profile.

          To set the name attribute:
          + provide the argument app_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Bigtable instance for the app profile.

          To set the instance attribute:
          + provide the argument app_profile on the command line with a fully
            specified name;
          + provide the argument --instance on the command line.

FLAGS
     --force
        Ignore warnings and force delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha bigtable app-profiles delete

        $ gcloud beta bigtable app-profiles delete
```

### gcloud bigtable app-profiles describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APP_PROFILE_ID`, `INSTANCE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable app-profiles describe - describe an existing Bigtable app
        profile

SYNOPSIS
    gcloud bigtable app-profiles describe (APP_PROFILE : --instance=INSTANCE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an existing Bigtable app profile.

EXAMPLES
    To view an app profile's description, run:

        $ gcloud bigtable app-profiles describe APP_PROFILE_ID \
            --instance=INSTANCE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     App profile resource - The app profile to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument app_profile on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       APP_PROFILE
          ID of the app profile or fully qualified identifier for the app
          profile.

          To set the name attribute:
          + provide the argument app_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Bigtable instance for the app profile.

          To set the instance attribute:
          + provide the argument app_profile on the command line with a fully
            specified name;
          + provide the argument --instance on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha bigtable app-profiles describe

        $ gcloud beta bigtable app-profiles describe
```

### gcloud bigtable app-profiles list

```text
NAME
    gcloud bigtable app-profiles list - list Bigtable app profiles

SYNOPSIS
    gcloud bigtable app-profiles list --instance=INSTANCE [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Bigtable app profiles.

EXAMPLES
    To list all app profiles for an instance, run:

        $ gcloud bigtable app-profiles list --instance=my-instance-id

REQUIRED FLAGS
     Instance resource - The instance to list app profiles for. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --instance=INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument --instance on the command line.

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

        $ gcloud alpha bigtable app-profiles list

        $ gcloud beta bigtable app-profiles list
```

### gcloud bigtable app-profiles update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APP_PROFILE_ID`, `INSTANCE_ID`, `ROUTE_TO_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable app-profiles update - update a Bigtable app profile

SYNOPSIS
    gcloud bigtable app-profiles update (APP_PROFILE : --instance=INSTANCE)
        [--async] [--description=DESCRIPTION] [--force]
        [--data-boost
          --data-boost-compute-billing-owner=DATA_BOOST_COMPUTE_BILLING_OWNER
          | --priority=PRIORITY --standard --use-memory-layer]
        [[--route-any : --restrict-to=[RESTRICT_TO,...] --row-affinity]
          | [--route-to=ROUTE_TO : --transactional-writes]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Bigtable app profile.

EXAMPLES
    To update an app profile to use a multi-cluster routing policy, run:

        $ gcloud bigtable app-profiles update APP_PROFILE_ID \
            --instance=INSTANCE_ID --route-any \
            --project=PROJECT_ID

    To update an app profile to use a single-cluster routing policy that routes
    all requests to ROUTE_TO_ID and allows transactional writes, run:

        $ gcloud bigtable app-profiles update APP_PROFILE_ID \
            --instance=INSTANCE_ID --route-to=ROUTE_TO_ID \
            --transactional-writes \
            --project=PROJECT_ID

    To update the description for an app profile, run:

        $ gcloud bigtable app-profiles update APP_PROFILE_ID \
            --instance=INSTANCE_ID --description="New description" \
            --project=PROJECT_ID

    To update the request priority for an app profile to PRIORITY_LOW, run:

        $ gcloud bigtable app-profiles update APP_PROFILE_ID \
            --instance=INSTANCE_ID --priority=PRIORITY_LOW \
            --project=PROJECT_ID

    To update an app profile to enable row-affinity routing, run:

        $ gcloud bigtable app-profiles update APP_PROFILE_ID \
            --instance=INSTANCE_ID --route-any --row-affinity \
            --project=PROJECT_ID

    To update an app profile to enable Data Boost which bills usage to the host
    project, run:

        $ gcloud bigtable app-profiles update APP_PROFILE_ID \
            --instance=INSTANCE_ID --data-boost \
            --data-boost-compute-billing-owner=HOST_PAYS \
            --project=PROJECT_ID

    To update an app profile to use the memory layer, run:

        $ gcloud bigtable app-profiles update APP_PROFILE_ID \
            --instance=INSTANCE_ID --use-memory-layer \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     App profile resource - The app profile to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument app_profile on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       APP_PROFILE
          ID of the app profile or fully qualified identifier for the app
          profile.

          To set the name attribute:
          + provide the argument app_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Bigtable instance for the app profile.

          To set the instance attribute:
          + provide the argument app_profile on the command line with a fully
            specified name;
          + provide the argument --instance on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Friendly name of the app profile.

     --force
        Ignore warnings and force update.

     At most one of these can be specified:

       Data Boost Read-only Isolation

       --data-boost
          Use Data Boost serverless compute option, rather than standard
          provisioned node compute. If specified,
          --data-boost-compute-billing-owner is required. Specifying Data Boost
          compute on an app profile that uses standard provisioned node compute
          may cause unexpected behavior for running applications.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --data-boost-compute-billing-owner=DATA_BOOST_COMPUTE_BILLING_OWNER
          Specify the Data Boost compute billing owner, required if
          --data-boost is passed. DATA_BOOST_COMPUTE_BILLING_OWNER must be
          (only one value is supported):

           HOST_PAYS
              Compute billing should be accounted towards the host Cloud
              project (containing the targeted Bigtable instance / table).

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Standard Isolation

       --priority=PRIORITY
          Specify the request priority under standard provisioned node compute
          capabilities. Passing this option implies standard provisioned node
          compute, e.g. the --standard option. If not specified, the app
          profile uses standard provisioned node compute with PRIORITY_HIGH by
          default. Specifying request priority on an app profile that has Data
          Boost serverless compute enabled changes the compute option to
          standard and uses the specified priority, which might cause
          unexpected behavior for running applications. PRIORITY must be one
          of:

           PRIORITY_HIGH
              Requests are treated with high priority.
           PRIORITY_LOW
              Requests are treated with low priority.
           PRIORITY_MEDIUM
              Requests are treated with medium priority.

       --standard
          Use standard provisioned node compute option, rather than Data Boost
          compute option. If specified, --priority or --use-memory-layer is
          required.

       --use-memory-layer
          Enables the in-memory layer for standard provisioned node compute.
          This option sets the compute option to --standard with the in-memory
          layer enabled. Use --no-use-memory-layer to disable the in-memory
          layer.

     At most one of these can be specified:

       Multi Cluster Routing Policy

       --route-any
          Use Multi Cluster Routing policy.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --restrict-to=[RESTRICT_TO,...]
          Cluster IDs to route to using the Multi Cluster Routing Policy. If
          unset, all clusters in the instance are eligible.

       --row-affinity
          Use row-affinity routing for this app profile.

       Single Cluster Routing Policy

       --route-to=ROUTE_TO
          Cluster ID to route to using Single Cluster Routing policy.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --transactional-writes
          Allow transactional writes with a Single Cluster Routing policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha bigtable app-profiles update

        $ gcloud beta bigtable app-profiles update
```

### gcloud beta bigtable app-profiles create

```text
NAME
    gcloud beta bigtable app-profiles create - create a new Bigtable app
        profile

SYNOPSIS
    gcloud beta bigtable app-profiles create
        (APP_PROFILE : --instance=INSTANCE)
        ([--route-any : --restrict-to=[RESTRICT_TO,...] --row-affinity]
          | [--route-to=ROUTE_TO : --transactional-writes])
        [--description=DESCRIPTION] [--force]
        [--data-boost
          --data-boost-compute-billing-owner=DATA_BOOST_COMPUTE_BILLING_OWNER
          | --priority=PRIORITY --standard --use-memory-layer]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable app-profiles delete

```text
NAME
    gcloud beta bigtable app-profiles delete - delete a Bigtable app profile

SYNOPSIS
    gcloud beta bigtable app-profiles delete
        (APP_PROFILE : --instance=INSTANCE) [--force] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable app-profiles describe

```text
NAME
    gcloud beta bigtable app-profiles describe - describe an existing Bigtable
        app profile

SYNOPSIS
    gcloud beta bigtable app-profiles describe
        (APP_PROFILE : --instance=INSTANCE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable app-profiles list

```text
NAME
    gcloud beta bigtable app-profiles list - list Bigtable app profiles

SYNOPSIS
    gcloud beta bigtable app-profiles list --instance=INSTANCE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable app-profiles update

```text
NAME
    gcloud beta bigtable app-profiles update - update a Bigtable app profile

SYNOPSIS
    gcloud beta bigtable app-profiles update
        (APP_PROFILE : --instance=INSTANCE) [--async]
        [--description=DESCRIPTION] [--force]
        [--data-boost
          --data-boost-compute-billing-owner=DATA_BOOST_COMPUTE_BILLING_OWNER
          | --priority=PRIORITY --standard --use-memory-layer]
        [[--route-any : --restrict-to=[RESTRICT_TO,...] --row-affinity]
          | [--route-to=ROUTE_TO : --transactional-writes]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable app-profiles config export

Adapted (not in the official docs): in this help text, the `export` examples name the target project with the `PROJECT_ID` placeholder, and those that name a single app profile add `--instance=INSTANCE_ID`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bigtable app-profiles config export - export the configuration
        for a Cloud Bigtable app profile

SYNOPSIS
    gcloud alpha bigtable app-profiles config export
        ([APP_PROFILE : --instance=INSTANCE] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for an app profile, run:

        $ gcloud alpha bigtable app-profiles config export my-app-profile \
            --instance=INSTANCE_ID \
            --project=PROJECT_ID

    To export the configuration for an app profile to a file, run:

        $ gcloud alpha bigtable app-profiles config export my-app-profile \
            --instance=INSTANCE_ID \
            --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for an app profile in Terraform HCL format,
    run:

        $ gcloud alpha bigtable app-profiles config export my-app-profile \
            --instance=INSTANCE_ID \
            --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all app profiles within a project, run:

        $ gcloud alpha bigtable app-profiles config export --all \
            --project=PROJECT_ID
```

### gcloud alpha bigtable app-profiles create

```text
NAME
    gcloud alpha bigtable app-profiles create - create a new Bigtable app
        profile

SYNOPSIS
    gcloud alpha bigtable app-profiles create
        (APP_PROFILE : --instance=INSTANCE)
        ([--route-any : --restrict-to=[RESTRICT_TO,...] --row-affinity]
          | [--route-to=ROUTE_TO : --transactional-writes])
        [--description=DESCRIPTION] [--force]
        [--data-boost
          --data-boost-compute-billing-owner=DATA_BOOST_COMPUTE_BILLING_OWNER
          | --priority=PRIORITY --standard --use-memory-layer]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable app-profiles delete

```text
NAME
    gcloud alpha bigtable app-profiles delete - delete a Bigtable app profile

SYNOPSIS
    gcloud alpha bigtable app-profiles delete
        (APP_PROFILE : --instance=INSTANCE) [--force] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable app-profiles describe

```text
NAME
    gcloud alpha bigtable app-profiles describe - describe an existing Bigtable
        app profile

SYNOPSIS
    gcloud alpha bigtable app-profiles describe
        (APP_PROFILE : --instance=INSTANCE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable app-profiles list

```text
NAME
    gcloud alpha bigtable app-profiles list - list Bigtable app profiles

SYNOPSIS
    gcloud alpha bigtable app-profiles list --instance=INSTANCE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable app-profiles update

```text
NAME
    gcloud alpha bigtable app-profiles update - update a Bigtable app profile

SYNOPSIS
    gcloud alpha bigtable app-profiles update
        (APP_PROFILE : --instance=INSTANCE) [--async]
        [--description=DESCRIPTION] [--force]
        [--data-boost
          --data-boost-compute-billing-owner=DATA_BOOST_COMPUTE_BILLING_OWNER
          | --priority=PRIORITY --standard --use-memory-layer]
        [[--route-any : --restrict-to=[RESTRICT_TO,...] --row-affinity]
          | [--route-to=ROUTE_TO : --transactional-writes]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bigtable app-profiles create` | `APP_PROFILE` | POSITIONAL ARGUMENTS | ID of the app profile or fully qualified identifier for the app profile. |
| `gcloud bigtable app-profiles create` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Bigtable instance for the app profile. |
| `gcloud bigtable app-profiles create` | `--route-any` | REQUIRED FLAGS | Use Multi Cluster Routing policy. |
| `gcloud bigtable app-profiles create` | `--restrict-to=[RESTRICT_TO,...]` | REQUIRED FLAGS | Cluster IDs to route to using the Multi Cluster Routing Policy. |
| `gcloud bigtable app-profiles create` | `--row-affinity` | REQUIRED FLAGS | Use row-affinity routing for this app profile. |
| `gcloud bigtable app-profiles create` | `--route-to=ROUTE_TO` | REQUIRED FLAGS | Cluster ID to route to using Single Cluster Routing policy. |
| `gcloud bigtable app-profiles create` | `--transactional-writes` | REQUIRED FLAGS | Allow transactional writes with a Single Cluster Routing policy. |
| `gcloud bigtable app-profiles create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Friendly name of the app profile. |
| `gcloud bigtable app-profiles create` | `--force` | OPTIONAL FLAGS | Ignore warnings and force create. |
| `gcloud bigtable app-profiles create` | `--data-boost` | OPTIONAL FLAGS | Use Data Boost serverless compute option, rather than standard provisioned node compute. |
| `gcloud bigtable app-profiles create` | `--data-boost-compute-billing-owner=DATA_BOOST_COMPUTE_BILLING_OWNER` | OPTIONAL FLAGS | Specify the Data Boost compute billing owner, required if --data-boost is passed. |
| `gcloud bigtable app-profiles create` | `--priority=PRIORITY` | OPTIONAL FLAGS | Specify the request priority under standard provisioned node compute capabilities. |
| `gcloud bigtable app-profiles create` | `--standard` | OPTIONAL FLAGS | Use standard provisioned node compute option, rather than Data Boost compute option. |
| `gcloud bigtable app-profiles create` | `--use-memory-layer` | OPTIONAL FLAGS | Enables the in-memory layer for standard provisioned node compute. |
| `gcloud bigtable app-profiles delete` | `APP_PROFILE` | POSITIONAL ARGUMENTS | ID of the app profile or fully qualified identifier for the app profile. |
| `gcloud bigtable app-profiles delete` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Bigtable instance for the app profile. |
| `gcloud bigtable app-profiles delete` | `--force` | FLAGS | Ignore warnings and force delete. |
| `gcloud bigtable app-profiles describe` | `APP_PROFILE` | POSITIONAL ARGUMENTS | ID of the app profile or fully qualified identifier for the app profile. |
| `gcloud bigtable app-profiles describe` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Bigtable instance for the app profile. |
| `gcloud bigtable app-profiles list` | `--instance=INSTANCE` | REQUIRED FLAGS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud bigtable app-profiles list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud bigtable app-profiles list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud bigtable app-profiles list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud bigtable app-profiles list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud bigtable app-profiles list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud bigtable app-profiles update` | `APP_PROFILE` | POSITIONAL ARGUMENTS | ID of the app profile or fully qualified identifier for the app profile. |
| `gcloud bigtable app-profiles update` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Bigtable instance for the app profile. |
| `gcloud bigtable app-profiles update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud bigtable app-profiles update` | `--description=DESCRIPTION` | FLAGS | Friendly name of the app profile. |
| `gcloud bigtable app-profiles update` | `--force` | FLAGS | Ignore warnings and force update. |
| `gcloud bigtable app-profiles update` | `--data-boost` | FLAGS | Use Data Boost serverless compute option, rather than standard provisioned node compute. |
| `gcloud bigtable app-profiles update` | `--data-boost-compute-billing-owner=DATA_BOOST_COMPUTE_BILLING_OWNER` | FLAGS | Specify the Data Boost compute billing owner, required if --data-boost is passed. |
| `gcloud bigtable app-profiles update` | `--priority=PRIORITY` | FLAGS | Specify the request priority under standard provisioned node compute capabilities. |
| `gcloud bigtable app-profiles update` | `--standard` | FLAGS | Use standard provisioned node compute option, rather than Data Boost compute option. |
| `gcloud bigtable app-profiles update` | `--use-memory-layer` | FLAGS | Enables the in-memory layer for standard provisioned node compute. |
| `gcloud bigtable app-profiles update` | `--route-any` | FLAGS | Use Multi Cluster Routing policy. |
| `gcloud bigtable app-profiles update` | `--restrict-to=[RESTRICT_TO,...]` | FLAGS | Cluster IDs to route to using the Multi Cluster Routing Policy. |
| `gcloud bigtable app-profiles update` | `--row-affinity` | FLAGS | Use row-affinity routing for this app profile. |
| `gcloud bigtable app-profiles update` | `--route-to=ROUTE_TO` | FLAGS | Cluster ID to route to using Single Cluster Routing policy. |
| `gcloud bigtable app-profiles update` | `--transactional-writes` | FLAGS | Allow transactional writes with a Single Cluster Routing policy. |
| `gcloud alpha bigtable app-profiles config export` | `APP_PROFILE` | POSITIONAL ARGUMENTS | ID of the app-profile or fully qualified identifier for the app-profile. |
| `gcloud alpha bigtable app-profiles config export` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud alpha bigtable app-profiles config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha bigtable app-profiles config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha bigtable app-profiles config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APP_PROFILE_ID`, `INSTANCE_ID`, `ROUTE_TO_ID`), also in their descriptions. The `config export` examples that name a single app profile add `--instance=INSTANCE_ID`, which the SYNOPSIS requires to resolve a short app profile ID.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the Data Boost example has no routing flag, but the SYNOPSIS requires exactly one of `--route-any` and `--route-to` (gcloud 593.0.0: "Exactly one of ... must be specified"); a Data Boost app profile uses a single-cluster routing policy (https://docs.cloud.google.com/bigtable/docs/data-boost-overview), so the runnable form adds `--route-to=ROUTE_TO_ID`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/app-profiles (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
