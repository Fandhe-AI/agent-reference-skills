---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/storage/tail
---

# gcloud storage tail

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha storage tail

```text
NAME
    gcloud alpha storage tail - outputs the last parts (the tail) of an object
        to stdout

SYNOPSIS
    gcloud alpha storage tail URL [--additional-headers=HEADER=VALUE]
        [--bytes=BYTES; default="1000"] [--follow]
        [--decryption-keys=[DECRYPTION_KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command outputs the last 1000 bytes of an object:

        $ gcloud alpha storage tail gs://my-bucket/object

    The following command outputs the last 100 bytes of an object:

        $ gcloud alpha storage tail gs://my-bucket/object --bytes=100

    The following command continuously streams new data as it is appended to
    the appendable object:

        $ gcloud alpha storage tail gs://my-bucket/appendable-object --follow
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha storage tail` | `URL` | POSITIONAL ARGUMENTS | The URL of the object to tail. |
| `gcloud alpha storage tail` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud alpha storage tail` | `--bytes=BYTES` | FLAGS | Output the last BYTES bytes of the object, or use +BYTES to output starting with byte BYTES of the object (capped at object size). Default: "1000". |
| `gcloud alpha storage tail` | `--follow` | FLAGS | Output the last B bytes of the appendable object and continuously streams new bytes appended to the appendable object. |
| `gcloud alpha storage tail` | `--decryption-keys=[DECRYPTION_KEY,...]` | ENCRYPTION FLAGS | A comma-separated list of customer-supplied encryption keys (RFC 4648 section 4 base64-encoded AES256 strings) that will be used to decrypt Cloud Storage objects. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/storage/tail (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
