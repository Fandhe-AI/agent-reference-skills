---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/data-products/data-assets
---

# gcloud dataplex data-products data-assets

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex data-products data-assets create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex data-products data-assets create - create a Dataplex data
        asset resource

SYNOPSIS
    gcloud dataplex data-products data-assets create
        (DATA_ASSET : --data-product=DATA_PRODUCT --location=LOCATION)
        --resource=RESOURCE [--access-groups=ACCESS_GROUPS] [--async]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Dataplex data asset resource.

EXAMPLES
    To create a Dataplex data asset test-da in data product test-dp in location
    us-central1 with resource
    "//SERVICE_NAME/projects/MY_PROJECT/datasets/MY_DATASET/tables/MY_TABLE",
    run:

        $ gcloud dataplex data-products data-assets create test-da \
          --data-product=test-dp --location=us-central1 \
          --resource=//SERVICE_NAME/projects/MY_PROJECT/datasets/MY_DATASET/tables/MY_TABLE \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Data asset resource - Arguments and flags that specify the Dataplex Data
     Asset you want to create. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument data_asset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATA_ASSET
          ID of the data asset or fully qualified identifier for the data
          asset.

          To set the data_asset attribute:
          + provide the argument data_asset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --data-product=DATA_PRODUCT
          Identifier of the Dataplex Data Product resource.

          To set the data-product attribute:
          + provide the argument data_asset on the command line with a fully
            specified name;
          + provide the argument --data-product on the command line.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument data_asset on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

REQUIRED FLAGS
     --resource=RESOURCE
        Full resource name of the cloud resource represented by the data asset.

OPTIONAL FLAGS
     --access-groups=ACCESS_GROUPS
        Access groups configurations for this data asset. Each access group
        config should be a JSON string. Expected schema: { "id": "group-id",
        "iam_roles": ["role-1", "role-2"] }

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex data-products data-assets create
```

### gcloud dataplex data-products data-assets delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex data-products data-assets delete - delete a Dataplex data
        asset resource

SYNOPSIS
    gcloud dataplex data-products data-assets delete
        (DATA_ASSET : --data-product=DATA_PRODUCT --location=LOCATION)
        [--async] [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Dataplex data asset resource.

EXAMPLES
    To delete a Dataplex data asset test-da in data product test-dp in location
    us-central1, run:

        $ gcloud dataplex data-products data-assets delete test-da \
          --data-product=test-dp --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Data asset resource - Arguments and flags that specify the Dataplex Data
     Asset you want to delete. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument data_asset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATA_ASSET
          ID of the data asset or fully qualified identifier for the data
          asset.

          To set the data_asset attribute:
          + provide the argument data_asset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --data-product=DATA_PRODUCT
          Identifier of the Dataplex Data Product resource.

          To set the data-product attribute:
          + provide the argument data_asset on the command line with a fully
            specified name;
          + provide the argument --data-product on the command line.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument data_asset on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --etag=ETAG
        Etag of the data asset to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex data-products data-assets delete
```

### gcloud dataplex data-products data-assets describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex data-products data-assets describe - describe a Dataplex
        data asset resource

