---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/vision/product-search/products
---

# gcloud ml vision product-search products

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta ml vision product-search products create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search products create - create a product

SYNOPSIS
    gcloud beta ml vision product-search products create
        (PRODUCT : --location=LOCATION) --category=CATEGORY
        --display-name=DISPLAY_NAME [--description=DESCRIPTION]
        [--product-labels=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a product 'my-product' in 'us-east1' with category of 'toys' and
    display name of 'favorite product', run:

        $ gcloud beta ml vision product-search products create my-product \
            --location=us-east1 --category=toys \
            --display-name='favorite product' \
            --project=PROJECT_ID
```

### gcloud beta ml vision product-search products delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search products delete - delete a product

SYNOPSIS
    gcloud beta ml vision product-search products delete
        (PRODUCT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete product 'PRODUCT_ID' in location 'us-east1', run:

        $ gcloud beta ml vision product-search products delete PRODUCT_ID \
            --location=us-east1 \
            --project=PROJECT_ID
```

### gcloud beta ml vision product-search products describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search products describe - describe a product

SYNOPSIS
    gcloud beta ml vision product-search products describe
        (PRODUCT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe product 'PRODUCT_ID' in location 'us-east1', run:

        $ gcloud beta ml vision product-search products describe \
            PRODUCT_ID --location=us-east1 \
            --project=PROJECT_ID
```

### gcloud beta ml vision product-search products list

```text
NAME
    gcloud beta ml vision product-search products list - list all products in a
        location

SYNOPSIS
    gcloud beta ml vision product-search products list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list products in location 'us-east1', run:

        $ gcloud beta ml vision product-search products list \
            --location=us-east1
```

### gcloud beta ml vision product-search products update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search products update - update a product

SYNOPSIS
    gcloud beta ml vision product-search products update
        (PRODUCT : --location=LOCATION) [--add-product-labels=[KEY=VALUE,...]]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--clear-product-labels | --remove-product-labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To change the display name to 'new-display--name', and description to
    'new-description' of product 'PRODUCT_ID' in location 'us-east1', run:

        $ gcloud beta ml vision product-search products update PRODUCT_ID \
            --location=us-east1 --display-name='new-display-name' \
            --description='new-description' \
            --project=PROJECT_ID

    To add labels 'color=blue' to and remove 'weight=10lbs' from product
    'my-product' in location 'us-east1', run:

        $ gcloud beta ml vision product-search products update PRODUCT_ID \
            --location=us-east1 --add-product-labels='color=blue' \
            --remove-product-labels='weight=10lbs' \
            --project=PROJECT_ID

    To clear all labels from product 'PRODUCT_ID' in location 'us-east1', run:

        $ gcloud beta ml vision product-search products update PRODUCT_ID \
            --location=us-east1 --clear-product-labels \
            --project=PROJECT_ID
```

### gcloud alpha ml vision product-search products create

```text
NAME
    gcloud alpha ml vision product-search products create - create a product

SYNOPSIS
    gcloud alpha ml vision product-search products create
        (PRODUCT : --location=LOCATION) --category=CATEGORY
        --display-name=DISPLAY_NAME [--description=DESCRIPTION]
        [--product-labels=KEY=VALUE,[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search products delete

```text
NAME
    gcloud alpha ml vision product-search products delete - delete a product

SYNOPSIS
    gcloud alpha ml vision product-search products delete
        (PRODUCT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search products delete-all

Adapted (not in the official docs): in this help text, the `delete-all` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha ml vision product-search products delete-all - deletes all
        Products in a ProductSet or all Products that are in no ProductSet

SYNOPSIS
    gcloud alpha ml vision product-search products delete-all LOCATION
        (--orphan-products | --product-set=PRODUCT_SET) [--force]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete all products in no product sets in location 'us-east1' and
    project 'PROJECT_ID', run:

        $ gcloud alpha ml vision product-search products delete-all \
            --orphan-products us-east1 --project=PROJECT_ID
```

### gcloud alpha ml vision product-search products describe

```text
NAME
    gcloud alpha ml vision product-search products describe - describe a
        product

SYNOPSIS
    gcloud alpha ml vision product-search products describe
        (PRODUCT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search products list

```text
NAME
    gcloud alpha ml vision product-search products list - list all products in
        a location

SYNOPSIS
    gcloud alpha ml vision product-search products list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search products update

```text
NAME
    gcloud alpha ml vision product-search products update - update a product

SYNOPSIS
    gcloud alpha ml vision product-search products update
        (PRODUCT : --location=LOCATION) [--add-product-labels=[KEY=VALUE,...]]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--clear-product-labels | --remove-product-labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta ml vision product-search products create` | `PRODUCT` | POSITIONAL ARGUMENTS | ID of the product or fully qualified identifier for the product. |
| `gcloud beta ml vision product-search products create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of product. |
| `gcloud beta ml vision product-search products create` | `--category=CATEGORY` | REQUIRED FLAGS | The category for the product. |
| `gcloud beta ml vision product-search products create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of this product. |
| `gcloud beta ml vision product-search products create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional description of this product. |
| `gcloud beta ml vision product-search products create` | `--product-labels=KEY=VALUE,[KEY=VALUE,...]` | OPTIONAL FLAGS | Labels that can be attached to the product. |
| `gcloud beta ml vision product-search products delete` | `PRODUCT` | POSITIONAL ARGUMENTS | ID of the product or fully qualified identifier for the product. |
| `gcloud beta ml vision product-search products delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of product. |
| `gcloud beta ml vision product-search products describe` | `PRODUCT` | POSITIONAL ARGUMENTS | ID of the product or fully qualified identifier for the product. |
| `gcloud beta ml vision product-search products describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of product. |
| `gcloud beta ml vision product-search products list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta ml vision product-search products list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta ml vision product-search products list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta ml vision product-search products list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta ml vision product-search products list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta ml vision product-search products list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta ml vision product-search products update` | `PRODUCT` | POSITIONAL ARGUMENTS | ID of the product or fully qualified identifier for the product. |
| `gcloud beta ml vision product-search products update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of product. |
| `gcloud beta ml vision product-search products update` | `--add-product-labels=[KEY=VALUE,...]` | FLAGS | List of product labels to add. |
| `gcloud beta ml vision product-search products update` | `--description=DESCRIPTION` | FLAGS | An optional description of this product. |
| `gcloud beta ml vision product-search products update` | `--display-name=DISPLAY_NAME` | FLAGS | The display name of this product. |
| `gcloud beta ml vision product-search products update` | `--clear-product-labels` | FLAGS | Remove all product labels. |
| `gcloud beta ml vision product-search products update` | `--remove-product-labels=[KEY=VALUE,...]` | FLAGS | List of product labels to remove. |
| `gcloud alpha ml vision product-search products delete-all` | `LOCATION` | POSITIONAL ARGUMENTS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha ml vision product-search products delete-all` | `--orphan-products` | REQUIRED FLAGS | Delete all Products that are in no ProductSet. |
| `gcloud alpha ml vision product-search products delete-all` | `--product-set=PRODUCT_SET` | REQUIRED FLAGS | Delete all Products that are in a ProductSet. |
| `gcloud alpha ml vision product-search products delete-all` | `--force` | OPTIONAL FLAGS | If specified, user will not be prompted and all the products in specified set will be deleted. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `delete-all` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PRODUCT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/vision/product-search/products (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
