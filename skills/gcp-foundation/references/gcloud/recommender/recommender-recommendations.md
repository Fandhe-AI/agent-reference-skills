---
source: https://docs.cloud.google.com/sdk/gcloud/reference/recommender/recommendations
---

# gcloud recommender recommendations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud recommender recommendations describe

```text
NAME
    gcloud recommender recommendations describe - describe a recommendation for
        a Cloud project

SYNOPSIS
    gcloud recommender recommendations describe RECOMMENDATION
        --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a recommendation. This currently supports the following parent
    entities: project, billing account, folder, and organization.

EXAMPLES
    To describe a recommendation:

        $ gcloud recommender recommendations describe RECOMMENDATION_ID \
             --project=${PROJECT} --location=${LOCATION} \
             --recommender=${RECOMMENDER}

POSITIONAL ARGUMENTS
     RECOMMENDATION
        Recommendation to describe

REQUIRED FLAGS
     --location=LOCATION
        Location

     --recommender=RECOMMENDER
        Recommender of the recommendations

     Resource that is associated with cloud entity type. Currently four
     mutually exclusive flags are supported, --project, --billing-account,
     --folder, --organization.

     Exactly one of these must be specified:

       --billing-account=BILLING_ACCOUNT
          The Google Cloud Platform billing account ID to use for this
          invocation.

       --folder=FOLDER_ID
          The Google Cloud Platform folder ID to use for this invocation.

       --organization=ORGANIZATION_ID
          The Google Cloud Platform organization ID to use for this invocation.

       --project=PROJECT_ID
          The Google Cloud Platform project ID. Overrides the default
          core/project property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha recommender recommendations describe

        $ gcloud beta recommender recommendations describe
```

Adapted (not in the official docs): runnable form of the example(s) above: `${VARIABLE}` placeholders are quoted and lines wrapped by `gcloud help` are joined.

```bash
gcloud recommender recommendations describe RECOMMENDATION_ID \
    --project="${PROJECT}" \
    --location="${LOCATION}" \
    --recommender="${RECOMMENDER}"
```

### gcloud recommender recommendations list

```text
NAME
    gcloud recommender recommendations list - list operations for a
        recommendation

SYNOPSIS
    gcloud recommender recommendations list --location=LOCATION
        --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists all recommendations for a given Google Cloud entity ID,
    location, and recommender. Supported recommenders can be found here:
    https://cloud.google.com/recommender/docs/recommenders. The following
    Google Cloud entity types are supported: project, billing_account, folder
    and organization.

EXAMPLES
    Lists recommendations for a Cloud project.        $ gcloud recommender recommendations list --project=project-id \
            --location=global \
            --recommender=google.compute.instance.MachineTypeRecommender

REQUIRED FLAGS
     --location=LOCATION
        Location to list recommendations for.

     --recommender=RECOMMENDER
        Recommender to list recommendations for. Supported recommenders can be
        found here: https://cloud.google.com/recommender/docs/recommenders.

     Resource that is associated with cloud entity type. Currently four
     mutually exclusive flags are supported, --project, --billing-account,
     --folder, --organization.

     Exactly one of these must be specified:

       --billing-account=BILLING_ACCOUNT
          The Google Cloud Platform billing account ID to use for this
          invocation.

       --folder=FOLDER_ID
          The Google Cloud Platform folder ID to use for this invocation.

       --organization=ORGANIZATION_ID
          The Google Cloud Platform organization ID to use for this invocation.

       --project=PROJECT_ID
          The Google Cloud Platform project ID. Overrides the default
          core/project property value for this command invocation.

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

        $ gcloud alpha recommender recommendations list

        $ gcloud beta recommender recommendations list
```

### gcloud recommender recommendations mark-claimed

Adapted (not in the official docs): in this help text, the `mark-claimed` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recommender recommendations mark-claimed - mark a recommendation's
        state as CLAIMED

SYNOPSIS
    gcloud recommender recommendations mark-claimed RECOMMENDATION --etag=ETAG
        --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Mark a recommendation's state as CLAIMED. Can be applied to recommendations
    in CLAIMED, SUCCEEDED, FAILED, or ACTIVE state. Users can use this method
    to indicate to the Recommender API that they are starting to apply the
    recommendation themselves. This stops the recommendation content from being
    updated.

