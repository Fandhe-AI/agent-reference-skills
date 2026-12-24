---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/blue-green-deployments
---

# gcloud sql blue-green-deployments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql blue-green-deployments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql blue-green-deployments create - creates a Cloud SQL blue-green
        deployment

SYNOPSIS
    gcloud sql blue-green-deployments create DEPLOYMENT
        --source-instance=SOURCE_INSTANCE [--async] [--description=DESCRIPTION]
        [--region=REGION] [--target-database-version=TARGET_DATABASE_VERSION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a Cloud SQL blue-green deployment.

EXAMPLES
    To create a blue-green deployment named my-deployment from source instance
    my-instance in region us-central1:

        $ gcloud sql blue-green-deployments create my-deployment \
            --source-instance=my-instance --region=us-central1 \
            --project=PROJECT_ID

    To create a blue-green deployment with a target database version for a
    major version upgrade:

        $ gcloud sql blue-green-deployments create my-deployment \
            --source-instance=my-instance \
            --target-database-version=POSTGRES_15 --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DEPLOYMENT
        The ID of the blue-green deployment.

REQUIRED FLAGS
     --source-instance=SOURCE_INSTANCE
        Cloud SQL instance to be used as source for the blue-green deployment.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        User-provided description for the blue-green deployment.

     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

     --target-database-version=TARGET_DATABASE_VERSION
        Database version for the target instance, for major version upgrade.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql blue-green-deployments create

        $ gcloud beta sql blue-green-deployments create
```

### gcloud sql blue-green-deployments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DEPLOYMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql blue-green-deployments delete - deletes a Cloud SQL blue-green
        deployment

SYNOPSIS
    gcloud sql blue-green-deployments delete DEPLOYMENT [--async]
        [--delete-old-source] [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a Cloud SQL blue-green deployment.

EXAMPLES
    To delete a blue-green deployment named DEPLOYMENT_ID in region
    us-central1:

        $ gcloud sql blue-green-deployments delete DEPLOYMENT_ID \
            --region=us-central1 \
            --project=PROJECT_ID

    To delete a blue-green deployment and delete the old source instance after
    a successful switchover:

        $ gcloud sql blue-green-deployments delete DEPLOYMENT_ID \
            --region=us-central1 --delete-old-source \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DEPLOYMENT
        The ID of the blue-green deployment.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --delete-old-source
        Delete the old source instance. This flag is only applicable when
        deleting a deployment after a switchover has been successfully
        completed.

        If deleting a deployment before switchover or after a failed
        switchover, the target instance will be deleted by default, and this
        flag will be ignored.

     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql blue-green-deployments delete

        $ gcloud beta sql blue-green-deployments delete
```

### gcloud sql blue-green-deployments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DEPLOYMENT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql blue-green-deployments describe - retrieves information about a
        Cloud SQL blue-green deployment

SYNOPSIS
    gcloud sql blue-green-deployments describe DEPLOYMENT [--region=REGION]
        [--show-config-diff] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieves information about a Cloud SQL blue-green deployment.

EXAMPLES
    To describe a blue-green deployment named DEPLOYMENT_ID in region
    us-central1:

        $ gcloud sql blue-green-deployments describe DEPLOYMENT_ID \
            --region=us-central1 \
            --project=PROJECT_ID

    To describe a blue-green deployment and display configuration differences
    between source and target instances:

        $ gcloud sql blue-green-deployments describe DEPLOYMENT_ID \
            --region=us-central1 --show-config-diff \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DEPLOYMENT
        The ID of the blue-green deployment.

FLAGS
     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

     --show-config-diff
        Show the configuration difference between source and target instances.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql blue-green-deployments describe

        $ gcloud beta sql blue-green-deployments describe
```

### gcloud sql blue-green-deployments list

```text
NAME
    gcloud sql blue-green-deployments list - lists Cloud SQL blue-green
        deployments

SYNOPSIS
    gcloud sql blue-green-deployments list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists Cloud SQL blue-green deployments.

EXAMPLES
    To list all blue-green deployments in region us-central1:

        $ gcloud sql blue-green-deployments list --region=us-central1

FLAGS
     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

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

        $ gcloud alpha sql blue-green-deployments list

        $ gcloud beta sql blue-green-deployments list
```

### gcloud sql blue-green-deployments switchover

Adapted (not in the official docs): in this help text, the `switchover` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DEPLOYMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql blue-green-deployments switchover - performs switchover for a
        Cloud SQL blue-green deployment

SYNOPSIS
    gcloud sql blue-green-deployments switchover DEPLOYMENT [--async]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Performs switchover for a Cloud SQL blue-green deployment.

EXAMPLES
    To switch over a blue-green deployment named DEPLOYMENT_ID in region
    us-central1:

        $ gcloud sql blue-green-deployments switchover DEPLOYMENT_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DEPLOYMENT
        The ID of the blue-green deployment.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql blue-green-deployments switchover

        $ gcloud beta sql blue-green-deployments switchover
```

### gcloud beta sql blue-green-deployments create

```text
NAME
    gcloud beta sql blue-green-deployments create - creates a Cloud SQL
        blue-green deployment

SYNOPSIS
    gcloud beta sql blue-green-deployments create DEPLOYMENT
        --source-instance=SOURCE_INSTANCE [--async] [--description=DESCRIPTION]
        [--region=REGION] [--target-database-version=TARGET_DATABASE_VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql blue-green-deployments delete

```text
NAME
    gcloud beta sql blue-green-deployments delete - deletes a Cloud SQL
        blue-green deployment

SYNOPSIS
    gcloud beta sql blue-green-deployments delete DEPLOYMENT [--async]
        [--delete-old-source] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql blue-green-deployments describe

```text
NAME
    gcloud beta sql blue-green-deployments describe - retrieves information
        about a Cloud SQL blue-green deployment

SYNOPSIS
    gcloud beta sql blue-green-deployments describe DEPLOYMENT
        [--region=REGION] [--show-config-diff] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql blue-green-deployments list

```text
NAME
    gcloud beta sql blue-green-deployments list - lists Cloud SQL blue-green
        deployments

SYNOPSIS
    gcloud beta sql blue-green-deployments list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql blue-green-deployments switchover

```text
NAME
    gcloud beta sql blue-green-deployments switchover - performs switchover for
        a Cloud SQL blue-green deployment

SYNOPSIS
    gcloud beta sql blue-green-deployments switchover DEPLOYMENT [--async]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql blue-green-deployments create

```text
NAME
    gcloud alpha sql blue-green-deployments create - creates a Cloud SQL
        blue-green deployment

SYNOPSIS
    gcloud alpha sql blue-green-deployments create DEPLOYMENT
        --source-instance=SOURCE_INSTANCE [--async] [--description=DESCRIPTION]
        [--region=REGION] [--target-database-version=TARGET_DATABASE_VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql blue-green-deployments delete

```text
NAME
    gcloud alpha sql blue-green-deployments delete - deletes a Cloud SQL
        blue-green deployment

SYNOPSIS
    gcloud alpha sql blue-green-deployments delete DEPLOYMENT [--async]
        [--delete-old-source] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql blue-green-deployments describe

```text
NAME
    gcloud alpha sql blue-green-deployments describe - retrieves information
        about a Cloud SQL blue-green deployment

SYNOPSIS
    gcloud alpha sql blue-green-deployments describe DEPLOYMENT
        [--region=REGION] [--show-config-diff] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql blue-green-deployments list

```text
NAME
    gcloud alpha sql blue-green-deployments list - lists Cloud SQL blue-green
        deployments

SYNOPSIS
    gcloud alpha sql blue-green-deployments list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql blue-green-deployments switchover

```text
NAME
    gcloud alpha sql blue-green-deployments switchover - performs switchover
        for a Cloud SQL blue-green deployment

SYNOPSIS
    gcloud alpha sql blue-green-deployments switchover DEPLOYMENT [--async]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql blue-green-deployments create` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | The ID of the blue-green deployment. |
| `gcloud sql blue-green-deployments create` | `--source-instance=SOURCE_INSTANCE` | REQUIRED FLAGS | Cloud SQL instance to be used as source for the blue-green deployment. |
| `gcloud sql blue-green-deployments create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql blue-green-deployments create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | User-provided description for the blue-green deployment. |
| `gcloud sql blue-green-deployments create` | `--region=REGION` | OPTIONAL FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud sql blue-green-deployments create` | `--target-database-version=TARGET_DATABASE_VERSION` | OPTIONAL FLAGS | Database version for the target instance, for major version upgrade. |
| `gcloud sql blue-green-deployments delete` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | The ID of the blue-green deployment. |
| `gcloud sql blue-green-deployments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql blue-green-deployments delete` | `--delete-old-source` | FLAGS | Delete the old source instance. |
| `gcloud sql blue-green-deployments delete` | `--region=REGION` | FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud sql blue-green-deployments describe` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | The ID of the blue-green deployment. |
| `gcloud sql blue-green-deployments describe` | `--region=REGION` | FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud sql blue-green-deployments describe` | `--show-config-diff` | FLAGS | Show the configuration difference between source and target instances. |
| `gcloud sql blue-green-deployments list` | `--region=REGION` | FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud sql blue-green-deployments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud sql blue-green-deployments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud sql blue-green-deployments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud sql blue-green-deployments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud sql blue-green-deployments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud sql blue-green-deployments switchover` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | The ID of the blue-green deployment. |
| `gcloud sql blue-green-deployments switchover` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql blue-green-deployments switchover` | `--region=REGION` | FLAGS | Regional location (e.g. asia-east1, us-east1). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `switchover` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DEPLOYMENT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/blue-green-deployments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
