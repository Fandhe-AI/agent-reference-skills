---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/health-sources
---

# gcloud compute health-sources

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute health-sources create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the example in the `--health-aggregation-policy` description names the project and the existing resources with placeholders (`PROJECT_ID`, `BACKEND_SERVICE_NAME`, `HEALTH_AGGREGATION_POLICY`); the example also adds `--project=PROJECT_ID`, and its wrapped resource path is joined on one line; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute health-sources create - create a health source

SYNOPSIS
    gcloud compute health-sources create (HEALTH_SOURCE : --region=REGION)
        --health-aggregation-policy=HEALTH_AGGREGATION_POLICY
        --sources=SOURCES,[SOURCES,...] [--async] [--description=DESCRIPTION]
        [--source-type=SOURCE_TYPE; default="backend-service"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a health source.

EXAMPLES
    The following command creates a new health source:

        $ gcloud compute health-sources create <HEALTH_SOURCE_NAME> \
            --region=<REGION> --source-type=BACKEND_SERVICE \
            --sources=my-backend-service \
            --health-aggregation-policy=my-health-aggregation-policy \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Health source resource - The name of the health source you want to create.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument health_source on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HEALTH_SOURCE
          ID of the health source or fully qualified identifier for the health
          source.

          To set the health_source attribute:
          + provide the argument health_source on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument health_source on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property compute/region.

REQUIRED FLAGS
     --health-aggregation-policy=HEALTH_AGGREGATION_POLICY
        Name, partial resource path, or complete API URL of the health
        aggregation policy to associate with the health source (for example,
        my-policy or
        projects/my-project/regions/us-central1/healthAggregationPolicies/my-policy).
        If only a policy name is provided, it is resolved in the same project
        and region as the health source. This parameter is required upon
        creation and can be mutated later. The referenced policy must be a
        regional resource and must be located in the exact same region as the
        health source.

        Example:

            $ gcloud compute health-sources create backend-health-source \
                --region=us-central1 --sources=BACKEND_SERVICE_NAME \
                --health-aggregation-policy=projects/PROJECT_ID/regions/us-central1/healthAggregationPolicies/HEALTH_AGGREGATION_POLICY \
                --project=PROJECT_ID

     --sources=SOURCES,[SOURCES,...]
        URLs to the source resources. Must be size 1. Must be a BackendService
        if the sourceType is BACKEND_SERVICE. The BackendService must have load
        balancing scheme INTERNAL or INTERNAL_MANAGED and must be regional and
        in the same region as the HealthSource (cross-region deployment for
        INTERNAL_MANAGED is not supported). The BackendService may use only
        IGs, MIGs, or NEGs of type GCE_VM_IP or GCE_VM_IP_PORT. The
        BackendService may not use haPolicy. Can be mutated.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A textual description of the HealthSource.

     --source-type=SOURCE_TYPE; default="backend-service"
        Specifies the type of the HealthSource. The only allowed value is
        BACKEND_SERVICE. Must be specified when the HealthSource is created,
        and cannot be mutated. SOURCE_TYPE must be (only one value is
        supported): backend-service.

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

        $ gcloud alpha compute health-sources create

        $ gcloud beta compute health-sources create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute health-sources create HEALTH_SOURCE_NAME \
    --region=REGION --source-type=backend-service \
    --sources=my-backend-service \
    --health-aggregation-policy=my-health-aggregation-policy \
    --project=PROJECT_ID
```

### gcloud compute health-sources delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the angle-bracket placeholders in the example (`<HEALTH_SOURCE_NAME>`, `<REGION>`) are written without the brackets (`HEALTH_SOURCE_NAME`, `REGION`), because a shell reads `<` and `>` as redirections (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute health-sources delete - delete a health source

SYNOPSIS
    gcloud compute health-sources delete (HEALTH_SOURCE : --region=REGION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a health source.

EXAMPLES
    To delete a single health source, run the following command:

        $ gcloud compute health-sources delete HEALTH_SOURCE_NAME \
            --region=REGION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Health source resource - Name of the health source you want to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument health_source on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HEALTH_SOURCE
          ID of the health source or fully qualified identifier for the health
          source.

          To set the health_source attribute:
          + provide the argument health_source on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument health_source on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property compute/region.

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
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute health-sources delete

        $ gcloud beta compute health-sources delete
```

### gcloud compute health-sources describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the angle-bracket placeholders in the example (`<HEALTH_SOURCE_NAME>`, `<REGION>`) are written without the brackets (`HEALTH_SOURCE_NAME`, `REGION`), because a shell reads `<` and `>` as redirections (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute health-sources describe - describe a health source

SYNOPSIS
    gcloud compute health-sources describe (HEALTH_SOURCE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a health source.

EXAMPLES
    To retrieve a single health source and print its properties, run the
    following command:

        $ gcloud compute health-sources describe HEALTH_SOURCE_NAME \
            --region=REGION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Health source resource - Name of the health source you want to inspect.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument health_source on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HEALTH_SOURCE
          ID of the health source or fully qualified identifier for the health
          source.

          To set the health_source attribute:
          + provide the argument health_source on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument health_source on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property compute/region.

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

        $ gcloud alpha compute health-sources describe

        $ gcloud beta compute health-sources describe
```

### gcloud compute health-sources get-health

```text
NAME
    gcloud compute health-sources get-health - get health status of a health
        source

SYNOPSIS
    gcloud compute health-sources get-health HEALTH_SOURCE [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get health status of a health source.

EXAMPLES
    To get health status of a single health source, run:

        $ gcloud compute health-sources get-health HEALTH_SOURCE \
            --region=REGION

POSITIONAL ARGUMENTS
     HEALTH_SOURCE
        Name of the health source to operate on.

FLAGS
     --region=REGION
        Region of the health source to operate on. Overrides the default
        compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute health-sources get-health

        $ gcloud beta compute health-sources get-health
```

### gcloud compute health-sources list

```text
NAME
    gcloud compute health-sources list - list health sources

SYNOPSIS
    gcloud compute health-sources list [NAME ...] [--regexp=REGEXP, -r REGEXP]
        [--regions=REGION,[REGION,...]] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List health sources.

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

        $ gcloud alpha compute health-sources list

        $ gcloud beta compute health-sources list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud compute health-sources list
```

### gcloud compute health-sources test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute health-sources test-iam-permissions - test IAM permissions
        for a health source

SYNOPSIS
    gcloud compute health-sources test-iam-permissions
        (HEALTH_SOURCE : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns permissions that a caller has on the specified health source.

EXAMPLES
    To test if the caller has 'compute.regionHealthSources.getIamPolicy'
    permission on a health source, run:

        $ gcloud compute health-sources test-iam-permissions \
            my-health-source --region=us-east1 \
            --permissions=compute.regionHealthSources.getIamPolicy \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Health source resource - Health source you want to test the IAM
     permissions of. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument health_source on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HEALTH_SOURCE
          ID of the health source or fully qualified identifier for the health
          source.

          To set the health_source attribute:
          + provide the argument health_source on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument health_source on the command line with a
            fully specified name;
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

        $ gcloud alpha compute health-sources test-iam-permissions

        $ gcloud beta compute health-sources test-iam-permissions
```

### gcloud compute health-sources update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the example in the `--health-aggregation-policy` description names the project and the existing resources with placeholders (`PROJECT_ID`, `HEALTH_SOURCE_NAME`, `HEALTH_AGGREGATION_POLICY`); the example also adds `--project=PROJECT_ID`, and its wrapped resource path is joined on one line; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute health-sources update - update a health source

SYNOPSIS
    gcloud compute health-sources update (HEALTH_SOURCE : --region=REGION)
        (--description=DESCRIPTION
          --health-aggregation-policy=HEALTH_AGGREGATION_POLICY
          --sources=SOURCES,[SOURCES,...]) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a health source.

EXAMPLES
    The following command updates a new health source named "my-health-source":

        $ gcloud compute health-sources update <HEALTH_SOURCE_NAME> \
            --region=<REGION> --sources=my-backend-service \
            --health-aggregation-policy=my-health-aggregation-policy \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Health source resource - The name of the health source you want to create.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument health_source on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HEALTH_SOURCE
          ID of the health source or fully qualified identifier for the health
          source.

          To set the health_source attribute:
          + provide the argument health_source on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument health_source on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property compute/region.

REQUIRED FLAGS
     At least one of these must be specified:

       --description=DESCRIPTION
          A textual description of the health source.

       --health-aggregation-policy=HEALTH_AGGREGATION_POLICY
          Name, partial resource path, or fully-qualified API URL of the health
          aggregation policy to associate with the health source. A health
          source must always have an associated policy, which can be changed
          after creation. The specified policy must be a regional resource and
          must reside in the exact same region as the health source itself.
          Accepts a bare policy name (resolved in the health source's project
          and region), a relative resource path, or a complete API URL (for
          example, primary-policy or
          projects/my-project/regions/us-central1/healthAggregationPolicies/primary-policy).

          Example:

              $ gcloud compute health-sources update HEALTH_SOURCE_NAME \
                  --region=us-central1 \
                  --health-aggregation-policy=projects/PROJECT_ID/regions/us-central1/healthAggregationPolicies/HEALTH_AGGREGATION_POLICY \
                  --project=PROJECT_ID

       --sources=SOURCES,[SOURCES,...]
          URLs to the source resources. Must be size 1. Must be a
          BackendService if the sourceType is BACKEND_SERVICE. The
          BackendService must have load balancing scheme INTERNAL or
          INTERNAL_MANAGED and must be regional and in the same region as the
          HealthSource (cross-region deployment for INTERNAL_MANAGED is not
          supported). The BackendService may use only IGs, MIGs, or NEGs of
          type GCE_VM_IP or GCE_VM_IP_PORT. The BackendService may not use
          haPolicy. Can be mutated.

OPTIONAL FLAGS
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
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute health-sources update

        $ gcloud beta compute health-sources update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute health-sources update HEALTH_SOURCE_NAME \
    --region=REGION --sources=my-backend-service \
    --health-aggregation-policy=my-health-aggregation-policy \
    --project=PROJECT_ID
```

### gcloud beta compute health-sources create

```text
NAME
    gcloud beta compute health-sources create - create a health source

SYNOPSIS
    gcloud beta compute health-sources create (HEALTH_SOURCE : --region=REGION)
        --health-aggregation-policy=HEALTH_AGGREGATION_POLICY
        --sources=SOURCES,[SOURCES,...] [--async] [--description=DESCRIPTION]
        [--source-type=SOURCE_TYPE; default="backend-service"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute health-sources delete

```text
NAME
    gcloud beta compute health-sources delete - delete a health source

SYNOPSIS
    gcloud beta compute health-sources delete (HEALTH_SOURCE : --region=REGION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute health-sources describe

```text
NAME
    gcloud beta compute health-sources describe - describe a health source

SYNOPSIS
    gcloud beta compute health-sources describe
        (HEALTH_SOURCE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute health-sources get-health

```text
NAME
    gcloud beta compute health-sources get-health - get health status of a
        health source

SYNOPSIS
    gcloud beta compute health-sources get-health HEALTH_SOURCE
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute health-sources list

```text
NAME
    gcloud beta compute health-sources list - list health sources

SYNOPSIS
    gcloud beta compute health-sources list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute health-sources test-iam-permissions

```text
NAME
    gcloud beta compute health-sources test-iam-permissions - test IAM
        permissions for a health source

SYNOPSIS
    gcloud beta compute health-sources test-iam-permissions
        (HEALTH_SOURCE : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute health-sources update

```text
NAME
    gcloud beta compute health-sources update - update a health source

SYNOPSIS
    gcloud beta compute health-sources update (HEALTH_SOURCE : --region=REGION)
        (--description=DESCRIPTION
          --health-aggregation-policy=HEALTH_AGGREGATION_POLICY
          --sources=SOURCES,[SOURCES,...]) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-sources create

```text
NAME
    gcloud alpha compute health-sources create - create a health source

SYNOPSIS
    gcloud alpha compute health-sources create
        (HEALTH_SOURCE : --region=REGION)
        --health-aggregation-policy=HEALTH_AGGREGATION_POLICY
        --sources=SOURCES,[SOURCES,...] [--async] [--description=DESCRIPTION]
        [--source-type=SOURCE_TYPE; default="backend-service"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-sources delete

```text
NAME
    gcloud alpha compute health-sources delete - delete a health source

SYNOPSIS
    gcloud alpha compute health-sources delete
        (HEALTH_SOURCE : --region=REGION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-sources describe

```text
NAME
    gcloud alpha compute health-sources describe - describe a health source

SYNOPSIS
    gcloud alpha compute health-sources describe
        (HEALTH_SOURCE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-sources get-health

```text
NAME
    gcloud alpha compute health-sources get-health - get health status of a
        health source

SYNOPSIS
    gcloud alpha compute health-sources get-health HEALTH_SOURCE
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-sources list

```text
NAME
    gcloud alpha compute health-sources list - list health sources

SYNOPSIS
    gcloud alpha compute health-sources list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-sources test-iam-permissions

```text
NAME
    gcloud alpha compute health-sources test-iam-permissions - test IAM
        permissions for a health source

SYNOPSIS
    gcloud alpha compute health-sources test-iam-permissions
        (HEALTH_SOURCE : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-sources update

```text
NAME
    gcloud alpha compute health-sources update - update a health source

SYNOPSIS
    gcloud alpha compute health-sources update
        (HEALTH_SOURCE : --region=REGION)
        (--description=DESCRIPTION
          --health-aggregation-policy=HEALTH_AGGREGATION_POLICY
          --sources=SOURCES,[SOURCES,...]) [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute health-sources create` | `HEALTH_SOURCE` | POSITIONAL ARGUMENTS | ID of the health source or fully qualified identifier for the health source. |
| `gcloud compute health-sources create` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute health-sources create` | `--health-aggregation-policy=HEALTH_AGGREGATION_POLICY` | REQUIRED FLAGS | Name, partial resource path, or complete API URL of the health aggregation policy to associate with the health source (for example, my-policy or projects/my-project/regions/us-central1/healthAggregationPolicies/my-policy). |
| `gcloud compute health-sources create` | `--sources=SOURCES,[SOURCES,...]` | REQUIRED FLAGS | URLs to the source resources. |
| `gcloud compute health-sources create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute health-sources create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A textual description of the HealthSource. |
| `gcloud compute health-sources create` | `--source-type=SOURCE_TYPE` | OPTIONAL FLAGS | Specifies the type of the HealthSource. Default: "backend-service". |
| `gcloud compute health-sources delete` | `HEALTH_SOURCE` | POSITIONAL ARGUMENTS | ID of the health source or fully qualified identifier for the health source. |
| `gcloud compute health-sources delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute health-sources delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute health-sources describe` | `HEALTH_SOURCE` | POSITIONAL ARGUMENTS | ID of the health source or fully qualified identifier for the health source. |
| `gcloud compute health-sources describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute health-sources get-health` | `HEALTH_SOURCE` | POSITIONAL ARGUMENTS | Name of the health source to operate on. |
| `gcloud compute health-sources get-health` | `--region=REGION` | FLAGS | Region of the health source to operate on. |
| `gcloud compute health-sources list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute health-sources list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute health-sources list` | `--regions=REGION,[REGION,...]` | FLAGS | If provided, only resources from the given regions are queried. |
| `gcloud compute health-sources list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute health-sources list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute health-sources list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute health-sources list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute health-sources list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute health-sources test-iam-permissions` | `HEALTH_SOURCE` | POSITIONAL ARGUMENTS | ID of the health source or fully qualified identifier for the health source. |
| `gcloud compute health-sources test-iam-permissions` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute health-sources test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |
| `gcloud compute health-sources update` | `HEALTH_SOURCE` | POSITIONAL ARGUMENTS | ID of the health source or fully qualified identifier for the health source. |
| `gcloud compute health-sources update` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute health-sources update` | `--description=DESCRIPTION` | REQUIRED FLAGS | A textual description of the health source. |
| `gcloud compute health-sources update` | `--health-aggregation-policy=HEALTH_AGGREGATION_POLICY` | REQUIRED FLAGS | Name, partial resource path, or fully-qualified API URL of the health aggregation policy to associate with the health source. |
| `gcloud compute health-sources update` | `--sources=SOURCES,[SOURCES,...]` | REQUIRED FLAGS | URLs to the source resources. |
| `gcloud compute health-sources update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute health-sources list` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (angle-bracket placeholders): the examples in `gcloud help` write placeholders in angle brackets (`<HEALTH_SOURCE_NAME>`, `<REGION>`). In a shell, `<` and `>` are redirections, so a pasted example fails with "No such file or directory" (tested with bash and zsh), and if a file of that name exists, the command runs without the value and writes its output to a file named by the word after `>` (such as the next flag, which the command then does not receive). The help text of `create` and `update` keeps the brackets, and the runnable form after each writes them without (`HEALTH_SOURCE_NAME`, `REGION`); in the help text of `delete` and `describe`, the examples marked Adapted are written without them. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the example command in the `--health-aggregation-policy` flag description names a fixed project (`my-project`) and fixed resources in full resource names; this page writes the placeholders `PROJECT_ID` and `HEALTH_AGGREGATION_POLICY` there (Adapted). Replace them with your values.
- Corrected from the official docs: value examples in the flag descriptions wrap a resource path with a trailing backslash and indentation, which would split the argument; this page joins those lines (Adapted).
- Corrected from the official docs (runnable form only): the `create` example writes `--source-type=BACKEND_SERVICE`; the runnable form uses `backend-service`, the value as the `--source-type` description lists it.
- Note on the help text: the resource path in the text of the `--health-aggregation-policy` descriptions (outside the example commands) names the project `my-project` as an example (verbatim). Replace it with your project ID.
- Adapted (not in the official docs): the examples inside the flag descriptions that change resources also use `--project=PROJECT_ID`, and placeholders for existing resources; replace them with your values.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute health-sources list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute health-sources list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/health-sources (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
