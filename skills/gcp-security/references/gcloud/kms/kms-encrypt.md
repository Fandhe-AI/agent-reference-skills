---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/encrypt
---

# gcloud kms encrypt

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms encrypt

Adapted (not in the official docs): in this help text, the `encrypt` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms encrypt - encrypt a plaintext file using a key

SYNOPSIS
    gcloud kms encrypt --ciphertext-file=CIPHERTEXT_FILE
        --plaintext-file=PLAINTEXT_FILE
        [--additional-authenticated-data-file=ADDITIONAL_AUTHENTICATED_DATA_FILE]
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--skip-integrity-verification] [--version=VERSION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Encrypts the given plaintext file using the given CryptoKey and writes the
    result to the named ciphertext file. The plaintext file must not be larger
    than 64KiB.

    If an additional authenticated data file is provided, its contents must
    also be provided during decryption. The file must not be larger than 64KiB.

    The flag --version indicates the version of the key to use for encryption.
    By default, the primary version is used.

    If --plaintext-file or --additional-authenticated-data-file is set to '-',
    that file is read from stdin. Similarly, if --ciphertext-file is set to
    '-', the ciphertext is written to stdout.

    By default, the command performs integrity verification on data sent to and
    received from Cloud KMS. Use --skip-integrity-verification to disable
    integrity verification.

EXAMPLES
    The following command will read the file 'path/to/plaintext', encrypt it
    using the CryptoKey frodo with the KeyRing fellowship and Location global,
    and write the ciphertext to 'path/to/ciphertext'.

        $ gcloud kms encrypt --key=frodo --keyring=fellowship \
            --location=global --plaintext-file=path/to/input/plaintext \
            --ciphertext-file=path/to/output/ciphertext \
            --project=PROJECT_ID

REQUIRED FLAGS
     --ciphertext-file=CIPHERTEXT_FILE
        File path of the ciphertext file to output.

     --plaintext-file=PLAINTEXT_FILE
        File path of the plaintext file to encrypt.

OPTIONAL FLAGS
     --additional-authenticated-data-file=ADDITIONAL_AUTHENTICATED_DATA_FILE
        File path to the optional file containing the additional authenticated
        data.

     --key=KEY
        The key to use for encryption.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --skip-integrity-verification
        Skip integrity verification on request and response API fields.

     --version=VERSION
        Version to use for encryption.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms encrypt

        $ gcloud beta kms encrypt
```

### gcloud beta kms encrypt

```text
NAME
    gcloud beta kms encrypt - encrypt a plaintext file using a key

SYNOPSIS
    gcloud beta kms encrypt --ciphertext-file=CIPHERTEXT_FILE
        --plaintext-file=PLAINTEXT_FILE
        [--additional-authenticated-data-file=ADDITIONAL_AUTHENTICATED_DATA_FILE]
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--skip-integrity-verification] [--version=VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms encrypt

```text
NAME
    gcloud alpha kms encrypt - encrypt a plaintext file using a key

SYNOPSIS
    gcloud alpha kms encrypt --ciphertext-file=CIPHERTEXT_FILE
        --plaintext-file=PLAINTEXT_FILE
        [--additional-authenticated-data-file=ADDITIONAL_AUTHENTICATED_DATA_FILE]
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--skip-integrity-verification] [--version=VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms encrypt` | `--ciphertext-file=CIPHERTEXT_FILE` | REQUIRED FLAGS | File path of the ciphertext file to output. |
| `gcloud kms encrypt` | `--plaintext-file=PLAINTEXT_FILE` | REQUIRED FLAGS | File path of the plaintext file to encrypt. |
| `gcloud kms encrypt` | `--additional-authenticated-data-file=ADDITIONAL_AUTHENTICATED_DATA_FILE` | OPTIONAL FLAGS | File path to the optional file containing the additional authenticated data. |
| `gcloud kms encrypt` | `--key=KEY` | OPTIONAL FLAGS | The key to use for encryption. |
| `gcloud kms encrypt` | `--keyring=KEYRING` | OPTIONAL FLAGS | Key ring of the key. |
| `gcloud kms encrypt` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the keyring. |
| `gcloud kms encrypt` | `--skip-integrity-verification` | OPTIONAL FLAGS | Skip integrity verification on request and response API fields. |
| `gcloud kms encrypt` | `--version=VERSION` | OPTIONAL FLAGS | Version to use for encryption. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `encrypt` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/encrypt (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
