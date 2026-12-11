---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/mac-sign
---

# gcloud kms mac-sign

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms mac-sign

Adapted (not in the official docs): in this help text, the `mac-sign` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms mac-sign - sign a user input file using a MAC key version

SYNOPSIS
    gcloud kms mac-sign --input-file=INPUT_FILE --signature-file=SIGNATURE_FILE
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--skip-integrity-verification] [--version=VERSION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a digital signature of the input file using the provided MAC
    signing key version and saves the base64 encoded signature.

    The required flag signature-file indicates the path to store signature.

    By default, the command performs integrity verification on data sent to and
    received from Cloud KMS. Use --skip-integrity-verification to disable
    integrity verification.

EXAMPLES
    The following command will read the file '/tmp/my/file.to.sign', and sign
    it using the symmetric MAC CryptoKey dont-panic Version 3, and save the
    signature in base64 format to '/tmp/my/signature'.

        $ gcloud kms mac-sign --location=us-central1 --keyring=hitchhiker \
            --key=dont-panic --version=3 --input-file=/tmp/my/file.to.sign \
            --signature-file=/tmp/my/signature \
            --project=PROJECT_ID

REQUIRED FLAGS
     --input-file=INPUT_FILE
        Path to the input file to sign.

     --signature-file=SIGNATURE_FILE
        Path to the signature file to output.

OPTIONAL FLAGS
     --key=KEY
        to use for signing.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --skip-integrity-verification
        Skip integrity verification on request and response API fields.

     --version=VERSION
        Version to use for signing.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms mac-sign

        $ gcloud beta kms mac-sign
```

### gcloud beta kms mac-sign

```text
NAME
    gcloud beta kms mac-sign - sign a user input file using a MAC key version

SYNOPSIS
    gcloud beta kms mac-sign --input-file=INPUT_FILE
        --signature-file=SIGNATURE_FILE [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--skip-integrity-verification]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms mac-sign

```text
NAME
    gcloud alpha kms mac-sign - sign a user input file using a MAC key version

SYNOPSIS
    gcloud alpha kms mac-sign --input-file=INPUT_FILE
        --signature-file=SIGNATURE_FILE [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--skip-integrity-verification]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms mac-sign` | `--input-file=INPUT_FILE` | REQUIRED FLAGS | Path to the input file to sign. |
| `gcloud kms mac-sign` | `--signature-file=SIGNATURE_FILE` | REQUIRED FLAGS | Path to the signature file to output. |
| `gcloud kms mac-sign` | `--key=KEY` | OPTIONAL FLAGS | to use for signing. |
| `gcloud kms mac-sign` | `--keyring=KEYRING` | OPTIONAL FLAGS | Key ring of the key. |
| `gcloud kms mac-sign` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the keyring. |
| `gcloud kms mac-sign` | `--skip-integrity-verification` | OPTIONAL FLAGS | Skip integrity verification on request and response API fields. |
| `gcloud kms mac-sign` | `--version=VERSION` | OPTIONAL FLAGS | Version to use for signing. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `mac-sign` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/mac-sign (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
