---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/scc/settings
---

# gcloud scc settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha scc settings describe-explicit

```text
NAME
    gcloud alpha scc settings describe-explicit - display settings of Security
        Command Center(SCC)

SYNOPSIS
    gcloud alpha scc settings describe-explicit
        [--organization=ORGANIZATION_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe effective settings of organization id="12345", run:

        $ gcloud alpha scc settings describe-explicit --organization=12345
```

### gcloud alpha scc settings services describe

```text
NAME
    gcloud alpha scc settings services describe - display effective service
        settings of Security Command Center(SCC)

SYNOPSIS
    gcloud alpha scc settings services describe --service=SERVICE_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe WEB_SECURITY_SCANNER settings of project id="12345", run:

        $ gcloud alpha scc settings services describe --project=12345 \
            --service=WEB_SECURITY_SCANNER
```

### gcloud alpha scc settings services describe-explicit

```text
NAME
    gcloud alpha scc settings services describe-explicit - display component
        settings of Security Command Center(SCC)

SYNOPSIS
    gcloud alpha scc settings services describe-explicit --service=SERVICE_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe WEB_SECURITY_SCANNER settings of project id="12345", run:

        $ gcloud alpha scc settings services describe-explicit \
            --project=12345 --service=WEB_SECURITY_SCANNER
```

### gcloud alpha scc settings services disable

Adapted (not in the official docs): in this help text, the `disable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc settings services disable - disable a service in Security
        Command Center(SCC)

SYNOPSIS
    gcloud alpha scc settings services disable --service=SERVICE_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To disable WEB_SECURITY_SCANNER of organization id="12345", run:

        $ gcloud alpha scc settings services disable --organization=12345 \
            --service=WEB_SECURITY_SCANNER \
            --project=PROJECT_ID
```

### gcloud alpha scc settings services enable

Adapted (not in the official docs): in this help text, the `enable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc settings services enable - enable a service in Security
        Command Center(SCC)

SYNOPSIS
    gcloud alpha scc settings services enable --service=SERVICE_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To enable WEB_SECURITY_SCANNER of organization id="12345", run:

        $ gcloud alpha scc settings services enable --organization=12345 \
            --service=WEB_SECURITY_SCANNER \
            --project=PROJECT_ID
```

### gcloud alpha scc settings services inherit

Adapted (not in the official docs): in this help text, the `inherit` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc settings services inherit - set service enablement state
        to "inherited" in Security Command Center(SCC)

