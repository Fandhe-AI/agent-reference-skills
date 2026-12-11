---
source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/capabilities
---

# gcloud resource-manager capabilities

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud resource-manager capabilities describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager capabilities describe - show whether a Capability
        is enabled

SYNOPSIS
    gcloud resource-manager capabilities describe CAPABILITY_ID
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Command to show whether a Capability is enabled.

    This command can fail for the following reasons:
      o The capability specified does not exist.
      o The active account does not have permission to access the given
        folder/capability.

EXAMPLES
    The following command prints metadata for a capability with the ID
    folders/123/capabilities/app-management:

        $ gcloud resource-manager capabilities describe \
            "folders/123/capabilities/app-management" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CAPABILITY_ID
        ID for the capability you want to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager capabilities describe

        $ gcloud beta resource-manager capabilities describe
```

### gcloud resource-manager capabilities update

Adapted (not in the official docs): in this help text, the `update` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager capabilities update - update a folder capability

SYNOPSIS
    gcloud resource-manager capabilities update CAPABILITY_ID --[no-]enable
        [--update-mask=UPDATE_MASK] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Command to Update/Set the value field of the Folder capability. This can be
    done by using the --enable flag to set the value to True, and the
    --no-enable flag to set the value to False.

    This command can fail for the following reasons:
      o There is no folder parenting the given capability name.
      o The active account does not have permission to update the given
        folder/capability.

EXAMPLES
    The following command updates a capability with the ID
    folders/123/capabilities/app-management to have the value True:

        $ gcloud resource-manager capabilities update \
            "folders/123/capabilities/app-management" --enable \
            --project=PROJECT_ID

    In order to set the value to False, the following command can be used:

        $ gcloud resource-manager capabilities update \
            "folders/123/capabilities/app-management" --no-enable \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CAPABILITY_ID
        ID for the capability you want to update.

REQUIRED FLAGS
     --[no-]enable
        Enable the Capability. Use --enable to enable and --no-enable to
        disable.

OPTIONAL FLAGS
     --update-mask=UPDATE_MASK
        Update Mask. This is an optional field, and the only valid value this
        can be set to currently is "value".

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager capabilities update

        $ gcloud beta resource-manager capabilities update
```

### gcloud beta resource-manager capabilities describe

```text
NAME
    gcloud beta resource-manager capabilities describe - show whether a
        Capability is enabled

SYNOPSIS
    gcloud beta resource-manager capabilities describe CAPABILITY_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager capabilities update

```text
NAME
    gcloud beta resource-manager capabilities update - update a folder
        capability

SYNOPSIS
    gcloud beta resource-manager capabilities update CAPABILITY_ID
        --[no-]enable [--update-mask=UPDATE_MASK] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager capabilities describe

```text
NAME
    gcloud alpha resource-manager capabilities describe - show whether a
        Capability is enabled

SYNOPSIS
    gcloud alpha resource-manager capabilities describe CAPABILITY_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager capabilities update

```text
NAME
    gcloud alpha resource-manager capabilities update - update a folder
        capability

SYNOPSIS
    gcloud alpha resource-manager capabilities update CAPABILITY_ID
        --[no-]enable [--update-mask=UPDATE_MASK] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud resource-manager capabilities describe` | `CAPABILITY_ID` | POSITIONAL ARGUMENTS | ID for the capability you want to describe. |
| `gcloud resource-manager capabilities update` | `CAPABILITY_ID` | POSITIONAL ARGUMENTS | ID for the capability you want to update. |
| `gcloud resource-manager capabilities update` | `--[no-]enable` | REQUIRED FLAGS | Enable the Capability. |
| `gcloud resource-manager capabilities update` | `--update-mask=UPDATE_MASK` | OPTIONAL FLAGS | Update Mask. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID` (replace it with your project). These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing). Replace the resource IDs in the example with your values, and check the target first by its ID and parent with the `describe` command of the same group where it exists.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (resource IDs are written as placeholders only where the Adapted line of the example says so; otherwise they are kept as the help gives them), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same resource ID (and, where the command takes one, location) as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/capabilities (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
