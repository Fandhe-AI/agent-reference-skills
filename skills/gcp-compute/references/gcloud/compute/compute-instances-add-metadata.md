---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/add-metadata
---

# gcloud compute instances add-metadata

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances add-metadata

Adapted (not in the official docs): in this help text, the `add-metadata` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances add-metadata - add or update instance metadata

SYNOPSIS
    gcloud compute instances add-metadata INSTANCE_NAME
        [--metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances add-metadata can be used to add or update the
    metadata of a virtual machine instance. Every instance has access to a
    metadata server that can be used to query metadata that has been set
    through this tool. For information on metadata, see
    https://cloud.google.com/compute/docs/metadata

    Only metadata keys that are provided are mutated. Existing metadata entries
    will remain unaffected.

    In order to retrieve custom metadata, run:

        $ gcloud compute instances describe example-instance --zone
        us-central1-a --format="value(metadata)"

    where example-instance is the name of the virtual machine instance you're
    querying custom metadata from. For more information about querying custom
    instance or project metadata through the Cloud Platform Console or the API,
    see
    https://cloud.google.com/compute/docs/storing-retrieving-metadata#querying_custom_metadata.

    If you are using this command to manage SSH keys for your project, please
    note the risks
    (https://docs.cloud.google.com/compute/docs/instances/access-overview#risks)
    of manual SSH key management as well as the required format for SSH key
    metadata, available at
    https://docs.cloud.google.com/compute/docs/connect/add-ssh-keys.

EXAMPLES
    To add metadata under key important-data to an instance named
    test-instance, run:

        $ gcloud compute instances add-metadata test-instance \
            --metadata=important-data="2 plus 2 equals 4" \
            --project=PROJECT_ID

    To add multiple key-value pairs at once, separate them with commas:

        $ gcloud compute instances add-metadata test-instance \
            --metadata=important-data="2 plus 2 equals 4",unimportant-data=zero \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to set metadata on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --metadata=KEY=VALUE,[KEY=VALUE,...]
        Metadata to be made available to the guest operating system running on
        the instances. Each metadata entry is a key/value pair separated by an
        equals sign. Each metadata key must be unique and have a max of 128
        bytes in length. Each value must have a max of 256 KB in length.
        Multiple arguments can be passed to this flag, e.g., --metadata
        key-1=value-1,key-2=value-2,key-3=value-3. The combined total size for
        all metadata entries is 512 KB.

        In images that have Compute Engine tools installed on them, such as the
        official images (https://cloud.google.com/compute/docs/images), the
        following metadata keys have special meanings:

         startup-script
            Specifies a script that will be executed by the instances once they
            start running. For convenience, --metadata-from-file can be used to
            pull the value from a file.

         startup-script-url
            Same as startup-script except that the script contents are pulled
            from a Cloud Storage location (e.g., gs://bucket/file.sh or
            https://storage.googleapis.com/bucket/file.sh).

            For startup scripts on Windows instances, the following metadata
            keys have special meanings: windows-startup-script-url,
            windows-startup-script-cmd, windows-startup-script-bat,
            windows-startup-script-ps1, sysprep-specialize-script-url,
            sysprep-specialize-script-cmd, sysprep-specialize-script-bat, and
            sysprep-specialize-script-ps1. For more information, see Running
            startup scripts
            (https://cloud.google.com/compute/docs/startupscript).

            At least one of [--metadata] or [--metadata-from-file] is required.

     --metadata-from-file=KEY=LOCAL_FILE_PATH,[...]
        Comma-separated list of key-value pairs where the key is the metadata
        entry name and the value is the path to a local file containing the
        metadata content (for example,
        startup-script=./startup.sh,ssh-keys=./keys.pub). If a file path
        contains spaces, then enclose the path or the flag value in double
        quotes (for example, "startup-script=./my script.sh"). You can also
        read a value from standard input by specifying '-' as the file path.
        This flag reads values directly from the local filesystem and is
        functionally equivalent to the --metadata flag, but is suitable for
        payloads that are too large to pass inline.

        At least one of [--metadata] or [--metadata-from-file] is required.

     --zone=ZONE
        Zone of the instance to set metadata on. If not specified, you might be
        prompted to select a zone (interactive mode only). gcloud attempts to
        identify the appropriate zone by searching for resources in your
        currently active project. If the zone cannot be determined, gcloud
        prompts you for a selection with all available Google Cloud Platform
        zones.

        To avoid prompting when this flag is omitted, the user can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instances add-metadata

        $ gcloud beta compute instances add-metadata
```

### gcloud beta compute instances add-metadata

```text
NAME
    gcloud beta compute instances add-metadata - add or update instance
        metadata

SYNOPSIS
    gcloud beta compute instances add-metadata INSTANCE_NAME
        [--metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances add-metadata

```text
NAME
    gcloud alpha compute instances add-metadata - add or update instance
        metadata

SYNOPSIS
    gcloud alpha compute instances add-metadata INSTANCE_NAME
        [--metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances add-metadata` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to set metadata on. |
| `gcloud compute instances add-metadata` | `--metadata=KEY=VALUE,[KEY=VALUE,...]` | FLAGS | Metadata to be made available to the guest operating system running on the instances. |
| `gcloud compute instances add-metadata` | `--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]` | FLAGS | Comma-separated list of key-value pairs where the key is the metadata entry name and the value is the path to a local file containing the metadata content (for example, startup-script=./startup.sh,ssh-keys=./keys.pub). |
| `gcloud compute instances add-metadata` | `--zone=ZONE` | FLAGS | Zone of the instance to set metadata on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-metadata` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The flag descriptions on this page are the `gcloud help` text of 596.0.1. Compared with 593.0.0, only the description of `--metadata-from-file` differs: it now gives the format as comma-separated key-value pairs of a metadata key and a local file path, and explains how to quote a path that contains spaces.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/add-metadata (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
