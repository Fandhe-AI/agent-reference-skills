---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/encryption-config
---

# gcloud dataplex encryption-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex encryption-config create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex encryption-config create - create a Dataplex encryption
        config resource

SYNOPSIS
    gcloud dataplex encryption-config create
        (ENCRYPTION_CONFIG : --location=LOCATION --organization=ORGANIZATION)
        [--key=KEY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    An EncryptionConfig is created only for CMEK opted in organizations.

EXAMPLES
    To create an EncryptionConfig default in organization test-org-id at
    location us-central1 with key test-key, run:

        $ gcloud dataplex encryption-config create default \
            --location=us-central1 --organization=test-org-id \
            --key='test-key' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Encryption config resource - Arguments and flags that define the Dataplex
     EncryptionConfig you want to create. The arguments in this group can be
     used to specify the attributes of this resource.

     This must be specified.

       ENCRYPTION_CONFIG
          ID of the encryption config or fully qualified identifier for the
          encryption config.

          To set the encryption_config attribute:
          + provide the argument encryption_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument encryption_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

       --organization=ORGANIZATION
          The name of encryption config to use.

          To set the organization attribute:
          + provide the argument encryption_config on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --key=KEY
        The KMS key to use for encryption.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex encryption-config create
```

### gcloud dataplex encryption-config describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the example starts on its own line instead of after "EncryptionConfig:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex encryption-config describe - describe an EncryptionConfig

SYNOPSIS
    gcloud dataplex encryption-config describe
        (ENCRYPTION_CONFIG : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an EncryptionConfig. Displays all the details of an
    EncryptionConfig used for CMEK with valid organization and location.

EXAMPLES
    To describe an EncryptionConfig:

        $ gcloud dataplex encryption-config describe default \
            --location=us-central1 --organization=test-org \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Encryption config resource - encryption_config you want to Describe The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       ENCRYPTION_CONFIG
          ID of the encryption config or fully qualified identifier for the
          encryption config.

          To set the encryption_config attribute:
          + provide the argument encryption_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument encryption_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

       --organization=ORGANIZATION
          Name of the Cloud organization to use.

          To set the organization attribute:
          + provide the argument encryption_config on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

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

        $ gcloud alpha dataplex encryption-config describe
```

### gcloud dataplex encryption-config update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex encryption-config update - update an Encryption Config

SYNOPSIS
    gcloud dataplex encryption-config update
        (ENCRYPTION_CONFIG : --location=LOCATION --organization=ORGANIZATION)
        [--enable-metastore-encryption] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Encryption Config.

EXAMPLES
    To update EncryptionConfig in organization 123 and location us-central1,
    run:

        $ gcloud dataplex encryption-config update \
            organizations/123/locations/us-central1/encryptionConfigs/default --enable-metastore-encryption \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Encryption config resource - Arguments and flags that define the Dataplex
     EncryptionConfig you want to update. The arguments in this group can be
     used to specify the attributes of this resource.

     This must be specified.

       ENCRYPTION_CONFIG
          ID of the encryption config or fully qualified identifier for the
          encryption config.

          To set the encryption_config attribute:
          + provide the argument encryption_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument encryption_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

       --organization=ORGANIZATION
          The name of encryption config to use.

          To set the organization attribute:
          + provide the argument encryption_config on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --enable-metastore-encryption
        Helps user to explicitly enable cmek encryption for dataplex metadata
        storage.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex encryption-config update
```

### gcloud alpha dataplex encryption-config create

```text
NAME
    gcloud alpha dataplex encryption-config create - create a Dataplex
        encryption config resource

SYNOPSIS
    gcloud alpha dataplex encryption-config create
        (ENCRYPTION_CONFIG : --location=LOCATION --organization=ORGANIZATION)
        [--key=KEY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex encryption-config describe

```text
NAME
    gcloud alpha dataplex encryption-config describe - describe an
        EncryptionConfig

SYNOPSIS
    gcloud alpha dataplex encryption-config describe
        (ENCRYPTION_CONFIG : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex encryption-config update

```text
NAME
    gcloud alpha dataplex encryption-config update - update an Encryption
        Config

SYNOPSIS
    gcloud alpha dataplex encryption-config update
        (ENCRYPTION_CONFIG : --location=LOCATION --organization=ORGANIZATION)
        [--enable-metastore-encryption] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex encryption-config create` | `ENCRYPTION_CONFIG` | POSITIONAL ARGUMENTS | ID of the encryption config or fully qualified identifier for the encryption config. |
| `gcloud dataplex encryption-config create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex encryption-config create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of encryption config to use. |
| `gcloud dataplex encryption-config create` | `--key=KEY` | FLAGS | The KMS key to use for encryption. |
| `gcloud dataplex encryption-config describe` | `ENCRYPTION_CONFIG` | POSITIONAL ARGUMENTS | ID of the encryption config or fully qualified identifier for the encryption config. |
| `gcloud dataplex encryption-config describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex encryption-config describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Name of the Cloud organization to use. |
| `gcloud dataplex encryption-config update` | `ENCRYPTION_CONFIG` | POSITIONAL ARGUMENTS | ID of the encryption config or fully qualified identifier for the encryption config. |
| `gcloud dataplex encryption-config update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex encryption-config update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The name of encryption config to use. |
| `gcloud dataplex encryption-config update` | `--enable-metastore-encryption` | FLAGS | Helps user to explicitly enable cmek encryption for dataplex metadata storage. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=us-central1`. An EncryptionConfig is an organization-scoped resource (`--organization`) and has no project attribute, so on this page `--project=PROJECT_ID` is not part of the resource name; it only names the project that gcloud uses for the call. When the name is fully qualified (`organizations/<ID>/locations/<LOCATION>/encryptionConfigs/<ID>`), the `--location` flag is not needed and is not added.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: a `--region` / `--location` that this page adds where the SYNOPSIS requires it takes the value of the full resource name in the example before an "Or with flags" example, or the region or location that the description of the example names; the `REGION` / `LOCATION` placeholder is used only when neither gives one.
- Corrected from the official docs: the help puts the `gcloud dataplex encryption-config create` example on the same line as the sentence before it ("... run:        $ gcloud dataplex encryption-config create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud dataplex encryption-config describe` example on the same line as the sentence before it ("... EncryptionConfig:        $ gcloud dataplex encryption-config describe ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/encryption-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
