---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/create-cred-config
---

# gcloud iam workload-identity-pools create-cred-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workload-identity-pools create-cred-config

Adapted (not in the official docs): in this help text, the `create-cred-config` example adds `--credential-cert-configuration-output-file=CREDENTIAL_CERT_CONFIGURATION_OUTPUT_FILE`, `--credential-cert-trust-chain-path=CREDENTIAL_CERT_TRUST_CHAIN_PATH`, which the SYNOPSIS requires; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workload-identity-pools create-cred-config - create a
        configuration file for generated credentials

SYNOPSIS
    gcloud iam workload-identity-pools create-cred-config AUDIENCE
        --output-file=OUTPUT_FILE
        (--aws | --azure | --credential-source-url=CREDENTIAL_SOURCE_URL
          | --executable-command=EXECUTABLE_COMMAND
          | --credential-cert-path=CREDENTIAL_CERT_PATH
          --credential-source-file=CREDENTIAL_SOURCE_FILE)
        [--actor-token-field-name=ACTOR_TOKEN_FIELD_NAME]
        [--actor-token-type=ACTOR_TOKEN_TYPE] [--app-id-uri=APP_ID_URI]
        [--credential-source-field-name=CREDENTIAL_SOURCE_FIELD_NAME]
        [--credential-source-headers=[key=value,...]]
        [--credential-source-type=CREDENTIAL_SOURCE_TYPE] [--enable-imdsv2]
        [--sts-location=STS_LOCATION] [--subject-token-type=SUBJECT_TOKEN_TYPE]
        [--credential-cert-private-key-path=CREDENTIAL_CERT_PRIVATE_KEY_PATH
          : --credential-cert-configuration-output-file=CREDENTIAL_CERT_CONFIGURATION_OUTPUT_FILE --credential-cert-trust-chain-path=CREDENTIAL_CERT_TRUST_CHAIN_PATH]
        [--executable-output-file=EXECUTABLE_OUTPUT_FILE
          --executable-timeout-millis=EXECUTABLE_TIMEOUT_MILLIS]
        [--service-account=SERVICE_ACCOUNT
          : --service-account-token-lifetime-seconds=SERVICE_ACCOUNT_TOKEN_LIFETIME_SECONDS]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a configuration file to allow access to authenticated
    Google Cloud actions from a variety of external accounts.

EXAMPLES
    To create a file-sourced credential configuration for your project, run:

        $ gcloud iam workload-identity-pools create-cred-config \
            projects/$PROJECT_NUMBER/locations/$REGION/workloadIdentityPools/$WORKLOAD_POOL_ID/providers/$PROVIDER_ID \
            --service-account=$EMAIL \
            --credential-source-file=$PATH_TO_OIDC_ID_TOKEN \
            --output-file=credentials.json

    To create a URL-sourced credential configuration for your project, run:

        $ gcloud iam workload-identity-pools create-cred-config \
            projects/$PROJECT_NUMBER/locations/$REGION/workloadIdentityPools/$WORKLOAD_POOL_ID/providers/$PROVIDER_ID \
            --service-account=$EMAIL \
            --credential-source-url=$URL_FOR_OIDC_TOKEN \
            --credential-source-headers=Key=Value \
            --output-file=credentials.json

    To create an executable-source credential configuration for your project,
    run the following command:

        $ gcloud iam workload-identity-pools create-cred-config \
            projects/$PROJECT_NUMBER/locations/$REGION/workloadIdentityPools/$WORKLOAD_POOL_ID/providers/$PROVIDER_ID \
            --executable-command=$EXECUTABLE_COMMAND \
            --executable-timeout-millis=30000 \
            --executable-output-file=$CACHE_FILE \
            --output-file=credentials.json

    To create an AWS-based credential configuration for your project, run:

        $ gcloud iam workload-identity-pools create-cred-config \
            projects/$PROJECT_NUMBER/locations/$REGION/workloadIdentityPools/$WORKLOAD_POOL_ID/providers/$PROVIDER_ID \
            --service-account=$EMAIL --aws --enable-imdsv2 \
            --output-file=credentials.json

    To create an Azure-based credential configuration for your project, run:

        $ gcloud iam workload-identity-pools create-cred-config \
            projects/$PROJECT_NUMBER/locations/$REGION/workloadIdentityPools/$WORKLOAD_POOL_ID/providers/$PROVIDER_ID \
            --service-account=$EMAIL --azure \
            --app-id-uri=$URI_FOR_AZURE_APP_ID \
            --output-file=credentials.json

    To create an X.509 certificate-based credential configuration for your
    project, run:

        $ gcloud iam workload-identity-pools create-cred-config \
            projects/$PROJECT_NUMBER/locations/$REGION/workloadIdentityPools/$WORKLOAD_POOL_ID/providers/$PROVIDER_ID \
            --service-account=$EMAIL \
            --credential-cert-path=$PATH_TO_CERTIFICATE_FILE \
            --credential-cert-private-key-path=$PATH_TO_PRIVATE_KEY_FILE \
            --output-file=credentials.json \
            --credential-cert-configuration-output-file=CREDENTIAL_CERT_CONFIGURATION_OUTPUT_FILE \
            --credential-cert-trust-chain-path=CREDENTIAL_CERT_TRUST_CHAIN_PATH

    To create a hybrid file-sourced and X.509 certificate-bound credential
    configuration with an actor token for your project, run:

        $ gcloud iam workload-identity-pools create-cred-config \
            projects/$PROJECT_NUMBER/locations/$REGION/workloadIdentityPools/$WORKLOAD_POOL_ID/providers/$PROVIDER_ID \
            --credential-source-file=$PATH_TO_JSON_TOKENS \
            --credential-source-field-name=$SUBJECT_TOKEN_FIELD \
            --actor-token-field-name=$ACTOR_TOKEN_FIELD \
            --credential-cert-path=$PATH_TO_CERTIFICATE_FILE \
            --credential-cert-private-key-path=$PATH_TO_PRIVATE_KEY_FILE \
            --output-file=credentials.json \
            --credential-cert-configuration-output-file=CREDENTIAL_CERT_CONFIGURATION_OUTPUT_FILE \
            --credential-cert-trust-chain-path=CREDENTIAL_CERT_TRUST_CHAIN_PATH

    To use the resulting file for any of these commands, set the
    GOOGLE_APPLICATION_CREDENTIALS environment variable to point to the
    generated file

