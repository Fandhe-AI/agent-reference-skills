---
source: https://docs.cloud.google.com/sdk/gcloud/reference/recommender/insights
---

# gcloud recommender insights

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud recommender insights describe

```text
NAME
    gcloud recommender insights describe - describe an insight

SYNOPSIS
    gcloud recommender insights describe INSIGHT --insight-type=INSIGHT_TYPE
        --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an insight. This currently supports the following parent entities:
    project, billing account, folder, and organization.

EXAMPLES
    To describe an insight:

        $ gcloud recommender insights describe \
            --insight-type=${INSIGHT_TYPE} --project=${PROJECT} \
            --location=${LOCATION}

POSITIONAL ARGUMENTS
     INSIGHT
        insight to describe

REQUIRED FLAGS
     --insight-type=INSIGHT_TYPE
        Insight type to describe insights

     --location=LOCATION
        Location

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

        $ gcloud alpha recommender insights describe

        $ gcloud beta recommender insights describe
```

Adapted (not in the official docs): runnable form of the example(s) above: `${VARIABLE}` placeholders are quoted and lines wrapped by `gcloud help` are joined.

```bash
gcloud recommender insights describe \
    --insight-type="${INSIGHT_TYPE}" \
    --project="${PROJECT}" \
    --location="${LOCATION}"
```

### gcloud recommender insights list

```text
NAME
    gcloud recommender insights list - list insights for a Google Cloud entity

SYNOPSIS
    gcloud recommender insights list --insight-type=INSIGHT_TYPE
        --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists all insights for a given Google Cloud entity, location,
    and insight type. Supported insight-types can be found here:
    https://cloud.google.com/recommender/docs/insights/insight-types. Currently
    the following Google Cloud entity types are supported: project,
    billing_account, folder, and organization.

EXAMPLES
    To list all insights for a billing account:

        $ gcloud recommender insights list --project=project-id \
            --location=global --insight-type=google.compute.firewall.Insight

REQUIRED FLAGS
     --insight-type=INSIGHT_TYPE
        Insight type to list insights for. Supported insight-types can be found
        here: https://cloud.google.com/recommender/docs/insights/insight-types

     --location=LOCATION
        Location to list insights for.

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

        $ gcloud alpha recommender insights list

        $ gcloud beta recommender insights list
```

### gcloud recommender insights mark-accepted

Adapted (not in the official docs): in this help text, the `mark-accepted` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recommender insights mark-accepted - mark an insight's state as
        ACCEPTED

SYNOPSIS
    gcloud recommender insights mark-accepted INSIGHT --etag=etag
        --insight-type=INSIGHT_TYPE --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Mark an insight's state as ACCEPTED. Can be applied to insights in ACTIVE
    or ACCEPTED state. The following are currently supported: project,
    billing_account, folder, and organization.

EXAMPLES
    To mark an insight as ACCEPTED:

        $ gcloud recommender insights mark-accepted abcd-1234 \
            --project=PROJECT_ID --location=global \
            --insight-type=google.compute.firewall.Insight --etag=abc123

POSITIONAL ARGUMENTS
     INSIGHT
        Insight id which will be marked as accepted

REQUIRED FLAGS
     --etag=etag
        Etag of a insight

     --insight-type=INSIGHT_TYPE
        Insight Type of the insights

     --location=LOCATION
        Location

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

        $ gcloud alpha recommender insights mark-accepted

        $ gcloud beta recommender insights mark-accepted
```

### gcloud beta recommender insights describe

```text
NAME
    gcloud beta recommender insights describe - describe an insight

SYNOPSIS
    gcloud beta recommender insights describe INSIGHT
        --insight-type=INSIGHT_TYPE --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta recommender insights list

```text
NAME
    gcloud beta recommender insights list - list insights for Google Cloud
        resources

SYNOPSIS
    gcloud beta recommender insights list
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--insight-type=INSIGHT_TYPE] [--location=LOCATION] [--[no-]recursive]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta recommender insights mark-accepted

```text
NAME
    gcloud beta recommender insights mark-accepted - mark an insight's state as
        ACCEPTED

SYNOPSIS
    gcloud beta recommender insights mark-accepted INSIGHT --etag=etag
        --insight-type=INSIGHT_TYPE --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recommender insights describe

```text
NAME
    gcloud alpha recommender insights describe - describe an insight

SYNOPSIS
    gcloud alpha recommender insights describe INSIGHT
        --insight-type=INSIGHT_TYPE --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recommender insights list

```text
NAME
    gcloud alpha recommender insights list - list insights for Google Cloud
        resources

SYNOPSIS
    gcloud alpha recommender insights list
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--insight-type=INSIGHT_TYPE] [--location=LOCATION] [--[no-]recursive]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recommender insights mark-accepted

```text
NAME
    gcloud alpha recommender insights mark-accepted - mark an insight's state
        as ACCEPTED

SYNOPSIS
    gcloud alpha recommender insights mark-accepted INSIGHT --etag=etag
        --insight-type=INSIGHT_TYPE --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--state-metadata=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recommender insights mark-active

Adapted (not in the official docs): in this help text, the `mark-active` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha recommender insights mark-active - mark an insight's state as
        ACTIVE

SYNOPSIS
    gcloud alpha recommender insights mark-active INSIGHT --etag=etag
        --insight-type=INSIGHT_TYPE --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To mark an insight as ACTIVE:

        $ gcloud alpha recommender insights mark-active abcd-1234 \
            --project=PROJECT_ID --location=global \
            --insight-type=google.compute.firewall.Insight --etag=abc123
```

