---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/sign-url
---

# gcloud storage sign-url

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage sign-url

Adapted (not in the official docs): in this help text, the `sign-url` example adds `--project=PROJECT_ID` (placeholder); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage sign-url - generate a URL with embedded authentication that
        can be used by anyone

SYNOPSIS
    gcloud storage sign-url URL [URL ...]
        [--duration=DURATION, -d DURATION; default=3600]
        [--headers=[KEY=VALUE,...]]
        [--http-verb=HTTP_VERB, -m HTTP_VERB; default="GET"] [--path-style-url]
        [--private-key-file=PRIVATE_KEY_FILE]
        [--private-key-password=PRIVATE_KEY_PASSWORD, -p PRIVATE_KEY_PASSWORD]
        [--query-params=[KEY=VALUE,...]] [--region=REGION, -r REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud storage sign-url will generate a signed URL that embeds
    authentication data so the URL can be used by someone who does not have a
    Google account. Use the global --impersonate-service-account flag to
    specify the service account that will be used to sign the specified URL or
    authenticate with a service account directly. Otherwise, a service account
    key is required. Please see the Signed URLs documentation
    (https://cloud.google.com/storage/docs/access-control/signed-urls) for
    background about signed URLs.

    Note, gcloud storage sign-url does not support operations on
    sub-directories. For example, unless you have an object named
    some-directory/ stored inside the bucket some-bucket, the following command
    returns an error: gcloud storage sign-url gs://some-bucket/some-directory/.

EXAMPLES
    To create a signed url for downloading an object valid for 10 minutes with
    the credentials of an impersonated service account:

        $ gcloud storage sign-url gs://my-bucket/file.txt --duration=10m \
            --impersonate-service-account=sa@my-project.iam.gserviceaccount.com \
            --project=PROJECT_ID

    To create a signed url that will bill to my-billing-project when already
    authenticated as a service account:

        $ gcloud storage sign-url gs://my-bucket/file.txt \
            --query-params=userProject=my-billing-project \
            --project=PROJECT_ID

    To create a signed url, valid for one hour, for uploading a plain text file
    via HTTP PUT:

        $ gcloud storage sign-url gs://my-bucket/file.txt --http-verb=PUT \
            --duration=1h --headers=content-type=text/plain \
            --impersonate-service-account=sa@my-project.iam.gserviceaccount.com \
            --project=PROJECT_ID

    To create a signed URL that initiates a resumable upload for a plain text
    file using a private key file:

        $ gcloud storage sign-url gs://my-bucket/file.txt --http-verb=POST \
            --headers=x-goog-resumable=start,content-type=text/plain \
            --private-key-file=key.json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     URL [URL ...]
        The URLs to be signed. May contain wildcards.

FLAGS
     --duration=DURATION, -d DURATION; default=3600
        Specifies the duration that the signed url should be valid for, default
        duration is 1 hour. For example 10s for 10 seconds. See $ gcloud topic
        datetimes for information on duration formats.

        The max duration allowed is 12 hours. This limitation exists because
        the system-managed key used to sign the URL may not remain valid after
        12 hours.

        Alternatively, the max duration allowed is 7 days when signing with
        either the --private-key-file flag or an account that authorized with
        gcloud auth activate-service-account.

     --headers=[KEY=VALUE,...]
        Specifies the headers to be used in the signed request. Possible
        headers are listed in the XML API's documentation:
        https://cloud.google.com/storage/docs/xml-api/reference-headers#headers

     --http-verb=HTTP_VERB, -m HTTP_VERB; default="GET"
        Specifies the HTTP verb to be authorized for use with the signed URL,
        default is GET. When using a signed URL to start a resumable upload
        session, you will need to specify the x-goog-resumable:start header in
        the request or else signature validation will fail.

     --path-style-url
        Generate path-style signed URL.

        By default, virtual hosted-style signed URL is generated, except for
        domain-named buckets
        (https://cloud.google.com/storage/docs/domain-name-verification). Use
        this flag to force the generation of path-style signed URL. Signed URL
        generated for domain-named buckets is always path-style. Learn more
        about the two URL styles here
        (https://cloud.google.com/storage/docs/request-endpoints#xml-api).

     --private-key-file=PRIVATE_KEY_FILE
        The service account private key used to generate the cryptographic
        signature for the generated URL. Must be in PKCS12 or JSON format. If
        encrypted, will prompt for the passphrase used to protect the private
        key file (default notasecret).

        Note: Service account keys are a security risk if not managed
        correctly. Review best practices for managing service account keys
        (https://cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys)
        before using this option.

     --private-key-password=PRIVATE_KEY_PASSWORD, -p PRIVATE_KEY_PASSWORD
        Specifies the PRIVATE_KEY_FILE password instead of prompting.

     --query-params=[KEY=VALUE,...]
        Specifies the query parameters to be used in the signed request.
        Possible query parameters are listed in the XML API's documentation:
        https://cloud.google.com/storage/docs/xml-api/reference-headers#query

     --region=REGION, -r REGION
        Specifies the region in which the resources for which you are creating
        signed URLs are stored.

        Default value is auto which will cause gcloud storage sign-url to fetch
        the region for the resource. When auto-detecting the region, the
        current user's credentials, not the credentials from PRIVATE_KEY_FILE,
        are used to fetch the bucket's metadata.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage sign-url
```

### gcloud alpha storage sign-url

```text
NAME
    gcloud alpha storage sign-url - generate a URL with embedded authentication
        that can be used by anyone

SYNOPSIS
    gcloud alpha storage sign-url URL [URL ...]
        [--duration=DURATION, -d DURATION; default=3600]
        [--headers=[KEY=VALUE,...]]
        [--http-verb=HTTP_VERB, -m HTTP_VERB; default="GET"] [--path-style-url]
        [--private-key-file=PRIVATE_KEY_FILE]
        [--private-key-password=PRIVATE_KEY_PASSWORD, -p PRIVATE_KEY_PASSWORD]
        [--query-params=[KEY=VALUE,...]] [--region=REGION, -r REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage sign-url` | `URL [URL ...]` | POSITIONAL ARGUMENTS | The URLs to be signed. |
| `gcloud storage sign-url` | `--duration=DURATION, -d DURATION` | FLAGS | Specifies the duration that the signed url should be valid for, default duration is 1 hour. Default: 3600. |
| `gcloud storage sign-url` | `--headers=[KEY=VALUE,...]` | FLAGS | Specifies the headers to be used in the signed request. |
| `gcloud storage sign-url` | `--http-verb=HTTP_VERB, -m HTTP_VERB` | FLAGS | Specifies the HTTP verb to be authorized for use with the signed URL, default is GET. Default: "GET". |
| `gcloud storage sign-url` | `--path-style-url` | FLAGS | Generate path-style signed URL. |
| `gcloud storage sign-url` | `--private-key-file=PRIVATE_KEY_FILE` | FLAGS | The service account private key used to generate the cryptographic signature for the generated URL. |
| `gcloud storage sign-url` | `--private-key-password=PRIVATE_KEY_PASSWORD, -p PRIVATE_KEY_PASSWORD` | FLAGS | Specifies the PRIVATE\_KEY\_FILE password instead of prompting. |
| `gcloud storage sign-url` | `--query-params=[KEY=VALUE,...]` | FLAGS | Specifies the query parameters to be used in the signed request. |
| `gcloud storage sign-url` | `--region=REGION, -r REGION` | FLAGS | Specifies the region in which the resources for which you are creating signed URLs are stored. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `sign-url` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so the examples here use the `PROJECT_ID` placeholder for the `--project` flag instead of a valid-looking project ID (other values in the examples, such as bucket names, service account addresses and `userProject`, are kept as in the official help text). `--project` does not restrict which bucket the command acts on: bucket names are global and the target is decided by the `gs://` URLs. Replace `PROJECT_ID` and the `gs://` URLs with your values, and before running confirm each bucket and object URL and the project that owns the bucket (for example with `gcloud storage buckets describe gs://BUCKET_NAME`).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/sign-url (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
