---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/vision/detect-product
---

# gcloud ml vision detect-product

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta ml vision detect-product

Adapted (not in the official docs): in this help text, the `detect-product` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml vision detect-product - detect products within an image

SYNOPSIS
    gcloud beta ml vision detect-product IMAGE_PATH --category=[CATEGORY,...]
        (--product-set=PRODUCT_SET
          : --product-set-location=PRODUCT_SET_LOCATION)
        [--bounding-polygon=BOUNDING_POLYGON] [--filter=FILTER]
        [--max-results=MAX_RESULTS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To detect product in image 'gs://my-bucket/my-image.jpg' by searching in
    product set 'my-product-set', in category 'toys', run:

        $ gcloud beta ml vision detect-product gs://my-bucket/my-image.jpg \
            --product-set='my-product-set' --product-set-location=us-east1 \
            --category='toys' \
            --project=PROJECT_ID
```

### gcloud alpha ml vision detect-product

```text
NAME
    gcloud alpha ml vision detect-product - detect products within an image

SYNOPSIS
    gcloud alpha ml vision detect-product IMAGE_PATH --category=[CATEGORY,...]
        (--product-set=PRODUCT_SET
          : --product-set-location=PRODUCT_SET_LOCATION)
        [--bounding-polygon=BOUNDING_POLYGON] [--filter=FILTER]
        [--max-results=MAX_RESULTS] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta ml vision detect-product` | `IMAGE_PATH` | POSITIONAL ARGUMENTS | Path to the image to be analyzed. |
| `gcloud beta ml vision detect-product` | `--category=[CATEGORY,...]` | REQUIRED FLAGS | Product category to search in. |
| `gcloud beta ml vision detect-product` | `--product-set=PRODUCT_SET` | REQUIRED FLAGS | ID of the product set or fully qualified identifier for the product set. |
| `gcloud beta ml vision detect-product` | `--product-set-location=PRODUCT_SET_LOCATION` | REQUIRED FLAGS | The location of the product set. |
| `gcloud beta ml vision detect-product` | `--bounding-polygon=BOUNDING_POLYGON` | OPTIONAL FLAGS | Bounding polygon around the areas of interest in the image. |
| `gcloud beta ml vision detect-product` | `--filter=FILTER` | OPTIONAL FLAGS | Filter expression to restrict search results based on product labels. |
| `gcloud beta ml vision detect-product` | `--max-results=MAX_RESULTS` | OPTIONAL FLAGS | Maximum number of results to be provided. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `detect-product` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/vision/detect-product (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
