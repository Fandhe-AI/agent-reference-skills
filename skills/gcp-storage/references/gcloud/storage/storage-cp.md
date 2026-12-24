---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/cp
---

# gcloud storage cp

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage cp

Adapted (not in the official docs): in this help text, the `cp` example names the target project with the `PROJECT_ID` placeholder and the bucket with `BUCKET_NAME` (`DESTINATION_BUCKET_NAME`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage cp - upload, download, and copy Cloud Storage objects

SYNOPSIS
    gcloud storage cp [SOURCE ...] DESTINATION
        [--additional-headers=HEADER=VALUE] [--all-versions, -A]
        [--no-clobber, -n] [--content-md5=MD5_DIGEST] [--continue-on-error, -c]
        [--daisy-chain, -D] [--do-not-decompress] [--include-managed-folders]
        [--manifest-path=MANIFEST_PATH, -L MANIFEST_PATH]
        [--preserve-posix, -P] [--print-created-message, -v]
        [--read-paths-from-stdin, -I] [--recursive, -R, -r]
        [--skip-unsupported, -U]
        [--storage-class=STORAGE_CLASS, -s STORAGE_CLASS]
        [--canned-acl=PREDEFINED_ACL, --predefined-acl=PREDEFINED_ACL,
          -a PREDEFINED_ACL --[no-]preserve-acl, -p]
        [--gzip-in-flight=[FILE_EXTENSIONS,...], -j [FILE_EXTENSIONS,...]
          | --gzip-in-flight-all, -J
          | --gzip-local=[FILE_EXTENSIONS,...], -z [FILE_EXTENSIONS,...]
          | --gzip-local-all, -Z] [--ignore-symlinks | --preserve-symlinks]
        [--decryption-keys=[DECRYPTION_KEY,...]
          --encryption-key=ENCRYPTION_KEY]
        [--cache-control=CACHE_CONTROL
          --content-disposition=CONTENT_DISPOSITION
          --content-encoding=CONTENT_ENCODING
          --content-language=CONTENT_LANGUAGE --content-type=CONTENT_TYPE
          --custom-time=CUSTOM_TIME --clear-custom-contexts
          | --custom-contexts=[CUSTOM_CONTEXTS_KEYS_AND_VALUES,...]
          | --custom-contexts-file=CUSTOM_CONTEXTS_FILE
          | --remove-custom-contexts=[CUSTOM_CONTEXTS_KEYS,...]
          --update-custom-contexts=[CUSTOM_CONTEXTS_KEYS_AND_VALUES,...]
          --clear-custom-metadata
          | --custom-metadata=[CUSTOM_METADATA_KEYS_AND_VALUES,...]
          | --remove-custom-metadata=[METADATA_KEYS,...]
          --update-custom-metadata=[CUSTOM_METADATA_KEYS_AND_VALUES,...]]
        [--if-generation-match=GENERATION
          --if-metageneration-match=METAGENERATION]
        [--retain-until=DATETIME --retention-mode=RETENTION_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Copy data between your local file system and the cloud, within the cloud,
    and between cloud storage providers.

    Please Note - By default, the cp command does not follow directory
    symlinks. You can use the --preserve-symlinks flag to follow directory
    symlinks.

EXAMPLES
    The following command uploads all text files from the local directory to a
    bucket:

        $ gcloud storage cp *.txt gs://BUCKET_NAME \
            --project=PROJECT_ID

    The following command downloads all text files from a bucket to your
    current directory:

        $ gcloud storage cp gs://BUCKET_NAME/*.txt . \
            --project=PROJECT_ID

    The following command transfers all text files from a bucket to a different
    cloud storage provider:

        $ gcloud storage cp gs://BUCKET_NAME/*.txt s3://BUCKET_NAME \
            --project=PROJECT_ID

    Use the --recursive option to copy an entire directory tree. The following
    command uploads the directory tree dir:

        $ gcloud storage cp --recursive dir gs://BUCKET_NAME \
            --project=PROJECT_ID

    Recursive listings are similar to adding ** to a query, except ** matches
    only cloud objects and will not match prefixes. For example, the following
    would not match gs://BUCKET_NAME/dir/log.txt

        $ gcloud storage cp gs://BUCKET_NAME/**/dir dir \
            --project=PROJECT_ID

    ** retrieves a flat list of objects in a single API call. However, **
    matches folders for non-cloud queries. For example, a folder dir would be
    copied in the following.

        $ gcloud storage cp ~/Downloads/**/dir gs://BUCKET_NAME \
            --project=PROJECT_ID

    The contexts are preserved when copying to Google Cloud Storage. To
    overwrite contexts on the destination object, use --custom-contexts or
    --custom-contexts-file. For example:

        $ gcloud storage cp gs://BUCKET_NAME/object \
            gs://DESTINATION_BUCKET_NAME/object \
            --custom-contexts=key1=value1,key2=value2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [SOURCE ...]
        The source path(s) to copy.

     DESTINATION
        The destination path.

FLAGS
     --additional-headers=HEADER=VALUE
        Includes arbitrary headers in storage API calls. Accepts a comma
        separated list of key=value pairs, e.g. header1=value1,header2=value2.
        Overrides the default storage/additional_headers property value for
        this command invocation.

     --all-versions, -A
        Copy all source versions from a source bucket or folder. If not set,
        only the live version of each source object is copied.

        Note: This option is only useful when the destination bucket has Object
        Versioning enabled. Additionally, the generation numbers of copied
        versions do not necessarily match the order of the original generation
        numbers.

     --no-clobber, -n
        Do not overwrite existing files or objects at the destination. Skipped
        items will be printed. This option may perform an additional GET
        request for cloud objects before attempting an upload.

     --content-md5=MD5_DIGEST
        Manually specified MD5 hash digest for the contents of an uploaded
        file. This flag cannot be used when uploading multiple files. The
        custom digest is used by the cloud provider for validation.

     --continue-on-error, -c
        If any operations are unsuccessful, the command will exit with a
        non-zero exit status after completing the remaining operations. This
        flag takes effect only in sequential execution mode (i.e. processor and
        thread count are set to 1). Parallelism is default.

     --daisy-chain, -D
        Copy in "daisy chain" mode, which means copying an object by first
        downloading it to the machine where the command is run, then uploading
        it to the destination bucket. The default mode is a "copy in the
        cloud," where data is copied without uploading or downloading. During a
        copy in the cloud, a source composite object remains composite at its
        destination. However, you can use daisy chain mode to change a
        composite object into a non-composite object. Note: Daisy chain mode is
        automatically used when copying between providers.

     --do-not-decompress
        Do not automatically decompress downloaded gzip files.

     --include-managed-folders
        Includes managed folders in command operations. For transfers, gcloud
        storage will set up managed folders in the destination with the same
        IAM policy bindings as the source. Managed folders are only included
        with recursive cloud-to-cloud transfers. Please note that for
        hierarchical namespace buckets, managed folders are always included.
        Hence this flag would not be applicable to hierarchical namespace
        buckets.

     --manifest-path=MANIFEST_PATH, -L MANIFEST_PATH
        Outputs a manifest log file with detailed information about each item
        that was copied. This manifest contains the following information for
        each item:

        * Source path.
        * Destination path.
        * Source size.
        * Bytes transferred.
        * MD5 hash.
        * Transfer start time and date in UTC and ISO 8601 format.
        * Transfer completion time and date in UTC and ISO 8601 format.
        * Final result of the attempted transfer: OK, error, or skipped.
        * Details, if any.

        If the manifest file already exists, gcloud storage appends log items
        to the existing file.

        Objects that are marked as "OK" or "skipped" in the existing manifest
        file are not retried by future commands. Objects marked as "error" are
        retried.

     --preserve-posix, -P
        Causes POSIX attributes to be preserved when objects are copied. With
        this feature enabled, gcloud storage will copy several fields provided
        by the stat command: access time, modification time, owner UID, owner
        group GID, and the mode (permissions) of the file.

        For uploads, these attributes are read off of local files and stored in
        the cloud as custom metadata. For downloads, custom cloud metadata is
        set as POSIX attributes on files after they are downloaded.

        On Windows, this flag will only set and restore access time and
        modification time because Windows doesn't have a notion of POSIX UID,
        GID, and mode.

     --print-created-message, -v
        Prints the version-specific URL for each copied object.

     --read-paths-from-stdin, -I
        Read the list of resources to copy from stdin. No need to enter a
        source argument if this flag is present. Example: "storage cp -I
        gs://bucket/destination". The input format must consist of one path
        (e.g., "Documents/data/file1.txt") or one object URL (e.g.,
        "gs://example-bucket/event.log") per line. Use a pipe to send the file
        list to the command. Example: "cat example-file-list.txt | gcloud
        storage cp --read-paths-from-stdin gs://example-destination-bucket".
        Note: To copy the contents of one file directly from stdin, use "-" as
        the source argument without the "-I" flag.

     --recursive, -R, -r
        Recursively copy the contents of any directories that match the source
        path expression.

     --skip-unsupported, -U
        Skip objects with unsupported object types.

     --storage-class=STORAGE_CLASS, -s STORAGE_CLASS
        Specify the storage class of the destination object. Applies only when
        objects are copied to the destination, and does not change the storage
        class of existing destination objects that are skipped or not
        overwritten. If not specified, the default storage class of the
        destination bucket is used. This option is not valid for copying to
        non-cloud destinations.

     --canned-acl=PREDEFINED_ACL, --predefined-acl=PREDEFINED_ACL, -a PREDEFINED_ACL
        Applies predefined, or "canned," ACLs to a resource. See docs for a
        list of predefined ACL constants:
        https://cloud.google.com/storage/docs/access-control/lists#predefined-acl

     --[no-]preserve-acl, -p
        Preserves ACLs when copying in the cloud. This option is Cloud
        Storage-only, and you need OWNER access to all copied objects. If all
        objects in the destination bucket should have the same ACL, you can
        also set a default object ACL on that bucket instead of using this
        flag. Preserving ACLs is the default behavior for updating existing
        objects. Use --preserve-acl to enable and --no-preserve-acl to disable.

     At most one of these can be specified:

       --gzip-in-flight=[FILE_EXTENSIONS,...], -j [FILE_EXTENSIONS,...]
          Applies gzip transport encoding to any file upload whose extension
          matches the input extension list. This is useful when uploading files
          with compressible content such as .js, .css, or .html files. This
          also saves network bandwidth while leaving the data uncompressed in
          Cloud Storage.

          When you specify the --gzip-in-flight option, files being uploaded
          are compressed in-memory and on-the-wire only. Both the local files
          and Cloud Storage objects remain uncompressed. The uploaded objects
          retain the Content-Type and name of the original files.

       --gzip-in-flight-all, -J
          Applies gzip transport encoding to file uploads. This option works
          like the --gzip-in-flight option described above, but it applies to
          all uploaded files, regardless of extension.

          CAUTION: If some of the source files don't compress well, such as
          binary data, using this option may result in longer uploads.

       --gzip-local=[FILE_EXTENSIONS,...], -z [FILE_EXTENSIONS,...]
          Applies gzip content encoding to any file upload whose extension
          matches the input extension list. This is useful when uploading files
          with compressible content such as .js, .css, or .html files. This
          saves network bandwidth and space in Cloud Storage.

          When you specify the --gzip-local option, the data from files is
          compressed before it is uploaded, but the original files are left
          uncompressed on the local disk. The uploaded objects retain the
          Content-Type and name of the original files. However, the
          Content-Encoding metadata is set to gzip and the Cache-Control
          metadata set to no-transform. The data remains compressed on Cloud
          Storage servers and will not be decompressed on download by gcloud
          storage because of the no-transform field.

          Since the local gzip option compresses data prior to upload, it is
          not subject to the same compression buffer bottleneck of the
          in-flight gzip option.

       --gzip-local-all, -Z
          Applies gzip content encoding to file uploads. This option works like
          the --gzip-local option described above, but it applies to all
          uploaded files, regardless of extension.

          CAUTION: If some of the source files don't compress well, such as
          binary data, using this option may result in files taking up more
          space in the cloud than they would if left uncompressed.

     Flags to influence behavior when handling symlinks. Only one value may be
     set.

     At most one of these can be specified:

       --ignore-symlinks
          Ignore file symlinks instead of copying what they point to.

       --preserve-symlinks
          Preserve symlinks instead of copying what they point to. With this
          feature enabled, uploaded symlinks will be represented as
          placeholders in the cloud whose content consists of the linked path.
          Inversely, such placeholders will be converted to symlinks when
          downloaded while this feature is enabled, as described at
          https://cloud.google.com/storage-transfer/docs/metadata-preservation#posix_to.

          Directory symlinks are only followed if this flag is specified.

          CAUTION: No validation is applied to the symlink target paths. Once
          downloaded, preserved symlinks will point to whatever path was
          specified by the placeholder, regardless of the location or
          permissions of the path, or whether it actually exists.

          This feature is not supported on Windows.

ENCRYPTION FLAGS
     --decryption-keys=[DECRYPTION_KEY,...]
        A comma-separated list of customer-supplied encryption keys (RFC 4648
        section 4 base64-encoded AES256 strings) that will be used to decrypt
        Cloud Storage objects. Data encrypted with a customer-managed
        encryption key (CMEK) is decrypted automatically, so CMEKs do not need
        to be listed here.

     --encryption-key=ENCRYPTION_KEY
        The encryption key to use for encrypting target objects. The specified
        encryption key can be a customer-supplied encryption key (An RFC 4648
        section 4 base64-encoded AES256 string), or a customer-managed
        encryption key of the form
        projects/{project}/locations/{location}/keyRings/{key-ring}/cryptoKeys/{crypto-key}.
        The specified key also acts as a decryption key, which is useful when
        copying or moving encrypted data to a new location. Using this flag in
        an objects update command triggers a rewrite of target objects.

OBJECT METADATA FLAGS
     --cache-control=CACHE_CONTROL
        How caches should handle requests and responses.

     --content-disposition=CONTENT_DISPOSITION
        How content should be displayed.

     --content-encoding=CONTENT_ENCODING
        How content is encoded (e.g. gzip).

     --content-language=CONTENT_LANGUAGE
        Content's language (e.g. en signifies "English").

     --content-type=CONTENT_TYPE
        Type of data contained in the object (e.g. text/html).

     --custom-time=CUSTOM_TIME
        Custom time for Cloud Storage objects in RFC 3339 format.

     Group that allow users to handle object contexts.

     At most one of these can be specified:

       --clear-custom-contexts
          Clears all custom contexts on objects.

       --custom-contexts=[CUSTOM_CONTEXTS_KEYS_AND_VALUES,...]
          Sets custom contexts on objects. The existing custom contexts (if
          any) would be overwritten.

       --custom-contexts-file=CUSTOM_CONTEXTS_FILE
          Path to a local JSON or YAML file containing custom contexts one
          wants to set on an object. For example:

          1. The following JSON document shows two key value pairs, i.e. (key1,
          value1) and (key2, value2):

                {
                  "key1": {"value": "value1"},
                  "key2": {"value": "value2"}
                }

          2. The following YAML document shows two key value pairs, i.e. (key1,
          value1) and (key2, value2):

                key1:
                  value: value1
                key2:
                  value: value2

          Note: Currently object contexts only supports string format for
          values.

       Or at least one of these can be specified:

         Flags that preserve the existing contexts on the object, and can be
         specified together. However they cannot be specified with
         --clear-custom-contexts, --custom-contexts or --custom-contexts-file.
         If --update-custom-contexts and --remove-custom-contexts are specified
         together, the --remove-custom-contexts would be applied first on
         object.

         --remove-custom-contexts=[CUSTOM_CONTEXTS_KEYS,...]
            Removes the custom contexts on the object, if an entry is not
            found, it would be ignored.

         --update-custom-contexts=[CUSTOM_CONTEXTS_KEYS_AND_VALUES,...]
            Updates the custom contexts on the object, if an entry is found, it
            would be overwritten, otherwise the entry would be added.

     At most one of these can be specified:

       --clear-custom-metadata
          Clears all custom metadata on objects. When used with
          --preserve-posix, POSIX attributes will still be stored in custom
          metadata.

       --custom-metadata=[CUSTOM_METADATA_KEYS_AND_VALUES,...]
          Sets custom metadata on objects. When used with --preserve-posix,
          POSIX attributes are also stored in custom metadata.

       Or at least one of these can be specified:

         Flags that preserve unspecified existing metadata cannot be used with
         --custom-metadata or --clear-custom-metadata, but can be specified
         together:

         --remove-custom-metadata=[METADATA_KEYS,...]
            Removes individual custom metadata keys from objects. This flag can
            be used with --update-custom-metadata. When used with
            --preserve-posix, POSIX attributes specified by this flag are not
            preserved.

         --update-custom-metadata=[CUSTOM_METADATA_KEYS_AND_VALUES,...]
            Adds or sets individual custom metadata key value pairs on objects.
            Existing custom metadata not specified with this flag is not
            changed. This flag can be used with --remove-custom-metadata. When
            keys overlap with those provided by --preserve-posix, values
            specified by this flag are used.

PRECONDITION FLAGS
     --if-generation-match=GENERATION
        Execute only if the generation matches the generation of the requested
        object.

     --if-metageneration-match=METAGENERATION
        Execute only if the metageneration matches the metageneration of the
        requested object.

RETENTION FLAGS
     --retain-until=DATETIME
        Ensures the destination object is retained until the specified time in
        RFC 3339 format.

     --retention-mode=RETENTION_MODE
        Sets the destination object retention mode to either "Locked" or
        "Unlocked". When retention mode is "Locked", the retain until time can
        only be increased. RETENTION_MODE must be one of: Locked, Unlocked.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage cp
```

### gcloud alpha storage cp

```text
NAME
    gcloud alpha storage cp - upload, download, and copy Cloud Storage objects

SYNOPSIS
    gcloud alpha storage cp [SOURCE ...] DESTINATION
        [--additional-headers=HEADER=VALUE] [--all-versions, -A]
        [--no-clobber, -n] [--content-md5=MD5_DIGEST] [--continue-on-error, -c]
        [--daisy-chain, -D] [--do-not-decompress] [--include-managed-folders]
        [--manifest-path=MANIFEST_PATH, -L MANIFEST_PATH]
        [--preserve-posix, -P] [--print-created-message, -v]
        [--read-paths-from-stdin, -I] [--recursive, -R, -r]
        [--skip-unsupported, -U]
        [--storage-class=STORAGE_CLASS, -s STORAGE_CLASS]
        [--canned-acl=PREDEFINED_ACL, --predefined-acl=PREDEFINED_ACL,
          -a PREDEFINED_ACL --[no-]preserve-acl, -p]
        [--gzip-in-flight=[FILE_EXTENSIONS,...], -j [FILE_EXTENSIONS,...]
          | --gzip-in-flight-all, -J
          | --gzip-local=[FILE_EXTENSIONS,...], -z [FILE_EXTENSIONS,...]
          | --gzip-local-all, -Z] [--ignore-symlinks | --preserve-symlinks]
        [--decryption-keys=[DECRYPTION_KEY,...]
          --encryption-key=ENCRYPTION_KEY]
        [--cache-control=CACHE_CONTROL
          --content-disposition=CONTENT_DISPOSITION
          --content-encoding=CONTENT_ENCODING
          --content-language=CONTENT_LANGUAGE --content-type=CONTENT_TYPE
          --custom-time=CUSTOM_TIME --clear-custom-contexts
          | --custom-contexts=[CUSTOM_CONTEXTS_KEYS_AND_VALUES,...]
          | --custom-contexts-file=CUSTOM_CONTEXTS_FILE
          | --remove-custom-contexts=[CUSTOM_CONTEXTS_KEYS,...]
          --update-custom-contexts=[CUSTOM_CONTEXTS_KEYS_AND_VALUES,...]
          --clear-custom-metadata
          | --custom-metadata=[CUSTOM_METADATA_KEYS_AND_VALUES,...]
          | --remove-custom-metadata=[METADATA_KEYS,...]
          --update-custom-metadata=[CUSTOM_METADATA_KEYS_AND_VALUES,...]]
        [--if-generation-match=GENERATION
          --if-metageneration-match=METAGENERATION]
        [--retain-until=DATETIME --retention-mode=RETENTION_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage cp` | `[SOURCE ...]` | POSITIONAL ARGUMENTS | The source path(s) to copy. |
| `gcloud storage cp` | `DESTINATION` | POSITIONAL ARGUMENTS | The destination path. |
| `gcloud storage cp` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud storage cp` | `--all-versions, -A` | FLAGS | Copy all source versions from a source bucket or folder. |
| `gcloud storage cp` | `--no-clobber, -n` | FLAGS | Do not overwrite existing files or objects at the destination. |
| `gcloud storage cp` | `--content-md5=MD5_DIGEST` | FLAGS | Manually specified MD5 hash digest for the contents of an uploaded file. |
| `gcloud storage cp` | `--continue-on-error, -c` | FLAGS | If any operations are unsuccessful, the command will exit with a non-zero exit status after completing the remaining operations. |
| `gcloud storage cp` | `--daisy-chain, -D` | FLAGS | Copy in "daisy chain" mode, which means copying an object by first downloading it to the machine where the command is run, then uploading it to the destination bucket. |
| `gcloud storage cp` | `--do-not-decompress` | FLAGS | Do not automatically decompress downloaded gzip files. |
| `gcloud storage cp` | `--include-managed-folders` | FLAGS | Includes managed folders in command operations. |
| `gcloud storage cp` | `--manifest-path=MANIFEST_PATH, -L MANIFEST_PATH` | FLAGS | Outputs a manifest log file with detailed information about each item that was copied. |
| `gcloud storage cp` | `--preserve-posix, -P` | FLAGS | Causes POSIX attributes to be preserved when objects are copied. |
| `gcloud storage cp` | `--print-created-message, -v` | FLAGS | Prints the version-specific URL for each copied object. |
| `gcloud storage cp` | `--read-paths-from-stdin, -I` | FLAGS | Read the list of resources to copy from stdin. |
| `gcloud storage cp` | `--recursive, -R, -r` | FLAGS | Recursively copy the contents of any directories that match the source path expression. |
| `gcloud storage cp` | `--skip-unsupported, -U` | FLAGS | Skip objects with unsupported object types. |
| `gcloud storage cp` | `--storage-class=STORAGE_CLASS, -s STORAGE_CLASS` | FLAGS | Specify the storage class of the destination object. |
| `gcloud storage cp` | `--canned-acl=PREDEFINED_ACL, --predefined-acl=PREDEFINED_ACL, -a PREDEFINED_ACL` | FLAGS | Applies predefined, or "canned," ACLs to a resource. |
| `gcloud storage cp` | `--[no-]preserve-acl, -p` | FLAGS | Preserves ACLs when copying in the cloud. |
| `gcloud storage cp` | `--gzip-in-flight=[FILE_EXTENSIONS,...], -j [FILE_EXTENSIONS,...]` | FLAGS | Applies gzip transport encoding to any file upload whose extension matches the input extension list. |
| `gcloud storage cp` | `--gzip-in-flight-all, -J` | FLAGS | Applies gzip transport encoding to file uploads. |
| `gcloud storage cp` | `--gzip-local=[FILE_EXTENSIONS,...], -z [FILE_EXTENSIONS,...]` | FLAGS | Applies gzip content encoding to any file upload whose extension matches the input extension list. |
| `gcloud storage cp` | `--gzip-local-all, -Z` | FLAGS | Applies gzip content encoding to file uploads. |
| `gcloud storage cp` | `--ignore-symlinks` | FLAGS | Ignore file symlinks instead of copying what they point to. |
| `gcloud storage cp` | `--preserve-symlinks` | FLAGS | Preserve symlinks instead of copying what they point to. |
| `gcloud storage cp` | `--decryption-keys=[DECRYPTION_KEY,...]` | ENCRYPTION FLAGS | A comma-separated list of customer-supplied encryption keys (RFC 4648 section 4 base64-encoded AES256 strings) that will be used to decrypt Cloud Storage objects. |
| `gcloud storage cp` | `--encryption-key=ENCRYPTION_KEY` | ENCRYPTION FLAGS | The encryption key to use for encrypting target objects. |
| `gcloud storage cp` | `--cache-control=CACHE_CONTROL` | OBJECT METADATA FLAGS | How caches should handle requests and responses. |
| `gcloud storage cp` | `--content-disposition=CONTENT_DISPOSITION` | OBJECT METADATA FLAGS | How content should be displayed. |
| `gcloud storage cp` | `--content-encoding=CONTENT_ENCODING` | OBJECT METADATA FLAGS | How content is encoded (e.g. gzip). |
| `gcloud storage cp` | `--content-language=CONTENT_LANGUAGE` | OBJECT METADATA FLAGS | Content's language (e.g. en signifies "English"). |
| `gcloud storage cp` | `--content-type=CONTENT_TYPE` | OBJECT METADATA FLAGS | Type of data contained in the object (e.g. text/html). |
| `gcloud storage cp` | `--custom-time=CUSTOM_TIME` | OBJECT METADATA FLAGS | Custom time for Cloud Storage objects in RFC 3339 format. |
| `gcloud storage cp` | `--clear-custom-contexts` | OBJECT METADATA FLAGS | Clears all custom contexts on objects. |
| `gcloud storage cp` | `--custom-contexts=[CUSTOM_CONTEXTS_KEYS_AND_VALUES,...]` | OBJECT METADATA FLAGS | Sets custom contexts on objects. |
| `gcloud storage cp` | `--custom-contexts-file=CUSTOM_CONTEXTS_FILE` | OBJECT METADATA FLAGS | Path to a local JSON or YAML file containing custom contexts one wants to set on an object. |
| `gcloud storage cp` | `--remove-custom-contexts=[CUSTOM_CONTEXTS_KEYS,...]` | OBJECT METADATA FLAGS | Removes the custom contexts on the object, if an entry is not found, it would be ignored. |
| `gcloud storage cp` | `--update-custom-contexts=[CUSTOM_CONTEXTS_KEYS_AND_VALUES,...]` | OBJECT METADATA FLAGS | Updates the custom contexts on the object, if an entry is found, it would be overwritten, otherwise the entry would be added. |
| `gcloud storage cp` | `--clear-custom-metadata` | OBJECT METADATA FLAGS | Clears all custom metadata on objects. |
| `gcloud storage cp` | `--custom-metadata=[CUSTOM_METADATA_KEYS_AND_VALUES,...]` | OBJECT METADATA FLAGS | Sets custom metadata on objects. |
| `gcloud storage cp` | `--remove-custom-metadata=[METADATA_KEYS,...]` | OBJECT METADATA FLAGS | Removes individual custom metadata keys from objects. |
| `gcloud storage cp` | `--update-custom-metadata=[CUSTOM_METADATA_KEYS_AND_VALUES,...]` | OBJECT METADATA FLAGS | Adds or sets individual custom metadata key value pairs on objects. |
| `gcloud storage cp` | `--if-generation-match=GENERATION` | PRECONDITION FLAGS | Execute only if the generation matches the generation of the requested object. |
| `gcloud storage cp` | `--if-metageneration-match=METAGENERATION` | PRECONDITION FLAGS | Execute only if the metageneration matches the metageneration of the requested object. |
| `gcloud storage cp` | `--retain-until=DATETIME` | RETENTION FLAGS | Ensures the destination object is retained until the specified time in RFC 3339 format. |
| `gcloud storage cp` | `--retention-mode=RETENTION_MODE` | RETENTION FLAGS | Sets the destination object retention mode to either "Locked" or "Unlocked". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cp` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. `--project` does not limit which bucket a `gs://` URL refers to (bucket names are global, so the same name in another project is not excluded): check the bucket URL and the project that owns the bucket before you run a command that copies, deletes or changes objects or folders, and use your own bucket name for the `BUCKET_NAME` placeholder.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/cp (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
