---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/os-config/guest-policies
---

# gcloud compute os-config guest-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute os-config guest-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute os-config guest-policies create - create a guest policy
        for a project

SYNOPSIS
    gcloud beta compute os-config guest-policies create POLICY_ID --file=FILE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a guest policy policy1 in the current project, run:

        $ gcloud beta compute os-config guest-policies create policy1 \
        --file=path_to_config_file \
        --project=PROJECT_ID
```

### gcloud beta compute os-config guest-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute os-config guest-policies delete - delete the specified
        guest policy

SYNOPSIS
    gcloud beta compute os-config guest-policies delete POLICY_ID
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the guest policy named policy1 in the current project, run:

        $ gcloud beta compute os-config guest-policies delete policy1 \
            --project=PROJECT_ID
```

### gcloud beta compute os-config guest-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute os-config guest-policies describe - describe the
        specified guest policy

SYNOPSIS
    gcloud beta compute os-config guest-policies describe POLICY_ID
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the guest policy policy1 in the current project, run:

        $ gcloud beta compute os-config guest-policies describe policy1 \
            --project=PROJECT_ID
```

### gcloud beta compute os-config guest-policies list

```text
NAME
    gcloud beta compute os-config guest-policies list - list guest policies in
        a project

SYNOPSIS
    gcloud beta compute os-config guest-policies list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list guest policies in the current project, run:

        $ gcloud beta compute os-config guest-policies list
```

### gcloud beta compute os-config guest-policies lookup

```text
NAME
    gcloud beta compute os-config guest-policies lookup - display the guest
        policies that are applied to an instance

SYNOPSIS
    gcloud beta compute os-config guest-policies lookup INSTANCE_NAME
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To view all guest policies that are applied to an instance named
    my-instance, run:

        $ gcloud beta compute os-config guest-policies lookup my-instance
```

### gcloud beta compute os-config guest-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute os-config guest-policies update - update the specified
        guest policy for a project

SYNOPSIS
    gcloud beta compute os-config guest-policies update POLICY_ID --file=FILE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the guest policy policy1 in the project PROJECT_ID, run:

        $ gcloud beta compute os-config guest-policies update policy1 \
        --file=path_to_config_file --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute os-config guest-policies create` | `POLICY_ID` | POSITIONAL ARGUMENTS | Name of the guest policy to create. |
| `gcloud beta compute os-config guest-policies create` | `--file=FILE` | REQUIRED FLAGS | The JSON or YAML file with the guest policy to create. |
| `gcloud beta compute os-config guest-policies delete` | `POLICY_ID` | POSITIONAL ARGUMENTS | Name of the guest policy to delete. |
| `gcloud beta compute os-config guest-policies describe` | `POLICY_ID` | POSITIONAL ARGUMENTS | Name of the guest policy to describe. |
| `gcloud beta compute os-config guest-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta compute os-config guest-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta compute os-config guest-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta compute os-config guest-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta compute os-config guest-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta compute os-config guest-policies lookup` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to look up guest policies for. |
| `gcloud beta compute os-config guest-policies lookup` | `--zone=ZONE` | FLAGS | Zone of the instance to look up guest policies for. |
| `gcloud beta compute os-config guest-policies update` | `POLICY_ID` | POSITIONAL ARGUMENTS | Name of the guest policy to update. |
| `gcloud beta compute os-config guest-policies update` | `--file=FILE` | REQUIRED FLAGS | The JSON or YAML file with the updated guest policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/os-config/guest-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
