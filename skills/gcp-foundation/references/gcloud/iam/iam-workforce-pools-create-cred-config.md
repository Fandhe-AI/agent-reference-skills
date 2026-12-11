---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/create-cred-config
---

# gcloud iam workforce-pools create-cred-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workforce-pools create-cred-config

Adapted (not in the official docs): in this help text, the `create-cred-config` example writes the `--project` value as the `PROJECT_ID` placeholder (a workforce pool has no project component); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workforce-pools create-cred-config - create a configuration file
        for generated credentials

SYNOPSIS
    gcloud iam workforce-pools create-cred-config AUDIENCE
        --output-file=OUTPUT_FILE
        --workforce-pool-user-project=WORKFORCE_POOL_USER_PROJECT
        (--credential-source-file=CREDENTIAL_SOURCE_FILE
          | --credential-source-url=CREDENTIAL_SOURCE_URL
          | --executable-command=EXECUTABLE_COMMAND)
        [--credential-source-field-name=CREDENTIAL_SOURCE_FIELD_NAME]
        [--credential-source-headers=[key=value,...]]
        [--credential-source-type=CREDENTIAL_SOURCE_TYPE]
        [--subject-token-type=SUBJECT_TOKEN_TYPE]
        [--executable-interactive-timeout-millis=EXECUTABLE_INTERACTIVE_TIMEOUT_MILLIS --executable-output-file=EXECUTABLE_OUTPUT_FILE --executable-timeout-millis=EXECUTABLE_TIMEOUT_MILLIS]
        [--service-account=SERVICE_ACCOUNT
          : --service-account-token-lifetime-seconds=SERVICE_ACCOUNT_TOKEN_LIFETIME_SECONDS]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a configuration file to allow access to authenticated
    Google Cloud actions from a variety of external user accounts.

EXAMPLES
    To create a file-sourced credential configuration by using the short-format
    audience, run:

        $ gcloud iam workforce-pools create-cred-config \
            $WORKFORCE_POOL_ID/$PROVIDER_ID \
            --credential-source-file=$PATH_TO_OIDC_ID_TOKEN \
            --workforce-pool-user-project=$PROJECT_NUMBER \
            --output-file=credentials.json \
            --project=PROJECT_ID

    To create a file-sourced credential configuration by using the full
    resource name audience, run:

        $ gcloud iam workforce-pools create-cred-config \
            locations/$REGION/workforcePools/$WORKFORCE_POOL_ID/providers/$PROVIDER_ID --credential-source-file=$PATH_TO_OIDC_ID_TOKEN \
            --workforce-pool-user-project=$PROJECT_NUMBER \
            --output-file=credentials.json \
            --project=PROJECT_ID

    To create a URL-sourced credential configuration for your project, run:

        $ gcloud iam workforce-pools create-cred-config \
            $WORKFORCE_POOL_ID/$PROVIDER_ID \
            --credential-source-url=$URL_FOR_OIDC_TOKEN \
            --credential-source-headers=Key=Value \
            --workforce-pool-user-project=$PROJECT_NUMBER \
            --output-file=credentials.json \
            --project=PROJECT_ID

    To create an executable-source credential configuration for your project,
    run the following command:

        $ gcloud iam workforce-pools create-cred-config \
            $WORKFORCE_POOL_ID/$PROVIDER_ID \
            --executable-command=$EXECUTABLE_COMMAND \
            --executable-timeout-millis=30000 \
            --executable-output-file=$CACHE_FILE \
            --workforce-pool-user-project=$PROJECT_NUMBER \
            --output-file=credentials.json \
            --project=PROJECT_ID

    To use the resulting file for any of these commands, set the
    GOOGLE_APPLICATION_CREDENTIALS environment variable to point to the
    generated file.

POSITIONAL ARGUMENTS
     AUDIENCE
        The workforce pool provider resource name in the format
        "<pool>/<provider>" or
        "locations/<location>/workforcePools/<pool>/providers/<provider>".

REQUIRED FLAGS
     --output-file=OUTPUT_FILE
        Location to store the generated credential configuration file.

     --workforce-pool-user-project=WORKFORCE_POOL_USER_PROJECT
        The client project number used to identify the application (client
        project) to the server when calling Google APIs. The user principal
        must have serviceusage.services.use IAM permission to use the specified
        project.

     Credential types.

     Exactly one of these must be specified:

       --credential-source-file=CREDENTIAL_SOURCE_FILE
          The location of the file which stores the credential.

       --credential-source-url=CREDENTIAL_SOURCE_URL
          The URL to obtain the credential from.

       --executable-command=EXECUTABLE_COMMAND
          The full command to run to retrieve the credential. Must be an
          absolute path for the program including arguments.