SYNOPSIS
    gcloud dataplex data-products data-assets describe
        (DATA_ASSET : --data-product=DATA_PRODUCT --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Dataplex data asset resource.

EXAMPLES
    To describe a Dataplex data asset test-da in data product test-dp in
    location us-central1, run:

        $ gcloud dataplex data-products data-assets describe test-da \
          --data-product=test-dp --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Data asset resource - Arguments and flags that specify the Dataplex Data
     Asset you want to describe. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument data_asset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATA_ASSET
          ID of the data asset or fully qualified identifier for the data
          asset.

          To set the data_asset attribute:
          + provide the argument data_asset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --data-product=DATA_PRODUCT
          Identifier of the Dataplex Data Product resource.

          To set the data-product attribute:
          + provide the argument data_asset on the command line with a fully
            specified name;
          + provide the argument --data-product on the command line.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument data_asset on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex data-products data-assets describe
```

### gcloud dataplex data-products data-assets list

```text
NAME
    gcloud dataplex data-products data-assets list - list Dataplex data asset
        resources

SYNOPSIS
    gcloud dataplex data-products data-assets list
        (--data-product=DATA_PRODUCT : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Dataplex data asset resources.

EXAMPLES
    To list Dataplex data assets in data product test-dp in location
    us-central1, run:

        $ gcloud dataplex data-products data-assets list \
          --data-product=test-dp --location=us-central1

REQUIRED FLAGS
     Data product resource - Arguments and flags that specify the parent
     Dataplex Data Product to list Data Assets under. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --data-product on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --data-product=DATA_PRODUCT
          ID of the data product or fully qualified identifier for the data
          product.

          To set the data-product attribute:
          + provide the argument --data-product on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument --data-product on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex data-products data-assets list
```

### gcloud dataplex data-products data-assets update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`DATA_ASSET_ID --data-product=DATA_PRODUCT --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex data-products data-assets update - update a Dataplex data
        asset resource

SYNOPSIS
    gcloud dataplex data-products data-assets update
        (DATA_ASSET : --data-product=DATA_PRODUCT --location=LOCATION)
        [--access-groups=ACCESS_GROUPS] [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Dataplex data asset resource.

EXAMPLES
    To update labels on a Dataplex data asset test-da in data product test-dp
    in location us-central1, run:

        $ gcloud dataplex data-products data-assets update test-da \
          --data-product=test-dp --location=us-central1 \
          --update-labels=k1=v1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Data asset resource - Arguments and flags that specify the Dataplex Data
     Asset you want to update. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument data_asset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATA_ASSET
          ID of the data asset or fully qualified identifier for the data
          asset.

          To set the data_asset attribute:
          + provide the argument data_asset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --data-product=DATA_PRODUCT
          Identifier of the Dataplex Data Product resource.

          To set the data-product attribute:
          + provide the argument data_asset on the command line with a fully
            specified name;
          + provide the argument --data-product on the command line.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument data_asset on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
     --access-groups=ACCESS_GROUPS
        New access groups configurations for this data asset. This will replace
        the existing configurations. Each access group config should be a JSON
        string. Expected schema: { "id": "group-id", "iam_roles": ["role-1",
        "role-2"] }

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud dataplex data-products data-assets update DATA_ASSET_ID --data-product=DATA_PRODUCT --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud dataplex data-products data-assets update DATA_ASSET_ID --data-product=DATA_PRODUCT --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex data-products data-assets update
```

### gcloud alpha dataplex data-products data-assets create

```text
NAME
    gcloud alpha dataplex data-products data-assets create - create a Dataplex
        data asset resource

SYNOPSIS
    gcloud alpha dataplex data-products data-assets create
        (DATA_ASSET : --data-product=DATA_PRODUCT --location=LOCATION)
        --resource=RESOURCE [--access-groups=ACCESS_GROUPS] [--async]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex data-products data-assets delete

```text
NAME
    gcloud alpha dataplex data-products data-assets delete - delete a Dataplex
        data asset resource

SYNOPSIS
    gcloud alpha dataplex data-products data-assets delete
        (DATA_ASSET : --data-product=DATA_PRODUCT --location=LOCATION)
        [--async] [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex data-products data-assets describe

```text
NAME
    gcloud alpha dataplex data-products data-assets describe - describe a
        Dataplex data asset resource

SYNOPSIS
    gcloud alpha dataplex data-products data-assets describe
        (DATA_ASSET : --data-product=DATA_PRODUCT --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex data-products data-assets list

```text
NAME
    gcloud alpha dataplex data-products data-assets list - list Dataplex data
        asset resources

SYNOPSIS
    gcloud alpha dataplex data-products data-assets list
        (--data-product=DATA_PRODUCT : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex data-products data-assets update

```text
NAME
    gcloud alpha dataplex data-products data-assets update - update a Dataplex
        data asset resource

SYNOPSIS
    gcloud alpha dataplex data-products data-assets update
        (DATA_ASSET : --data-product=DATA_PRODUCT --location=LOCATION)
        [--access-groups=ACCESS_GROUPS] [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex data-products data-assets create` | `DATA_ASSET` | POSITIONAL ARGUMENTS | ID of the data asset or fully qualified identifier for the data asset. |
| `gcloud dataplex data-products data-assets create` | `--data-product=DATA_PRODUCT` | POSITIONAL ARGUMENTS | Identifier of the Dataplex Data Product resource. |
| `gcloud dataplex data-products data-assets create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex data-products data-assets create` | `--resource=RESOURCE` | REQUIRED FLAGS | Full resource name of the cloud resource represented by the data asset. |
| `gcloud dataplex data-products data-assets create` | `--access-groups=ACCESS_GROUPS` | OPTIONAL FLAGS | Access groups configurations for this data asset. |
| `gcloud dataplex data-products data-assets create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex data-products data-assets create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex data-products data-assets delete` | `DATA_ASSET` | POSITIONAL ARGUMENTS | ID of the data asset or fully qualified identifier for the data asset. |
| `gcloud dataplex data-products data-assets delete` | `--data-product=DATA_PRODUCT` | POSITIONAL ARGUMENTS | Identifier of the Dataplex Data Product resource. |
| `gcloud dataplex data-products data-assets delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex data-products data-assets delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex data-products data-assets delete` | `--etag=ETAG` | FLAGS | Etag of the data asset to delete. |
| `gcloud dataplex data-products data-assets describe` | `DATA_ASSET` | POSITIONAL ARGUMENTS | ID of the data asset or fully qualified identifier for the data asset. |
| `gcloud dataplex data-products data-assets describe` | `--data-product=DATA_PRODUCT` | POSITIONAL ARGUMENTS | Identifier of the Dataplex Data Product resource. |
| `gcloud dataplex data-products data-assets describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex data-products data-assets list` | `--data-product=DATA_PRODUCT` | REQUIRED FLAGS | ID of the data product or fully qualified identifier for the data product. |
| `gcloud dataplex data-products data-assets list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the Dataplex resource. |
| `gcloud dataplex data-products data-assets list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataplex data-products data-assets list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataplex data-products data-assets list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dataplex data-products data-assets list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataplex data-products data-assets list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud dataplex data-products data-assets update` | `DATA_ASSET` | POSITIONAL ARGUMENTS | ID of the data asset or fully qualified identifier for the data asset. |
| `gcloud dataplex data-products data-assets update` | `--data-product=DATA_PRODUCT` | POSITIONAL ARGUMENTS | Identifier of the Dataplex Data Product resource. |
| `gcloud dataplex data-products data-assets update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex data-products data-assets update` | `--access-groups=ACCESS_GROUPS` | FLAGS | New access groups configurations for this data asset. |
| `gcloud dataplex data-products data-assets update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex data-products data-assets update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud dataplex data-products data-assets update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud dataplex data-products data-assets update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud dataplex data-products data-assets update` (added: `DATA_ASSET_ID --data-product=DATA_PRODUCT --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/data-products/data-assets (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
