---
source: https://docs.cloud.google.com/sdk/gcloud/reference/parametermanager/parameters/update
---

# gcloud parametermanager parameters update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud parametermanager parameters update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PARAMETER_ID`), also in its description; the `update` example adds a field to change (`--parameter-format=json`) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud parametermanager parameters update - updates the metadata of an
        Parameter Manager parameter resource

SYNOPSIS
    gcloud parametermanager parameters update PARAMETER [--location=LOCATION]
        [--parameter-format=PARAMETER_FORMAT] [--request-id=REQUEST_ID]
        [--key-ring=KEY_RING --clear-kms-key | --kms-key=KMS_KEY]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the metadata of a parameter (e.g. labels). This command will return
    an error if you specify a parameter that does not exist.

EXAMPLES
    To update a parameter PARAMETER_ID in location global run:

        $ gcloud parametermanager parameters update PARAMETER_ID \
            --location=global \
            --project=PROJECT_ID --parameter-format=json

POSITIONAL ARGUMENTS
     Parameter resource - Identifier. [Output only] The resource name of the
     Parameter in the format projects/*/locations/*/parameters/*. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument parameter on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument parameter on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       PARAMETER
          ID of the parameter or fully qualified identifier for the parameter.

          To set the parameter attribute:
          + provide the argument parameter on the command line.

FLAGS
     --location=LOCATION
        For resources [parameter, kms-key], provides fallback value for
        resource location attribute. When the resource's full URI path is not
        provided, location will fallback to this flag value.

     --parameter-format=PARAMETER_FORMAT
        Specifies the format of a Parameter. PARAMETER_FORMAT must be one of:

         json
            JSON format.
         unformatted
            Unformatted.
         yaml
            YAML format.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     Arguments for the kms key.

     All arguments needed to update kms_key.

     --key-ring=KEY_RING
        The keyRing id of the cryptoKey resource.

        To set the key-ring attribute:
        * provide the argument --current on the command line with a fully
          specified name;
        * provide the argument --key-ring on the command line.

     Update kms_key.

     At most one of these can be specified:

       --clear-kms-key
          Clear kms_key value and set to null.

       CryptoKey resource - Set kms_key to new value.

       Customer managed encryption key (CMEK) to use for encrypting the
       Parameter Versions. If not set, the default Google-managed encryption
       key will be used. Cloud KMS CryptoKeys must reside in the same location
       as the Parameter. The expected format is
       projects/*/locations/*/keyRings/*/cryptoKeys/*. This represents a Cloud
       resource. (NOTE) Some attributes are not given arguments in this group
       but can be set in other ways.

       To set the project attribute:
        + provide the argument --kms-key on the command line with a fully
          specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --kms-key on the command line with a fully
          specified name;
        + provide the argument --location on the command line.

       To set the key-ring attribute:
        + provide the argument --kms-key on the command line with a fully
          specified name;
        + provide the argument --key-ring on the command line.

       --kms-key=KMS_KEY
          ID of the cryptoKey or fully qualified identifier for the cryptoKey.

          To set the crypto-key attribute:
          + provide the argument --kms-key on the command line.

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Labels as key value pairs.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. Labels as key value
            pairs.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the parametermanager/v1 API. The full documentation for
    this API can be found at:
    https://cloud.google.com/secret-manager/parameter-manager/docs/overview

NOTES
    This variant is also available:

        $ gcloud beta parametermanager parameters update
```

### gcloud beta parametermanager parameters update

```text
NAME
    gcloud beta parametermanager parameters update - updates the metadata of an
        Parameter Manager parameter resource

SYNOPSIS
    gcloud beta parametermanager parameters update PARAMETER
        [--location=LOCATION] [--parameter-format=PARAMETER_FORMAT]
        [--request-id=REQUEST_ID]
        [--key-ring=KEY_RING --clear-kms-key | --kms-key=KMS_KEY]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud parametermanager parameters update` | `PARAMETER` | POSITIONAL ARGUMENTS | ID of the parameter or fully qualified identifier for the parameter. |
| `gcloud parametermanager parameters update` | `--location=LOCATION` | FLAGS | For resources \[parameter, kms-key\], provides fallback value for resource location attribute. |
| `gcloud parametermanager parameters update` | `--parameter-format=PARAMETER_FORMAT` | FLAGS | Specifies the format of a Parameter. |
| `gcloud parametermanager parameters update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud parametermanager parameters update` | `--key-ring=KEY_RING` | FLAGS | The keyRing id of the cryptoKey resource. |
| `gcloud parametermanager parameters update` | `--clear-kms-key` | FLAGS | Clear kms\_key value and set to null. |
| `gcloud parametermanager parameters update` | `--kms-key=KMS_KEY` | FLAGS | ID of the cryptoKey or fully qualified identifier for the cryptoKey. |
| `gcloud parametermanager parameters update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud parametermanager parameters update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud parametermanager parameters update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud parametermanager parameters update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PARAMETER_ID`), also in their descriptions.
- Corrected from the official docs (update example): the `gcloud parametermanager parameters update` example in `gcloud help` names no field to change (it passes only the resource to change and its location); the example here adds `--parameter-format=json`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (the help text above is verbatim): the `--key-ring` description of `update` says to set the key-ring attribute by "provide the argument --current on the command line with a fully specified name", but `update` has no `--current` flag (the SYNOPSIS does not list it, and gcloud 593.0.0 rejects it as an unrecognized argument); the CryptoKey resource description on this page says "provide the argument --kms-key on the command line with a fully specified name".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/parametermanager/parameters/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
