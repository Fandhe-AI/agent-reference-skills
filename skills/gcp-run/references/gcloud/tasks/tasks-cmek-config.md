---
source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/cmek-config
---

# gcloud tasks cmek-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud tasks cmek-config describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud tasks cmek-config describe - get CMEK configuration for Cloud Tasks
        in the specified location

SYNOPSIS
    gcloud tasks cmek-config describe --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get CMEK configuration for Cloud Tasks in the specified location.

EXAMPLES
    To get a CMEK config:

        $ gcloud tasks cmek-config describe --location=my-location \
            --project=PROJECT_ID

REQUIRED FLAGS
     --location=LOCATION
        Google Cloud location for the KMS key.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha tasks cmek-config describe

        $ gcloud beta tasks cmek-config describe
```

### gcloud tasks cmek-config update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`KEY_RING_ID`, `LOCATION`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud tasks cmek-config update - enable, disable, or edit CMEK
        configuration for Cloud Tasks in the specified location

SYNOPSIS
    gcloud tasks cmek-config update [--location=LOCATION]
        [--clear-kms-key | [--kms-key-name=KMS_KEY_NAME
          : --kms-keyring=KMS_KEYRING --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enable, disable, or edit CMEK configuration for Cloud Tasks in the
    specified location.

EXAMPLES
    To update a CMEK config:

        $ gcloud tasks cmek-config update \
          --kms-key-name=projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING_ID/cryptoKeys/key \
          --project=PROJECT_ID

FLAGS
     --location=LOCATION
        Google Cloud location for the KMS key.

     Flags for Clearing or Updating CMEK Resource

     At most one of these can be specified:

       Flags for clearing CMEK Resource key.

       --clear-kms-key
          Disables CMEK for Cloud Tasks in the specified location by clearing
          the Cloud KMS cryptokey from the Cloud Tasks project and CMEK
          configuration.

       Flags for Updating CMEK Resource key

       --kms-key-name=KMS_KEY_NAME
          Fully qualified identifier for the key or just the key ID. The latter
          requires that the --kms-keyring and --kms-project flags be provided
          too.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --kms-keyring=KMS_KEYRING
          KMS keyring of the KMS key.

       --kms-project=KMS_PROJECT
          Google Cloud project for the KMS key.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha tasks cmek-config update

        $ gcloud beta tasks cmek-config update
```

### gcloud beta tasks cmek-config describe

```text
NAME
    gcloud beta tasks cmek-config describe - get CMEK configuration for Cloud
        Tasks in the specified location

SYNOPSIS
    gcloud beta tasks cmek-config describe --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta tasks cmek-config update

```text
NAME
    gcloud beta tasks cmek-config update - enable, disable, or edit CMEK
        configuration for Cloud Tasks in the specified location

SYNOPSIS
    gcloud beta tasks cmek-config update [--location=LOCATION]
        [--clear-kms-key | [--kms-key-name=KMS_KEY_NAME
          : --kms-keyring=KMS_KEYRING --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha tasks cmek-config describe

```text
NAME
    gcloud alpha tasks cmek-config describe - get CMEK configuration for Cloud
        Tasks in the specified location

SYNOPSIS
    gcloud alpha tasks cmek-config describe --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha tasks cmek-config update

```text
NAME
    gcloud alpha tasks cmek-config update - enable, disable, or edit CMEK
        configuration for Cloud Tasks in the specified location

SYNOPSIS
    gcloud alpha tasks cmek-config update [--location=LOCATION]
        [--clear-kms-key | [--kms-key-name=KMS_KEY_NAME
          : --kms-keyring=KMS_KEYRING --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud tasks cmek-config describe` | `--location=LOCATION` | REQUIRED FLAGS | Google Cloud location for the KMS key. |
| `gcloud tasks cmek-config update` | `--location=LOCATION` | FLAGS | Google Cloud location for the KMS key. |
| `gcloud tasks cmek-config update` | `--clear-kms-key` | FLAGS | Disables CMEK for Cloud Tasks in the specified location by clearing the Cloud KMS cryptokey from the Cloud Tasks project and CMEK configuration. |
| `gcloud tasks cmek-config update` | `--kms-key-name=KMS_KEY_NAME` | FLAGS | Fully qualified identifier for the key or just the key ID. |
| `gcloud tasks cmek-config update` | `--kms-keyring=KMS_KEYRING` | FLAGS | KMS keyring of the KMS key. |
| `gcloud tasks cmek-config update` | `--kms-project=KMS_PROJECT` | FLAGS | Google Cloud project for the KMS key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`KEY_RING_ID`, `LOCATION`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/cmek-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
