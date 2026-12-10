---
source: https://docs.cloud.google.com/sdk/gcloud/reference/auth/enterprise-certificate-config
---

# gcloud auth enterprise-certificate-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud auth enterprise-certificate-config create linux

Adapted (not in the official docs): in this help text, the `linux` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud auth enterprise-certificate-config create linux - create an
        enterprise-certificate configuration file for Linux

SYNOPSIS
    gcloud auth enterprise-certificate-config create linux --label=LABEL
        --module=MODULE --slot=SLOT [--ecp=ECP] [--ecp-client=ECP_CLIENT]
        [--ecp-http-proxy=ECP_HTTP_PROXY] [--output-file=OUTPUT_FILE]
        [--user-pin=USER_PIN] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a configuration file used by gcloud to use the
    enterprise-certificate-proxy component for mTLS.

EXAMPLES
    To create a credential configuration run:

        $ gcloud auth enterprise-certificate-config create linux \
            --module=$PATH_TO_PKCS11_MODULE --slot=$PKCS11_SLOT_ID \
            --label=$PKCS11_OBJECT_LABEL --user-pin=$PKCS11_USER_PIN \
            --project=PROJECT_ID

REQUIRED FLAGS
     --label=LABEL
        The PKCS #11 label for the target credentials. The certificate, public
        key, and private key MUST have the same label.
        enterprise-certificate-proxy will use all three objects.

     --module=MODULE
        The full file path to the PKCS #11 module.

     --slot=SLOT
        The PKCS #11 slot containing the target credentials.

OPTIONAL FLAGS
     --ecp=ECP
        Provide a custom path to the enterprise-certificate-proxy binary. This
        flag must be the full path to the binary.

     --ecp-client=ECP_CLIENT
        Provide a custom path to the enterprise-certificate-proxy shared client
        library. This flag must be the full path to the shared library.

     --ecp-http-proxy=ECP_HTTP_PROXY
        Provide a custom path to the ECP HTTP proxy binary. This flag must be
        the full path to the binary.

     --output-file=OUTPUT_FILE
        Override the file path that the enterprise-certificate-proxy
        configuration is written to.

     --user-pin=USER_PIN
        The user pin used to login to the PKCS #11 module. If there is no user
        pin leave this field empty.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha auth enterprise-certificate-config create linux

        $ gcloud beta auth enterprise-certificate-config create linux
```

Adapted (not in the official docs): runnable form of the example(s) above: `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud auth enterprise-certificate-config create linux \
    --module="${PATH_TO_PKCS11_MODULE}" \
    --slot="${PKCS11_SLOT_ID}" \
    --label="${PKCS11_OBJECT_LABEL}" \
    --user-pin="${PKCS11_USER_PIN}" \
    --project=PROJECT_ID
```

### gcloud auth enterprise-certificate-config create macos

Adapted (not in the official docs): in this help text, the `macos` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud auth enterprise-certificate-config create macos - create an
        enterprise-certificate configuration file for MacOS

SYNOPSIS
    gcloud auth enterprise-certificate-config create macos --issuer=ISSUER
        [--ecp=ECP] [--ecp-client=ECP_CLIENT] [--ecp-http-proxy=ECP_HTTP_PROXY]
        [--keychain-type=KEYCHAIN_TYPE; default="all"]
        [--output-file=OUTPUT_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a configuration file used by gcloud to use the
    enterprise-certificate-proxy component for mTLS.

EXAMPLES
    To create a credential configuration run:

        $ gcloud auth enterprise-certificate-config create macos \
            --issuer=$CERT_ISSUER \
            --project=PROJECT_ID

REQUIRED FLAGS
     --issuer=ISSUER
        The certificate issuer.

OPTIONAL FLAGS
     --ecp=ECP
        Provide a custom path to the enterprise-certificate-proxy binary. This
        flag must be the full path to the binary.

     --ecp-client=ECP_CLIENT
        Provide a custom path to the enterprise-certificate-proxy shared client
        library. This flag must be the full path to the shared library.

     --ecp-http-proxy=ECP_HTTP_PROXY
        Provide a custom path to the ECP HTTP proxy binary. This flag must be
        the full path to the binary.

     --keychain-type=KEYCHAIN_TYPE; default="all"
        Specify the target keychain(s) for certificate lookup.Accepted values
        are "login", "system", or "all". If omitted,defaults to "all". Use
        "all" to include custom keychains.

     --output-file=OUTPUT_FILE
        Override the file path that the enterprise-certificate-proxy
        configuration is written to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha auth enterprise-certificate-config create macos

        $ gcloud beta auth enterprise-certificate-config create macos
```