EXAMPLES
    To mark a recommendation as CLAIMED:

        $ gcloud recommender recommendations mark-claimed abcd-1234 \
            --project=PROJECT_ID --location=global \
            --recommender=google.compute.instance.MachineTypeRecommender \
            --etag=abc123 --state-metadata=key1=value1,key2=value2

POSITIONAL ARGUMENTS
     RECOMMENDATION
        Recommendation id which will be marked as claimed

REQUIRED FLAGS
     --etag=ETAG
        Etag of a recommendation

     --location=LOCATION
        Location

     --recommender=RECOMMENDER
        Recommender of recommendation

     Resource that is associated with cloud entity type. Currently four
     mutually exclusive flags are supported, --project, --billing-account,
     --folder, --organization.

     Exactly one of these must be specified:

       --billing-account=BILLING_ACCOUNT
          The Google Cloud Platform billing account ID to use for this
          invocation.

       --folder=FOLDER_ID
          The Google Cloud Platform folder ID to use for this invocation.

       --organization=ORGANIZATION_ID
          The Google Cloud Platform organization ID to use for this invocation.

       --project=PROJECT_ID
          The Google Cloud Platform project ID. Overrides the default
          core/project property value for this command invocation.

OPTIONAL FLAGS
     --state-metadata=KEY=VALUE,[KEY=VALUE,...]
        State metadata for recommendation, in format of
        --state-metadata=key1=value1,key2=value2

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha recommender recommendations mark-claimed

        $ gcloud beta recommender recommendations mark-claimed
```

### gcloud recommender recommendations mark-dismissed

Adapted (not in the official docs): in this help text, the `mark-dismissed` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recommender recommendations mark-dismissed - mark recommendation's
        state as DISMISSED

SYNOPSIS
    gcloud recommender recommendations mark-dismissed RECOMMENDATION
        --etag=ETAG --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Mark recommendation's state as DISMISSED. Can be applied to recommendations
    in ACTIVE state. The following parent resources are supported: project,
    billing account, folder, and organization as parent resources for
    recommendations.

EXAMPLES
    To mark a recommendation as DISMISSED:

        $ gcloud recommender recommendations mark-dismissed abcd-1234 \
            --project=PROJECT_ID --location=global \
            --recommender=google.compute.instance.MachineTypeRecommender \
            --etag=abc123

POSITIONAL ARGUMENTS
     RECOMMENDATION
        Recommendation ID which will be marked as dismissed

REQUIRED FLAGS
     --etag=ETAG
        Etag of a recommendation

     --location=LOCATION
        Location

     --recommender=RECOMMENDER
        Recommender of the recommendations

     Resource that is associated with cloud entity type. Currently four
     mutually exclusive flags are supported, --project, --billing-account,
     --folder, --organization.

     Exactly one of these must be specified:

       --billing-account=BILLING_ACCOUNT
          The Google Cloud Platform billing account ID to use for this
          invocation.

       --folder=FOLDER_ID
          The Google Cloud Platform folder ID to use for this invocation.

       --organization=ORGANIZATION_ID
          The Google Cloud Platform organization ID to use for this invocation.

       --project=PROJECT_ID
          The Google Cloud Platform project ID. Overrides the default
          core/project property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha recommender recommendations mark-dismissed

        $ gcloud beta recommender recommendations mark-dismissed
```

### gcloud recommender recommendations mark-failed

Adapted (not in the official docs): in this help text, the `mark-failed` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recommender recommendations mark-failed - mark a recommendation's
        state as FAILED

SYNOPSIS
    gcloud recommender recommendations mark-failed RECOMMENDATION --etag=ETAG
        --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Mark a recommendation's state as FAILED. Can be applied to recommendations
    in ACTIVE, CLAIMED, SUCCEEDED, or FAILED state.

EXAMPLES
    To mark a recommendation as FAILED:

        $ gcloud recommender recommendations mark-failed abcd-1234 \
            --project=PROJECT_ID --location=global \
            --recommender=google.compute.instance.MachineTypeRecommender \
            --etag=abc123 --state-metadata=key1=value1,key2=value2

POSITIONAL ARGUMENTS
     RECOMMENDATION
        Recommendation id which will be marked as FAILED.

