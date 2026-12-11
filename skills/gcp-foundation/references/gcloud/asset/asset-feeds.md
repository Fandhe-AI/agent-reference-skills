---
source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/feeds
---

# gcloud asset feeds

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud asset feeds create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset feeds create - create a Cloud Asset Inventory Feed

SYNOPSIS
    gcloud asset feeds create FEED_ID --pubsub-topic=PUBSUB_TOPIC
        (--asset-names=[ASSET_NAMES,...] --asset-types=[ASSET_TYPES,...]
          --relationship-types=[RELATIONSHIP_TYPES,...])
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID)
        [--condition-description=CONDITION_DESCRIPTION]
        [--condition-expression=CONDITION_EXPRESSION]
        [--condition-title=CONDITION_TITLE] [--content-type=CONTENT_TYPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Cloud Asset Inventory Feed for updates on assets.

EXAMPLES
    To create a new feed 'feed1' in project 'PROJECT_ID' which alerts on compute disks
    and network resources types, run:

        $ gcloud asset feeds create feed1 --project=PROJECT_ID \
            --asset-types=compute.googleapis.com/Network,compute.googleapis.com/Disk --content-type=resource \
            --pubsub-topic=projects/PROJECT_ID/topics/feed-topic

POSITIONAL ARGUMENTS
     FEED_ID
        Asset feed identifier being created, it must be unique under the
        specified parent resource project/folder/organization.

REQUIRED FLAGS
     --pubsub-topic=PUBSUB_TOPIC
        Name of the Cloud Pub/Sub topic to publish to, of the form
        projects/PROJECT_ID/topics/TOPIC_ID. You can list existing topics with
        gcloud pubsub topics list --format="text(name)"

     At least one of these must be specified:

       --asset-names=[ASSET_NAMES,...]
          A comma-separated list of the full names of the assets to receive
          updates. For example:
          //compute.googleapis.com/projects/my_project_123/zones/zone1/instances/instance1.
          For more information, see:
          https://cloud.google.com/apis/design/resource_names#full_resource_name

       --asset-types=[ASSET_TYPES,...]
          A comma-separated list of types of the assets types to receive
          updates. For example:
          compute.googleapis.com/Disk,compute.googleapis.com/Network. Regular
          expressions (https://github.com/google/re2/wiki/Syntax) are also
          supported. For more information, see:
          https://cloud.google.com/resource-manager/docs/cloud-asset-inventory/overview

       --relationship-types=[RELATIONSHIP_TYPES,...]
          A comma-separated list of the relationship types (i.e.,
          "INSTANCE_TO_INSTANCEGROUP") to receive updates. This argument will
          only be honoured if content_type=RELATIONSHIP.See
          http://cloud.google.com/asset-inventory/docs/supported-asset-types
          for supported relationship types.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the feed.

       --organization=ORGANIZATION_ID
          Organization of the feed.

       --project=PROJECT_ID
          project of the feed.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

OPTIONAL FLAGS
     --condition-description=CONDITION_DESCRIPTION
        Description of the feed condition. For reference only.

     --condition-expression=CONDITION_EXPRESSION
        Feed condition expression. If not specified, no condition will be
        applied to feed. For more information, see:
        https://cloud.google.com/asset-inventory/docs/monitoring-asset-changes#feed_with_condition

     --condition-title=CONDITION_TITLE
        Title of the feed condition. For reference only.

     --content-type=CONTENT_TYPE
        Asset content type. If not specified, no content but the asset name and
        type will be returned in the feed. For more information, see
        https://cloud.google.com/resource-manager/docs/cloud-asset-inventory/overview#asset_content_type.
        CONTENT_TYPE must be one of: resource, iam-policy, org-policy,
        access-policy, os-inventory, relationship.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset feeds create

        $ gcloud beta asset feeds create
```

### gcloud asset feeds delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset feeds delete - delete a Cloud Asset Inventory Feed

SYNOPSIS
    gcloud asset feeds delete FEED_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Cloud Asset Inventory Feed.

EXAMPLES
    To delete a feed 'feed1' in project 'PROJECT_ID', run:

        $ gcloud asset feeds delete feed1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FEED_ID
        Asset feed identifier to delete.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the feed.

       --organization=ORGANIZATION_ID
          Organization of the feed.

       --project=PROJECT_ID
          project of the feed.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset feeds delete

        $ gcloud beta asset feeds delete
```

### gcloud asset feeds describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset feeds describe - describe a Cloud Asset Inventory Feed

SYNOPSIS
    gcloud asset feeds describe FEED_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Cloud Asset Inventory Feed.

EXAMPLES
    To describe a feed 'feed1' in project 'PROJECT_ID', run:

        $ gcloud asset feeds describe feed1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FEED_ID
        Asset feed identifier to describe.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the feed.

       --organization=ORGANIZATION_ID
          Organization of the feed.

       --project=PROJECT_ID
          project of the feed.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset feeds describe

        $ gcloud beta asset feeds describe
```

### gcloud asset feeds list

```text
NAME
    gcloud asset feeds list - list Cloud Asset Inventory Feeds

SYNOPSIS
    gcloud asset feeds list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Cloud Asset Inventory Feeds under a parent resource.

EXAMPLES
    To list feeds in organization 'org1', run:

        $ gcloud asset feeds list --organization=org1

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the feed.

       --organization=ORGANIZATION_ID
          Organization of the feed.

       --project=PROJECT_ID
          project of the feed.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset feeds list

        $ gcloud beta asset feeds list
```

### gcloud asset feeds update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset feeds update - update an existing Cloud Asset Inventory Feed

SYNOPSIS
    gcloud asset feeds update FEED_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--pubsub-topic=PUBSUB_TOPIC]
        [--add-asset-names=[ASSET-NAMES,...] | --clear-asset-names
          | --remove-asset-names=[ASSET-NAMES,...]]
        [--add-asset-types=[ASSET-TYPES,...] | --clear-asset-types
          | --remove-asset-types=[ASSET-TYPES,...]]
        [--add-relationship-types=[RELATIONSHIP-TYPES,...]
          | --clear-relationship-types
          | --remove-relationship-types=[RELATIONSHIP-TYPES,...]]
        [--clear-condition-description
          | --condition-description=CONDITION_DESCRIPTION]
        [--clear-condition-expression
          | --condition-expression=CONDITION_EXPRESSION]
        [--clear-condition-title | --condition-title=CONDITION_TITLE]
        [--clear-content-type | --content-type=CONTENT_TYPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing Cloud Asset Inventory Feed.

EXAMPLES
    To add an asset-type to an existing feed, run:

        $ gcloud asset feeds update feed1 --project=PROJECT_ID \
            --add-asset-types=pubsub.googleapis.com/Topic

POSITIONAL ARGUMENTS
     FEED_ID
        Identifier of the asset feed to update, which must be unique in its
        parent resource. Parent resource can be a project, folder, or an
        organization.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the feed.

       --organization=ORGANIZATION_ID
          Organization of the feed.

       --project=PROJECT_ID
          project of the feed.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

OPTIONAL FLAGS
     --pubsub-topic=PUBSUB_TOPIC
        Name of the Cloud Pub/Sub topic to publish to, of the form
        projects/PROJECT_ID/topics/TOPIC_ID. You can list existing topics with
        gcloud pubsub topics list --format="text(name)"

     These flags modify the member assetNames of this Feed. See
     https://cloud.google.com/apis/design/resource_names#full_resource_name for
     more information.

     At most one of these can be specified:

       --add-asset-names=[ASSET-NAMES,...]
          Append the given values to the current assetNames.

       --clear-asset-names
          Empty the current assetNames.

       --remove-asset-names=[ASSET-NAMES,...]
          Remove the given values from the current assetNames.

     These flags modify the member assetTypes of this Feed. See
     https://cloud.google.com/resource-manager/docs/cloud-asset-inventory/overview
     for all supported asset types.

     At most one of these can be specified:

       --add-asset-types=[ASSET-TYPES,...]
          Append the given values to the current assetTypes.

       --clear-asset-types
          Empty the current assetTypes.

       --remove-asset-types=[ASSET-TYPES,...]
          Remove the given values from the current assetTypes.

     These flags modify the member relationshipTypes of this Feed. See
     https://cloud.google.com/resource-manager/docs/cloud-asset-inventory/overview
     for all supported relationship types.

     At most one of these can be specified:

       --add-relationship-types=[RELATIONSHIP-TYPES,...]
          Append the given values to the current relationshipTypes.

       --clear-relationship-types
          Empty the current relationshipTypes.

       --remove-relationship-types=[RELATIONSHIP-TYPES,...]
          Remove the given values from the current relationshipTypes.

     At most one of these can be specified:

       --clear-condition-description
          Clear any existing condition description setting on the feed.
          Condition description will be empty.

       --condition-description=CONDITION_DESCRIPTION
          Condition description to overwrite the existing one.

     At most one of these can be specified:

       --clear-condition-expression
          Clear any existing condition expression setting on the feed. No
          condition will be applied to feed.

       --condition-expression=CONDITION_EXPRESSION
          Condition expression to overwrite the existing one. For more
          information, see:
          https://cloud.google.com/asset-inventory/docs/monitoring-asset-changes#feed_with_condition

     At most one of these can be specified:

       --clear-condition-title
          Clear any existing condition title setting on the feed. Condition
          title will be empty.

       --condition-title=CONDITION_TITLE
          Condition title to overwrite the existing one.

     At most one of these can be specified:

       --clear-content-type
          Clear any existing content type setting on the feed. Content type
          will be unspecified, no content but the asset name and type will be
          returned in the feed.

       --content-type=CONTENT_TYPE
          Asset content type to overwrite the existing one. For more
          information, see:
          https://cloud.google.com/resource-manager/docs/cloud-asset-inventory/overview#asset_content_type.
          CONTENT_TYPE must be one of: resource, iam-policy, org-policy,
          access-policy, os-inventory, relationship.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset feeds update

        $ gcloud beta asset feeds update
```

### gcloud beta asset feeds create

```text
NAME
    gcloud beta asset feeds create - create a Cloud Asset Inventory Feed

SYNOPSIS
    gcloud beta asset feeds create FEED_ID --pubsub-topic=PUBSUB_TOPIC
        (--asset-names=[ASSET_NAMES,...] --asset-types=[ASSET_TYPES,...]
          --relationship-types=[RELATIONSHIP_TYPES,...])
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID)
        [--condition-description=CONDITION_DESCRIPTION]
        [--condition-expression=CONDITION_EXPRESSION]
        [--condition-title=CONDITION_TITLE] [--content-type=CONTENT_TYPE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta asset feeds delete

```text
NAME
    gcloud beta asset feeds delete - delete a Cloud Asset Inventory Feed

SYNOPSIS
    gcloud beta asset feeds delete FEED_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta asset feeds describe

```text
NAME
    gcloud beta asset feeds describe - describe a Cloud Asset Inventory Feed

SYNOPSIS
    gcloud beta asset feeds describe FEED_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta asset feeds list

```text
NAME
    gcloud beta asset feeds list - list Cloud Asset Inventory Feeds

SYNOPSIS
    gcloud beta asset feeds list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta asset feeds update

```text
NAME
    gcloud beta asset feeds update - update an existing Cloud Asset Inventory
        Feed

SYNOPSIS
    gcloud beta asset feeds update FEED_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--pubsub-topic=PUBSUB_TOPIC]
        [--add-asset-names=[ASSET-NAMES,...] | --clear-asset-names
          | --remove-asset-names=[ASSET-NAMES,...]]
        [--add-asset-types=[ASSET-TYPES,...] | --clear-asset-types
          | --remove-asset-types=[ASSET-TYPES,...]]
        [--add-relationship-types=[RELATIONSHIP-TYPES,...]
          | --clear-relationship-types
          | --remove-relationship-types=[RELATIONSHIP-TYPES,...]]
        [--clear-condition-description
          | --condition-description=CONDITION_DESCRIPTION]
        [--clear-condition-expression
          | --condition-expression=CONDITION_EXPRESSION]
        [--clear-condition-title | --condition-title=CONDITION_TITLE]
        [--clear-content-type | --content-type=CONTENT_TYPE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset feeds create

```text
NAME
    gcloud alpha asset feeds create - create a Cloud Asset Inventory Feed

SYNOPSIS
    gcloud alpha asset feeds create FEED_ID --pubsub-topic=PUBSUB_TOPIC
        (--asset-names=[ASSET_NAMES,...] --asset-types=[ASSET_TYPES,...]
          --relationship-types=[RELATIONSHIP_TYPES,...])
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID)
        [--condition-description=CONDITION_DESCRIPTION]
        [--condition-expression=CONDITION_EXPRESSION]
        [--condition-title=CONDITION_TITLE] [--content-type=CONTENT_TYPE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset feeds delete

```text
NAME
    gcloud alpha asset feeds delete - delete a Cloud Asset Inventory Feed

SYNOPSIS
    gcloud alpha asset feeds delete FEED_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset feeds describe

```text
NAME
    gcloud alpha asset feeds describe - describe a Cloud Asset Inventory Feed

SYNOPSIS
    gcloud alpha asset feeds describe FEED_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset feeds list

```text
NAME
    gcloud alpha asset feeds list - list Cloud Asset Inventory Feeds

SYNOPSIS
    gcloud alpha asset feeds list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset feeds update

```text
NAME
    gcloud alpha asset feeds update - update an existing Cloud Asset Inventory
        Feed

SYNOPSIS
    gcloud alpha asset feeds update FEED_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--pubsub-topic=PUBSUB_TOPIC]
        [--add-asset-names=[ASSET-NAMES,...] | --clear-asset-names
          | --remove-asset-names=[ASSET-NAMES,...]]
        [--add-asset-types=[ASSET-TYPES,...] | --clear-asset-types
          | --remove-asset-types=[ASSET-TYPES,...]]
        [--add-relationship-types=[RELATIONSHIP-TYPES,...]
          | --clear-relationship-types
          | --remove-relationship-types=[RELATIONSHIP-TYPES,...]]
        [--clear-condition-description
          | --condition-description=CONDITION_DESCRIPTION]
        [--clear-condition-expression
          | --condition-expression=CONDITION_EXPRESSION]
        [--clear-condition-title | --condition-title=CONDITION_TITLE]
        [--clear-content-type | --content-type=CONTENT_TYPE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud asset feeds create` | `FEED_ID` | POSITIONAL ARGUMENTS | Asset feed identifier being created, it must be unique under the specified parent resource project/folder/organization. |
| `gcloud asset feeds create` | `--pubsub-topic=PUBSUB_TOPIC` | REQUIRED FLAGS | Name of the Cloud Pub/Sub topic to publish to, of the form projects/PROJECT\_ID/topics/TOPIC\_ID. |
| `gcloud asset feeds create` | `--asset-names=[ASSET_NAMES,...]` | REQUIRED FLAGS | A comma-separated list of the full names of the assets to receive updates. |
| `gcloud asset feeds create` | `--asset-types=[ASSET_TYPES,...]` | REQUIRED FLAGS | A comma-separated list of types of the assets types to receive updates. |
| `gcloud asset feeds create` | `--relationship-types=[RELATIONSHIP_TYPES,...]` | REQUIRED FLAGS | A comma-separated list of the relationship types (i.e., "INSTANCE\_TO\_INSTANCEGROUP") to receive updates. |
| `gcloud asset feeds create` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the feed. |
| `gcloud asset feeds create` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the feed. |
| `gcloud asset feeds create` | `--project=PROJECT_ID` | REQUIRED FLAGS | project of the feed. |
| `gcloud asset feeds create` | `--condition-description=CONDITION_DESCRIPTION` | OPTIONAL FLAGS | Description of the feed condition. |
| `gcloud asset feeds create` | `--condition-expression=CONDITION_EXPRESSION` | OPTIONAL FLAGS | Feed condition expression. |
| `gcloud asset feeds create` | `--condition-title=CONDITION_TITLE` | OPTIONAL FLAGS | Title of the feed condition. |
| `gcloud asset feeds create` | `--content-type=CONTENT_TYPE` | OPTIONAL FLAGS | Asset content type. |
| `gcloud asset feeds delete` | `FEED_ID` | POSITIONAL ARGUMENTS | Asset feed identifier to delete. |
| `gcloud asset feeds delete` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the feed. |
| `gcloud asset feeds delete` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the feed. |
| `gcloud asset feeds delete` | `--project=PROJECT_ID` | REQUIRED FLAGS | project of the feed. |
| `gcloud asset feeds describe` | `FEED_ID` | POSITIONAL ARGUMENTS | Asset feed identifier to describe. |
| `gcloud asset feeds describe` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the feed. |
| `gcloud asset feeds describe` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the feed. |
| `gcloud asset feeds describe` | `--project=PROJECT_ID` | REQUIRED FLAGS | project of the feed. |
| `gcloud asset feeds list` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the feed. |
| `gcloud asset feeds list` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the feed. |
| `gcloud asset feeds list` | `--project=PROJECT_ID` | REQUIRED FLAGS | project of the feed. |
| `gcloud asset feeds update` | `FEED_ID` | POSITIONAL ARGUMENTS | Identifier of the asset feed to update, which must be unique in its parent resource. |
| `gcloud asset feeds update` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the feed. |
| `gcloud asset feeds update` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the feed. |
| `gcloud asset feeds update` | `--project=PROJECT_ID` | REQUIRED FLAGS | project of the feed. |
| `gcloud asset feeds update` | `--pubsub-topic=PUBSUB_TOPIC` | OPTIONAL FLAGS | Name of the Cloud Pub/Sub topic to publish to, of the form projects/PROJECT\_ID/topics/TOPIC\_ID. |
| `gcloud asset feeds update` | `--add-asset-names=[ASSET-NAMES,...]` | OPTIONAL FLAGS | Append the given values to the current assetNames. |
| `gcloud asset feeds update` | `--clear-asset-names` | OPTIONAL FLAGS | Empty the current assetNames. |
| `gcloud asset feeds update` | `--remove-asset-names=[ASSET-NAMES,...]` | OPTIONAL FLAGS | Remove the given values from the current assetNames. |
| `gcloud asset feeds update` | `--add-asset-types=[ASSET-TYPES,...]` | OPTIONAL FLAGS | Append the given values to the current assetTypes. |
| `gcloud asset feeds update` | `--clear-asset-types` | OPTIONAL FLAGS | Empty the current assetTypes. |
| `gcloud asset feeds update` | `--remove-asset-types=[ASSET-TYPES,...]` | OPTIONAL FLAGS | Remove the given values from the current assetTypes. |
| `gcloud asset feeds update` | `--add-relationship-types=[RELATIONSHIP-TYPES,...]` | OPTIONAL FLAGS | Append the given values to the current relationshipTypes. |
| `gcloud asset feeds update` | `--clear-relationship-types` | OPTIONAL FLAGS | Empty the current relationshipTypes. |
| `gcloud asset feeds update` | `--remove-relationship-types=[RELATIONSHIP-TYPES,...]` | OPTIONAL FLAGS | Remove the given values from the current relationshipTypes. |
| `gcloud asset feeds update` | `--clear-condition-description` | OPTIONAL FLAGS | Clear any existing condition description setting on the feed. |
| `gcloud asset feeds update` | `--condition-description=CONDITION_DESCRIPTION` | OPTIONAL FLAGS | Condition description to overwrite the existing one. |
| `gcloud asset feeds update` | `--clear-condition-expression` | OPTIONAL FLAGS | Clear any existing condition expression setting on the feed. |
| `gcloud asset feeds update` | `--condition-expression=CONDITION_EXPRESSION` | OPTIONAL FLAGS | Condition expression to overwrite the existing one. |
| `gcloud asset feeds update` | `--clear-condition-title` | OPTIONAL FLAGS | Clear any existing condition title setting on the feed. |
| `gcloud asset feeds update` | `--condition-title=CONDITION_TITLE` | OPTIONAL FLAGS | Condition title to overwrite the existing one. |
| `gcloud asset feeds update` | `--clear-content-type` | OPTIONAL FLAGS | Clear any existing content type setting on the feed. |
| `gcloud asset feeds update` | `--content-type=CONTENT_TYPE` | OPTIONAL FLAGS | Asset content type to overwrite the existing one. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/feeds (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