POSITIONAL ARGUMENTS
     AUDIENCE
        The workload identity pool provider fully qualified identifier.

REQUIRED FLAGS
     --output-file=OUTPUT_FILE
        Location to store the generated credential configuration file.

     Credential types.

     Exactly one of these must be specified:

       --aws
          Use AWS.

       --azure
          Use Azure.

       --credential-source-url=CREDENTIAL_SOURCE_URL
          URL to obtain the credential from.

       --executable-command=EXECUTABLE_COMMAND
          The full command to run to retrieve the credential. Must be an
          absolute path for the program including arguments.

       Or at least one of these can be specified:

         File and/or X.509 certificate credential sources.

         --credential-cert-path=CREDENTIAL_CERT_PATH
            Path of the X.509 certificate file. Can be used standalone for
            X.509 certificate-based credentials or combined with
            --credential-source-file for certificate-bound token exchanges.

         --credential-source-file=CREDENTIAL_SOURCE_FILE
            Location of the credential source file.

OPTIONAL FLAGS
     --actor-token-field-name=ACTOR_TOKEN_FIELD_NAME
        The field name in the JSON credential source file containing the actor
        token. Must be used with --credential-source-file and
        --credential-source-field-name.

     --actor-token-type=ACTOR_TOKEN_TYPE
        The type of actor token being used for authorization. This defaults to
        urn:ietf:params:oauth:token-type:jwt.

     --app-id-uri=APP_ID_URI
        The custom Application ID URI for the Azure access token.

     --credential-source-field-name=CREDENTIAL_SOURCE_FIELD_NAME
        Subject token field name (key) in a JSON credential source.

     --credential-source-headers=[key=value,...]
        Headers to use when querying the credential-source-url.

     --credential-source-type=CREDENTIAL_SOURCE_TYPE
        Format of the credential source (JSON or text).

     --enable-imdsv2
        Adds the AWS IMDSv2 session token Url to the credential source to
        enforce the AWS IMDSv2 flow.

     --sts-location=STS_LOCATION
        The location to use for the Security Token Service token endpoint. For
        example, specifying us-central1 will configure the client to use the
        regional endpoint sts.us-central1.rep.googleapis.com. If not specified,
        the global endpoint sts.googleapis.com is used.

     --subject-token-type=SUBJECT_TOKEN_TYPE
        The type of token being used for authorization. This defaults to
        urn:ietf:params:oauth:token-type:jwt.

     Arguments for configuring X.509 certificates.

     --credential-cert-private-key-path=CREDENTIAL_CERT_PRIVATE_KEY_PATH
        Path of the X.509 private key file.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --credential-cert-configuration-output-file=CREDENTIAL_CERT_CONFIGURATION_OUTPUT_FILE
        Path for the certificate configuration file. If specified, a
        certificate configuration file will be created at the specified path.
        If not specified, the certificate configuration will be created at the
        default gcloud location.

     --credential-cert-trust-chain-path=CREDENTIAL_CERT_TRUST_CHAIN_PATH
        Path for the trust chain file. A trust chain file is required if there
        are intermediate certificates in the certificate chain in between the
        root certificate stored in the workload identity pool provider trust
        store. This trust chain file should be a list of PEM certificates, with
        the leaf certificate at the top.

     Arguments for an executable type credential source.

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

        $ gcloud alpha iam workload-identity-pools create-cred-config

        $ gcloud beta iam workload-identity-pools create-cred-config
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud iam workload-identity-pools create-cred-config "projects/${PROJECT_NUMBER}/locations/${REGION}/workloadIdentityPools/${WORKLOAD_POOL_ID}/providers/${PROVIDER_ID}" \
    --service-account="${EMAIL}" \
    --credential-source-file="${PATH_TO_OIDC_ID_TOKEN}" \
    --output-file=credentials.json

