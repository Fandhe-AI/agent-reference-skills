---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/cat
---

# gcloud storage cat

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage cat

Adapted (not in the official docs): in this help text, the `cat` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage cat - outputs the contents of one or more URLs to stdout

SYNOPSIS
    gcloud storage cat URL [URL ...] [--additional-headers=HEADER=VALUE]
        [--display-url, -d] [--range=RANGE, -r RANGE]
        [--decryption-keys=[DECRYPTION_KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    The cat command outputs the contents of one or more URLs to stdout. While
    the cat command does not compute a checksum, it is otherwise equivalent to
    doing:

        $ gcloud storage cp url... -

    (The final '-' causes gcloud to stream the output to stdout.)

EXAMPLES
    The following command writes all text files in a bucket to stdout:

        $ gcloud storage cat gs://bucket/*.txt \
            --project=PROJECT_ID

    The following command outputs a short header describing file.txt, along
    with its contents:

        $ gcloud storage cat -d gs://my-bucket/file.txt \
            --project=PROJECT_ID

    The following command outputs bytes 256-939 of file.txt:

        $ gcloud storage cat -r 256-939 gs://my-bucket/file.txt \
            --project=PROJECT_ID

    The following command outputs the last 5 bytes of file.txt:

        $ gcloud storage cat -r -5 gs://my-bucket/file.txt \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     URL [URL ...]
        The url of objects to list.

FLAGS
     --additional-headers=HEADER=VALUE
        Includes arbitrary headers in storage API calls. Accepts a comma
        separated list of key=value pairs, e.g. header1=value1,header2=value2.
        Overrides the default storage/additional_headers property value for
        this command invocation.

     --display-url, -d
        Prints the header before each object.

     --range=RANGE, -r RANGE
        Causes gcloud storage to output just the specified byte range of the
        object. In a case where "start" = 'x', and "end" = 'y', ranges take the
        form: x-y (e.g., -r 256-5939), x- (e.g., -r 256-), -y (e.g., -r -5)

        When offsets start at 0, x-y means to return bytes x through y
        (inclusive), x- means to return bytes x through the end of the object,
        and -y changes the role of y. If -y is present, then it returns the
        last y bytes of the object.

        If the bytes are out of range of the object, then nothing is printed

ENCRYPTION FLAGS
     --decryption-keys=[DECRYPTION_KEY,...]
        A comma-separated list of customer-supplied encryption keys (RFC 4648
        section 4 base64-encoded AES256 strings) that will be used to decrypt
        Cloud Storage objects. Data encrypted with a customer-managed
        encryption key (CMEK) is decrypted automatically, so CMEKs do not need
        to be listed here.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage cat
```

### gcloud alpha storage cat

```text
NAME
    gcloud alpha storage cat - outputs the contents of one or more URLs to
        stdout

SYNOPSIS
    gcloud alpha storage cat URL [URL ...] [--additional-headers=HEADER=VALUE]
        [--display-url, -d] [--range=RANGE, -r RANGE]
        [--decryption-keys=[DECRYPTION_KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage cat` | `URL [URL ...]` | POSITIONAL ARGUMENTS | The url of objects to list. |
| `gcloud storage cat` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud storage cat` | `--display-url, -d` | FLAGS | Prints the header before each object. |
| `gcloud storage cat` | `--range=RANGE, -r RANGE` | FLAGS | Causes gcloud storage to output just the specified byte range of the object. |
| `gcloud storage cat` | `--decryption-keys=[DECRYPTION_KEY,...]` | ENCRYPTION FLAGS | A comma-separated list of customer-supplied encryption keys (RFC 4648 section 4 base64-encoded AES256 strings) that will be used to decrypt Cloud Storage objects. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of the read-only `cat` command): the `cat` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could read an object from a bucket you did not intend; the examples here use `--project=PROJECT_ID`, which sets the project that the command runs against (quota and billing) but does not limit which existing bucket a `gs://BUCKET` URL refers to, because bucket names are global across projects. Replace it and the bucket and object names in the example with your values, and confirm the bucket name and its owning project before reading.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/cat (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
