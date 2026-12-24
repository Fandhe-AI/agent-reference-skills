---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/health-aggregation-policies
---

# gcloud compute health-aggregation-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute health-aggregation-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the angle-bracket placeholders in the example (`<HEALTH_AGGREGATION_POLICY_NAME>`, `<REGION>`) are written without the brackets (`HEALTH_AGGREGATION_POLICY_NAME`, `REGION`), because a shell reads `<` and `>` as redirections (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute health-aggregation-policies create - create a health
        aggregation policy

SYNOPSIS
    gcloud compute health-aggregation-policies create
        (HEALTH_AGGREGATION_POLICY : --region=REGION) [--async]
        [--description=DESCRIPTION]
        [--healthy-percent-threshold=HEALTHY_PERCENT_THRESHOLD; default=60]
        [--min-healthy-threshold=MIN_HEALTHY_THRESHOLD; default=1]
        [--policy-type=POLICY_TYPE; default="backend-service-policy"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a health aggregation policy.

EXAMPLES
    The following command creates a new health aggregation policy:

        $ gcloud compute health-aggregation-policies create \
            HEALTH_AGGREGATION_POLICY_NAME --region=REGION \
            --healthy-percent-threshold 60 --min-healthy-threshold 2 \
            --policy-type=BACKEND_SERVICE_POLICY \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Health aggregation policy resource - The name of the health aggregation
     policy you want to create. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument health_aggregation_policy on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HEALTH_AGGREGATION_POLICY
          ID of the health aggregation policy or fully qualified identifier for
          the health aggregation policy.

          To set the health_aggregation_policy attribute:
          + provide the argument health_aggregation_policy on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument health_aggregation_policy on the command
            line with a fully specified name;
          + provide the argument --region on the command line;
          + set the property compute/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A textual description of the health aggregation policy.

     --healthy-percent-threshold=HEALTHY_PERCENT_THRESHOLD; default=60
        Can only be set if the policyType field is BACKEND_SERVICE_POLICY.
        Specifies the threshold (as a percentage) of healthy endpoints required
        in order to consider the aggregated health result HEALTHY. Defaults to
        60. Must be in range [0, 100]. Not applicable if the policyType field
        is DNS_PUBLIC_IP_POLICY. Can be mutated. This field is optional, and
        will be set to the default if unspecified. Note that both this
        threshold and minHealthyThreshold must be satisfied in order for
        HEALTHY to be the aggregated result. "Endpoints" refers to network
        endpoints within a Network Endpoint Group or instances within an
        Instance Group.

     --min-healthy-threshold=MIN_HEALTHY_THRESHOLD; default=1
        Can only be set if the policyType field is BACKEND_SERVICE_POLICY.
        Specifies the minimum number of healthy endpoints required in order to
        consider the aggregated health result HEALTHY. Defaults to 1. Must be
        positive. Not applicable if the policyType field is
        DNS_PUBLIC_IP_POLICY. Can be mutated. This field is optional, and will
        be set to the default if unspecified. Note that both this threshold and
        healthyPercentThreshold must be satisfied in order for HEALTHY to be
        the aggregated result. "Endpoints" refers to network endpoints within a
        Network Endpoint Group or instances within an Instance Group.

     --policy-type=POLICY_TYPE; default="backend-service-policy"
        Classification type of the health aggregation policy, provided as a
        string enum. Accepted values are backend-service-policy and
        dns-public-ip-policy. For regional resources, the only allowed value is
        backend-service-policy. It must be specified during policy creation and
        cannot be mutated afterward. POLICY_TYPE must be one of:
        backend-service-policy, dns-public-ip-policy.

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

        $ gcloud alpha compute health-aggregation-policies create

        $ gcloud beta compute health-aggregation-policies create
```

### gcloud compute health-aggregation-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the angle-bracket placeholders in the example (`<HEALTH_AGGREGATION_POLICY_NAME>`, `<REGION>`) are written without the brackets (`HEALTH_AGGREGATION_POLICY_NAME`, `REGION`), because a shell reads `<` and `>` as redirections (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute health-aggregation-policies delete - delete a health
        aggregation policy

SYNOPSIS
    gcloud compute health-aggregation-policies delete
        (HEALTH_AGGREGATION_POLICY : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a health aggregation policy.

EXAMPLES
    To delete a single health aggregation policy, run the following command:

        $ gcloud compute health-aggregation-policies delete \
            HEALTH_AGGREGATION_POLICY_NAME --region=REGION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Health aggregation policy resource - Name of the health aggregation policy
     you want to delete. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument health_aggregation_policy on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HEALTH_AGGREGATION_POLICY
          ID of the health aggregation policy or fully qualified identifier for
          the health aggregation policy.

          To set the health_aggregation_policy attribute:
          + provide the argument health_aggregation_policy on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument health_aggregation_policy on the command
            line with a fully specified name;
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

        $ gcloud alpha compute health-aggregation-policies delete

        $ gcloud beta compute health-aggregation-policies delete
```

### gcloud compute health-aggregation-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the angle-bracket placeholders in the example (`<HEALTH_AGGREGATION_POLICY_NAME>`, `<REGION>`) are written without the brackets (`HEALTH_AGGREGATION_POLICY_NAME`, `REGION`), because a shell reads `<` and `>` as redirections (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute health-aggregation-policies describe - describe a health
        aggregation policy

SYNOPSIS
    gcloud compute health-aggregation-policies describe
        (HEALTH_AGGREGATION_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a health aggregation policy.

EXAMPLES
    To retrieve a single health aggregation policy and print its properties,
    run the following command:

        $ gcloud compute health-aggregation-policies describe \
            HEALTH_AGGREGATION_POLICY_NAME --region=REGION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Health aggregation policy resource - Name of the health aggregation policy
     you want to inspect. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument health_aggregation_policy on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HEALTH_AGGREGATION_POLICY
          ID of the health aggregation policy or fully qualified identifier for
          the health aggregation policy.

          To set the health_aggregation_policy attribute:
          + provide the argument health_aggregation_policy on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument health_aggregation_policy on the command
            line with a fully specified name;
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

        $ gcloud alpha compute health-aggregation-policies describe

        $ gcloud beta compute health-aggregation-policies describe
```

### gcloud compute health-aggregation-policies list

```text
NAME
    gcloud compute health-aggregation-policies list - list health aggregation
        policies

SYNOPSIS
    gcloud compute health-aggregation-policies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List health aggregation policies.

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

        $ gcloud alpha compute health-aggregation-policies list

        $ gcloud beta compute health-aggregation-policies list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud compute health-aggregation-policies list
```

### gcloud compute health-aggregation-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the angle-bracket placeholders in the example (`<HEALTH_AGGREGATION_POLICY_NAME>`, `<REGION>`) are written without the brackets (`HEALTH_AGGREGATION_POLICY_NAME`, `REGION`), because a shell reads `<` and `>` as redirections (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute health-aggregation-policies update - update a health
        aggregation policy

SYNOPSIS
    gcloud compute health-aggregation-policies update
        (HEALTH_AGGREGATION_POLICY : --region=REGION)
        (--description=DESCRIPTION
          --healthy-percent-threshold=HEALTHY_PERCENT_THRESHOLD
          --min-healthy-threshold=MIN_HEALTHY_THRESHOLD) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a health aggregation policy.

EXAMPLES
    The following command updates a health aggregation policy:

        $ gcloud compute health-aggregation-policies update \
            HEALTH_AGGREGATION_POLICY_NAME --region=REGION \
            --healthy-percent-threshold 60 --min-healthy-threshold 2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Health aggregation policy resource - The health aggregation policy you
     want to update. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument health_aggregation_policy on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HEALTH_AGGREGATION_POLICY
          ID of the health aggregation policy or fully qualified identifier for
          the health aggregation policy.

          To set the health_aggregation_policy attribute:
          + provide the argument health_aggregation_policy on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument health_aggregation_policy on the command
            line with a fully specified name;
          + provide the argument --region on the command line;
          + set the property compute/region.

REQUIRED FLAGS
     At least one of these must be specified:

       --description=DESCRIPTION
          A textual description of the health aggregation policy.

       --healthy-percent-threshold=HEALTHY_PERCENT_THRESHOLD
          Can only be set if the policyType field is BACKEND_SERVICE_POLICY.
          Specifies the threshold (as a percentage) of healthy endpoints
          required in order to consider the aggregated health result HEALTHY.
          Defaults to 60. Must be in range [0, 100]. Not applicable if the
          policyType field is DNS_PUBLIC_IP_POLICY. Can be mutated. This field
          is optional, and will be set to the default if unspecified. Note that
          both this threshold and minHealthyThreshold must be satisfied in
          order for HEALTHY to be the aggregated result. "Endpoints" refers to
          network endpoints within a Network Endpoint Group or instances within
          an Instance Group.

       --min-healthy-threshold=MIN_HEALTHY_THRESHOLD
          Can only be set if the policyType field is BACKEND_SERVICE_POLICY.
          Specifies the minimum number of healthy endpoints required in order
          to consider the aggregated health result HEALTHY. Defaults to 1. Must
          be positive. Not applicable if the policyType field is
          DNS_PUBLIC_IP_POLICY. Can be mutated. This field is optional, and
          will be set to the default if unspecified. Note that both this
          threshold and healthyPercentThreshold must be satisfied in order for
          HEALTHY to be the aggregated result. "Endpoints" refers to network
          endpoints within a Network Endpoint Group or instances within an
          Instance Group.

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

        $ gcloud alpha compute health-aggregation-policies update

        $ gcloud beta compute health-aggregation-policies update
```

### gcloud beta compute health-aggregation-policies create

```text
NAME
    gcloud beta compute health-aggregation-policies create - create a health
        aggregation policy

SYNOPSIS
    gcloud beta compute health-aggregation-policies create
        (HEALTH_AGGREGATION_POLICY : --region=REGION) [--async]
        [--description=DESCRIPTION]
        [--healthy-percent-threshold=HEALTHY_PERCENT_THRESHOLD; default=60]
        [--min-healthy-threshold=MIN_HEALTHY_THRESHOLD; default=1]
        [--policy-type=POLICY_TYPE; default="backend-service-policy"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute health-aggregation-policies delete

```text
NAME
    gcloud beta compute health-aggregation-policies delete - delete a health
        aggregation policy

SYNOPSIS
    gcloud beta compute health-aggregation-policies delete
        (HEALTH_AGGREGATION_POLICY : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute health-aggregation-policies describe

```text
NAME
    gcloud beta compute health-aggregation-policies describe - describe a
        health aggregation policy

SYNOPSIS
    gcloud beta compute health-aggregation-policies describe
        (HEALTH_AGGREGATION_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute health-aggregation-policies list

```text
NAME
    gcloud beta compute health-aggregation-policies list - list health
        aggregation policies

SYNOPSIS
    gcloud beta compute health-aggregation-policies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute health-aggregation-policies update

```text
NAME
    gcloud beta compute health-aggregation-policies update - update a health
        aggregation policy

SYNOPSIS
    gcloud beta compute health-aggregation-policies update
        (HEALTH_AGGREGATION_POLICY : --region=REGION)
        (--description=DESCRIPTION
          --healthy-percent-threshold=HEALTHY_PERCENT_THRESHOLD
          --min-healthy-threshold=MIN_HEALTHY_THRESHOLD) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-aggregation-policies create

```text
NAME
    gcloud alpha compute health-aggregation-policies create - create a health
        aggregation policy

SYNOPSIS
    gcloud alpha compute health-aggregation-policies create
        (HEALTH_AGGREGATION_POLICY : --region=REGION) [--async]
        [--description=DESCRIPTION]
        [--healthy-percent-threshold=HEALTHY_PERCENT_THRESHOLD; default=60]
        [--min-healthy-threshold=MIN_HEALTHY_THRESHOLD; default=1]
        [--policy-type=POLICY_TYPE; default="backend-service-policy"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-aggregation-policies delete

```text
NAME
    gcloud alpha compute health-aggregation-policies delete - delete a health
        aggregation policy

SYNOPSIS
    gcloud alpha compute health-aggregation-policies delete
        (HEALTH_AGGREGATION_POLICY : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-aggregation-policies describe

```text
NAME
    gcloud alpha compute health-aggregation-policies describe - describe a
        health aggregation policy

SYNOPSIS
    gcloud alpha compute health-aggregation-policies describe
        (HEALTH_AGGREGATION_POLICY : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-aggregation-policies list

```text
NAME
    gcloud alpha compute health-aggregation-policies list - list health
        aggregation policies

SYNOPSIS
    gcloud alpha compute health-aggregation-policies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-aggregation-policies update

```text
NAME
    gcloud alpha compute health-aggregation-policies update - update a health
        aggregation policy

SYNOPSIS
    gcloud alpha compute health-aggregation-policies update
        (HEALTH_AGGREGATION_POLICY : --region=REGION)
        (--description=DESCRIPTION
          --healthy-percent-threshold=HEALTHY_PERCENT_THRESHOLD
          --min-healthy-threshold=MIN_HEALTHY_THRESHOLD) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute health-aggregation-policies create` | `HEALTH_AGGREGATION_POLICY` | POSITIONAL ARGUMENTS | ID of the health aggregation policy or fully qualified identifier for the health aggregation policy. |
| `gcloud compute health-aggregation-policies create` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute health-aggregation-policies create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute health-aggregation-policies create` | `--description=DESCRIPTION` | FLAGS | A textual description of the health aggregation policy. |
| `gcloud compute health-aggregation-policies create` | `--healthy-percent-threshold=HEALTHY_PERCENT_THRESHOLD` | FLAGS | Can only be set if the policyType field is BACKEND\_SERVICE\_POLICY. Default: 60. |
| `gcloud compute health-aggregation-policies create` | `--min-healthy-threshold=MIN_HEALTHY_THRESHOLD` | FLAGS | Can only be set if the policyType field is BACKEND\_SERVICE\_POLICY. Default: 1. |
| `gcloud compute health-aggregation-policies create` | `--policy-type=POLICY_TYPE` | FLAGS | Classification type of the health aggregation policy, provided as a string enum. Default: "backend-service-policy". |
| `gcloud compute health-aggregation-policies delete` | `HEALTH_AGGREGATION_POLICY` | POSITIONAL ARGUMENTS | ID of the health aggregation policy or fully qualified identifier for the health aggregation policy. |
| `gcloud compute health-aggregation-policies delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute health-aggregation-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute health-aggregation-policies describe` | `HEALTH_AGGREGATION_POLICY` | POSITIONAL ARGUMENTS | ID of the health aggregation policy or fully qualified identifier for the health aggregation policy. |
| `gcloud compute health-aggregation-policies describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute health-aggregation-policies list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute health-aggregation-policies list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute health-aggregation-policies list` | `--regions=REGION,[REGION,...]` | FLAGS | If provided, only resources from the given regions are queried. |
| `gcloud compute health-aggregation-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute health-aggregation-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute health-aggregation-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute health-aggregation-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute health-aggregation-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute health-aggregation-policies update` | `HEALTH_AGGREGATION_POLICY` | POSITIONAL ARGUMENTS | ID of the health aggregation policy or fully qualified identifier for the health aggregation policy. |
| `gcloud compute health-aggregation-policies update` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute health-aggregation-policies update` | `--description=DESCRIPTION` | REQUIRED FLAGS | A textual description of the health aggregation policy. |
| `gcloud compute health-aggregation-policies update` | `--healthy-percent-threshold=HEALTHY_PERCENT_THRESHOLD` | REQUIRED FLAGS | Can only be set if the policyType field is BACKEND\_SERVICE\_POLICY. |
| `gcloud compute health-aggregation-policies update` | `--min-healthy-threshold=MIN_HEALTHY_THRESHOLD` | REQUIRED FLAGS | Can only be set if the policyType field is BACKEND\_SERVICE\_POLICY. |
| `gcloud compute health-aggregation-policies update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute health-aggregation-policies list` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (angle-bracket placeholders): the examples in `gcloud help` write placeholders in angle brackets (`<HEALTH_AGGREGATION_POLICY_NAME>`, `<REGION>`). In a shell, `<` and `>` are redirections, so a pasted example fails with "No such file or directory" (tested with bash and zsh), and if a file of that name exists, the command runs without the value and writes its output to a file named by the word after `>` (such as the next flag, which the command then does not receive). The examples marked Adapted write them without the brackets (`HEALTH_AGGREGATION_POLICY_NAME`, `REGION`). Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute health-aggregation-policies list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute health-aggregation-policies list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/health-aggregation-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