OPTIONAL FLAGS
     --credential-source-field-name=CREDENTIAL_SOURCE_FIELD_NAME
        Subject token field name (key) in a JSON credential source.

     --credential-source-headers=[key=value,...]
        Headers to use when querying the credential-source-url.

     --credential-source-type=CREDENTIAL_SOURCE_TYPE
        Format of the credential source (JSON or text).

     --subject-token-type=SUBJECT_TOKEN_TYPE
        The type of token being used for authorization. This defaults to
        urn:ietf:params:oauth:token-type:id_token.

     Arguments for an executable type credential source.

     --executable-interactive-timeout-millis=EXECUTABLE_INTERACTIVE_TIMEOUT_MILLIS
        Timeout duration, in milliseconds, to wait for the executable to finish
        when the command is running in interactive mode.

     --executable-output-file=EXECUTABLE_OUTPUT_FILE
        Absolute path to the file storing the executable response.

     --executable-timeout-millis=EXECUTABLE_TIMEOUT_MILLIS
        Timeout duration, in milliseconds, to wait for the executable to
        finish.

     Service account impersonation options.

     --service-account=SERVICE_ACCOUNT
        Email of the service account to impersonate.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --service-account-token-lifetime-seconds=SERVICE_ACCOUNT_TOKEN_LIFETIME_SECONDS
        Lifetime duration of the service account access token in seconds.
        Defaults to one hour if not specified. If a lifetime greater than one
        hour is required, the service account must be added as an allowed value
        in an Organization Policy that enforces the
        constraints/iam.allowServiceAccountCredentialLifetimeExtension
        constraint.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam workforce-pools create-cred-config

        $ gcloud beta iam workforce-pools create-cred-config
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud iam workforce-pools create-cred-config "${WORKFORCE_POOL_ID}/${PROVIDER_ID}" \
    --credential-source-file="${PATH_TO_OIDC_ID_TOKEN}" \
    --workforce-pool-user-project="${PROJECT_NUMBER}" \
    --output-file=credentials.json \
    --project=PROJECT_ID

gcloud iam workforce-pools create-cred-config "locations/${REGION}/workforcePools/${WORKFORCE_POOL_ID}/providers/${PROVIDER_ID}" \
    --credential-source-file="${PATH_TO_OIDC_ID_TOKEN}" \
    --workforce-pool-user-project="${PROJECT_NUMBER}" \
    --output-file=credentials.json \
    --project=PROJECT_ID

gcloud iam workforce-pools create-cred-config "${WORKFORCE_POOL_ID}/${PROVIDER_ID}" \
    --credential-source-url="${URL_FOR_OIDC_TOKEN}" \
    --credential-source-headers=Key=Value \
    --workforce-pool-user-project="${PROJECT_NUMBER}" \
    --output-file=credentials.json \
    --project=PROJECT_ID

gcloud iam workforce-pools create-cred-config "${WORKFORCE_POOL_ID}/${PROVIDER_ID}" \
    --executable-command="${EXECUTABLE_COMMAND}" \
    --executable-timeout-millis=30000 \
    --executable-output-file="${CACHE_FILE}" \
    --workforce-pool-user-project="${PROJECT_NUMBER}" \
    --output-file=credentials.json \
    --project=PROJECT_ID
```

### gcloud beta iam workforce-pools create-cred-config

```text
NAME
    gcloud beta iam workforce-pools create-cred-config - create a configuration
        file for generated credentials

