---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/data-products/create
---

# gcloud dataplex data-products create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex data-products create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex data-products create - create a Dataplex data product
        resource

SYNOPSIS
    gcloud dataplex data-products create (DATA_PRODUCT : --location=LOCATION)
        --display-name=DISPLAY_NAME --owner-emails=[OWNER_EMAILS,...]
        [--access-groups=ACCESS_GROUPS] [--async] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Dataplex data product resource.

    The data product ID must conform to RFC-1034 and contain only lower-case
    letters (a-z), numbers (0-9), or hyphens, with the first character a
    letter, the last a letter or a number, and a 63 character maximum. If not
    provided, a system generated ID will be used.

EXAMPLES
    To create a Dataplex data product test-dp in location us-central1 with
    display name "test dp" and owner "test@example.com", run:

        $ gcloud dataplex data-products create test-dp \
          --location=us-central1 --display-name="test dp" \
          --owner-emails="test@example.com" \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Data product resource - Arguments and flags that specify the Dataplex Data
     Product you want to create. The arguments in this group can be used to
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

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Display name of the Dataplex data product.

     --owner-emails=[OWNER_EMAILS,...]
        Emails of the data product owners.

OPTIONAL FLAGS
     --access-groups=ACCESS_GROUPS
        List of custom user-defined access groups at the data product level.
        Each access group should be a JSON string. Expected schema: { "id":
        "group-id", "display_name": "display-name", "description":
        "description", "principal": { "google_group": "group-email@example.com"
        } }

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the Dataplex data product.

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

        $ gcloud alpha dataplex data-products create
```

### gcloud alpha dataplex data-products create

```text
NAME
    gcloud alpha dataplex data-products create - create a Dataplex data product
        resource

SYNOPSIS
    gcloud alpha dataplex data-products create
        (DATA_PRODUCT : --location=LOCATION) --display-name=DISPLAY_NAME
        --owner-emails=[OWNER_EMAILS,...] [--access-groups=ACCESS_GROUPS]
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex data-products create` | `DATA_PRODUCT` | POSITIONAL ARGUMENTS | ID of the data product or fully qualified identifier for the data product. |
| `gcloud dataplex data-products create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex data-products create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the Dataplex data product. |
| `gcloud dataplex data-products create` | `--owner-emails=[OWNER_EMAILS,...]` | REQUIRED FLAGS | Emails of the data product owners. |
| `gcloud dataplex data-products create` | `--access-groups=ACCESS_GROUPS` | OPTIONAL FLAGS | List of custom user-defined access groups at the data product level. |
| `gcloud dataplex data-products create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex data-products create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the Dataplex data product. |
| `gcloud dataplex data-products create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test@google.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test@example.com` for `test@google.com`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/data-products/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
