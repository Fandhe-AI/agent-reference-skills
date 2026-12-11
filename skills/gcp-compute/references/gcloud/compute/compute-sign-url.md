---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/sign-url
---

# gcloud compute sign-url

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute sign-url

```text
NAME
    gcloud compute sign-url - sign specified URL for use with Cloud CDN Signed
        URLs

SYNOPSIS
    gcloud compute sign-url URL --expires-in=EXPIRES_IN
        --key-file=LOCAL_FILE_PATH --key-name=KEY_NAME [--validate]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute sign-url generates a signed URL for the specified URL and
    optionally validates the response by sending a request to the signed URL.

    Cloud CDN Signed URLs give you a way to serve responses from the globally
    distributed CDN cache, even if the request needs to be authorized.

    Signed URLs are a mechanism to temporarily give a client access to a
    private resource without requiring additional authorization. To achieve
    this, the full request URL that should be allowed is hashed and
    cryptographically signed. By using the signed URL you give it, that one
    request will be considered authorized to receive the requested content.

    Generally, a signed URL can be used by anyone who has it. However, it is
    usually only intended to be used by the client that was directly given the
    URL. To mitigate this, they expire at a time chosen by the issuer. To
    minimize the risk of a signed URL being shared, it is recommended that the
    signed URL be set to expire as soon as possible.

    A 128-bit secret key is used for signing the URLs.

    The URLs to sign have the following restrictions:

      o The URL scheme must be either HTTP or HTTPS.
      o The URLs must not contain the query parameters: Expires, KeyName or
        Signature, since they are used for signing.
      o The URL must not have a fragment.

POSITIONAL ARGUMENTS
     URL
        The URL to sign.

REQUIRED FLAGS
     --expires-in=EXPIRES_IN
        The duration for which the signed URL will be valid. For example,
        specifying 12h will cause the signed URL to be valid up to 12 hours.
        See $ gcloud topic datetimes for information on duration formats.

     --key-file=LOCAL_FILE_PATH
        The file containing the RFC 4648 Section 5 base64url encoded 128-bit
        secret key for Cloud CDN Signed URL. It is vital that the key is
        strongly random. One way to generate such a key is with the following
        command:

            head -c 16 /dev/random | base64 | tr +/ -_ > [KEY_FILE_NAME]

     --key-name=KEY_NAME
        Name of the Cloud CDN Signed URL key.

OPTIONAL FLAGS
     --validate
        If provided, validates the generated signed URL by sending a HEAD
        request and prints out the HTTP response code.

        If the signed URL is valid, the result should be the same as the
        response code sent by the backend. If it isn't, recheck the key name
        and the contents of the key file, and ensure that expires-in is set to
        at least several seconds and that the clock on the computer running
        this command is accurate.

        If not provided, the generated signed URL is not verified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute sign-url

        $ gcloud beta compute sign-url
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute sign-url URL_ID \
    --expires-in=EXPIRES_IN \
    --key-file=LOCAL_FILE_PATH \
    --key-name=KEY_NAME
```

### gcloud beta compute sign-url

```text
NAME
    gcloud beta compute sign-url - sign specified URL for use with Cloud CDN
        Signed URLs

SYNOPSIS
    gcloud beta compute sign-url URL --expires-in=EXPIRES_IN
        --key-file=LOCAL_FILE_PATH --key-name=KEY_NAME [--validate]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute sign-url

```text
NAME
    gcloud alpha compute sign-url - sign specified URL for use with Cloud CDN
        Signed URLs

SYNOPSIS
    gcloud alpha compute sign-url URL --expires-in=EXPIRES_IN
        --key-file=LOCAL_FILE_PATH --key-name=KEY_NAME [--validate]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute sign-url` | `URL` | POSITIONAL ARGUMENTS | The URL to sign. |
| `gcloud compute sign-url` | `--expires-in=EXPIRES_IN` | REQUIRED FLAGS | The duration for which the signed URL will be valid. |
| `gcloud compute sign-url` | `--key-file=LOCAL_FILE_PATH` | REQUIRED FLAGS | The file containing the RFC 4648 Section 5 base64url encoded 128-bit secret key for Cloud CDN Signed URL. |
| `gcloud compute sign-url` | `--key-name=KEY_NAME` | REQUIRED FLAGS | Name of the Cloud CDN Signed URL key. |
| `gcloud compute sign-url` | `--validate` | OPTIONAL FLAGS | If provided, validates the generated signed URL by sending a HEAD request and prints out the HTTP response code. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute sign-url` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute sign-url`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/sign-url (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