SYNOPSIS
    gcloud beta iam workforce-pools create-cred-config AUDIENCE
        --output-file=OUTPUT_FILE
        --workforce-pool-user-project=WORKFORCE_POOL_USER_PROJECT
        (--credential-source-file=CREDENTIAL_SOURCE_FILE
          | --credential-source-url=CREDENTIAL_SOURCE_URL
          | --executable-command=EXECUTABLE_COMMAND)
        [--credential-source-field-name=CREDENTIAL_SOURCE_FIELD_NAME]
        [--credential-source-headers=[key=value,...]]
        [--credential-source-type=CREDENTIAL_SOURCE_TYPE]
        [--subject-token-type=SUBJECT_TOKEN_TYPE]
        [--executable-interactive-timeout-millis=EXECUTABLE_INTERACTIVE_TIMEOUT_MILLIS --executable-output-file=EXECUTABLE_OUTPUT_FILE --executable-timeout-millis=EXECUTABLE_TIMEOUT_MILLIS]
        [--service-account=SERVICE_ACCOUNT
          : --service-account-token-lifetime-seconds=SERVICE_ACCOUNT_TOKEN_LIFETIME_SECONDS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools create-cred-config

```text
NAME
    gcloud alpha iam workforce-pools create-cred-config - create a
        configuration file for generated credentials

SYNOPSIS
    gcloud alpha iam workforce-pools create-cred-config AUDIENCE
        --output-file=OUTPUT_FILE
        --workforce-pool-user-project=WORKFORCE_POOL_USER_PROJECT
        (--credential-source-file=CREDENTIAL_SOURCE_FILE
          | --credential-source-url=CREDENTIAL_SOURCE_URL
          | --executable-command=EXECUTABLE_COMMAND)
        [--credential-source-field-name=CREDENTIAL_SOURCE_FIELD_NAME]
        [--credential-source-headers=[key=value,...]]
        [--credential-source-type=CREDENTIAL_SOURCE_TYPE]
        [--subject-token-type=SUBJECT_TOKEN_TYPE]
        [--executable-interactive-timeout-millis=EXECUTABLE_INTERACTIVE_TIMEOUT_MILLIS --executable-output-file=EXECUTABLE_OUTPUT_FILE --executable-timeout-millis=EXECUTABLE_TIMEOUT_MILLIS]
        [--service-account=SERVICE_ACCOUNT
          : --service-account-token-lifetime-seconds=SERVICE_ACCOUNT_TOKEN_LIFETIME_SECONDS]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workforce-pools create-cred-config` | `AUDIENCE` | POSITIONAL ARGUMENTS | The workforce pool provider resource name in the format "\<pool\>/\<provider\>" or "locations/\<location\>/workforcePools/\<pool\>/providers/\<provider\>". |
| `gcloud iam workforce-pools create-cred-config` | `--output-file=OUTPUT_FILE` | REQUIRED FLAGS | Location to store the generated credential configuration file. |
| `gcloud iam workforce-pools create-cred-config` | `--workforce-pool-user-project=WORKFORCE_POOL_USER_PROJECT` | REQUIRED FLAGS | The client project number used to identify the application (client project) to the server when calling Google APIs. |
| `gcloud iam workforce-pools create-cred-config` | `--credential-source-file=CREDENTIAL_SOURCE_FILE` | REQUIRED FLAGS | The location of the file which stores the credential. |
| `gcloud iam workforce-pools create-cred-config` | `--credential-source-url=CREDENTIAL_SOURCE_URL` | REQUIRED FLAGS | The URL to obtain the credential from. |
| `gcloud iam workforce-pools create-cred-config` | `--executable-command=EXECUTABLE_COMMAND` | REQUIRED FLAGS | The full command to run to retrieve the credential. |
| `gcloud iam workforce-pools create-cred-config` | `--credential-source-field-name=CREDENTIAL_SOURCE_FIELD_NAME` | OPTIONAL FLAGS | Subject token field name (key) in a JSON credential source. |
| `gcloud iam workforce-pools create-cred-config` | `--credential-source-headers=[key=value,...]` | OPTIONAL FLAGS | Headers to use when querying the credential-source-url. |
| `gcloud iam workforce-pools create-cred-config` | `--credential-source-type=CREDENTIAL_SOURCE_TYPE` | OPTIONAL FLAGS | Format of the credential source (JSON or text). |
| `gcloud iam workforce-pools create-cred-config` | `--subject-token-type=SUBJECT_TOKEN_TYPE` | OPTIONAL FLAGS | The type of token being used for authorization. |
| `gcloud iam workforce-pools create-cred-config` | `--executable-interactive-timeout-millis=EXECUTABLE_INTERACTIVE_TIMEOUT_MILLIS` | OPTIONAL FLAGS | Timeout duration, in milliseconds, to wait for the executable to finish when the command is running in interactive mode. |
| `gcloud iam workforce-pools create-cred-config` | `--executable-output-file=EXECUTABLE_OUTPUT_FILE` | OPTIONAL FLAGS | Absolute path to the file storing the executable response. |
| `gcloud iam workforce-pools create-cred-config` | `--executable-timeout-millis=EXECUTABLE_TIMEOUT_MILLIS` | OPTIONAL FLAGS | Timeout duration, in milliseconds, to wait for the executable to finish. |
| `gcloud iam workforce-pools create-cred-config` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | Email of the service account to impersonate. |
| `gcloud iam workforce-pools create-cred-config` | `--service-account-token-lifetime-seconds=SERVICE_ACCOUNT_TOKEN_LIFETIME_SECONDS` | OPTIONAL FLAGS | Lifetime duration of the service account access token in seconds. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create-cred-config` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command depends on the `core/project` property; the examples here use `--project=PROJECT_ID` explicitly. A workforce pool is identified by `locations/{location}/workforcePools/{id}`, which has no project component, so `--project` does not select the pool, provider or key: check its full name before the change. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/create-cred-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
