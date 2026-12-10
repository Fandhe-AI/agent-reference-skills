---
source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/settings
---

# gcloud logging settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud logging settings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging settings describe - display the settings for the Cloud
        Logging Logs Router

SYNOPSIS
    gcloud logging settings describe
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If kmsKeyName is present in the output, then CMEK is enabled for your
    project, folder, organization or billing-account. You can also find the
    Logs Router service account using this command.

EXAMPLES
    To describe the Logs Router settings for a project, run:

        $ gcloud logging settings describe --project=[PROJECT_ID]

    To describe the Logs Router settings for an organization, run:

        $ gcloud logging settings describe --organization=[ORGANIZATION_ID] \
            --project=PROJECT_ID

        kmsKeyName:
        'projects/my-project/locations/my-location/keyRings/my-keyring/cryptoKeys/key'
        name: 'organizations/[ORGANIZATION_ID]/settings'
        serviceAccountId:
        '[SERVICE_ACCOUNT_ID]@gcp-sa-logging.iam.gserviceaccount.com'

FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the settings to describe.

       --folder=FOLDER_ID
          Folder of the settings to describe.

       --organization=ORGANIZATION_ID
          Organization of the settings to describe.

       --project=PROJECT_ID
          Project of the settings to describe.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging settings describe

        $ gcloud beta logging settings describe
```

### gcloud logging settings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`KEY_RING_ID`, `LOCATION`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging settings update - update the settings for the Cloud Logging
        Logs Router

SYNOPSIS
    gcloud logging settings update
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID)
        [--disable-default-sink] [--storage-location=STORAGE_LOCATION]
        [--clear-kms-key | [--kms-key-name=KMS_KEY_NAME
          : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Use this command to update the --kms-key-name, --storage-location,
    --disable-default-sink and --analytics-mode associated with the Cloud
    Logging Logs Router.

    The Cloud KMS key must already exist and Cloud Logging must have permission
    to access it.

    The storage location must be allowed by Org Policy.

    Customer-managed encryption keys (CMEK) for the Logs Router can currently
    only be configured at the organization-level and will apply to all projects
    in the organization.

EXAMPLES
    To enable CMEK for the Logs Router for an organization, run:

        $ gcloud logging settings update --organization=[ORGANIZATION_ID] \
            --kms-key-name='projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING_ID/cryptoKeys/key' \
            --project=PROJECT_ID

    To disable CMEK for the Logs Router for an organization, run:

        $ gcloud logging settings update --organization=[ORGANIZATION_ID] \
            --clear-kms-key \
            --project=PROJECT_ID

    To update storage location for the Logs Router for an organization, run:

        $ gcloud logging settings update --organization=[ORGANIZATION_ID] \
            --storage-location=[LOCATION_ID] \
            --project=PROJECT_ID

    To update storage location for the Logs Router for a folder, run:

        $ gcloud logging settings update --folder=[FOLDER_ID] \
            --storage-location=[LOCATION_ID] \
            --project=PROJECT_ID

    To disable default sink for the Logs Router for an organization, run:

        $ gcloud logging settings update --organization=[ORGANIZATION_ID] \
            --disable-default-sink=true \
            --project=PROJECT_ID

    To enable default sink for the Logs Router for an organization, run:

        $ gcloud logging settings update --organization=[ORGANIZATION_ID] \
            --disable-default-sink=false \
            --project=PROJECT_ID

    To enable analytics for the log buckets under an organization, run:

        $ gcloud logging settings update --organization=[ORGANIZATION_ID] \
            --disable-default-sink=false --analytics-mode=required \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder to update Logs Router settings for.

       --organization=ORGANIZATION_ID
          Organization to update Logs Router settings for.

OPTIONAL FLAGS
     --disable-default-sink
        Enable or disable _Default sink for the _Default bucket. Specify
        --no-disable-default-sink to enable a disabled _Default sink. Note: It
        only applies to the newly created projects and will not affect the
        projects created before.

     --storage-location=STORAGE_LOCATION
        Update the storage location for _Default bucket and _Required bucket.
        Note: It only applies to the newly created projects and will not affect
        the projects created before.

     At most one of these can be specified:

       --clear-kms-key
          Disable CMEK for the Logs Router by clearing out Cloud KMS cryptokey
          in the organization's CMEK settings.

       Or at least one of these can be specified:

         Key resource - The Cloud KMS (Key Management Service) cryptokey that
         will be used to protect the logs being processed by the Cloud Logging
         Logs Router. The Cloud KMS CryptoKey Encrypter/Decryper role must be
         assigned to the Cloud Logging Logs Router service account. The
         arguments in this group can be used to specify the attributes of this
         resource.

         --kms-key-name=KMS_KEY_NAME
            ID of the key or fully qualified identifier for the key.

            To set the kms-key attribute:
            - provide the argument --kms-key-name on the command line.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --kms-keyring=KMS_KEYRING
            The KMS keyring of the key.

            To set the kms-keyring attribute:
            - provide the argument --kms-key-name on the command line with a
              fully specified name;
            - provide the argument --kms-keyring on the command line.

         --kms-location=KMS_LOCATION
            The Google Cloud location for the key.

            To set the kms-location attribute:
            - provide the argument --kms-key-name on the command line with a
              fully specified name;
            - provide the argument --kms-location on the command line.

         --kms-project=KMS_PROJECT
            The Google Cloud project for the key.

            To set the kms-project attribute:
            - provide the argument --kms-key-name on the command line with a
              fully specified name;
            - provide the argument --kms-project on the command line;
            - set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging settings update

        $ gcloud beta logging settings update
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud logging settings update \
    --organization=[ORGANIZATION_ID] \
    --kms-key-name='projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING_ID/cryptoKeys/key' \
    --project=PROJECT_ID

gcloud logging settings update \
    --organization=[ORGANIZATION_ID] \
    --disable-default-sink \
    --project=PROJECT_ID

gcloud logging settings update \
    --organization=[ORGANIZATION_ID] \
    --no-disable-default-sink \
    --project=PROJECT_ID

gcloud beta logging settings update \
    --organization=[ORGANIZATION_ID] \
    --no-disable-default-sink \
    --analytics-mode=required \
    --project=PROJECT_ID
```

