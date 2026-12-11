---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/ls
---

# gcloud storage ls

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage ls

Adapted (not in the official docs): in this help text, the `ls` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage ls - list Cloud Storage buckets and objects

SYNOPSIS
    gcloud storage ls [PATH ...] [--additional-headers=HEADER=VALUE]
        [--all-versions, -a] [--buckets, -b] [--etag, -e] [--exhaustive]
        [--fetch-encrypted-object-hashes] [--format=FORMAT]
        [--metadata-filter=METADATA_FILTER] [--next-page-token=NEXT_PAGE_TOKEN]
        [--read-paths-from-stdin, -I] [--readable-sizes] [--recursive, -R, -r]
        [--soft-deleted] [--full, -L | --json, -j | --long, -l]
        [--decryption-keys=[DECRYPTION_KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List your Cloud Storage buckets in a project and objects in a bucket. This
    command treats forward slashes in object names as directories. See below
    for examples of how to use wildcards to get the listing behavior you want.

EXAMPLES
    The following command lists the buckets in the default project:

        $ gcloud storage ls \
            --project=PROJECT_ID

    The following command lists the buckets in the specified project:

        $ gcloud storage ls --project=PROJECT_ID

    The following command lists the contents of a bucket:

        $ gcloud storage ls gs://my-bucket \
            --project=PROJECT_ID

    You can use wildcards (https://cloud.google.com/storage/docs/wildcards) to
    match multiple paths (including multiple buckets). Bucket wildcards are
    expanded to match only buckets contained in your current project. The
    following command matches .txt objects that begin with log and that are
    stored in buckets in your project that begin with my-b:

        $ gcloud storage ls gs://my-b*/log*.txt \
            --project=PROJECT_ID

    You can use double-star wildcards to match zero or more directory levels in
    a path. The following command matches all .txt objects in a bucket.

        $ gcloud storage ls gs://my-bucket/**/*.txt \
            --project=PROJECT_ID

    The wildcard ** retrieves a flat list of objects in a single API call and
    does not match prefixes. The following command would not match
    gs://my-bucket/dir/log.txt:

        $ gcloud storage ls gs://my-bucket/**/dir \
            --project=PROJECT_ID

    Double-star expansion also can not be combined with other expressions in a
    given path segment and operates as a single star in that context. For
    example, the command gs://my-bucket/dir**/log.txt is treated as
    gs://my-bucket/dir*/log.txt. To get the recursive behavior, the command
    should instead be written the following way:

        gs://my-bucket/dir*/**/log.txt

    The following command lists all items recursively with formatting by using
    --recursive:

        $ gcloud storage ls --recursive gs://bucket \
            --project=PROJECT_ID

    Recursive listings are similar to ** except recursive listings include line
    breaks and header formatting for each subdirectory.

    The following command filters objects based on specified filter while
    listing. Note that the flag is only supported for Google Cloud Storage URLs
    and only applies to objects. This means that directories or buckets will
    still be listed even if they do not contain objects that match the filter.

        $ gcloud storage ls gs://my-bucket \
            --metadata-filter='contexts."foo"="bar"' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [PATH ...]
        The path of objects and directories to list. The path must begin with
        gs:// and is allowed to contain wildcard characters.

FLAGS
     --additional-headers=HEADER=VALUE
        Includes arbitrary headers in storage API calls. Accepts a comma
        separated list of key=value pairs, e.g. header1=value1,header2=value2.
        Overrides the default storage/additional_headers property value for
        this command invocation.

     --all-versions, -a
        Include noncurrent object versions in the listing. This flag is
        typically only useful for buckets with object versioning
        (https://cloud.google.com/storage/docs/object-versioning) enabled. If
        combined with the --long option, the metageneration for each listed
        object is also included.

     --buckets, -b
        When given a bucket URL, only return buckets. Useful for avoiding the
        rule that prints the top-level objects of buckets matching a query.
        Typically used in combination with --full to get the full metadata of
        buckets.

     --etag, -e
        Include ETag metadata in listings that use the --long flag.

     --exhaustive
        For features like soft delete, the API may return an empty list. If
        present, continue querying. This may incur costs from repeated LIST
        calls and may not return any additional objects.

     --fetch-encrypted-object-hashes
        API requests to the LIST endpoint do not fetch the hashes for encrypted
        objects by default. If this flag is set, a GET request is sent for each
        encrypted object in order to fetch hashes. This can significantly
        increase the cost of the command.

     --format=FORMAT
        Use "gsutil" to get the style of the older gsutil CLI. (e.g.
        "--format=gsutil"). Other format values (e.g. "json") do not work. See
        different ls flags and commands for alternative formatting.

     --metadata-filter=METADATA_FILTER
        Server side filtering for objects. Works only for Google Cloud Storage
        URLs. The filter only works for objects, and not directories or
        buckets, which means commands like storage ls and storage du will still
        list directories or buckets even if they do not contain any objects
        matching the filter. See
        https://cloud.google.com/storage/docs/listing-objects#filter-by-object-contexts-syntax
        for more details.

     --next-page-token=NEXT_PAGE_TOKEN
        Page token for resuming LIST calls.

     --read-paths-from-stdin, -I
        Read the list of URLs from stdin.

     --readable-sizes
        When used with --long, print object sizes in human readable format,
        such as 1 KiB, 234 MiB, or 2 GiB.

     --recursive, -R, -r
        Recursively list the contents of any directories that match the path
        expression.

     --soft-deleted
        Displays soft-deleted resources only. For objects, it will exclude live
        and noncurrent ones.

     At most one of these can be specified:

       --full, -L
          List all available metadata about items in rows.

       --json, -j
          List all available metadata about items as a JSON dump.

       --long, -l
          For objects only. List size in bytes, creation time, and URL.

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

        $ gcloud alpha storage ls
```

### gcloud alpha storage ls

```text
NAME
    gcloud alpha storage ls - list Cloud Storage buckets and objects

SYNOPSIS
    gcloud alpha storage ls [PATH ...] [--additional-headers=HEADER=VALUE]
        [--all-versions, -a] [--buckets, -b] [--etag, -e] [--exhaustive]
        [--fetch-encrypted-object-hashes] [--format=FORMAT]
        [--metadata-filter=METADATA_FILTER] [--next-page-token=NEXT_PAGE_TOKEN]
        [--read-paths-from-stdin, -I] [--readable-sizes] [--recursive, -R, -r]
        [--soft-deleted] [--full, -L | --json, -j | --long, -l]
        [--decryption-keys=[DECRYPTION_KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage ls` | `[PATH ...]` | POSITIONAL ARGUMENTS | The path of objects and directories to list. |
| `gcloud storage ls` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud storage ls` | `--all-versions, -a` | FLAGS | Include noncurrent object versions in the listing. |
| `gcloud storage ls` | `--buckets, -b` | FLAGS | When given a bucket URL, only return buckets. |
| `gcloud storage ls` | `--etag, -e` | FLAGS | Include ETag metadata in listings that use the --long flag. |
| `gcloud storage ls` | `--exhaustive` | FLAGS | For features like soft delete, the API may return an empty list. |
| `gcloud storage ls` | `--fetch-encrypted-object-hashes` | FLAGS | API requests to the LIST endpoint do not fetch the hashes for encrypted objects by default. |
| `gcloud storage ls` | `--format=FORMAT` | FLAGS | Use "gsutil" to get the style of the older gsutil CLI. |
| `gcloud storage ls` | `--metadata-filter=METADATA_FILTER` | FLAGS | Server side filtering for objects. |
| `gcloud storage ls` | `--next-page-token=NEXT_PAGE_TOKEN` | FLAGS | Page token for resuming LIST calls. |
| `gcloud storage ls` | `--read-paths-from-stdin, -I` | FLAGS | Read the list of URLs from stdin. |
| `gcloud storage ls` | `--readable-sizes` | FLAGS | When used with --long, print object sizes in human readable format, such as 1 KiB, 234 MiB, or 2 GiB. |
| `gcloud storage ls` | `--recursive, -R, -r` | FLAGS | Recursively list the contents of any directories that match the path expression. |
| `gcloud storage ls` | `--soft-deleted` | FLAGS | Displays soft-deleted resources only. |
| `gcloud storage ls` | `--full, -L` | FLAGS | List all available metadata about items in rows. |
| `gcloud storage ls` | `--json, -j` | FLAGS | List all available metadata about items as a JSON dump. |
| `gcloud storage ls` | `--long, -l` | FLAGS | For objects only. |
| `gcloud storage ls` | `--decryption-keys=[DECRYPTION_KEY,...]` | ENCRYPTION FLAGS | A comma-separated list of customer-supplied encryption keys (RFC 4648 section 4 base64-encoded AES256 strings) that will be used to decrypt Cloud Storage objects. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `ls` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could run against the `core/project` property or a project you did not intend; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. A `gs://` URL names a bucket globally, so `--project` does not change which bucket or object a URL targets: before a change, confirm that the bucket belongs to the project you expect (for example with `gcloud storage buckets describe gs://BUCKET_NAME --format="value(project_number)"`) and check the URL itself.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/ls (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
