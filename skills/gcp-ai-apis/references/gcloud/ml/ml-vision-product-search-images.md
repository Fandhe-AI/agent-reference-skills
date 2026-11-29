---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/vision/product-search/images
---

# gcloud ml vision product-search images

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta ml vision product-search images create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_ID`, `REFERENCE_IMAGE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search images create - create a reference
        image

SYNOPSIS
    gcloud beta ml vision product-search images create
        (REFERENCE_IMAGE : --location=LOCATION --product=PRODUCT)
        --storage-location=STORAGE_LOCATION
        [--bounding-polygon=[normalized-vertices=NORMALIZED-VERTICES],
          [vertices=VERTICES]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a reference image 'REFERENCE_IMAGE_ID' in product 'PRODUCT_ID' in the
    location 'us-east1' from image of 'gs://my-bucket/image.jpg' with two
    bounding polygons, run:

        $ gcloud beta ml vision product-search images create REFERENCE_IMAGE_ID \
            --location=my-location --product=PRODUCT_ID \
            --storage-location=gs://my-bucket/image.jpg \
            --flags-file=my-flags.yaml \
            --project=PROJECT_ID

    The content of 'my-flags.yaml' is as following:

        - --bounding-polygon:
            vertices:
              - {x: 0, y: 0}
              - {x: 0, y: 10}
              - {x: 10, y: 0}
              - {x: 10, y: 10}
        - --bounding-polygon:
            normalized-vertices:
              - {x: 0.8, y: 0.8}
              - {x: 0.8, y: 1}
              - {x: 1, y: 0.8}
              - {x: 1, y: 1}
```

### gcloud beta ml vision product-search images delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_ID`, `REFERENCE_IMAGE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search images delete - delete a reference
        image

SYNOPSIS
    gcloud beta ml vision product-search images delete
        (REFERENCE_IMAGE : --location=LOCATION --product=PRODUCT)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the image 'REFERENCE_IMAGE_ID' from 'PRODUCT_ID' in location of 'us-east1',
    run:

        $ gcloud beta ml vision product-search images delete REFERENCE_IMAGE_ID \
            --location=us-east1 --product=PRODUCT_ID \
            --project=PROJECT_ID
```

### gcloud beta ml vision product-search images describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_ID`, `REFERENCE_IMAGE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision product-search images describe - descibe a reference
        image

SYNOPSIS
    gcloud beta ml vision product-search images describe
        (REFERENCE_IMAGE : --location=LOCATION --product=PRODUCT)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the image 'REFERENCE_IMAGE_ID' of 'PRODUCT_ID' in location of 'us-east1',
    run:

        $ gcloud beta ml vision product-search images describe REFERENCE_IMAGE_ID \
            --location=us-east1 --product=PRODUCT_ID \
            --project=PROJECT_ID
```

### gcloud beta ml vision product-search images list

```text
NAME
    gcloud beta ml vision product-search images list - list all reference
        images for a product

SYNOPSIS
    gcloud beta ml vision product-search images list
        (--product=PRODUCT : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all reference images in product 'my-product' and 'my-product' is in
    'us-east1', run:

        $ gcloud beta ml vision product-search images list \
            --location=us-east1 --product=my-product
```

### gcloud alpha ml vision product-search images create

```text
NAME
    gcloud alpha ml vision product-search images create - create a reference
        image

SYNOPSIS
    gcloud alpha ml vision product-search images create
        (REFERENCE_IMAGE : --location=LOCATION --product=PRODUCT)
        --storage-location=STORAGE_LOCATION
        [--bounding-polygon=[normalized-vertices=NORMALIZED-VERTICES],
          [vertices=VERTICES]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search images delete

```text
NAME
    gcloud alpha ml vision product-search images delete - delete a reference
        image

SYNOPSIS
    gcloud alpha ml vision product-search images delete
        (REFERENCE_IMAGE : --location=LOCATION --product=PRODUCT)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search images describe

```text
NAME
    gcloud alpha ml vision product-search images describe - descibe a reference
        image

SYNOPSIS
    gcloud alpha ml vision product-search images describe
        (REFERENCE_IMAGE : --location=LOCATION --product=PRODUCT)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml vision product-search images list

```text
NAME
    gcloud alpha ml vision product-search images list - list all reference
        images for a product

SYNOPSIS
    gcloud alpha ml vision product-search images list
        (--product=PRODUCT : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta ml vision product-search images create` | `REFERENCE_IMAGE` | POSITIONAL ARGUMENTS | ID of the reference image or fully qualified identifier for the reference image. |
| `gcloud beta ml vision product-search images create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of reference image. |
| `gcloud beta ml vision product-search images create` | `--product=PRODUCT` | POSITIONAL ARGUMENTS | The ID of product. |
| `gcloud beta ml vision product-search images create` | `--storage-location=STORAGE_LOCATION` | REQUIRED FLAGS | The Google Cloud Storage URI of the reference image. |
| `gcloud beta ml vision product-search images create` | `--bounding-polygon=[normalized-vertices=NORMALIZED-VERTICES],[vertices=VERTICES]` | OPTIONAL FLAGS | Bounding polygon around the areas of interest in the reference image. |
| `gcloud beta ml vision product-search images delete` | `REFERENCE_IMAGE` | POSITIONAL ARGUMENTS | ID of the reference image or fully qualified identifier for the reference image. |
| `gcloud beta ml vision product-search images delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of reference image. |
| `gcloud beta ml vision product-search images delete` | `--product=PRODUCT` | POSITIONAL ARGUMENTS | The ID of product. |
| `gcloud beta ml vision product-search images describe` | `REFERENCE_IMAGE` | POSITIONAL ARGUMENTS | ID of the reference image or fully qualified identifier for the reference image. |
| `gcloud beta ml vision product-search images describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of reference image. |
| `gcloud beta ml vision product-search images describe` | `--product=PRODUCT` | POSITIONAL ARGUMENTS | The ID of product. |
| `gcloud beta ml vision product-search images list` | `--product=PRODUCT` | REQUIRED FLAGS | ID of the product or fully qualified identifier for the product. |
| `gcloud beta ml vision product-search images list` | `--location=LOCATION` | REQUIRED FLAGS | The location of product. |
| `gcloud beta ml vision product-search images list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta ml vision product-search images list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta ml vision product-search images list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta ml vision product-search images list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta ml vision product-search images list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PRODUCT_ID`, `REFERENCE_IMAGE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/vision/product-search/images (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