### gcloud beta logging settings describe

```text
NAME
    gcloud beta logging settings describe - display the settings for the Cloud
        Logging Logs Router

SYNOPSIS
    gcloud beta logging settings describe
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging settings update

```text
NAME
    gcloud beta logging settings update - update the settings for the Cloud
        Logging Logs Router

SYNOPSIS
    gcloud beta logging settings update
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID)
        [--disable-default-sink] [--storage-location=STORAGE_LOCATION]
        [--clear-kms-key | [--kms-key-name=KMS_KEY_NAME
          : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging settings describe

```text
NAME
    gcloud alpha logging settings describe - display the settings for the Cloud
        Logging Logs Router

SYNOPSIS
    gcloud alpha logging settings describe
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging settings update

```text
NAME
    gcloud alpha logging settings update - update the settings for the Cloud
        Logging Logs Router

SYNOPSIS
    gcloud alpha logging settings update
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID)
        [--disable-default-sink] [--storage-location=STORAGE_LOCATION]
        [--clear-kms-key | [--kms-key-name=KMS_KEY_NAME
          : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud logging settings describe` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the settings to describe. |
| `gcloud logging settings describe` | `--folder=FOLDER_ID` | FLAGS | Folder of the settings to describe. |
| `gcloud logging settings describe` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the settings to describe. |
| `gcloud logging settings describe` | `--project=PROJECT_ID` | FLAGS | Project of the settings to describe. |
| `gcloud logging settings update` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder to update Logs Router settings for. |
| `gcloud logging settings update` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization to update Logs Router settings for. |
| `gcloud logging settings update` | `--disable-default-sink` | OPTIONAL FLAGS | Enable or disable \_Default sink for the \_Default bucket. |
| `gcloud logging settings update` | `--storage-location=STORAGE_LOCATION` | OPTIONAL FLAGS | Update the storage location for \_Default bucket and \_Required bucket. |
| `gcloud logging settings update` | `--clear-kms-key` | OPTIONAL FLAGS | Disable CMEK for the Logs Router by clearing out Cloud KMS cryptokey in the organization's CMEK settings. |
| `gcloud logging settings update` | `--kms-key-name=KMS_KEY_NAME` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud logging settings update` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud logging settings update` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud logging settings update` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`KEY_RING_ID`, `LOCATION`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): `--disable-default-sink` is a boolean flag that takes no value (gcloud 593.0.0: "ignored explicit argument 'true'"); the runnable form passes `--disable-default-sink` to disable the `_Default` sink and `--no-disable-default-sink` (as the flag description says) to enable it.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the analytics example passes `--analytics-mode`, which the GA command does not have in 593.0.0 ("unrecognized arguments"); `gcloud beta logging settings update` has it, so the runnable form uses the beta command. In addition, `--disable-default-sink` is a boolean flag that takes no value (gcloud 593.0.0: "ignored explicit argument 'false'"); the flag description says to specify `--no-disable-default-sink` to enable a disabled `_Default` sink.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