SYNOPSIS
    gcloud alpha scc settings services inherit --service=SERVICE_NAME
        [--folder=FOLDER_ID | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To set WEB_SECURITY_SCANNER enablement state to "inherited" for folder
    "12345", run:

        $ gcloud alpha scc settings services inherit --folder=12345 \
            --service=WEB_SECURITY_SCANNER \
            --project=PROJECT_ID
```

### gcloud alpha scc settings services modules describe

```text
NAME
    gcloud alpha scc settings services modules describe - display effective
        module settings of Security Command Center(SCC)

SYNOPSIS
    gcloud alpha scc settings services modules describe --module=MODULE_NAME
        --service=SERVICE_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the 'OPEN_FIREWALL' module setting in service
    'SECURITY_HEALTH_ANALYTICS' of project "12345", run:

        $ gcloud alpha scc settings services modules describe \
            --project=12345 --service=SECURITY_HEALTH_ANALYTICS \
            --module=OPEN_FIREWALL
```

### gcloud alpha scc settings services modules describe-explicit

```text
NAME
    gcloud alpha scc settings services modules describe-explicit - display
        module settings of Security Command Center(SCC)

SYNOPSIS
    gcloud alpha scc settings services modules describe-explicit
        --module=MODULE_NAME --service=SERVICE_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the explict 'OPEN_FIREWALL' module setting in service
    'SECURITY_HEALTH_ANALYTICS' of project "12345", run:

        $ gcloud alpha scc settings services modules describe-explicit \
            --project=12345 --service=SECURITY_HEALTH_ANALYTICS \
            --module=OPEN_FIREWALL
```

### gcloud alpha scc settings services modules disable

Adapted (not in the official docs): in this help text, the `disable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc settings services modules disable - disable a module in
        Security Command Center(SCC)

SYNOPSIS
    gcloud alpha scc settings services modules disable --module=MODULE_NAME
        --service=SERVICE_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To disable the "PUBLIC_BUCKET_ACL" module in service
    SECURITY_HEALTH_ANALYTICS of organization "12345", run:

        $ gcloud alpha scc settings services modules disable \
            --organization=12345 --service=SECURITY_HEALTH_ANALYTICS \
            --module=PUBLIC_BUCKET_ACL \
            --project=PROJECT_ID
```

### gcloud alpha scc settings services modules enable

Adapted (not in the official docs): in this help text, the `enable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc settings services modules enable - enable a module in
        Security Command Center(SCC)

SYNOPSIS
    gcloud alpha scc settings services modules enable --module=MODULE_NAME
        --service=SERVICE_NAME
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To enable the "PUBLIC_BUCKET_ACL" module in service
    SECURITY_HEALTH_ANALYTICS of organization "12345", run:

        $ gcloud alpha scc settings services modules enable \
            --organization=12345 --service=SECURITY_HEALTH_ANALYTICS \
            --module=PUBLIC_BUCKET_ACL \
            --project=PROJECT_ID
```

### gcloud alpha scc settings services modules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc settings services modules update - update a module config
        in Security Command Center(SCC)

SYNOPSIS
    gcloud alpha scc settings services modules update
        --enablement-state=ENABLEMENT_STATE --module=MODULE_NAME
        --service=SERVICE_NAME [--clear-config | --config=CONFIG_VALUE]
        [--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the "CONFIGURABLE_BAD_DOMAIN" module in service
    EVENT_THREAT_DETECTION of organization "12345", run:

        $ gcloud alpha scc settings services modules update \
            --organization=12345 --service=EVENT_THREAT_DETECTION \
            --module=CONFIGURABLE_BAD_DOMAIN --enablement-state=ENABLED \
            --config='{
            "domains": {
              "domain1": {
                "ed11": "ed-1",
                "ed12": "ed-2"
              }
            },
            "metadata": {
              "module_name": "etd_bad_domain",
              "severity": "CRITICAL"
            }
          }' \
            --project=PROJECT_ID

    To clear the config value and disable the module in the
    "CONFIGURABLE_BAD_DOMAIN" module in service EVENT_THREAT_DETECTION of
    organization "12345", run:

        $ gcloud alpha scc settings services modules update \
            --organization=12345 --service=EVENT_THREAT_DETECTION \
            --module=CONFIGURABLE_BAD_DOMAIN --enablement-state=DISABLED \
            --clear-config \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha scc settings describe-explicit` | `--organization=ORGANIZATION_ID` | FLAGS | ORGANIZATION\_ID |
| `gcloud alpha scc settings services describe` | `--service=SERVICE_NAME` | REQUIRED FLAGS | Service name in Security Command Center. |
| `gcloud alpha scc settings services describe` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder ID |
| `gcloud alpha scc settings services describe` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization ID |
| `gcloud alpha scc settings services describe` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project ID |
| `gcloud alpha scc settings services describe-explicit` | `--service=SERVICE_NAME` | REQUIRED FLAGS | Service name in Security Command Center. |
| `gcloud alpha scc settings services describe-explicit` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder ID |
| `gcloud alpha scc settings services describe-explicit` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization ID |
| `gcloud alpha scc settings services describe-explicit` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project ID |
| `gcloud alpha scc settings services disable` | `--service=SERVICE_NAME` | REQUIRED FLAGS | Service name in Security Command Center. |
| `gcloud alpha scc settings services disable` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder ID |
| `gcloud alpha scc settings services disable` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization ID |
| `gcloud alpha scc settings services disable` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project ID |
| `gcloud alpha scc settings services enable` | `--service=SERVICE_NAME` | REQUIRED FLAGS | Service name in Security Command Center. |
| `gcloud alpha scc settings services enable` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder ID |
| `gcloud alpha scc settings services enable` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization ID |
| `gcloud alpha scc settings services enable` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project ID |
| `gcloud alpha scc settings services inherit` | `--service=SERVICE_NAME` | REQUIRED FLAGS | Service name in Security Command Center. |
| `gcloud alpha scc settings services inherit` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder ID |
| `gcloud alpha scc settings services inherit` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project ID |
| `gcloud alpha scc settings services modules describe` | `--module=MODULE_NAME` | REQUIRED FLAGS | Module name in Security Command Center |
| `gcloud alpha scc settings services modules describe` | `--service=SERVICE_NAME` | REQUIRED FLAGS | Service name in Security Command Center. |
| `gcloud alpha scc settings services modules describe` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder ID |
| `gcloud alpha scc settings services modules describe` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization ID |
| `gcloud alpha scc settings services modules describe` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project ID |
| `gcloud alpha scc settings services modules describe-explicit` | `--module=MODULE_NAME` | REQUIRED FLAGS | Module name in Security Command Center |
| `gcloud alpha scc settings services modules describe-explicit` | `--service=SERVICE_NAME` | REQUIRED FLAGS | Service name in Security Command Center. |
| `gcloud alpha scc settings services modules describe-explicit` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder ID |
| `gcloud alpha scc settings services modules describe-explicit` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization ID |
| `gcloud alpha scc settings services modules describe-explicit` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project ID |
| `gcloud alpha scc settings services modules disable` | `--module=MODULE_NAME` | REQUIRED FLAGS | Module name in Security Command Center |
| `gcloud alpha scc settings services modules disable` | `--service=SERVICE_NAME` | REQUIRED FLAGS | Service name in Security Command Center. |
| `gcloud alpha scc settings services modules disable` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder ID |
| `gcloud alpha scc settings services modules disable` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization ID |
| `gcloud alpha scc settings services modules disable` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project ID |
| `gcloud alpha scc settings services modules enable` | `--module=MODULE_NAME` | REQUIRED FLAGS | Module name in Security Command Center |
| `gcloud alpha scc settings services modules enable` | `--service=SERVICE_NAME` | REQUIRED FLAGS | Service name in Security Command Center. |
| `gcloud alpha scc settings services modules enable` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder ID |
| `gcloud alpha scc settings services modules enable` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization ID |
| `gcloud alpha scc settings services modules enable` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project ID |
| `gcloud alpha scc settings services modules update` | `--enablement-state=ENABLEMENT_STATE` | REQUIRED FLAGS | Module enablement state in Security Command Center. |
| `gcloud alpha scc settings services modules update` | `--module=MODULE_NAME` | REQUIRED FLAGS | Module name in Security Command Center |
| `gcloud alpha scc settings services modules update` | `--service=SERVICE_NAME` | REQUIRED FLAGS | Service name in Security Command Center. |
| `gcloud alpha scc settings services modules update` | `--clear-config` | OPTIONAL FLAGS | Clear module config in Security Command Center |
| `gcloud alpha scc settings services modules update` | `--config=CONFIG_VALUE` | OPTIONAL FLAGS | Module config in Security Command Center |
| `gcloud alpha scc settings services modules update` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder ID |
| `gcloud alpha scc settings services modules update` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization ID |
| `gcloud alpha scc settings services modules update` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project ID |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `disable` / `enable` / `inherit` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/scc/settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
