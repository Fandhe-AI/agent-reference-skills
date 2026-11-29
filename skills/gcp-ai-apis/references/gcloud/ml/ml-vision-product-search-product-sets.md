---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/vision/product-search/product-sets
---

# gcloud ml vision product-search product-sets

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta ml vision product-search product-sets add-product

Adapted (not in the official docs): in this help text, the `add-product` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_SET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search product-sets add-product - add a
        product to the specified product set

SYNOPSIS
    gcloud beta ml vision product-search product-sets add-product
        (PRODUCT_SET : --location=LOCATION) --product=PRODUCT
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To add product 'my-product' to product set 'PRODUCT_SET_ID' in location
    'us-east1', run:

        $ gcloud beta ml vision product-search product-sets add-product \
            PRODUCT_SET_ID --location=us-east1 --product=my-product \
            --project=PROJECT_ID
```

### gcloud beta ml vision product-search product-sets create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search product-sets create - create a new
        product set

SYNOPSIS
    gcloud beta ml vision product-search product-sets create
        (PRODUCT_SET : --location=LOCATION) --display-name=DISPLAY_NAME
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a product set 'my-product-set' in location 'us-east1' with a
    display name 'my favorite', run:

        $ gcloud beta ml vision product-search product-sets create \
            my-product-set --location=us-east1 --display-name='my favorite' \
            --project=PROJECT_ID
```

### gcloud beta ml vision product-search product-sets delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_SET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search product-sets delete - delete a product
        set