gcloud iam workload-identity-pools create-cred-config "projects/${PROJECT_NUMBER}/locations/${REGION}/workloadIdentityPools/${WORKLOAD_POOL_ID}/providers/${PROVIDER_ID}" \
    --service-account="${EMAIL}" \
    --credential-source-url="${URL_FOR_OIDC_TOKEN}" \
    --credential-source-headers=Key=Value \
    --output-file=credentials.json

gcloud iam workload-identity-pools create-cred-config "projects/${PROJECT_NUMBER}/locations/${REGION}/workloadIdentityPools/${WORKLOAD_POOL_ID}/providers/${PROVIDER_ID}" \
    --executable-command="${EXECUTABLE_COMMAND}" \
    --executable-timeout-millis=30000 \
    --executable-output-file="${CACHE_FILE}" \
    --output-file=credentials.json

gcloud iam workload-identity-pools create-cred-config "projects/${PROJECT_NUMBER}/locations/${REGION}/workloadIdentityPools/${WORKLOAD_POOL_ID}/providers/${PROVIDER_ID}" \
    --service-account="${EMAIL}" \
    --aws \
    --enable-imdsv2 \
    --output-file=credentials.json

gcloud iam workload-identity-pools create-cred-config "projects/${PROJECT_NUMBER}/locations/${REGION}/workloadIdentityPools/${WORKLOAD_POOL_ID}/providers/${PROVIDER_ID}" \
    --service-account="${EMAIL}" \
    --azure \
    --app-id-uri="${URI_FOR_AZURE_APP_ID}" \
    --output-file=credentials.json

gcloud iam workload-identity-pools create-cred-config "projects/${PROJECT_NUMBER}/locations/${REGION}/workloadIdentityPools/${WORKLOAD_POOL_ID}/providers/${PROVIDER_ID}" \
    --service-account="${EMAIL}" \
    --credential-cert-path="${PATH_TO_CERTIFICATE_FILE}" \
    --credential-cert-private-key-path="${PATH_TO_PRIVATE_KEY_FILE}" \
    --output-file=credentials.json \
    --credential-cert-configuration-output-file=CREDENTIAL_CERT_CONFIGURATION_OUTPUT_FILE \
    --credential-cert-trust-chain-path=CREDENTIAL_CERT_TRUST_CHAIN_PATH

gcloud iam workload-identity-pools create-cred-config "projects/${PROJECT_NUMBER}/locations/${REGION}/workloadIdentityPools/${WORKLOAD_POOL_ID}/providers/${PROVIDER_ID}" \
    --credential-source-file="${PATH_TO_JSON_TOKENS}" \
    --credential-source-field-name="${SUBJECT_TOKEN_FIELD}" \
    --actor-token-field-name="${ACTOR_TOKEN_FIELD}" \
    --credential-cert-path="${PATH_TO_CERTIFICATE_FILE}" \
    --credential-cert-private-key-path="${PATH_TO_PRIVATE_KEY_FILE}" \
    --output-file=credentials.json \
    --credential-cert-configuration-output-file=CREDENTIAL_CERT_CONFIGURATION_OUTPUT_FILE \
    --credential-cert-trust-chain-path=CREDENTIAL_CERT_TRUST_CHAIN_PATH
