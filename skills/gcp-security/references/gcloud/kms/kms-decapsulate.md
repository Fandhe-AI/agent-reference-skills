---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/decapsulate
---

# gcloud kms decapsulate

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms decapsulate

Adapted (not in the official docs): in this help text, the `decapsulate` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms decapsulate - decapsulate an input file using a
        key-encapsulation key version

SYNOPSIS
    gcloud kms decapsulate --ciphertext-file=CIPHERTEXT_FILE
        --shared-secret-file=SHARED_SECRET_FILE [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--skip-integrity-verification]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Decapsulates the given ciphertext file using the provided key-encapsulation
    key version and saves the decapsulated shared secret to the shared secret
    file.

    By default, the command performs integrity verification on data sent to and
    received from Cloud KMS. Use --skip-integrity-verification to disable
    integrity verification.

EXAMPLES
    The following command will read the file '/tmp/my/secret.file.enc',
    decapsulate it using the key encapsulation CryptoKey my-key Version 3 and
    write the shared secret to '/tmp/my/secret.file.dec'.

        $ gcloud kms decapsulate --location=us-central1 \
            --keyring=my-keyring --key=my-key --version=3 \
            --ciphertext-file=/tmp/my/secret.file.enc \
            --shared-secret-file=/tmp/my/secret.file.dec \
            --project=PROJECT_ID

REQUIRED FLAGS
     --ciphertext-file=CIPHERTEXT_FILE
        File path of the ciphertext file to decapsulate.

     --shared-secret-file=SHARED_SECRET_FILE
        File path of the shared secret file to output.

OPTIONAL FLAGS
     --key=KEY
        to use for decapsulation.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --skip-integrity-verification
        Skip integrity verification on request and response API fields.

     --version=VERSION
        Version to use for decapsulation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms decapsulate

        $ gcloud beta kms decapsulate
```

### gcloud beta kms decapsulate

```text
NAME
    gcloud beta kms decapsulate - decapsulate an input file using a
        key-encapsulation key version

SYNOPSIS
    gcloud beta kms decapsulate --ciphertext-file=CIPHERTEXT_FILE
        --shared-secret-file=SHARED_SECRET_FILE [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--skip-integrity-verification]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms decapsulate

```text
NAME
    gcloud alpha kms decapsulate - decapsulate an input file using a
        key-encapsulation key version

SYNOPSIS
    gcloud alpha kms decapsulate --ciphertext-file=CIPHERTEXT_FILE
        --shared-secret-file=SHARED_SECRET_FILE [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--skip-integrity-verification]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms decapsulate` | `--ciphertext-file=CIPHERTEXT_FILE` | REQUIRED FLAGS | File path of the ciphertext file to decapsulate. |
| `gcloud kms decapsulate` | `--shared-secret-file=SHARED_SECRET_FILE` | REQUIRED FLAGS | File path of the shared secret file to output. |
| `gcloud kms decapsulate` | `--key=KEY` | OPTIONAL FLAGS | to use for decapsulation. |
| `gcloud kms decapsulate` | `--keyring=KEYRING` | OPTIONAL FLAGS | Key ring of the key. |
| `gcloud kms decapsulate` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the keyring. |
| `gcloud kms decapsulate` | `--skip-integrity-verification` | OPTIONAL FLAGS | Skip integrity verification on request and response API fields. |
| `gcloud kms decapsulate` | `--version=VERSION` | OPTIONAL FLAGS | Version to use for decapsulation. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `decapsulate` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/decapsulate (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
