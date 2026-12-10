---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/data-products/update
---

# gcloud dataplex data-products update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex data-products update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`DATA_PRODUCT_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex data-products update - update a Dataplex data product
        resource

SYNOPSIS
    gcloud dataplex data-products update (DATA_PRODUCT : --location=LOCATION)
        [--access-groups=ACCESS_GROUPS] [--async] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--owner-emails=[OWNER_EMAILS,...]]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Dataplex data product resource.

EXAMPLES
    To update display name of data product test-dp in location us-central1,
    run:

        $ gcloud dataplex data-products update test-dp \
          --location=us-central1 --display-name="new dp name" \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Data product resource - Arguments and flags that specify the Dataplex Data
     Product you want to update. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument data_product on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATA_PRODUCT
          ID of the data product or fully qualified identifier for the data
          product.

          To set the data_product attribute:
          + provide the argument data_product on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument data_product on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
     --access-groups=ACCESS_GROUPS
        New access groups to associate with the Dataplex data product. This
        will replace the existing access groups. Each access group should be a
        JSON string. Expected schema: { "id": "group-id", "display_name":
        "display-name", "description": "description", "principal": {
        "google_group": "group-email@example.com" } }

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        New description of the Dataplex data product.

     --display-name=DISPLAY_NAME
        New display name of the Dataplex data product.

     --owner-emails=[OWNER_EMAILS,...]
        New emails of the data product owners.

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

              $ gcloud dataplex data-products update DATA_PRODUCT_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud dataplex data-products update DATA_PRODUCT_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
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

        $ gcloud alpha dataplex data-products update
```

### gcloud alpha dataplex data-products update

```text
NAME
    gcloud alpha dataplex data-products update - update a Dataplex data product
        resource

SYNOPSIS
    gcloud alpha dataplex data-products update
        (DATA_PRODUCT : --location=LOCATION) [--access-groups=ACCESS_GROUPS]
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--owner-emails=[OWNER_EMAILS,...]] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex data-products update` | `DATA_PRODUCT` | POSITIONAL ARGUMENTS | ID of the data product or fully qualified identifier for the data product. |
| `gcloud dataplex data-products update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex data-products update` | `--access-groups=ACCESS_GROUPS` | FLAGS | New access groups to associate with the Dataplex data product. |
| `gcloud dataplex data-products update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex data-products update` | `--description=DESCRIPTION` | FLAGS | New description of the Dataplex data product. |
| `gcloud dataplex data-products update` | `--display-name=DISPLAY_NAME` | FLAGS | New display name of the Dataplex data product. |
| `gcloud dataplex data-products update` | `--owner-emails=[OWNER_EMAILS,...]` | FLAGS | New emails of the data product owners. |
| `gcloud dataplex data-products update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud dataplex data-products update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud dataplex data-products update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud dataplex data-products update` (added: `DATA_PRODUCT_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/data-products/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
