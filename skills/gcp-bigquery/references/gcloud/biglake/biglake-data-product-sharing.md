---
source: https://docs.cloud.google.com/sdk/gcloud/reference/biglake/data-product-sharing
---

# gcloud biglake data-product-sharing

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud biglake data-product-sharing publish

```text
NAME
    gcloud biglake data-product-sharing publish - publish a Knowledge Catalog
        Data Product or BigLake tables to external partners

SYNOPSIS
    gcloud biglake data-product-sharing publish
        --connection-catalog=CONNECTION_CATALOG
        --sap-federated-identity-provider=SAP_FEDERATED_IDENTITY_PROVIDER
        --share=SHARE
        (--data-product=DATA_PRODUCT | --iceberg-catalog=ICEBERG_CATALOG)
        [--description=DESCRIPTION] [--short-description=SHORT_DESCRIPTION]
        [--title=TITLE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Publish a Knowledge Catalog Data Product or BigLake tables to external
    partners.

REQUIRED FLAGS
     Catalog resource - The delta sharing catalog that contains information
     about where the data product is published. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --connection-catalog on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --connection-catalog=CONNECTION_CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument --connection-catalog on the command line.

     --sap-federated-identity-provider=SAP_FEDERATED_IDENTITY_PROVIDER
        The resource name of the Workload Identity Federation (WIF) provider
        resource representing the SAP federated identity. You must manually
        grant this identity the necessary IAM permissions (e.g.,
        roles/biglake.viewer) on the underlying catalog.

     --share=SHARE
        The desired name of the Share as it will be published to

     source

     Exactly one of these must be specified:

       --data-product=DATA_PRODUCT
          The Knowledge Catalog Data Product to publish.

       Or at least one of these can be specified:

         Catalog resource - The BigLake Iceberg REST Catalog whose tables will
         be published. This represents a Cloud resource. (NOTE) Some attributes
         are not given arguments in this group but can be set in other ways.

         To set the project attribute:
          - provide the argument --iceberg-catalog on the command line with a
            fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         --iceberg-catalog=ICEBERG_CATALOG
            ID of the catalog or fully qualified identifier for the catalog.

            To set the catalog attribute:
            - provide the argument --iceberg-catalog on the command line.

OPTIONAL FLAGS
     --description=DESCRIPTION
        The optional detailed description of the published share.

     --short-description=SHORT_DESCRIPTION
        The short, concise description of the published share. Required when
        publishing an Iceberg catalog.

     --title=TITLE
        The title of the published share. Required when publishing an Iceberg
        catalog.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha biglake data-product-sharing publish
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--data-product=DATA_PRODUCT`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud biglake data-product-sharing publish \
    --connection-catalog=CONNECTION_CATALOG \
    --sap-federated-identity-provider=SAP_FEDERATED_IDENTITY_PROVIDER \
    --share=SHARE \
    --data-product=DATA_PRODUCT \
    --project=PROJECT_ID
```

### gcloud biglake data-product-sharing unpublish

Adapted (not in the official docs): in this help text, the `unpublish` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_CATALOG_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake data-product-sharing unpublish - unpublish a Knowledge
        Catalog Data Product or BigLake tables from external partners

SYNOPSIS
    gcloud biglake data-product-sharing unpublish
        --connection-catalog=CONNECTION_CATALOG --share=SHARE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Unpublish a Knowledge Catalog Data Product or BigLake tables from external
    partners.

EXAMPLES
    To unpublish a share my-share from the connection catalog CONNECTION_CATALOG_ID, run:

        $ gcloud biglake data-product-sharing unpublish \
            --connection-catalog=CONNECTION_CATALOG_ID --share=my-share \
            --project=PROJECT_ID

REQUIRED FLAGS
     Catalog resource - The delta sharing catalog that contains information
     about where the data product is published. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --connection-catalog on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --connection-catalog=CONNECTION_CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument --connection-catalog on the command line.

     --share=SHARE
        Name of the Share to unpublish from external partners.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha biglake data-product-sharing unpublish
```

### gcloud alpha biglake data-product-sharing publish

```text
NAME
    gcloud alpha biglake data-product-sharing publish - publish a Knowledge
        Catalog Data Product or BigLake tables to external partners

SYNOPSIS
    gcloud alpha biglake data-product-sharing publish
        --connection-catalog=CONNECTION_CATALOG
        --sap-federated-identity-provider=SAP_FEDERATED_IDENTITY_PROVIDER
        --share=SHARE
        (--data-product=DATA_PRODUCT | --iceberg-catalog=ICEBERG_CATALOG)
        [--description=DESCRIPTION] [--short-description=SHORT_DESCRIPTION]
        [--title=TITLE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake data-product-sharing unpublish

```text
NAME
    gcloud alpha biglake data-product-sharing unpublish - unpublish a Knowledge
        Catalog Data Product or BigLake tables from external partners

SYNOPSIS
    gcloud alpha biglake data-product-sharing unpublish
        --connection-catalog=CONNECTION_CATALOG --share=SHARE
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud biglake data-product-sharing publish` | `--connection-catalog=CONNECTION_CATALOG` | REQUIRED FLAGS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake data-product-sharing publish` | `--sap-federated-identity-provider=SAP_FEDERATED_IDENTITY_PROVIDER` | REQUIRED FLAGS | The resource name of the Workload Identity Federation (WIF) provider resource representing the SAP federated identity. |
| `gcloud biglake data-product-sharing publish` | `--share=SHARE` | REQUIRED FLAGS | The desired name of the Share as it will be published to |
| `gcloud biglake data-product-sharing publish` | `--data-product=DATA_PRODUCT` | REQUIRED FLAGS | The Knowledge Catalog Data Product to publish. |
| `gcloud biglake data-product-sharing publish` | `--iceberg-catalog=ICEBERG_CATALOG` | REQUIRED FLAGS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake data-product-sharing publish` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The optional detailed description of the published share. |
| `gcloud biglake data-product-sharing publish` | `--short-description=SHORT_DESCRIPTION` | OPTIONAL FLAGS | The short, concise description of the published share. |
| `gcloud biglake data-product-sharing publish` | `--title=TITLE` | OPTIONAL FLAGS | The title of the published share. |
| `gcloud biglake data-product-sharing unpublish` | `--connection-catalog=CONNECTION_CATALOG` | REQUIRED FLAGS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake data-product-sharing unpublish` | `--share=SHARE` | REQUIRED FLAGS | Name of the Share to unpublish from external partners. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud biglake data-product-sharing publish` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud biglake data-product-sharing publish`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `unpublish` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CONNECTION_CATALOG_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/biglake/data-product-sharing (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
