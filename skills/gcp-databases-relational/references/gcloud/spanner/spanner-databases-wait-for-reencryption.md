---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/spanner/databases/wait-for-reencryption
---

# gcloud spanner databases wait-for-reencryption

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta spanner databases wait-for-reencryption

Adapted (not in the official docs): in this help text, the `wait-for-reencryption` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_ID`, `INSTANCE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta spanner databases wait-for-reencryption - wait for a Cloud
        Spanner database CMEK re-encryption to converge

SYNOPSIS
    gcloud beta spanner databases wait-for-reencryption
        (DATABASE : --instance=INSTANCE)
        (--clear-kms-keys | --kms-keys=KMS_KEY,[KMS_KEY,...])
        [--endpoint-mode=ENDPOINT_MODE] [--timeout=TIMEOUT; default="4h"]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To wait for a Cloud Spanner database 'DATABASE_ID' to finish re-encrypting
    to KMS keys, run:

        $ gcloud beta spanner databases wait-for-reencryption DATABASE_ID \
            --instance=INSTANCE_ID \
            --kms-keys="projects/PROJECT_ID/locations/location1/keyRings/ring1/cryptoKeys/key1,projects/PROJECT_ID/locations/location2/keyRings/ring2/cryptoKeys/key2" \
            --project=PROJECT_ID

    To wait for a Cloud Spanner database 'DATABASE_ID' to finish reverting to
    Google-managed encryption, run:

        $ gcloud beta spanner databases wait-for-reencryption DATABASE_ID \
            --instance=INSTANCE_ID --clear-kms-keys \
            --project=PROJECT_ID

    To wait with a custom timeout of 30 minutes, run:

        $ gcloud beta spanner databases wait-for-reencryption DATABASE_ID \
            --instance=INSTANCE_ID \
            --kms-keys="projects/PROJECT_ID/locations/location1/keyRings/ring1/cryptoKeys/key1" --timeout=30m \
            --project=PROJECT_ID

    To start an asynchronous KMS key update and then wait for background
    re-encryption to converge, run:

        $ gcloud spanner databases update DATABASE_ID \
            --instance=INSTANCE_ID \
            --kms-keys="projects/PROJECT_ID/locations/location1/keyRings/ring1/cryptoKeys/key1,projects/PROJECT_ID/locations/location2/keyRings/ring2/cryptoKeys/key2" --async \
            --project=PROJECT_ID
        $ gcloud beta spanner databases wait-for-reencryption DATABASE_ID \
            --instance=INSTANCE_ID \
            --kms-keys="projects/PROJECT_ID/locations/location1/keyRings/ring1/cryptoKeys/key1,projects/PROJECT_ID/locations/location2/keyRings/ring2/cryptoKeys/key2" \
            --project=PROJECT_ID
```

### gcloud alpha spanner databases wait-for-reencryption

```text
NAME
    gcloud alpha spanner databases wait-for-reencryption - wait for a Cloud
        Spanner database CMEK re-encryption to converge

SYNOPSIS
    gcloud alpha spanner databases wait-for-reencryption
        (DATABASE : --instance=INSTANCE)
        (--clear-kms-keys | --kms-keys=KMS_KEY,[KMS_KEY,...])
        [--endpoint-mode=ENDPOINT_MODE] [--timeout=TIMEOUT; default="4h"]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta spanner databases wait-for-reencryption` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud beta spanner databases wait-for-reencryption` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The Cloud Spanner instance for the database. |
| `gcloud beta spanner databases wait-for-reencryption` | `--clear-kms-keys` | REQUIRED FLAGS | Wait for the database to converge to Google-managed encryption. |
| `gcloud beta spanner databases wait-for-reencryption` | `--kms-keys=KMS_KEY,[KMS_KEY,...]` | REQUIRED FLAGS | Full set of KMS keys the database's encryption is expected to converge to. |
| `gcloud beta spanner databases wait-for-reencryption` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta spanner databases wait-for-reencryption` | `--timeout=TIMEOUT` | OPTIONAL FLAGS | Maximum time to wait for database CMEK re-encryption to converge. Default: "4h". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `wait-for-reencryption` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DATABASE_ID`, `INSTANCE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/spanner/databases/wait-for-reencryption (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
