---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/rm
---

# gcloud storage rm

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage rm

Adapted (not in the official docs): in this help text, the `rm` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage rm - delete objects and buckets

SYNOPSIS
    gcloud storage rm [URLS ...] [--additional-headers=HEADER=VALUE]
        [--all-versions, -a] [--continue-on-error, -c]
        [--exclude-managed-folders] [--read-paths-from-stdin, -I]
        [--recursive, -R, -r]
        [--if-generation-match=GENERATION
          --if-metageneration-match=METAGENERATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete objects and buckets.

EXAMPLES
    The following command deletes a Cloud Storage object named my-object from
    the bucket my-bucket:

        $ gcloud storage rm gs://my-bucket/my-object \
            --project=PROJECT_ID

    The following command deletes all objects directly within the directory
    my-dir but no objects within subdirectories:

        $ gcloud storage rm gs://my-bucket/my-dir/* \
            --project=PROJECT_ID

    The following command deletes all objects and subdirectories within the
    directory my-dir:

        $ gcloud storage rm gs://my-bucket/my-dir/** \
            --project=PROJECT_ID

    Note that for buckets that contain versioned objects
    (https://cloud.google.com/storage/docs/object-versioning), the above
    command only affects live versions. Use the --recursive flag instead to
    delete all versions.

    The following command deletes all versions of all resources in my-bucket
    and then deletes the bucket.

        $ gcloud storage rm --recursive gs://my-bucket/ \
            --project=PROJECT_ID

    The following command deletes all text files in the top-level of my-bucket,
    but not text files in subdirectories:

        $ gcloud storage rm -recursive gs://my-bucket/*.txt \
            --project=PROJECT_ID

    The following command deletes one wildcard expression per line passed in by
    stdin:

        $ some_program | gcloud storage rm -I

POSITIONAL ARGUMENTS
     [URLS ...]
        The URLs of the resources to delete.

FLAGS
     --additional-headers=HEADER=VALUE
        Includes arbitrary headers in storage API calls. Accepts a comma
        separated list of key=value pairs, e.g. header1=value1,header2=value2.
        Overrides the default storage/additional_headers property value for
        this command invocation.

     --all-versions, -a
        Delete all versions
        (https://cloud.google.com/storage/docs/object-versioning) of an object.

     --continue-on-error, -c
        If any operations are unsuccessful, the command will exit with a
        non-zero exit status after completing the remaining operations. This
        flag takes effect only in sequential execution mode (i.e. processor and
        thread count are set to 1). Parallelism is default.

     --exclude-managed-folders
        Excludes managed folders from command operations. By default gcloud
        storage includes managed folders in recursive removals. Please note
        that this flag would not be applicable for hierarchical namespace
        buckets as we always list managed folders for these buckets.

     --read-paths-from-stdin, -I
        Read the list of URLs from stdin.

     --recursive, -R, -r
        Recursively delete the contents of buckets or directories that match
        the path expression. By default, this will delete managed folders as
        well. If the path is set to a bucket, like gs://bucket, the bucket is
        also deleted. This option implies the --all-versions option. If you
        want to delete only live object versions, use the ``**'' wildcard
        instead.

PRECONDITION FLAGS
     --if-generation-match=GENERATION
        Execute only if the generation matches the generation of the requested
        object.

     --if-metageneration-match=METAGENERATION
        Execute only if the metageneration matches the metageneration of the
        requested object.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage rm
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud storage rm 'gs://my-bucket/*.txt' \
    --project=PROJECT_ID
```

### gcloud alpha storage rm

```text
NAME
    gcloud alpha storage rm - delete objects and buckets

SYNOPSIS
    gcloud alpha storage rm [URLS ...] [--additional-headers=HEADER=VALUE]
        [--all-versions, -a] [--continue-on-error, -c]
        [--exclude-managed-folders] [--read-paths-from-stdin, -I]
        [--recursive, -R, -r]
        [--if-generation-match=GENERATION
          --if-metageneration-match=METAGENERATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage rm` | `[URLS ...]` | POSITIONAL ARGUMENTS | The URLs of the resources to delete. |
| `gcloud storage rm` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud storage rm` | `--all-versions, -a` | FLAGS | Delete all versions (https://cloud.google.com/storage/docs/object-versioning) of an object. |
| `gcloud storage rm` | `--continue-on-error, -c` | FLAGS | If any operations are unsuccessful, the command will exit with a non-zero exit status after completing the remaining operations. |
| `gcloud storage rm` | `--exclude-managed-folders` | FLAGS | Excludes managed folders from command operations. |
| `gcloud storage rm` | `--read-paths-from-stdin, -I` | FLAGS | Read the list of URLs from stdin. |
| `gcloud storage rm` | `--recursive, -R, -r` | FLAGS | Recursively delete the contents of buckets or directories that match the path expression. |
| `gcloud storage rm` | `--if-generation-match=GENERATION` | PRECONDITION FLAGS | Execute only if the generation matches the generation of the requested object. |
| `gcloud storage rm` | `--if-metageneration-match=METAGENERATION` | PRECONDITION FLAGS | Execute only if the metageneration matches the metageneration of the requested object. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `rm` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could run against the `core/project` property or a project you did not intend; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. A `gs://` URL names a bucket globally, so `--project` does not change which bucket or object a URL targets: before a change, confirm that the bucket belongs to the project you expect (for example with `gcloud storage buckets describe gs://BUCKET_NAME --format="value(project_number)"`) and check the URL itself.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Destructive: `gcloud storage rm --recursive gs://BUCKET/` deletes every object version in the bucket and then the bucket itself; run `gcloud storage ls --recursive` on the same URL first and target a disposable bucket when trying the examples.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example that deletes only the top-level text files is written `gcloud storage rm -recursive gs://my-bucket/*.txt`; `-recursive` is not a valid flag and recursion contradicts the description, so the runnable form drops it and single-quotes the wildcard so the local shell does not expand it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/rm (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