```

### gcloud beta iam workload-identity-pools create-cred-config

```text
NAME
    gcloud beta iam workload-identity-pools create-cred-config - create a
        configuration file for generated credentials

SYNOPSIS
    gcloud beta iam workload-identity-pools create-cred-config AUDIENCE
        --output-file=OUTPUT_FILE
        (--aws | --azure | --credential-source-url=CREDENTIAL_SOURCE_URL
          | --executable-command=EXECUTABLE_COMMAND
          | --credential-cert-path=CREDENTIAL_CERT_PATH
          --credential-source-file=CREDENTIAL_SOURCE_FILE)
        [--actor-token-field-name=ACTOR_TOKEN_FIELD_NAME]
        [--actor-token-type=ACTOR_TOKEN_TYPE] [--app-id-uri=APP_ID_URI]
        [--credential-source-field-name=CREDENTIAL_SOURCE_FIELD_NAME]
        [--credential-source-headers=[key=value,...]]
        [--credential-source-type=CREDENTIAL_SOURCE_TYPE] [--enable-imdsv2]
        [--sts-location=STS_LOCATION] [--subject-token-type=SUBJECT_TOKEN_TYPE]
        [--credential-cert-private-key-path=CREDENTIAL_CERT_PRIVATE_KEY_PATH
          : --credential-cert-configuration-output-file=CREDENTIAL_CERT_CONFIGURATION_OUTPUT_FILE --credential-cert-trust-chain-path=CREDENTIAL_CERT_TRUST_CHAIN_PATH]
        [--executable-output-file=EXECUTABLE_OUTPUT_FILE
          --executable-timeout-millis=EXECUTABLE_TIMEOUT_MILLIS]
        [--service-account=SERVICE_ACCOUNT
          : --service-account-token-lifetime-seconds=SERVICE_ACCOUNT_TOKEN_LIFETIME_SECONDS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workload-identity-pools create-cred-config

```text
NAME
    gcloud alpha iam workload-identity-pools create-cred-config - create a
        configuration file for generated credentials

SYNOPSIS
    gcloud alpha iam workload-identity-pools create-cred-config AUDIENCE
        --output-file=OUTPUT_FILE
        (--aws | --azure | --credential-source-url=CREDENTIAL_SOURCE_URL
          | --executable-command=EXECUTABLE_COMMAND
          | --credential-cert-path=CREDENTIAL_CERT_PATH
          --credential-source-file=CREDENTIAL_SOURCE_FILE)
        [--actor-token-field-name=ACTOR_TOKEN_FIELD_NAME]
        [--actor-token-type=ACTOR_TOKEN_TYPE] [--app-id-uri=APP_ID_URI]
        [--credential-source-field-name=CREDENTIAL_SOURCE_FIELD_NAME]
        [--credential-source-headers=[key=value,...]]
        [--credential-source-type=CREDENTIAL_SOURCE_TYPE] [--enable-imdsv2]
        [--sts-location=STS_LOCATION] [--subject-token-type=SUBJECT_TOKEN_TYPE]
        [--credential-cert-private-key-path=CREDENTIAL_CERT_PRIVATE_KEY_PATH
          : --credential-cert-configuration-output-file=CREDENTIAL_CERT_CONFIGURATION_OUTPUT_FILE --credential-cert-trust-chain-path=CREDENTIAL_CERT_TRUST_CHAIN_PATH]
        [--executable-output-file=EXECUTABLE_OUTPUT_FILE
          --executable-timeout-millis=EXECUTABLE_TIMEOUT_MILLIS]
        [--service-account=SERVICE_ACCOUNT
          : --service-account-token-lifetime-seconds=SERVICE_ACCOUNT_TOKEN_LIFETIME_SECONDS]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workload-identity-pools create-cred-config` | `AUDIENCE` | POSITIONAL ARGUMENTS | The workload identity pool provider fully qualified identifier. |
| `gcloud iam workload-identity-pools create-cred-config` | `--output-file=OUTPUT_FILE` | REQUIRED FLAGS | Location to store the generated credential configuration file. |
| `gcloud iam workload-identity-pools create-cred-config` | `--aws` | REQUIRED FLAGS | Use AWS. |
| `gcloud iam workload-identity-pools create-cred-config` | `--azure` | REQUIRED FLAGS | Use Azure. |
| `gcloud iam workload-identity-pools create-cred-config` | `--credential-source-url=CREDENTIAL_SOURCE_URL` | REQUIRED FLAGS | URL to obtain the credential from. |
| `gcloud iam workload-identity-pools create-cred-config` | `--executable-command=EXECUTABLE_COMMAND` | REQUIRED FLAGS | The full command to run to retrieve the credential. |
| `gcloud iam workload-identity-pools create-cred-config` | `--credential-cert-path=CREDENTIAL_CERT_PATH` | REQUIRED FLAGS | Path of the X.509 certificate file. |
| `gcloud iam workload-identity-pools create-cred-config` | `--credential-source-file=CREDENTIAL_SOURCE_FILE` | REQUIRED FLAGS | Location of the credential source file. |
| `gcloud iam workload-identity-pools create-cred-config` | `--actor-token-field-name=ACTOR_TOKEN_FIELD_NAME` | OPTIONAL FLAGS | The field name in the JSON credential source file containing the actor token. |
| `gcloud iam workload-identity-pools create-cred-config` | `--actor-token-type=ACTOR_TOKEN_TYPE` | OPTIONAL FLAGS | The type of actor token being used for authorization. |
| `gcloud iam workload-identity-pools create-cred-config` | `--app-id-uri=APP_ID_URI` | OPTIONAL FLAGS | The custom Application ID URI for the Azure access token. |
| `gcloud iam workload-identity-pools create-cred-config` | `--credential-source-field-name=CREDENTIAL_SOURCE_FIELD_NAME` | OPTIONAL FLAGS | Subject token field name (key) in a JSON credential source. |
| `gcloud iam workload-identity-pools create-cred-config` | `--credential-source-headers=[key=value,...]` | OPTIONAL FLAGS | Headers to use when querying the credential-source-url. |
| `gcloud iam workload-identity-pools create-cred-config` | `--credential-source-type=CREDENTIAL_SOURCE_TYPE` | OPTIONAL FLAGS | Format of the credential source (JSON or text). |
| `gcloud iam workload-identity-pools create-cred-config` | `--enable-imdsv2` | OPTIONAL FLAGS | Adds the AWS IMDSv2 session token Url to the credential source to enforce the AWS IMDSv2 flow. |
| `gcloud iam workload-identity-pools create-cred-config` | `--sts-location=STS_LOCATION` | OPTIONAL FLAGS | The location to use for the Security Token Service token endpoint. |
| `gcloud iam workload-identity-pools create-cred-config` | `--subject-token-type=SUBJECT_TOKEN_TYPE` | OPTIONAL FLAGS | The type of token being used for authorization. |
| `gcloud iam workload-identity-pools create-cred-config` | `--credential-cert-private-key-path=CREDENTIAL_CERT_PRIVATE_KEY_PATH` | OPTIONAL FLAGS | Path of the X.509 private key file. |
| `gcloud iam workload-identity-pools create-cred-config` | `--credential-cert-configuration-output-file=CREDENTIAL_CERT_CONFIGURATION_OUTPUT_FILE` | OPTIONAL FLAGS | Path for the certificate configuration file. |
| `gcloud iam workload-identity-pools create-cred-config` | `--credential-cert-trust-chain-path=CREDENTIAL_CERT_TRUST_CHAIN_PATH` | OPTIONAL FLAGS | Path for the trust chain file. |
| `gcloud iam workload-identity-pools create-cred-config` | `--executable-output-file=EXECUTABLE_OUTPUT_FILE` | OPTIONAL FLAGS | Absolute path to the file storing the executable response. |
| `gcloud iam workload-identity-pools create-cred-config` | `--executable-timeout-millis=EXECUTABLE_TIMEOUT_MILLIS` | OPTIONAL FLAGS | Timeout duration, in milliseconds, to wait for the executable to finish. |
| `gcloud iam workload-identity-pools create-cred-config` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | Email of the service account to impersonate. |
| `gcloud iam workload-identity-pools create-cred-config` | `--service-account-token-lifetime-seconds=SERVICE_ACCOUNT_TOKEN_LIFETIME_SECONDS` | OPTIONAL FLAGS | Lifetime duration of the service account access token in seconds. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: examples that omit the `--credential-cert-configuration-output-file` / `--credential-cert-trust-chain-path` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--credential-cert-configuration-output-file=CREDENTIAL_CERT_CONFIGURATION_OUTPUT_FILE` / `--credential-cert-trust-chain-path=CREDENTIAL_CERT_TRUST_CHAIN_PATH`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/create-cred-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
