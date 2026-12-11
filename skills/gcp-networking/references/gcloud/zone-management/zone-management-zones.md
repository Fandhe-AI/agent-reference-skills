---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/zone-management/zones
---

# gcloud zone-management zones

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha zone-management zones describe

Adapted (not in the official docs): in this help text, the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha zone-management zones describe - describe zone

SYNOPSIS
    gcloud alpha zone-management zones describe
        (ZONE : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a zone called test-zone in organization test-org and location
    us-central1, run:

        $ gcloud alpha zone-management zones describe test-zone \
            --location=us-central1 --organization=test-org
```

### gcloud alpha zone-management zones get-iam-policy

Adapted (not in the official docs): in this help text, the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha zone-management zones get-iam-policy - get IAM policy for a
        project on the zone

SYNOPSIS
    gcloud alpha zone-management zones get-iam-policy
        (ZONE : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the IAM policy for a project called PROJECT_ID on the zone
    test-zone in location us-central1, run:

        $ gcloud alpha zone-management zones get-iam-policy test-zone \
            --project=PROJECT_ID --location=us-central1
```

### gcloud alpha zone-management zones list

```text
NAME
    gcloud alpha zone-management zones list - list zones

SYNOPSIS
    gcloud alpha zone-management zones list
        (--location=LOCATION : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list zones in organization test-org and location us-central1, run:

        $ gcloud alpha zone-management zones list --location=us-central1 \
            --organization=test-org
```

### gcloud alpha zone-management zones set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha zone-management zones set-iam-policy - set IAM policy for a
        project on the zone

SYNOPSIS
    gcloud alpha zone-management zones set-iam-policy POLICY_FILE
        (--zone=ZONE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud alpha zone-management zones get-iam-policy test-zone \
    --project=PROJECT_ID \
    --location=us-central1
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha zone-management zones describe` | `ZONE` | POSITIONAL ARGUMENTS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud alpha zone-management zones describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The global location name. |
| `gcloud alpha zone-management zones describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization name. |
| `gcloud alpha zone-management zones get-iam-policy` | `ZONE` | POSITIONAL ARGUMENTS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud alpha zone-management zones get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The global location name. |
| `gcloud alpha zone-management zones get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha zone-management zones get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha zone-management zones get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha zone-management zones get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha zone-management zones list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha zone-management zones list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The organization name. |
| `gcloud alpha zone-management zones list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha zone-management zones list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha zone-management zones list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha zone-management zones list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha zone-management zones list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha zone-management zones set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud alpha zone-management zones set-iam-policy` | `--zone=ZONE` | REQUIRED FLAGS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud alpha zone-management zones set-iam-policy` | `--location=LOCATION` | REQUIRED FLAGS | The global location name. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud alpha zone-management zones describe` example on the same line as the sentence before it ("... run:        $ gcloud alpha zone-management zones describe ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/zone-management/zones (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
