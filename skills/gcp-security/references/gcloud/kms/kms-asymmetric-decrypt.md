---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/asymmetric-decrypt
---

# gcloud kms asymmetric-decrypt

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms asymmetric-decrypt

Adapted (not in the official docs): in this help text, the `asymmetric-decrypt` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms asymmetric-decrypt - decrypt an input file using an
        asymmetric-encryption key version

SYNOPSIS
    gcloud kms asymmetric-decrypt --ciphertext-file=CIPHERTEXT_FILE
        --plaintext-file=PLAINTEXT_FILE [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--skip-integrity-verification]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Decrypts the given ciphertext file using the provided asymmetric-encryption
    key version and saves the decrypted data to the plaintext file.

    By default, the command performs integrity verification on data sent to and
    received from Cloud KMS. Use --skip-integrity-verification to disable
    integrity verification.

EXAMPLES
    The following command will read the file '/tmp/my/secret.file.enc', decrypt
    it using the asymmetric CryptoKey dont-panic Version 3 and write the
    plaintext to '/tmp/my/secret.file.dec'.

        $ gcloud kms asymmetric-decrypt --location=us-central1 \
            --keyring=hitchhiker --key=dont-panic --version=3 \
            --ciphertext-file=/tmp/my/secret.file.enc \
            --plaintext-file=/tmp/my/secret.file.dec \
            --project=PROJECT_ID

REQUIRED FLAGS
     --ciphertext-file=CIPHERTEXT_FILE
        File path of the ciphertext file to decrypt.

     --plaintext-file=PLAINTEXT_FILE
        File path of the plaintext file to output.

OPTIONAL FLAGS
     --key=KEY
        to use for asymmetric-decryption.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --skip-integrity-verification
        Skip integrity verification on request and response API fields.

     --version=VERSION
        Version to use for asymmetric-decryption.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms asymmetric-decrypt

        $ gcloud beta kms asymmetric-decrypt
```

### gcloud beta kms asymmetric-decrypt

```text
NAME
    gcloud beta kms asymmetric-decrypt - decrypt an input file using an
        asymmetric-encryption key version

SYNOPSIS
    gcloud beta kms asymmetric-decrypt --ciphertext-file=CIPHERTEXT_FILE
        --plaintext-file=PLAINTEXT_FILE [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--skip-integrity-verification]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms asymmetric-decrypt

```text
NAME
    gcloud alpha kms asymmetric-decrypt - decrypt an input file using an
        asymmetric-encryption key version

SYNOPSIS
    gcloud alpha kms asymmetric-decrypt --ciphertext-file=CIPHERTEXT_FILE
        --plaintext-file=PLAINTEXT_FILE [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--skip-integrity-verification]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms asymmetric-decrypt` | `--ciphertext-file=CIPHERTEXT_FILE` | REQUIRED FLAGS | File path of the ciphertext file to decrypt. |
| `gcloud kms asymmetric-decrypt` | `--plaintext-file=PLAINTEXT_FILE` | REQUIRED FLAGS | File path of the plaintext file to output. |
| `gcloud kms asymmetric-decrypt` | `--key=KEY` | OPTIONAL FLAGS | to use for asymmetric-decryption. |
| `gcloud kms asymmetric-decrypt` | `--keyring=KEYRING` | OPTIONAL FLAGS | Key ring of the key. |
| `gcloud kms asymmetric-decrypt` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the keyring. |
| `gcloud kms asymmetric-decrypt` | `--skip-integrity-verification` | OPTIONAL FLAGS | Skip integrity verification on request and response API fields. |
| `gcloud kms asymmetric-decrypt` | `--version=VERSION` | OPTIONAL FLAGS | Version to use for asymmetric-decryption. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `asymmetric-decrypt` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/asymmetric-decrypt (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