REQUIRED FLAGS
     --etag=ETAG
        Etag of a recommendation.

     --location=LOCATION
        Location.

     --recommender=RECOMMENDER
        Recommender of recommendation.

     Resource that is associated with cloud entity type. Currently four
     mutually exclusive flags are supported, --project, --billing-account,
     --folder, --organization.

     Exactly one of these must be specified:

       --billing-account=BILLING_ACCOUNT
          The Google Cloud Platform billing account ID to use for this
          invocation.

       --folder=FOLDER_ID
          The Google Cloud Platform folder ID to use for this invocation.

       --organization=ORGANIZATION_ID
          The Google Cloud Platform organization ID to use for this invocation.

       --project=PROJECT_ID
          The Google Cloud Platform project ID. Overrides the default
          core/project property value for this command invocation.

OPTIONAL FLAGS
     --state-metadata=KEY=VALUE,[KEY=VALUE,...]
        State metadata for recommendation, in format of
        --state-metadata=key1=value1,key2=value2

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha recommender recommendations mark-failed

        $ gcloud beta recommender recommendations mark-failed
```

### gcloud recommender recommendations mark-succeeded

Adapted (not in the official docs): in this help text, the `mark-succeeded` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recommender recommendations mark-succeeded - mark a recommendation's
        state as SUCCEEDED

SYNOPSIS
    gcloud recommender recommendations mark-succeeded RECOMMENDATION
        --etag=ETAG --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Mark a recommendation's state as SUCCEEDED. Can be applied to
    recommendations in ACTIVE, CLAIMED, SUCCEEDED, or FAILED state.

EXAMPLES
    To mark a recommendation as SUCCEEDED:

        $ gcloud recommender recommendations mark-succeeded abcd-1234 \
            --project=PROJECT_ID --location=global \
            --recommender=google.compute.instance.MachineTypeRecommender \
            --etag=abc123 --state-metadata=key1=value1,key2=value2

POSITIONAL ARGUMENTS
     RECOMMENDATION
        Recommendation id which will be marked as succeeded

REQUIRED FLAGS
     --etag=ETAG
        Etag of a recommendation

     --location=LOCATION
        Location

     --recommender=RECOMMENDER
        Recommender of recommendation

     Resource that is associated with cloud entity type. Currently four
     mutually exclusive flags are supported, --project, --billing-account,
     --folder, --organization.

     Exactly one of these must be specified:

       --billing-account=BILLING_ACCOUNT
          The Google Cloud Platform billing account ID to use for this
          invocation.

       --folder=FOLDER_ID
          The Google Cloud Platform folder ID to use for this invocation.

       --organization=ORGANIZATION_ID
          The Google Cloud Platform organization ID to use for this invocation.

       --project=PROJECT_ID
          The Google Cloud Platform project ID. Overrides the default
          core/project property value for this command invocation.

OPTIONAL FLAGS
     --state-metadata=KEY=VALUE,[KEY=VALUE,...]
        State metadata for recommendation, in format of
        --state-metadata=key1=value1,key2=value2

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha recommender recommendations mark-succeeded

        $ gcloud beta recommender recommendations mark-succeeded
```

### gcloud beta recommender recommendations describe

```text
NAME
    gcloud beta recommender recommendations describe - describe a
        recommendation for a Cloud project

SYNOPSIS
    gcloud beta recommender recommendations describe RECOMMENDATION
        --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta recommender recommendations list

```text
NAME
    gcloud beta recommender recommendations list - list recommendations for
        Google Cloud resources

SYNOPSIS
    gcloud beta recommender recommendations list
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--location=LOCATION] [--recommender=RECOMMENDER] [--[no-]recursive]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta recommender recommendations mark-claimed

```text
NAME
    gcloud beta recommender recommendations mark-claimed - mark a
        recommendation's state as CLAIMED

SYNOPSIS
    gcloud beta recommender recommendations mark-claimed RECOMMENDATION
        --etag=ETAG --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta recommender recommendations mark-dismissed

```text
NAME
    gcloud beta recommender recommendations mark-dismissed - mark
        recommendation's state as DISMISSED

SYNOPSIS
    gcloud beta recommender recommendations mark-dismissed RECOMMENDATION
        --etag=ETAG --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta recommender recommendations mark-failed

```text
NAME
    gcloud beta recommender recommendations mark-failed - mark a
        recommendation's state as FAILED

SYNOPSIS
    gcloud beta recommender recommendations mark-failed RECOMMENDATION
        --etag=ETAG --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta recommender recommendations mark-succeeded

```text
NAME
    gcloud beta recommender recommendations mark-succeeded - mark a
        recommendation's state as SUCCEEDED

