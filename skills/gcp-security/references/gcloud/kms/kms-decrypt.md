---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/decrypt
---

# gcloud kms decrypt

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms decrypt

Adapted (not in the official docs): in this help text, the `decrypt` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms decrypt - decrypt a ciphertext file using a Cloud KMS key

SYNOPSIS
    gcloud kms decrypt --ciphertext-file=CIPHERTEXT_FILE
        --plaintext-file=PLAINTEXT_FILE
        [--additional-authenticated-data-file=ADDITIONAL_AUTHENTICATED_DATA_FILE]
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--skip-integrity-verification] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud kms decrypt decrypts the given ciphertext file using the given Cloud
    KMS key and writes the result to the named plaintext file. Note that to
    permit users to decrypt using a key, they must be have at least one of the
    following IAM roles for that key: roles/cloudkms.cryptoKeyDecrypter,
    roles/cloudkms.cryptoKeyEncrypterDecrypter.

    Additional authenticated data (AAD) is used as an additional check by Cloud
    KMS to authenticate a decryption request. If an additional authenticated
    data file is provided, its contents must match the additional authenticated
    data provided during encryption and must not be larger than 64KiB. If you
    don't provide a value for --additional-authenticated-data-file, an empty
    string is used. For a thorough explanation of AAD, refer to this guide:
    https://cloud.google.com/kms/docs/additional-authenticated-data

    If --ciphertext-file or --additional-authenticated-data-file is set to '-',
    that file is read from stdin. Note that both files cannot be read from
    stdin. Similarly, if --plaintext-file is set to '-', the decrypted
    plaintext is written to stdout.

    By default, the command performs integrity verification on data sent to and
    received from Cloud KMS. Use --skip-integrity-verification to disable
    integrity verification.

EXAMPLES
    To decrypt the file 'path/to/ciphertext' using the key frodo with key ring
    fellowship and location global and write the plaintext to
    'path/to/plaintext.dec', run:

        $ gcloud kms decrypt --key=frodo --keyring=fellowship \
            --location=global --ciphertext-file=path/to/input/ciphertext \
            --plaintext-file=path/to/output/plaintext.dec \
            --project=PROJECT_ID

    To decrypt the file 'path/to/ciphertext' using the key frodo and the
    additional authenticated data that was used to encrypt the ciphertext, and
    write the decrypted plaintext to stdout, run:

        $ gcloud kms decrypt --key=frodo --keyring=fellowship \
            --location=global \
            --additional-authenticated-data-file=path/to/aad \
            --ciphertext-file=path/to/input/ciphertext --plaintext-file='-' \
            --project=PROJECT_ID

REQUIRED FLAGS
     --ciphertext-file=CIPHERTEXT_FILE
        File path of the ciphertext file to decrypt. This file should contain
        the result of encrypting a file with gcloud kms encrypt.

     --plaintext-file=PLAINTEXT_FILE
        File path of the plaintext file to output.

OPTIONAL FLAGS
     --additional-authenticated-data-file=ADDITIONAL_AUTHENTICATED_DATA_FILE
        File path to the optional file containing the additional authenticated
        data.

     --key=KEY
        Cloud KMS key to use for decryption.
        * For symmetric keys, Cloud KMS detects the decryption key version
          from the ciphertext. If you specify a key version as part of a
          symmetric decryption request, an error is logged and decryption
          fails.
        * For asymmetric keys, the encryption key version can't be detected
          automatically. You must keep track of this information and provide
          the key version in the decryption request. The key version itself is
          not sensitive data and does not need to be encrypted.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --skip-integrity-verification
        Skip integrity verification on request and response API fields.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms decrypt

        $ gcloud beta kms decrypt
```

### gcloud beta kms decrypt

```text
NAME
    gcloud beta kms decrypt - decrypt a ciphertext file using a Cloud KMS key

SYNOPSIS
    gcloud beta kms decrypt --ciphertext-file=CIPHERTEXT_FILE
        --plaintext-file=PLAINTEXT_FILE
        [--additional-authenticated-data-file=ADDITIONAL_AUTHENTICATED_DATA_FILE]
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--skip-integrity-verification] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms decrypt

```text
NAME
    gcloud alpha kms decrypt - decrypt a ciphertext file using a Cloud KMS key

SYNOPSIS
    gcloud alpha kms decrypt --ciphertext-file=CIPHERTEXT_FILE
        --plaintext-file=PLAINTEXT_FILE
        [--additional-authenticated-data-file=ADDITIONAL_AUTHENTICATED_DATA_FILE]
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--skip-integrity-verification] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms decrypt` | `--ciphertext-file=CIPHERTEXT_FILE` | REQUIRED FLAGS | File path of the ciphertext file to decrypt. |
| `gcloud kms decrypt` | `--plaintext-file=PLAINTEXT_FILE` | REQUIRED FLAGS | File path of the plaintext file to output. |
| `gcloud kms decrypt` | `--additional-authenticated-data-file=ADDITIONAL_AUTHENTICATED_DATA_FILE` | OPTIONAL FLAGS | File path to the optional file containing the additional authenticated data. |
| `gcloud kms decrypt` | `--key=KEY` | OPTIONAL FLAGS | Cloud KMS key to use for decryption. \* For symmetric keys, Cloud KMS detects the decryption key version from the ciphertext. |
| `gcloud kms decrypt` | `--keyring=KEYRING` | OPTIONAL FLAGS | Key ring of the key. |
| `gcloud kms decrypt` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the keyring. |
| `gcloud kms decrypt` | `--skip-integrity-verification` | OPTIONAL FLAGS | Skip integrity verification on request and response API fields. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `decrypt` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (the help text above differs only where marked Adapted): the `--key` description says "For asymmetric keys, the encryption key version can't be detected automatically. You must keep track of this information and provide the key version in the decryption request", but `gcloud kms decrypt` has no flag for a key version (the SYNOPSIS lists none) and decrypts with symmetric keys. Decrypt with an asymmetric key with `gcloud kms asymmetric-decrypt --version=VERSION` (see [kms-asymmetric-decrypt.md](./kms-asymmetric-decrypt.md)).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/decrypt (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
