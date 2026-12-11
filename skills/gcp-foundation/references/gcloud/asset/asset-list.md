---
source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/list
---

# gcloud asset list

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud asset list

```text
NAME
    gcloud asset list - list the Cloud assets

SYNOPSIS
    gcloud asset list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--asset-types=[ASSET_TYPES,...]]
        [--content-type=CONTENT_TYPE]
        [--relationship-types=[RELATIONSHIP_TYPES,...]]
        [--snapshot-time=SNAPSHOT_TIME] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the Cloud assets. Note that to list a project different from the
    project you want to bill, you can use --billing-project or authenticate
    with a service account. See
    https://cloud.google.com/resource-manager/docs/cloud-asset-inventory/gcloud-asset
    for examples of using a service account.

EXAMPLES
    To list a snapshot of assets of type 'compute.googleapis.com/Disk' in
    project 'test-project' at '2019-03-05T00:00:00Z', run:

        $ gcloud asset list --project='test-project' \
            --asset-types='compute.googleapis.com/Disk' \
            --snapshot-time='2019-03-05T00:00:00Z'

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          The ID of the folder which is the root asset.

       --organization=ORGANIZATION_ID
          The ID of the organization which is the root asset.

       --project=PROJECT_ID
          The project which is the root asset.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

FLAGS
     --asset-types=[ASSET_TYPES,...]
        A list of asset types (i.e., "compute.googleapis.com/Disk") to take a
        snapshot. If specified and non-empty, only assets matching the
        specified types will be returned. See
        http://cloud.google.com/asset-inventory/docs/supported-asset-types for
        supported asset types.

     --content-type=CONTENT_TYPE
        Asset content type. If not specified, no content but the asset name and
        type will be returned in the feed. For more information, see
        https://cloud.google.com/asset-inventory/docs/reference/rest/v1/feeds#ContentType.
        CONTENT_TYPE must be one of: resource, iam-policy, org-policy,
        access-policy, os-inventory, relationship.

     --relationship-types=[RELATIONSHIP_TYPES,...]
        A list of relationship types (i.e., "INSTANCE_TO_INSTANCEGROUP") to
        take a snapshot. This argument will only be honoured if
        content_type=RELATIONSHIP. If specified and non-empty, only
        relationships matching the specified types will be returned. See
        http://cloud.google.com/asset-inventory/docs/supported-asset-types for
        supported relationship types.

     --snapshot-time=SNAPSHOT_TIME
        Timestamp to take a snapshot on assets. This can only be a current or
        past time. If not specified, the current time will be used. Due to
        delays in resource data collection and indexing, there is a volatile
        window during which running the same query at different times may
        return different results. See $ gcloud topic datetimes for information
        on time formats.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset list

        $ gcloud beta asset list
```

### gcloud beta asset list

```text
NAME
    gcloud beta asset list - list the Cloud assets

SYNOPSIS
    gcloud beta asset list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--asset-types=[ASSET_TYPES,...]]
        [--content-type=CONTENT_TYPE]
        [--relationship-types=[RELATIONSHIP_TYPES,...]]
        [--snapshot-time=SNAPSHOT_TIME] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset list

```text
NAME
    gcloud alpha asset list - list the Cloud assets

SYNOPSIS
    gcloud alpha asset list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--asset-types=[ASSET_TYPES,...]]
        [--content-type=CONTENT_TYPE]
        [--relationship-types=[RELATIONSHIP_TYPES,...]]
        [--snapshot-time=SNAPSHOT_TIME] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud asset list` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The ID of the folder which is the root asset. |
| `gcloud asset list` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The ID of the organization which is the root asset. |
| `gcloud asset list` | `--project=PROJECT_ID` | REQUIRED FLAGS | The project which is the root asset. |
| `gcloud asset list` | `--asset-types=[ASSET_TYPES,...]` | FLAGS | A list of asset types (i.e., "compute.googleapis.com/Disk") to take a snapshot. |
| `gcloud asset list` | `--content-type=CONTENT_TYPE` | FLAGS | Asset content type. |
| `gcloud asset list` | `--relationship-types=[RELATIONSHIP_TYPES,...]` | FLAGS | A list of relationship types (i.e., "INSTANCE\_TO\_INSTANCEGROUP") to take a snapshot. |
| `gcloud asset list` | `--snapshot-time=SNAPSHOT_TIME` | FLAGS | Timestamp to take a snapshot on assets. |
| `gcloud asset list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud asset list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud asset list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud asset list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/list (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
