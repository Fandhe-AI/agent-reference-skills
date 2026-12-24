---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/project-info
---

# gcloud compute project-info

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute project-info add-metadata

Adapted (not in the official docs): in this help text, the `add-metadata` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute project-info add-metadata - add or update project-wide
        metadata

SYNOPSIS
    gcloud compute project-info add-metadata
        [--metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute project-info add-metadata can be used to add or update
    project-wide metadata. Every instance has access to a metadata server that
    can be used to query metadata that has been set through this tool.
    Project-wide metadata entries are visible to all instances. To set metadata
    for individual instances, use gcloud compute instances add-metadata. For
    information on metadata, see https://cloud.google.com/compute/docs/metadata

    Only metadata keys that are provided are mutated. Existing metadata entries
    will remain unaffected.

    If you are using this command to manage SSH keys for your project, please
    note the risks
    (https://docs.cloud.google.com/compute/docs/instances/access-overview#risks)
    of manual SSH key management as well as the required format for SSH key
    metadata, available at
    https://docs.cloud.google.com/compute/docs/connect/add-ssh-keys

EXAMPLES
    To add project-wide metadata with the key important-data, run:

        $ gcloud compute project-info add-metadata \
            --metadata=important-data="2 plus 2 equals 4" \
            --project=PROJECT_ID

    To add project-wide metadata from a local startup script file, specified by
    using a path relative to the current directory or an absolute path, run:

        $ gcloud compute project-info add-metadata \
            --metadata-from-file=startup-script=./startup.sh \
            --project=PROJECT_ID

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute project-info add-metadata

        $ gcloud beta compute project-info add-metadata
```

### gcloud compute project-info describe

```text
NAME
    gcloud compute project-info describe - describe the Compute Engine project
        resource

SYNOPSIS
    gcloud compute project-info describe [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute project-info describe displays all data associated with the
    Compute Engine project resource. The project resource contains data such as
    global quotas, common instance metadata, and the project's creation time.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute project-info describe

        $ gcloud beta compute project-info describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud compute project-info describe
```

### gcloud compute project-info remove-metadata

Adapted (not in the official docs): in this help text, the `remove-metadata` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute project-info remove-metadata - remove project-wide metadata
        entries

SYNOPSIS
    gcloud compute project-info remove-metadata [--all | --keys=KEY,[KEY,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute project-info remove-metadata can be used to remove
    project-wide metadata entries.

EXAMPLES
    To remove the project-wide metadata entries with the keys ssh-keys and
    startup-script, run:

        $ gcloud compute project-info remove-metadata \
            --keys=ssh-keys,startup-script \
            --project=PROJECT_ID

    To remove all custom project-wide metadata entries from the project, run:

        $ gcloud compute project-info remove-metadata --all \
            --project=PROJECT_ID

FLAGS
     At most one of these can be specified:

       --all
          If set, permanently removes all custom project-wide metadata entries
          from the Compute Engine project. This flag is mutually exclusive with
          --keys. Warning: Deleting project-wide metadata can disrupt virtual
          machines that rely on global configurations such as SSH keys or OS
          Login.

       --keys=KEY,[KEY,...]
          Project-wide custom metadata keys to remove, specified as a
          comma-separated list (for example, ssh-keys,startup-script). If a
          specified key does not exist in the project metadata, then the
          command ignores that key and removes the remaining valid keys.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute project-info remove-metadata

        $ gcloud beta compute project-info remove-metadata
```

### gcloud compute project-info update

```text
NAME
    gcloud compute project-info update - update a Compute Engine project
        resource

SYNOPSIS
    gcloud compute project-info update [--cloud-armor-tier=CLOUD_ARMOR_TIER]
        [--default-network-tier=DEFAULT_NETWORK_TIER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute project-info update is used to update a Compute Engine
    project resource.

FLAGS
     --cloud-armor-tier=CLOUD_ARMOR_TIER
        Cloud armor tier to assign to the project. CLOUD_ARMOR_TIER must be one
        of: CA_STANDARD, CA_ENTERPRISE_PAYGO, CA_ENTERPRISE_ANNUAL.

     --default-network-tier=DEFAULT_NETWORK_TIER
        The default network tier to assign to the project. DEFAULT_NETWORK_TIER
        must be one of: PREMIUM, STANDARD.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute project-info update

        $ gcloud beta compute project-info update
```

### gcloud beta compute project-info add-metadata

```text
NAME
    gcloud beta compute project-info add-metadata - add or update project-wide
        metadata

SYNOPSIS
    gcloud beta compute project-info add-metadata
        [--metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute project-info describe

```text
NAME
    gcloud beta compute project-info describe - describe the Compute Engine
        project resource

SYNOPSIS
    gcloud beta compute project-info describe [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute project-info remove-metadata

```text
NAME
    gcloud beta compute project-info remove-metadata - remove project-wide
        metadata entries

SYNOPSIS
    gcloud beta compute project-info remove-metadata
        [--all | --keys=KEY,[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute project-info update

```text
NAME
    gcloud beta compute project-info update - update a Compute Engine project
        resource

SYNOPSIS
    gcloud beta compute project-info update
        [--cloud-armor-tier=CLOUD_ARMOR_TIER]
        [--default-network-tier=DEFAULT_NETWORK_TIER]
        [--managed-protection-tier=MANAGED_PROTECTION_TIER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute project-info add-metadata

```text
NAME
    gcloud alpha compute project-info add-metadata - add or update project-wide
        metadata

SYNOPSIS
    gcloud alpha compute project-info add-metadata
        [--metadata=KEY=VALUE,[KEY=VALUE,...]]
        [--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute project-info describe

```text
NAME
    gcloud alpha compute project-info describe - describe the Compute Engine
        project resource

SYNOPSIS
    gcloud alpha compute project-info describe [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute project-info remove-metadata

```text
NAME
    gcloud alpha compute project-info remove-metadata - remove project-wide
        metadata entries

SYNOPSIS
    gcloud alpha compute project-info remove-metadata
        [--all | --keys=KEY,[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute project-info set-default-service-account

```text
NAME
    gcloud alpha compute project-info set-default-service-account - set the
        default service account on the project

SYNOPSIS
    gcloud alpha compute project-info set-default-service-account
        [--service-account=SERVICE_ACCOUNT | --no-service-account]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute project-info update

```text
NAME
    gcloud alpha compute project-info update - update a Compute Engine project
        resource

SYNOPSIS
    gcloud alpha compute project-info update
        [--cloud-armor-tier=CLOUD_ARMOR_TIER]
        [--default-network-tier=DEFAULT_NETWORK_TIER]
        [--managed-protection-tier=MANAGED_PROTECTION_TIER]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute project-info add-metadata` | `--metadata=KEY=VALUE,[KEY=VALUE,...]` | FLAGS | Metadata to be made available to the guest operating system running on the instances. |
| `gcloud compute project-info add-metadata` | `--metadata-from-file=KEY=LOCAL_FILE_PATH,[...]` | FLAGS | Comma-separated list of key-value pairs where the key is the metadata entry name and the value is the path to a local file containing the metadata content (for example, startup-script=./startup.sh,ssh-keys=./keys.pub). |
| `gcloud compute project-info remove-metadata` | `--all` | FLAGS | If set, permanently removes all custom project-wide metadata entries from the Compute Engine project. |
| `gcloud compute project-info remove-metadata` | `--keys=KEY,[KEY,...]` | FLAGS | Project-wide custom metadata keys to remove, specified as a comma-separated list (for example, ssh-keys,startup-script). |
| `gcloud compute project-info update` | `--cloud-armor-tier=CLOUD_ARMOR_TIER` | FLAGS | Cloud armor tier to assign to the project. |
| `gcloud compute project-info update` | `--default-network-tier=DEFAULT_NETWORK_TIER` | FLAGS | The default network tier to assign to the project. |
| `gcloud alpha compute project-info set-default-service-account` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The email address of the service account that will be set as the default service account for all newly created instances in the project. |
| `gcloud alpha compute project-info set-default-service-account` | `--no-service-account` | FLAGS | Sets the default service account on the project as no service account. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute project-info describe` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS (it has no required argument or flag).
- No example (not in the official docs): the help of `gcloud compute project-info update` and `gcloud alpha compute project-info set-default-service-account` has no EXAMPLES in any release track on this page, and their SYNOPSIS has no required argument that names what to change, so this page adds no minimal example for them; see the SYNOPSIS and the flag descriptions above.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-metadata` / `remove-metadata` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Note on `ssh-keys` (the help text above is verbatim): the `add-metadata` description says that existing metadata entries remain unaffected, and `--metadata-from-file` shows `ssh-keys=./keys.pub`. The whole value of a key that you pass is replaced: "If you don't re-add your existing keys, adding a new key erases the existing keys." (https://docs.cloud.google.com/compute/docs/connect/add-ssh-keys). Get the current `ssh-keys` value with `gcloud compute project-info describe` first and include it in the file.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal example after the help text of a command without EXAMPLES is not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/project-info (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
