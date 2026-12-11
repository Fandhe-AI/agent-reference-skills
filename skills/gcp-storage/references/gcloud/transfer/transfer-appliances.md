---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/transfer/appliances
---

# gcloud transfer appliances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha transfer appliances delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha transfer appliances delete - delete a transfer appliance

SYNOPSIS
    gcloud alpha transfer appliances delete APPLIANCE [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an appliance, run:

        $ gcloud alpha transfer appliances delete APPLIANCE \
            --project=PROJECT_ID
```

### gcloud alpha transfer appliances describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes), and the second example reads `appliances orders describe ORDER` where the official help has the invalid `appliances describe orders describe ORDER`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha transfer appliances describe - get configuration details about
        a Transfer Appliance

SYNOPSIS
    gcloud alpha transfer appliances describe APPLIANCE [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an appliance, run:

        $ gcloud alpha transfer appliances describe APPLIANCE \
            --project=PROJECT_ID

    To view details of the order associated with an appliance, first obtain the
    ORDER identifier, then use it to look up the order:

        $ gcloud alpha transfer appliances describe APPLIANCE \
            --format="value(order)" \
            --project=PROJECT_ID

        $ gcloud alpha transfer appliances orders describe ORDER \
            --project=PROJECT_ID
```

### gcloud alpha transfer appliances list

```text
NAME
    gcloud alpha transfer appliances list - list Transfer Appliances

SYNOPSIS
    gcloud alpha transfer appliances list [--appliances=[APPLIANCES,...]]
        [--orders=[ORDERS,...]] [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all appliances in your current project, run:

        $ gcloud alpha transfer appliances list

    To list all information about all jobs formatted as JSON, run:

        $ gcloud alpha transfer appliances list --format=json
```

### gcloud alpha transfer appliances orders create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha transfer appliances orders create - create an order for a
        transfer appliance

SYNOPSIS
    gcloud alpha transfer appliances orders create NAME --country=COUNTRY
        [--submit] [--clone=CLONE : --clone-region=CLONE_REGION]
        [[--model=MODEL : --cmek=CMEK --display-name=DISPLAY_NAME
          --internet-enabled
          --offline-export=[manifest=MANIFEST],[source=SOURCE]
          --offline-import=OFFLINE_IMPORT --online-import=ONLINE_IMPORT]]
        [--address=[administrative-area=ADMINISTRATIVE-AREA],
          [lines=LINES],[locality=LOCALITY],[postal-code=POSTAL-CODE]
          --delivery-notes=DELIVERY_NOTES
          --order-contact=[business=BUSINESS],
          [emails=EMAILS],[name=NAME],[phone=PHONE]
          --shipping-contact=[business=BUSINESS],
          [emails=EMAILS],[name=NAME],[phone=PHONE]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To order a rackable appliance with 40 TB of storage, named NAME_ID, a
    Cloud Storage destination of my-bucket and the minimum amount of contact
    information.

        $ gcloud alpha transfer appliances orders create NAME_ID \
            --model=TA40_RACKABLE \
            --shipping-contact="name=Jane Doe,emails=[jane@example.com],phone=12345678910" \
            --offline-import=gs://my-bucket \
            --order-contact="name=John Doe,phone=123456578910,emails=[john@example.com]" --country=US \
            --address="lines=['1600 Amphitheatre Parkway'],locality=Mountain View,administrative-area=CA,postal-code=94043" \
            --project=PROJECT_ID

    To clone an appliance order with the ID my-appliance and location
    us-central1, only changing the name and Cloud Storage destination:

        $ gcloud alpha transfer appliances orders create \
            NAME_ID --country=US --clone=my-appliance \
            --clone-region=us-central1 --offline-import=my-other-bucket \
            --project=PROJECT_ID

    To use a flags file to create an appliance rather than provide a long list
    of flags:

        $ gcloud alpha transfer appliances orders create NAME_ID \
            --flags-file=FLAGS_FILE \
            --project=PROJECT_ID

    Example file with all possible flags set:

        --address:
          lines:
          - 1600 Amphitheatre Parkway
          locality: Mountain View
          administrative-area: California
          postal-code: 94043
        --cmek: projects/p/locations/global/keyRings/kr/cryptoKeys/ck
        --country: US
        --delivery-notes: None
        --display-name: test
        --internet-enabled:
        --model: TA40_RACKABLE
        --offline-export:
          source: gs://my-bucket/path
          manifest: gs://my-other-bucket/manifest
        --offline-import: gs://my-bucket/path
        --online-import: gs://my-bucket/path
        --order-contact:
          business: Google
          name: Jane Doe
          phone: 1234567890
          emails:
          - janedoe@example.com
        --shipping-contact:
          business: Google
          name: John Doe
          phone: 1234567890
          emails:
          - johndoe@example.com
```

### gcloud alpha transfer appliances orders delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha transfer appliances orders delete - delete transfer appliance
        orders

SYNOPSIS
    gcloud alpha transfer appliances orders delete ORDER [--keep-appliances]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an order, run:

        $ gcloud alpha transfer appliances orders delete ORDER \
            --project=PROJECT_ID

    To delete an order but keep the associated appliance records:

        $ gcloud alpha transfer appliances orders delete ORDER \
            --keep-appliances \
            --project=PROJECT_ID
```

### gcloud alpha transfer appliances orders describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha transfer appliances orders describe - get information about
        Transfer Appliance orders

SYNOPSIS
    gcloud alpha transfer appliances orders describe ORDER [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an order by name, including its prefix, run:

        $ gcloud alpha transfer appliances orders describe ORDER \
            --region=REGION \
            --project=PROJECT_ID
```

### gcloud alpha transfer appliances orders list

```text
NAME
    gcloud alpha transfer appliances orders list - list Transfer Appliance
        orders

SYNOPSIS
    gcloud alpha transfer appliances orders list
        [--appliances=[APPLIANCES,...]] [--orders=[ORDERS,...]]
        [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all appliances in your current project, run:

        $ gcloud alpha transfer appliances orders list

    To list all information about all jobs formatted as JSON, run:

        $ gcloud alpha transfer appliances orders list --format=json
```

### gcloud alpha transfer appliances orders update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORDER_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha transfer appliances orders update - update an order for a
        transfer appliance

SYNOPSIS
    gcloud alpha transfer appliances orders update ORDER [--region=REGION]
        [--submit]
        [--cmek=CMEK --display-name=DISPLAY_NAME --model=MODEL
          --offline-export=[manifest=MANIFEST],[source=SOURCE]
          --offline-import=OFFLINE_IMPORT --online-import=ONLINE_IMPORT]
        [--address=[administrative-area=ADMINISTRATIVE-AREA],
          [lines=LINES],[locality=LOCALITY],[postal-code=POSTAL-CODE]
          --delivery-notes=DELIVERY_NOTES
          --order-contact=[business=BUSINESS],
          [emails=EMAILS],[name=NAME],[phone=PHONE]
          --shipping-contact=[business=BUSINESS],
          [emails=EMAILS],[name=NAME],[phone=PHONE]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the shipping contact of an appliance called ORDER_ID:

        $ gcloud alpha transfer appliances orders update ORDER_ID \
            --shipping-contact="name=Jane Doe,emails=[jane@example.com],phone=12345678910" \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha transfer appliances delete` | `APPLIANCE` | POSITIONAL ARGUMENTS | ID of the appliance or fully qualified identifier for the appliance. |
| `gcloud alpha transfer appliances delete` | `--region=REGION` | FLAGS | The location affiliated with the appliance order to delete. |
| `gcloud alpha transfer appliances describe` | `APPLIANCE` | POSITIONAL ARGUMENTS | ID of the appliance or fully qualified identifier for the appliance. |
| `gcloud alpha transfer appliances describe` | `--region=REGION` | FLAGS | The location affiliated with the appliance order to describe. |
| `gcloud alpha transfer appliances list` | `--appliances=[APPLIANCES,...]` | FLAGS | IDs of the appliancess or fully qualified identifiers for the appliancess. |
| `gcloud alpha transfer appliances list` | `--orders=[ORDERS,...]` | FLAGS | IDs of the orderss or fully qualified identifiers for the orderss. |
| `gcloud alpha transfer appliances list` | `--region=REGION` | FLAGS | The location affiliated with the appliance order to list. |
| `gcloud alpha transfer appliances list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha transfer appliances list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha transfer appliances list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha transfer appliances list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha transfer appliances list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha transfer appliances orders create` | `NAME` | POSITIONAL ARGUMENTS | Immutable ID that will uniquely identify the appliance. |
| `gcloud alpha transfer appliances orders create` | `--country=COUNTRY` | REQUIRED FLAGS | Country where the appliance will be shipped. |
| `gcloud alpha transfer appliances orders create` | `--submit` | FLAGS | When specified the order will be submitted immediately. |
| `gcloud alpha transfer appliances orders create` | `--clone=CLONE` | FLAGS | ID of the order or fully qualified identifier for the order. |
| `gcloud alpha transfer appliances orders create` | `--clone-region=CLONE_REGION` | FLAGS | The region affiliated with the order. |
| `gcloud alpha transfer appliances orders create` | `--model=MODEL` | APPLIANCE FLAGS | Model of the appliance to order. |
| `gcloud alpha transfer appliances orders create` | `--cmek=CMEK` | APPLIANCE FLAGS | Customer-managed key which will add additional layer of security. |
| `gcloud alpha transfer appliances orders create` | `--display-name=DISPLAY_NAME` | APPLIANCE FLAGS | A mutable, user-settable name for both the appliance and the order. |
| `gcloud alpha transfer appliances orders create` | `--internet-enabled` | APPLIANCE FLAGS | Gives the option to put the appliance into online mode, allowing it to transfer data and/or remotely report progress to the cloud over the network. |
| `gcloud alpha transfer appliances orders create` | `--offline-export=[manifest=MANIFEST],[source=SOURCE]` | APPLIANCE FLAGS | Configuration for an offline export transfer, where data is downloaded onto the appliance at Google and copied from the appliance at the customer site. |
| `gcloud alpha transfer appliances orders create` | `--offline-import=OFFLINE_IMPORT` | APPLIANCE FLAGS | Destination for a offline import, where data is loaded onto the appliance at the customer site and ingested at Google. |
| `gcloud alpha transfer appliances orders create` | `--online-import=ONLINE_IMPORT` | APPLIANCE FLAGS | Destination for a online import, where data is loaded onto the appliance and automatically transferred to Cloud Storage whenever it has an internet connection. |
| `gcloud alpha transfer appliances orders create` | `--address=[administrative-area=ADMINISTRATIVE-AREA],[lines=LINES],[locality=LOCALITY],[postal-code=POSTAL-CODE]` | DELIVERY FLAGS | Address where the appliance will be shipped. |
| `gcloud alpha transfer appliances orders create` | `--delivery-notes=DELIVERY_NOTES` | DELIVERY FLAGS | Add any additional details about your order, such as site details and a preference date when the appliance should be delivered. |
| `gcloud alpha transfer appliances orders create` | `--order-contact=[business=BUSINESS],[emails=EMAILS],[name=NAME],[phone=PHONE]` | DELIVERY FLAGS | Contact information for the order. |
| `gcloud alpha transfer appliances orders create` | `--shipping-contact=[business=BUSINESS],[emails=EMAILS],[name=NAME],[phone=PHONE]` | DELIVERY FLAGS | Contact information for the shipment. |
| `gcloud alpha transfer appliances orders delete` | `ORDER` | POSITIONAL ARGUMENTS | ID of the order or fully qualified identifier for the order. |
| `gcloud alpha transfer appliances orders delete` | `--keep-appliances` | FLAGS | Keep appliances associated with the order rather than deleting them. |
| `gcloud alpha transfer appliances orders delete` | `--region=REGION` | FLAGS | The location affiliated with the appliance order to delete. |
| `gcloud alpha transfer appliances orders describe` | `ORDER` | POSITIONAL ARGUMENTS | ID of the order or fully qualified identifier for the order. |
| `gcloud alpha transfer appliances orders describe` | `--region=REGION` | FLAGS | The location affiliated with the appliance order to describe. |
| `gcloud alpha transfer appliances orders list` | `--appliances=[APPLIANCES,...]` | FLAGS | IDs of the appliancess or fully qualified identifiers for the appliancess. |
| `gcloud alpha transfer appliances orders list` | `--orders=[ORDERS,...]` | FLAGS | IDs of the orderss or fully qualified identifiers for the orderss. |
| `gcloud alpha transfer appliances orders list` | `--region=REGION` | FLAGS | The location affiliated with the appliance order to list. |
| `gcloud alpha transfer appliances orders list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha transfer appliances orders list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha transfer appliances orders list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha transfer appliances orders list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha transfer appliances orders list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha transfer appliances orders update` | `ORDER` | POSITIONAL ARGUMENTS | ID of the order or fully qualified identifier for the order. |
| `gcloud alpha transfer appliances orders update` | `--region=REGION` | FLAGS | The location affiliated with the appliance order to update. |
| `gcloud alpha transfer appliances orders update` | `--submit` | FLAGS | Submits an order that is in draft. |
| `gcloud alpha transfer appliances orders update` | `--cmek=CMEK` | APPLIANCE FLAGS | Customer-managed key which will add additional layer of security. |
| `gcloud alpha transfer appliances orders update` | `--display-name=DISPLAY_NAME` | APPLIANCE FLAGS | A mutable, user-settable name for both the appliance and the order. |
| `gcloud alpha transfer appliances orders update` | `--model=MODEL` | APPLIANCE FLAGS | Model of the appliance to order. |
| `gcloud alpha transfer appliances orders update` | `--offline-export=[manifest=MANIFEST],[source=SOURCE]` | APPLIANCE FLAGS | Configuration for an offline export transfer, where data is downloaded onto the appliance at Google and copied from the appliance at the customer site. |
| `gcloud alpha transfer appliances orders update` | `--offline-import=OFFLINE_IMPORT` | APPLIANCE FLAGS | Destination for a offline import, where data is loaded onto the appliance at the customer site and ingested at Google. |
| `gcloud alpha transfer appliances orders update` | `--online-import=ONLINE_IMPORT` | APPLIANCE FLAGS | Destination for a online import, where data is loaded onto the appliance and automatically transferred to Cloud Storage whenever it has an internet connection. |
| `gcloud alpha transfer appliances orders update` | `--address=[administrative-area=ADMINISTRATIVE-AREA],[lines=LINES],[locality=LOCALITY],[postal-code=POSTAL-CODE]` | DELIVERY FLAGS | Address where the appliance will be shipped. |
| `gcloud alpha transfer appliances orders update` | `--delivery-notes=DELIVERY_NOTES` | DELIVERY FLAGS | Add any additional details about your order, such as site details and a preference date when the appliance should be delivered. |
| `gcloud alpha transfer appliances orders update` | `--order-contact=[business=BUSINESS],[emails=EMAILS],[name=NAME],[phone=PHONE]` | DELIVERY FLAGS | Contact information for the order. |
| `gcloud alpha transfer appliances orders update` | `--shipping-contact=[business=BUSINESS],[emails=EMAILS],[name=NAME],[phone=PHONE]` | DELIVERY FLAGS | Contact information for the shipment. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`, `ORDER_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the second example of `gcloud alpha transfer appliances describe` in `gcloud help` reads `appliances describe orders describe ORDER`, which does not match any command; it is written as `gcloud alpha transfer appliances orders describe ORDER` (the command defined in this page).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/transfer/appliances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
