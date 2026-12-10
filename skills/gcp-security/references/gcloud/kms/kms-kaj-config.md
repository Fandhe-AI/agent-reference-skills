---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/kms/kaj-config
---

# gcloud kms kaj-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta kms kaj-config describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta kms kaj-config describe - describe the KajPolicyConfig of an
        organization/folder/project

SYNOPSIS
    gcloud beta kms kaj-config describe
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command retrieves the KajPolicyConfig of organizations/123:

        $ gcloud beta kms kaj-config describe --organization=123

    The following command retrieves the KajPolicyConfig of folders/456:

        $ gcloud beta kms kaj-config describe --folder=456

    The following command retrieves the KajPolicyConfig of projects/789:

        $ gcloud beta kms kaj-config describe --project=PROJECT_ID
```

### gcloud beta kms kaj-config show-effective-config

```text
NAME
    gcloud beta kms kaj-config show-effective-config - gets the effective
        KajPolicyConfig for a given project

SYNOPSIS
    gcloud beta kms kaj-config show-effective-config [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command retrieves the effective KajPolicyConfig for a given
    project my-project:

        $ gcloud beta kms kaj-config show-effective-config \
            --project=my-project

    If --project flag is not provided, then the current project will be used.
```

### gcloud beta kms kaj-config update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta kms kaj-config update - updates the
        KeyAccessJustificationsPolicyConfig of an organization/folder/project

SYNOPSIS
    gcloud beta kms kaj-config update
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT_ID)
        [--allowed-access-reasons=[ALLOWED_ACCESS_REASONS,...]
          | --reset-kaj-policy-config] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command will set the KeyAccessJustificationsPolicyConfig of
    folders/123 with CUSTOMER_INITIATED_ACCESS:

        $ gcloud beta kms kaj-config update --folder=123 \
            --allowed-access-reasons=customer-initiated-access

    To update the policy for project 'abc' with CUSTOMER_INITIATED_ACCESS and
    display the updated configuration as YAML, run:

        $ gcloud beta kms kaj-config update --project=PROJECT_ID \
            --allowed-access-reasons=customer-initiated-access --format=yaml

    The following command resets the KeyAccessJustificationsPolicyConfig in
    organizations/123 to a default value (allow-all access reasons).

        $ gcloud beta kms kaj-config update --organization=123 \
            --reset-kaj-policy-config
```

### gcloud alpha kms kaj-config describe

```text
NAME
    gcloud alpha kms kaj-config describe - describe the KajPolicyConfig of an
        organization/folder/project

SYNOPSIS
    gcloud alpha kms kaj-config describe
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT_ID)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms kaj-config show-effective-config

```text
NAME
    gcloud alpha kms kaj-config show-effective-config - gets the effective
        KajPolicyConfig for a given project

SYNOPSIS
    gcloud alpha kms kaj-config show-effective-config [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms kaj-config update

```text
NAME
    gcloud alpha kms kaj-config update - updates the
        KeyAccessJustificationsPolicyConfig of an organization/folder/project

SYNOPSIS
    gcloud alpha kms kaj-config update
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT_ID)
        [--allowed-access-reasons=[ALLOWED_ACCESS_REASONS,...]
          | --reset-kaj-policy-config] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta kms kaj-config describe` | `--folder=FOLDER` | REQUIRED FLAGS | The ID of the folder under which the KajPolicyConfig exists. |
| `gcloud beta kms kaj-config describe` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The ID of the organization under which the KajPolicyConfig exists. |
| `gcloud beta kms kaj-config describe` | `--project=PROJECT_ID` | REQUIRED FLAGS | The ID of the project underwhich the KajPolicyConfig exists. |
| `gcloud beta kms kaj-config update` | `--folder=FOLDER` | REQUIRED FLAGS | The ID of the folder under which the KajPolicyConfig exists. |
| `gcloud beta kms kaj-config update` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The ID of the organization under which the KajPolicyConfig exists. |
| `gcloud beta kms kaj-config update` | `--project=PROJECT_ID` | REQUIRED FLAGS | The ID of the project underwhich the KajPolicyConfig exists. |
| `gcloud beta kms kaj-config update` | `--allowed-access-reasons=[ALLOWED_ACCESS_REASONS,...]` | OPTIONAL FLAGS | List of allowed Key Access Justifications access reasons in this KAJ Policy Config. |
| `gcloud beta kms kaj-config update` | `--reset-kaj-policy-config` | OPTIONAL FLAGS | Reset KAJ Policy Config to empty. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the `update` reset example in `gcloud help` uses `--organizations=123`, but the flag is `--organization` (see the SYNOPSIS and Options); the example here uses `--organization=123`. `--folder`, `--organization` and `--project` are mutually exclusive, so the organization and folder examples do not combine them with `--project`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/kms/kaj-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