SYNOPSIS
    gcloud beta ml vision product-search product-sets delete
        (PRODUCT_SET : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete 'PRODUCT_SET_ID' from location 'us-east1', run:

        $ gcloud beta ml vision product-search product-sets delete \
            PRODUCT_SET_ID --location=us-east1 \
            --project=PROJECT_ID
```

### gcloud beta ml vision product-search product-sets describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_SET_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search product-sets describe - describe a
        product set

SYNOPSIS
    gcloud beta ml vision product-search product-sets describe
        (PRODUCT_SET : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe 'PRODUCT_SET_ID' in location 'us-east1', run:

        $ gcloud beta ml vision product-search product-sets describe \
            PRODUCT_SET_ID --location=us-east1 \
            --project=PROJECT_ID
```

### gcloud beta ml vision product-search product-sets import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search product-sets import - import a list of
        reference images to specified product sets

SYNOPSIS
    gcloud beta ml vision product-search product-sets import SOURCE
        --location=LOCATION [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To import reference images from 'gs://my-bucket/my-object.csv' into
    location 'us-east1', run:

        $ gcloud beta ml vision product-search product-sets import \
            --location=us-east1 gs://my-bucket/my-object.csv \
            --project=PROJECT_ID
```

### gcloud beta ml vision product-search product-sets list

```text
NAME
    gcloud beta ml vision product-search product-sets list - list product sets
        in a location

SYNOPSIS
    gcloud beta ml vision product-search product-sets list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all product sets in location 'us-east1', run:

        $ gcloud beta ml vision product-search product-sets list \
            --location=us-east1
```

### gcloud beta ml vision product-search product-sets list-products

```text
NAME
    gcloud beta ml vision product-search product-sets list-products - list
        products in a product set

SYNOPSIS
    gcloud beta ml vision product-search product-sets list-products
        (--product-set=PRODUCT_SET : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list products in product set 'my-product-set' in location 'us-east1',
    run:

        $ gcloud beta ml vision product-search product-sets list-products \
            --product-set=my-product-set --location=us-east1
```

### gcloud beta ml vision product-search product-sets remove-product

Adapted (not in the official docs): in this help text, the `remove-product` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_SET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search product-sets remove-product - remove a
        product from a product set

SYNOPSIS
    gcloud beta ml vision product-search product-sets remove-product
        (PRODUCT_SET : --location=LOCATION) --product=PRODUCT
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To remove product 'my-product' from product set 'PRODUCT_SET_ID' in
    location 'us-east1', run:

        $ gcloud beta ml vision product-search product-sets remove-product \
            PRODUCT_SET_ID --location=us-east1 --product=my-product \
            --project=PROJECT_ID
```

### gcloud beta ml vision product-search product-sets update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_SET_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search product-sets update - update a product
        set

SYNOPSIS
    gcloud beta ml vision product-search product-sets update
        (PRODUCT_SET : --location=LOCATION) [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To change the display name to 'my favorite' of product set 'my-product-set'
    in locaiton 'us-east1', run:

        $ gcloud beta ml vision product-search product-sets update \
            PRODUCT_SET_ID --location=us-east1 --display-name='my favorite' \
            --project=PROJECT_ID
```

### gcloud alpha ml vision product-search product-sets add-product

```text
NAME
    gcloud alpha ml vision product-search product-sets add-product - add a
        product to the specified product set

SYNOPSIS
    gcloud alpha ml vision product-search product-sets add-product
        (PRODUCT_SET : --location=LOCATION) --product=PRODUCT
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search product-sets create

```text
NAME
    gcloud alpha ml vision product-search product-sets create - create a new
        product set

SYNOPSIS
    gcloud alpha ml vision product-search product-sets create
        (PRODUCT_SET : --location=LOCATION) --display-name=DISPLAY_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search product-sets delete

```text
NAME
    gcloud alpha ml vision product-search product-sets delete - delete a
        product set

SYNOPSIS
    gcloud alpha ml vision product-search product-sets delete
        (PRODUCT_SET : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search product-sets describe

```text
NAME
    gcloud alpha ml vision product-search product-sets describe - describe a
        product set

SYNOPSIS
    gcloud alpha ml vision product-search product-sets describe
        (PRODUCT_SET : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search product-sets import

```text
NAME
    gcloud alpha ml vision product-search product-sets import - import a list
        of reference images to specified product sets

SYNOPSIS
    gcloud alpha ml vision product-search product-sets import SOURCE
        --location=LOCATION [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search product-sets list

```text
NAME
    gcloud alpha ml vision product-search product-sets list - list product sets
        in a location

SYNOPSIS
    gcloud alpha ml vision product-search product-sets list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search product-sets list-products

```text
NAME
    gcloud alpha ml vision product-search product-sets list-products - list
        products in a product set

SYNOPSIS
    gcloud alpha ml vision product-search product-sets list-products
        (--product-set=PRODUCT_SET : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search product-sets remove-product

```text
NAME
    gcloud alpha ml vision product-search product-sets remove-product - remove
        a product from a product set

SYNOPSIS
    gcloud alpha ml vision product-search product-sets remove-product
        (PRODUCT_SET : --location=LOCATION) --product=PRODUCT
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search product-sets update

```text
NAME
    gcloud alpha ml vision product-search product-sets update - update a
        product set

SYNOPSIS
    gcloud alpha ml vision product-search product-sets update
        (PRODUCT_SET : --location=LOCATION) [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta ml vision product-search product-sets add-product` | `PRODUCT_SET` | POSITIONAL ARGUMENTS | ID of the product set or fully qualified identifier for the product set. |
| `gcloud beta ml vision product-search product-sets add-product` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of product set. |
| `gcloud beta ml vision product-search product-sets add-product` | `--product=PRODUCT` | REQUIRED FLAGS | The id of the product to add to the product set. |
| `gcloud beta ml vision product-search product-sets create` | `PRODUCT_SET` | POSITIONAL ARGUMENTS | ID of the product set or fully qualified identifier for the product set. |
| `gcloud beta ml vision product-search product-sets create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of product set. |
| `gcloud beta ml vision product-search product-sets create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The user provided name for this product set. |
| `gcloud beta ml vision product-search product-sets delete` | `PRODUCT_SET` | POSITIONAL ARGUMENTS | ID of the product set or fully qualified identifier for the product set. |
| `gcloud beta ml vision product-search product-sets delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of product set. |
| `gcloud beta ml vision product-search product-sets describe` | `PRODUCT_SET` | POSITIONAL ARGUMENTS | ID of the product set or fully qualified identifier for the product set. |
| `gcloud beta ml vision product-search product-sets describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of product set. |
| `gcloud beta ml vision product-search product-sets import` | `SOURCE` | POSITIONAL ARGUMENTS | Google Cloud Storage URI of the input csv file which must start with gs://. |
| `gcloud beta ml vision product-search product-sets import` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta ml vision product-search product-sets import` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta ml vision product-search product-sets list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta ml vision product-search product-sets list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta ml vision product-search product-sets list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta ml vision product-search product-sets list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta ml vision product-search product-sets list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta ml vision product-search product-sets list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta ml vision product-search product-sets list-products` | `--product-set=PRODUCT_SET` | REQUIRED FLAGS | ID of the product set or fully qualified identifier for the product set. |
| `gcloud beta ml vision product-search product-sets list-products` | `--location=LOCATION` | REQUIRED FLAGS | The location of product set. |
| `gcloud beta ml vision product-search product-sets list-products` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta ml vision product-search product-sets list-products` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta ml vision product-search product-sets list-products` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta ml vision product-search product-sets list-products` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta ml vision product-search product-sets remove-product` | `PRODUCT_SET` | POSITIONAL ARGUMENTS | ID of the product set or fully qualified identifier for the product set. |
| `gcloud beta ml vision product-search product-sets remove-product` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of product set. |
| `gcloud beta ml vision product-search product-sets remove-product` | `--product=PRODUCT` | REQUIRED FLAGS | The id of the product to remove from the product set. |
| `gcloud beta ml vision product-search product-sets update` | `PRODUCT_SET` | POSITIONAL ARGUMENTS | ID of the product set or fully qualified identifier for the product set. |
| `gcloud beta ml vision product-search product-sets update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of product set. |
| `gcloud beta ml vision product-search product-sets update` | `--display-name=DISPLAY_NAME` | FLAGS | The user provided name for this product set. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-product` / `create` / `delete` / `import` / `remove-product` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PRODUCT_SET_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/vision/product-search/product-sets (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