### gcloud alpha recommender insights mark-dismissed

Adapted (not in the official docs): in this help text, the `mark-dismissed` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha recommender insights mark-dismissed - mark an insight's state
        as DISMISSED

SYNOPSIS
    gcloud alpha recommender insights mark-dismissed INSIGHT --etag=etag
        --insight-type=INSIGHT_TYPE --location=LOCATION
        (--billing-account=BILLING_ACCOUNT | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID)
        [--recommendation-change-type=Recommendation change type]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To mark an insight as DISMISSED:

        $ gcloud alpha recommender insights mark-dismissed abcd-1234 \
            --project=PROJECT_ID --location=global \
            --insight-type=google.compute.firewall.Insight --etag=abc123
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud recommender insights describe` | `INSIGHT` | POSITIONAL ARGUMENTS | insight to describe |
| `gcloud recommender insights describe` | `--insight-type=INSIGHT_TYPE` | REQUIRED FLAGS | Insight type to describe insights |
| `gcloud recommender insights describe` | `--location=LOCATION` | REQUIRED FLAGS | Location |
| `gcloud recommender insights describe` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud recommender insights describe` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud recommender insights describe` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud recommender insights describe` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |
| `gcloud recommender insights list` | `--insight-type=INSIGHT_TYPE` | REQUIRED FLAGS | Insight type to list insights for. |
| `gcloud recommender insights list` | `--location=LOCATION` | REQUIRED FLAGS | Location to list insights for. |
| `gcloud recommender insights list` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud recommender insights list` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud recommender insights list` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud recommender insights list` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |
| `gcloud recommender insights list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud recommender insights list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud recommender insights list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud recommender insights list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud recommender insights list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud recommender insights mark-accepted` | `INSIGHT` | POSITIONAL ARGUMENTS | Insight id which will be marked as accepted |
| `gcloud recommender insights mark-accepted` | `--etag=etag` | REQUIRED FLAGS | Etag of a insight |
| `gcloud recommender insights mark-accepted` | `--insight-type=INSIGHT_TYPE` | REQUIRED FLAGS | Insight Type of the insights |
| `gcloud recommender insights mark-accepted` | `--location=LOCATION` | REQUIRED FLAGS | Location |
| `gcloud recommender insights mark-accepted` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud recommender insights mark-accepted` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud recommender insights mark-accepted` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud recommender insights mark-accepted` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |
| `gcloud recommender insights mark-accepted` | `--state-metadata=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | State metadata for recommendation, in format of --state-metadata=key1=value1,key2=value2 |
| `gcloud alpha recommender insights mark-active` | `INSIGHT` | POSITIONAL ARGUMENTS | Insight id which will be marked as active |
| `gcloud alpha recommender insights mark-active` | `--etag=etag` | REQUIRED FLAGS | Etag of a insight |
| `gcloud alpha recommender insights mark-active` | `--insight-type=INSIGHT_TYPE` | REQUIRED FLAGS | Insight Type of the insights |
| `gcloud alpha recommender insights mark-active` | `--location=LOCATION` | REQUIRED FLAGS | Location |
| `gcloud alpha recommender insights mark-active` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud alpha recommender insights mark-active` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud alpha recommender insights mark-active` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud alpha recommender insights mark-active` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |
| `gcloud alpha recommender insights mark-dismissed` | `INSIGHT` | POSITIONAL ARGUMENTS | Insight id which will be marked as dismissed |
| `gcloud alpha recommender insights mark-dismissed` | `--etag=etag` | REQUIRED FLAGS | Etag of a insight |
| `gcloud alpha recommender insights mark-dismissed` | `--insight-type=INSIGHT_TYPE` | REQUIRED FLAGS | Insight Type of the insights |
| `gcloud alpha recommender insights mark-dismissed` | `--location=LOCATION` | REQUIRED FLAGS | Location |
| `gcloud alpha recommender insights mark-dismissed` | `--billing-account=BILLING_ACCOUNT` | REQUIRED FLAGS | The Google Cloud Platform billing account ID to use for this invocation. |
| `gcloud alpha recommender insights mark-dismissed` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The Google Cloud Platform folder ID to use for this invocation. |
| `gcloud alpha recommender insights mark-dismissed` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The Google Cloud Platform organization ID to use for this invocation. |
| `gcloud alpha recommender insights mark-dismissed` | `--project=PROJECT_ID` | REQUIRED FLAGS | The Google Cloud Platform project ID. |
| `gcloud alpha recommender insights mark-dismissed` | `--recommendation-change-type=Recommendation change type` | OPTIONAL FLAGS | Recommendation change type must be one of: dismiss, leave\_unchanged. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `mark-accepted` / `mark-active` / `mark-dismissed` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Adapted from the official docs: where `gcloud help` leaves `${VARIABLE}` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text (`--etag=\"123\"` in the help is written as the `ETAG` placeholder: use the etag from the `describe` output of the same resource).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/recommender/insights (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