Adapted (not in the official docs): runnable form of the example(s) above: `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud auth enterprise-certificate-config create macos \
    --issuer="${CERT_ISSUER}" \
    --project=PROJECT_ID
```

### gcloud auth enterprise-certificate-config create windows

Adapted (not in the official docs): in this help text, the `windows` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud auth enterprise-certificate-config create windows - create an
        enterprise-certificate configuration file for Windows

SYNOPSIS
    gcloud auth enterprise-certificate-config create windows --issuer=ISSUER
        --provider=PROVIDER --store=STORE [--ecp=ECP] [--ecp-client=ECP_CLIENT]
        [--ecp-http-proxy=ECP_HTTP_PROXY] [--output-file=OUTPUT_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a configuration file used by gcloud to use the
    enterprise-certificate-proxy component for mTLS.

EXAMPLES
    To create a credential configuration run:

        $ gcloud auth enterprise-certificate-config create windows \
            --issuer=$CERT_ISSUER --store=$STORE --provider=$PROVIDER \
            --project=PROJECT_ID

REQUIRED FLAGS
     --issuer=ISSUER
        The certificate issuer.

     --provider=PROVIDER
        The Windows secure store provider.

     --store=STORE
        The Windows secure store.

OPTIONAL FLAGS
     --ecp=ECP
        Provide a custom path to the enterprise-certificate-proxy binary. This
        flag must be the full path to the binary.

     --ecp-client=ECP_CLIENT
        Provide a custom path to the enterprise-certificate-proxy shared client
        library. This flag must be the full path to the shared library.

     --ecp-http-proxy=ECP_HTTP_PROXY
        Provide a custom path to the ECP HTTP proxy binary. This flag must be
        the full path to the binary.

     --output-file=OUTPUT_FILE
        Override the file path that the enterprise-certificate-proxy
        configuration is written to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha auth enterprise-certificate-config create windows

        $ gcloud beta auth enterprise-certificate-config create windows
```

Adapted (not in the official docs): runnable form of the example(s) above: `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud auth enterprise-certificate-config create windows \
    --issuer="${CERT_ISSUER}" \
    --store="${STORE}" \
    --provider="${PROVIDER}" \
    --project=PROJECT_ID
```

### gcloud beta auth enterprise-certificate-config create linux

```text
NAME
    gcloud beta auth enterprise-certificate-config create linux - create an
        enterprise-certificate configuration file for Linux

SYNOPSIS
    gcloud beta auth enterprise-certificate-config create linux --label=LABEL
        --module=MODULE --slot=SLOT [--ecp=ECP] [--ecp-client=ECP_CLIENT]
        [--ecp-http-proxy=ECP_HTTP_PROXY] [--output-file=OUTPUT_FILE]
        [--user-pin=USER_PIN] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta auth enterprise-certificate-config create macos

```text
NAME
    gcloud beta auth enterprise-certificate-config create macos - create an
        enterprise-certificate configuration file for MacOS

SYNOPSIS
    gcloud beta auth enterprise-certificate-config create macos --issuer=ISSUER
        [--ecp=ECP] [--ecp-client=ECP_CLIENT] [--ecp-http-proxy=ECP_HTTP_PROXY]
        [--keychain-type=KEYCHAIN_TYPE; default="all"]
        [--output-file=OUTPUT_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta auth enterprise-certificate-config create windows

```text
NAME
    gcloud beta auth enterprise-certificate-config create windows - create an
        enterprise-certificate configuration file for Windows

SYNOPSIS
    gcloud beta auth enterprise-certificate-config create windows
        --issuer=ISSUER --provider=PROVIDER --store=STORE [--ecp=ECP]
        [--ecp-client=ECP_CLIENT] [--ecp-http-proxy=ECP_HTTP_PROXY]
        [--output-file=OUTPUT_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha auth enterprise-certificate-config create linux

```text
NAME
    gcloud alpha auth enterprise-certificate-config create linux - create an
        enterprise-certificate configuration file for Linux

SYNOPSIS
    gcloud alpha auth enterprise-certificate-config create linux --label=LABEL
        --module=MODULE --slot=SLOT [--ecp=ECP] [--ecp-client=ECP_CLIENT]
        [--ecp-http-proxy=ECP_HTTP_PROXY] [--output-file=OUTPUT_FILE]
        [--user-pin=USER_PIN] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha auth enterprise-certificate-config create macos

```text
NAME
    gcloud alpha auth enterprise-certificate-config create macos - create an
        enterprise-certificate configuration file for MacOS

SYNOPSIS
    gcloud alpha auth enterprise-certificate-config create macos
        --issuer=ISSUER [--ecp=ECP] [--ecp-client=ECP_CLIENT]
        [--ecp-http-proxy=ECP_HTTP_PROXY]
        [--keychain-type=KEYCHAIN_TYPE; default="all"]
        [--output-file=OUTPUT_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha auth enterprise-certificate-config create windows

```text
NAME
    gcloud alpha auth enterprise-certificate-config create windows - create an
        enterprise-certificate configuration file for Windows

SYNOPSIS
    gcloud alpha auth enterprise-certificate-config create windows
        --issuer=ISSUER --provider=PROVIDER --store=STORE [--ecp=ECP]
        [--ecp-client=ECP_CLIENT] [--ecp-http-proxy=ECP_HTTP_PROXY]
        [--output-file=OUTPUT_FILE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud auth enterprise-certificate-config create linux` | `--label=LABEL` | REQUIRED FLAGS | The PKCS #11 label for the target credentials. |
| `gcloud auth enterprise-certificate-config create linux` | `--module=MODULE` | REQUIRED FLAGS | The full file path to the PKCS #11 module. |
| `gcloud auth enterprise-certificate-config create linux` | `--slot=SLOT` | REQUIRED FLAGS | The PKCS #11 slot containing the target credentials. |
| `gcloud auth enterprise-certificate-config create linux` | `--ecp=ECP` | OPTIONAL FLAGS | Provide a custom path to the enterprise-certificate-proxy binary. |
| `gcloud auth enterprise-certificate-config create linux` | `--ecp-client=ECP_CLIENT` | OPTIONAL FLAGS | Provide a custom path to the enterprise-certificate-proxy shared client library. |
| `gcloud auth enterprise-certificate-config create linux` | `--ecp-http-proxy=ECP_HTTP_PROXY` | OPTIONAL FLAGS | Provide a custom path to the ECP HTTP proxy binary. |
| `gcloud auth enterprise-certificate-config create linux` | `--output-file=OUTPUT_FILE` | OPTIONAL FLAGS | Override the file path that the enterprise-certificate-proxy configuration is written to. |
| `gcloud auth enterprise-certificate-config create linux` | `--user-pin=USER_PIN` | OPTIONAL FLAGS | The user pin used to login to the PKCS #11 module. |
| `gcloud auth enterprise-certificate-config create macos` | `--issuer=ISSUER` | REQUIRED FLAGS | The certificate issuer. |
| `gcloud auth enterprise-certificate-config create macos` | `--ecp=ECP` | OPTIONAL FLAGS | Provide a custom path to the enterprise-certificate-proxy binary. |
| `gcloud auth enterprise-certificate-config create macos` | `--ecp-client=ECP_CLIENT` | OPTIONAL FLAGS | Provide a custom path to the enterprise-certificate-proxy shared client library. |
| `gcloud auth enterprise-certificate-config create macos` | `--ecp-http-proxy=ECP_HTTP_PROXY` | OPTIONAL FLAGS | Provide a custom path to the ECP HTTP proxy binary. |
| `gcloud auth enterprise-certificate-config create macos` | `--keychain-type=KEYCHAIN_TYPE` | OPTIONAL FLAGS | Specify the target keychain(s) for certificate lookup.Accepted values are "login", "system", or "all". Default: "all". |
| `gcloud auth enterprise-certificate-config create macos` | `--output-file=OUTPUT_FILE` | OPTIONAL FLAGS | Override the file path that the enterprise-certificate-proxy configuration is written to. |
| `gcloud auth enterprise-certificate-config create windows` | `--issuer=ISSUER` | REQUIRED FLAGS | The certificate issuer. |
| `gcloud auth enterprise-certificate-config create windows` | `--provider=PROVIDER` | REQUIRED FLAGS | The Windows secure store provider. |
| `gcloud auth enterprise-certificate-config create windows` | `--store=STORE` | REQUIRED FLAGS | The Windows secure store. |
| `gcloud auth enterprise-certificate-config create windows` | `--ecp=ECP` | OPTIONAL FLAGS | Provide a custom path to the enterprise-certificate-proxy binary. |
| `gcloud auth enterprise-certificate-config create windows` | `--ecp-client=ECP_CLIENT` | OPTIONAL FLAGS | Provide a custom path to the enterprise-certificate-proxy shared client library. |
| `gcloud auth enterprise-certificate-config create windows` | `--ecp-http-proxy=ECP_HTTP_PROXY` | OPTIONAL FLAGS | Provide a custom path to the ECP HTTP proxy binary. |
| `gcloud auth enterprise-certificate-config create windows` | `--output-file=OUTPUT_FILE` | OPTIONAL FLAGS | Override the file path that the enterprise-certificate-proxy configuration is written to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `linux` / `macos` / `windows` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/auth/enterprise-certificate-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