SYNOPSIS
    gcloud beta recommender recommendations mark-succeeded RECOMMENDATION
        --etag=ETAG --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recommender recommendations describe

```text
NAME
    gcloud alpha recommender recommendations describe - describe a
        recommendation for a Cloud project

SYNOPSIS
    gcloud alpha recommender recommendations describe RECOMMENDATION
        --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recommender recommendations list

```text
NAME
    gcloud alpha recommender recommendations list - list recommendations for
        Google Cloud resources

SYNOPSIS
    gcloud alpha recommender recommendations list
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--location=LOCATION] [--recommender=RECOMMENDER] [--[no-]recursive]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recommender recommendations mark-active

Adapted (not in the official docs): in this help text, the `mark-active` example names the existing resources with placeholders (`ETAG`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha recommender recommendations mark-active - mark Active
        operations for a recommendation

SYNOPSIS
    gcloud alpha recommender recommendations mark-active RECOMMENDATION
        --etag=ETAG --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To mark a recommenation as ACTIVE:

        $ gcloud alpha recommender recommendations mark-active \
             RECOMMENDATION_ID --project=${PROJECT} --location=${LOCATION} \
             --recommender=${RECOMMENDER} --etag=ETAG
```

Adapted (not in the official docs): runnable form of the example(s) above: `${VARIABLE}` placeholders are quoted and lines wrapped by `gcloud help` are joined.

```bash
gcloud alpha recommender recommendations mark-active RECOMMENDATION_ID \
    --project="${PROJECT}" \
    --location="${LOCATION}" \
    --recommender="${RECOMMENDER}" \
    --etag=ETAG
```

### gcloud alpha recommender recommendations mark-claimed

```text
NAME
    gcloud alpha recommender recommendations mark-claimed - mark a
        recommendation's state as CLAIMED

SYNOPSIS
    gcloud alpha recommender recommendations mark-claimed RECOMMENDATION
        --etag=ETAG --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recommender recommendations mark-dismissed

```text
NAME
    gcloud alpha recommender recommendations mark-dismissed - mark
        recommendation's state as DISMISSED

SYNOPSIS
    gcloud alpha recommender recommendations mark-dismissed RECOMMENDATION
        --etag=ETAG --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recommender recommendations mark-failed

```text
NAME
    gcloud alpha recommender recommendations mark-failed - mark a
        recommendation's state as FAILED

SYNOPSIS
    gcloud alpha recommender recommendations mark-failed RECOMMENDATION
        --etag=ETAG --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recommender recommendations mark-succeeded

```text
NAME
    gcloud alpha recommender recommendations mark-succeeded - mark a
        recommendation's state as SUCCEEDED

SYNOPSIS
    gcloud alpha recommender recommendations mark-succeeded RECOMMENDATION
        --etag=ETAG --location=LOCATION --recommender=RECOMMENDER
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud recommender recommendations describe` | `RECOMMENDATION` | POSITIONAL ARGUMENTS | Recommendation to describe |
| `gcloud recommender recommendations describe` | `--location=LOCATION` | REQUIRED FLAGS | Location |
| `gcloud recommender recommendations describe` | `--recommender=RECOMMENDER` | REQUIRED FLAGS | Recommender of the recommendations |
| `gcloud recommender recommendations describe` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud recommender recommendations describe` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud recommender recommendations describe` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud recommender recommendations describe` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |
| `gcloud recommender recommendations list` | `--location=LOCATION` | REQUIRED FLAGS | Location to list recommendations for. |
| `gcloud recommender recommendations list` | `--recommender=RECOMMENDER` | REQUIRED FLAGS | Recommender to list recommendations for. |
| `gcloud recommender recommendations list` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud recommender recommendations list` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud recommender recommendations list` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud recommender recommendations list` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |
| `gcloud recommender recommendations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud recommender recommendations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud recommender recommendations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud recommender recommendations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud recommender recommendations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud recommender recommendations mark-claimed` | `RECOMMENDATION` | POSITIONAL ARGUMENTS | Recommendation id which will be marked as claimed |
| `gcloud recommender recommendations mark-claimed` | `--etag=ETAG` | REQUIRED FLAGS | Etag of a recommendation |
| `gcloud recommender recommendations mark-claimed` | `--location=LOCATION` | REQUIRED FLAGS | Location |
| `gcloud recommender recommendations mark-claimed` | `--recommender=RECOMMENDER` | REQUIRED FLAGS | Recommender of recommendation |
| `gcloud recommender recommendations mark-claimed` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud recommender recommendations mark-claimed` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud recommender recommendations mark-claimed` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud recommender recommendations mark-claimed` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |
| `gcloud recommender recommendations mark-claimed` | `--state-metadata=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | State metadata for recommendation, in format of --state-metadata=key1=value1,key2=value2 |
| `gcloud recommender recommendations mark-dismissed` | `RECOMMENDATION` | POSITIONAL ARGUMENTS | Recommendation ID which will be marked as dismissed |
| `gcloud recommender recommendations mark-dismissed` | `--etag=ETAG` | REQUIRED FLAGS | Etag of a recommendation |
| `gcloud recommender recommendations mark-dismissed` | `--location=LOCATION` | REQUIRED FLAGS | Location |
| `gcloud recommender recommendations mark-dismissed` | `--recommender=RECOMMENDER` | REQUIRED FLAGS | Recommender of the recommendations |
| `gcloud recommender recommendations mark-dismissed` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud recommender recommendations mark-dismissed` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud recommender recommendations mark-dismissed` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud recommender recommendations mark-dismissed` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |
| `gcloud recommender recommendations mark-failed` | `RECOMMENDATION` | POSITIONAL ARGUMENTS | Recommendation id which will be marked as FAILED. |
| `gcloud recommender recommendations mark-failed` | `--etag=ETAG` | REQUIRED FLAGS | Etag of a recommendation. |
| `gcloud recommender recommendations mark-failed` | `--location=LOCATION` | REQUIRED FLAGS | Location. |
| `gcloud recommender recommendations mark-failed` | `--recommender=RECOMMENDER` | REQUIRED FLAGS | Recommender of recommendation. |
| `gcloud recommender recommendations mark-failed` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud recommender recommendations mark-failed` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud recommender recommendations mark-failed` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud recommender recommendations mark-failed` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |
| `gcloud recommender recommendations mark-failed` | `--state-metadata=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | State metadata for recommendation, in format of --state-metadata=key1=value1,key2=value2 |
| `gcloud recommender recommendations mark-succeeded` | `RECOMMENDATION` | POSITIONAL ARGUMENTS | Recommendation id which will be marked as succeeded |
| `gcloud recommender recommendations mark-succeeded` | `--etag=ETAG` | REQUIRED FLAGS | Etag of a recommendation |
| `gcloud recommender recommendations mark-succeeded` | `--location=LOCATION` | REQUIRED FLAGS | Location |
| `gcloud recommender recommendations mark-succeeded` | `--recommender=RECOMMENDER` | REQUIRED FLAGS | Recommender of recommendation |
| `gcloud recommender recommendations mark-succeeded` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud recommender recommendations mark-succeeded` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud recommender recommendations mark-succeeded` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud recommender recommendations mark-succeeded` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |
| `gcloud recommender recommendations mark-succeeded` | `--state-metadata=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | State metadata for recommendation, in format of --state-metadata=key1=value1,key2=value2 |
| `gcloud alpha recommender recommendations mark-active` | `RECOMMENDATION` | POSITIONAL ARGUMENTS | Recommendation id which will be marked as active |
| `gcloud alpha recommender recommendations mark-active` | `--etag=ETAG` | REQUIRED FLAGS | Etag of the recommendation |
| `gcloud alpha recommender recommendations mark-active` | `--location=LOCATION` | REQUIRED FLAGS | Location |
| `gcloud alpha recommender recommendations mark-active` | `--recommender=RECOMMENDER` | REQUIRED FLAGS | Recommender of the recommendations |
| `gcloud alpha recommender recommendations mark-active` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud alpha recommender recommendations mark-active` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud alpha recommender recommendations mark-active` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud alpha recommender recommendations mark-active` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `mark-claimed` / `mark-dismissed` / `mark-failed` / `mark-succeeded` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`etag`) are written as placeholders (`ETAG`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Adapted from the official docs: where `gcloud help` leaves `${VARIABLE}` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text (`--etag=\"123\"` in the help is written as the `ETAG` placeholder: use the etag from the `describe` output of the same resource).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/recommender/recommendations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
