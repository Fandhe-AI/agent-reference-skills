---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/snapshot-recycle-bin-policy
---

# gcloud compute snapshot-recycle-bin-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute snapshot-recycle-bin-policy describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute snapshot-recycle-bin-policy describe - describe the
        project's or organization's snapshot recycle bin policy

SYNOPSIS
    gcloud beta compute snapshot-recycle-bin-policy describe
        [--organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the snapshot recycle bin policy for project PROJECT_ID:

        $ gcloud beta compute snapshot-recycle-bin-policy describe \
            --project=PROJECT_ID

    To describe the snapshot recycle bin policy for organization 123456789:

        $ gcloud beta compute snapshot-recycle-bin-policy describe \
            --organization=123456789
```

### gcloud beta compute snapshot-recycle-bin-policy update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute snapshot-recycle-bin-policy update - update the
        project's or organization's snapshot recycle bin policy

SYNOPSIS
    gcloud beta compute snapshot-recycle-bin-policy update
        (--remove-rule=RULE_KEY
          | [--standard-snapshots-retention-duration-days=STANDARD_SNAPSHOTS_RETENTION_DURATION_DAYS : --set-rule=RULE_KEY])
        [--organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To set retention days for the default rule to 10 days for a project:

        $ gcloud beta compute snapshot-recycle-bin-policy update \
            --set-rule=default \
            --standard-snapshots-retention-duration-days=10 \
            --project=PROJECT_ID

    To set retention days for the default rule to 6 days for organization
    123456789:

        $ gcloud beta compute snapshot-recycle-bin-policy update \
            --organization=123456789 --set-rule=default \
            --standard-snapshots-retention-duration-days=6

    To set retention days for a tag-based rule '12345/env/prod' to 5 days for a
    project:

        $ gcloud beta compute snapshot-recycle-bin-policy update \
            --set-rule='12345/env/prod' \
            --standard-snapshots-retention-duration-days=5 \
            --project=PROJECT_ID

    To remove rule '12345/env/prod' for a project:

        $ gcloud beta compute snapshot-recycle-bin-policy update \
            --remove-rule='12345/env/prod' \
            --project=PROJECT_ID
```

### gcloud alpha compute snapshot-recycle-bin-policy describe

```text
NAME
    gcloud alpha compute snapshot-recycle-bin-policy describe - describe the
        project's or organization's snapshot recycle bin policy

SYNOPSIS
    gcloud alpha compute snapshot-recycle-bin-policy describe
        [--organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute snapshot-recycle-bin-policy update

```text
NAME
    gcloud alpha compute snapshot-recycle-bin-policy update - update the
        project's or organization's snapshot recycle bin policy

SYNOPSIS
    gcloud alpha compute snapshot-recycle-bin-policy update
        (--remove-rule=RULE_KEY
          | [--standard-snapshots-retention-duration-days=STANDARD_SNAPSHOTS_RETENTION_DURATION_DAYS : --set-rule=RULE_KEY])
        [--organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute snapshot-recycle-bin-policy describe` | `--organization=ORGANIZATION` | FLAGS | Organization ID for the policy. |
| `gcloud beta compute snapshot-recycle-bin-policy describe` | `--project=PROJECT` | FLAGS | Project ID for the policy. |
| `gcloud beta compute snapshot-recycle-bin-policy update` | `--remove-rule=RULE_KEY` | REQUIRED FLAGS | Key of the rule to remove. |
| `gcloud beta compute snapshot-recycle-bin-policy update` | `--standard-snapshots-retention-duration-days=STANDARD_SNAPSHOTS_RETENTION_DURATION_DAYS` | REQUIRED FLAGS | Retention duration in days for standard snapshots. |
| `gcloud beta compute snapshot-recycle-bin-policy update` | `--set-rule=RULE_KEY` | REQUIRED FLAGS | Key of the rule to set. |
| `gcloud beta compute snapshot-recycle-bin-policy update` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization ID to apply this policy to. |
| `gcloud beta compute snapshot-recycle-bin-policy update` | `--project=PROJECT` | OPTIONAL FLAGS | Project ID to apply this policy to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/snapshot-recycle-bin-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
