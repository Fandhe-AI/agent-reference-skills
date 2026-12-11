---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/network-services/telemetry-policies
---

# gcloud network-services telemetry-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta network-services telemetry-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TELEMETRY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta network-services telemetry-policies delete - delete a
        TelemetryPolicy

SYNOPSIS
    gcloud beta network-services telemetry-policies delete
        (TELEMETRY_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a TelemetryPolicy named 'TELEMETRY_POLICY_ID', run:

        $ gcloud beta network-services telemetry-policies delete \
            TELEMETRY_POLICY_ID --location=global \
            --project=PROJECT_ID
```

### gcloud beta network-services telemetry-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TELEMETRY_POLICY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta network-services telemetry-policies describe - describe a
        TelemetryPolicy

SYNOPSIS
    gcloud beta network-services telemetry-policies describe
        (TELEMETRY_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a TelemetryPolicy named 'TELEMETRY_POLICY_ID', run:

        $ gcloud beta network-services telemetry-policies describe \
            TELEMETRY_POLICY_ID --location=global \
            --project=PROJECT_ID
```

### gcloud beta network-services telemetry-policies export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TELEMETRY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta network-services telemetry-policies export - export a
        TelemetryPolicy

SYNOPSIS
    gcloud beta network-services telemetry-policies export
        (TELEMETRY_POLICY : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export a TelemetryPolicy named 'TELEMETRY_POLICY_ID' to a YAML file,
    run:

        $ gcloud beta network-services telemetry-policies export \
            TELEMETRY_POLICY_ID --destination=my-telemetry-policy.yaml \
            --location=global \
            --project=PROJECT_ID
```

### gcloud beta network-services telemetry-policies import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta network-services telemetry-policies import - import a
        TelemetryPolicy

SYNOPSIS
    gcloud beta network-services telemetry-policies import
        (TELEMETRY_POLICY : --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To import a TelemetryPolicy named 'my-telemetry-policy' from a YAML file,
    run:

        $ gcloud beta network-services telemetry-policies import \
            my-telemetry-policy --source=my-telemetry-policy.yaml \
            --location=global \
            --project=PROJECT_ID
```

### gcloud beta network-services telemetry-policies list

```text
NAME
    gcloud beta network-services telemetry-policies list - list
        TelemetryPolicies

SYNOPSIS
    gcloud beta network-services telemetry-policies list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list TelemetryPolicies in 'us-central1', run:

        $ gcloud beta network-services telemetry-policies list \
            --location=us-central1
```

### gcloud alpha network-services telemetry-policies delete

```text
NAME
    gcloud alpha network-services telemetry-policies delete - delete a
        TelemetryPolicy

SYNOPSIS
    gcloud alpha network-services telemetry-policies delete
        (TELEMETRY_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services telemetry-policies describe

```text
NAME
    gcloud alpha network-services telemetry-policies describe - describe a
        TelemetryPolicy

SYNOPSIS
    gcloud alpha network-services telemetry-policies describe
        (TELEMETRY_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services telemetry-policies export

```text
NAME
    gcloud alpha network-services telemetry-policies export - export a
        TelemetryPolicy

SYNOPSIS
    gcloud alpha network-services telemetry-policies export
        (TELEMETRY_POLICY : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services telemetry-policies import

```text
NAME
    gcloud alpha network-services telemetry-policies import - import a
        TelemetryPolicy

SYNOPSIS
    gcloud alpha network-services telemetry-policies import
        (TELEMETRY_POLICY : --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services telemetry-policies list

```text
NAME
    gcloud alpha network-services telemetry-policies list - list
        TelemetryPolicies

SYNOPSIS
    gcloud alpha network-services telemetry-policies list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta network-services telemetry-policies delete` | `TELEMETRY_POLICY` | POSITIONAL ARGUMENTS | ID of the telemetry policy or fully qualified identifier for the telemetry policy. |
| `gcloud beta network-services telemetry-policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud beta network-services telemetry-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta network-services telemetry-policies describe` | `TELEMETRY_POLICY` | POSITIONAL ARGUMENTS | ID of the telemetry policy or fully qualified identifier for the telemetry policy. |
| `gcloud beta network-services telemetry-policies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud beta network-services telemetry-policies export` | `TELEMETRY_POLICY` | POSITIONAL ARGUMENTS | ID of the telemetry policy or fully qualified identifier for the telemetry policy. |
| `gcloud beta network-services telemetry-policies export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud beta network-services telemetry-policies export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud beta network-services telemetry-policies import` | `TELEMETRY_POLICY` | POSITIONAL ARGUMENTS | ID of the telemetry policy or fully qualified identifier for the telemetry policy. |
| `gcloud beta network-services telemetry-policies import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud beta network-services telemetry-policies import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta network-services telemetry-policies import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud beta network-services telemetry-policies list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta network-services telemetry-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta network-services telemetry-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta network-services telemetry-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta network-services telemetry-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta network-services telemetry-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` / `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`TELEMETRY_POLICY_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/network-services/telemetry-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
