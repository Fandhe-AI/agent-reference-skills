---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/web-security-scanner/scan-configs
---

# gcloud web-security-scanner scan-configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha web-security-scanner scan-configs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and adds `--starting-urls=https://example.com`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha web-security-scanner scan-configs create - create a Web
        Security Scanner ScanConfig

SYNOPSIS
    gcloud alpha web-security-scanner scan-configs create
        --display-name=DISPLAY_NAME --starting-urls=[STARTING_URLS,...]
        [--blacklist-patterns=[BLACKLIST_PATTERNS,...]]
        [--no-export-to-security-center] [--max-qps=MAX_QPS]
        [--risk-level=RISK_LEVEL; default="normal"]
        [--target-platforms=[TARGET_PLATFORMS,...];
          default="app_engine,compute"] [--user-agent=USER_AGENT]
        [--auth-password=AUTH_PASSWORD
          --auth-type=AUTH_TYPE --auth-url=AUTH_URL --auth-user=AUTH_USER]
        [--schedule-interval-days=SCHEDULE_INTERVAL_DAYS
          --schedule-next-start=SCHEDULE_NEXT_START] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates a scan config named "my-scan-config":

        $ gcloud alpha web-security-scanner scan-configs create \
            --display-name=my-scan-config \
            --starting-urls=https://example.com \
            --project=PROJECT_ID
```

### gcloud alpha web-security-scanner scan-configs delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha web-security-scanner scan-configs delete - delete a scan
        config

SYNOPSIS
    gcloud alpha web-security-scanner scan-configs delete SCAN_CONFIG
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command deletes the specified scan config:

        $ gcloud alpha web-security-scanner scan-configs delete SCAN_CONFIG \
            --project=PROJECT_ID
```

### gcloud alpha web-security-scanner scan-configs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha web-security-scanner scan-configs describe - describe a scan
        config

SYNOPSIS
    gcloud alpha web-security-scanner scan-configs describe SCAN_CONFIG
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command describes the given scan config:

        $ gcloud alpha web-security-scanner scan-configs describe SCAN_CONFIG \
            --project=PROJECT_ID
```

### gcloud alpha web-security-scanner scan-configs list

```text
NAME
    gcloud alpha web-security-scanner scan-configs list - list all scan configs

SYNOPSIS
    gcloud alpha web-security-scanner scan-configs list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following commands list all the scan configs in the given project:

        $ gcloud alpha web-security-scanner scan-configs list \
            --project=testProject

        $ gcloud alpha web-security-scanner scan-configs list \
            --project=testProject --limit=5
```

### gcloud alpha web-security-scanner scan-configs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha web-security-scanner scan-configs update - update a Web
        Security Scanner ScanConfig

SYNOPSIS
    gcloud alpha web-security-scanner scan-configs update SCAN_CONFIG
        [--blacklist-patterns=[BLACKLIST_PATTERNS,...]]
        [--display-name=DISPLAY_NAME] [--no-export-to-security-center]
        [--max-qps=MAX_QPS] [--risk-level=RISK_LEVEL; default="normal"]
        [--schedule-interval-days=SCHEDULE_INTERVAL_DAYS]
        [--schedule-next-start=SCHEDULE_NEXT_START]
        [--starting-urls=[STARTING_URLS,...]]
        [--target-platforms=[TARGET_PLATFORMS,...];
          default="app_engine,compute"] [--user-agent=USER_AGENT]
        [--auth-password=AUTH_PASSWORD
          --auth-type=AUTH_TYPE --auth-url=AUTH_URL --auth-user=AUTH_USER]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following commands update the attributes of the specified scan config:

        $ gcloud alpha web-security-scanner scan-configs update \
            SCAN_CONFIG --user-agent=CHROME_ANDROID \
            --project=PROJECT_ID

        $ gcloud alpha web-security-scanner scan-configs update \
            SCAN_CONFIG --auth-type=google --auth-user=username@example.com \
            --auth-password=password \
            --project=PROJECT_ID

        $ gcloud alpha web-security-scanner scan-configs update \
            SCAN_CONFIG --auth-type=custom --auth-user=username \
            --auth-password=password --auth-url=http://example.com/login \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha web-security-scanner scan-configs create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | A human-readable name for the scan config. |
| `gcloud alpha web-security-scanner scan-configs create` | `--starting-urls=[STARTING_URLS,...]` | REQUIRED FLAGS | URLs the scan starts scanning from. |
| `gcloud alpha web-security-scanner scan-configs create` | `--blacklist-patterns=[BLACKLIST_PATTERNS,...]` | OPTIONAL FLAGS | List of blacklist URL patterns as described online: https://cloud.google.com/security-scanner/docs/excluded-urls |
| `gcloud alpha web-security-scanner scan-configs create` | `--export-to-security-center` | OPTIONAL FLAGS | If True, the scanner will export scan results to Cloud Security Command Center. |
| `gcloud alpha web-security-scanner scan-configs create` | `--max-qps=MAX_QPS` | OPTIONAL FLAGS | Maximum queries per second (QPS) of the scanners. |
| `gcloud alpha web-security-scanner scan-configs create` | `--risk-level=RISK_LEVEL` | OPTIONAL FLAGS | The risk level selected for the scan. Default: "normal". |
| `gcloud alpha web-security-scanner scan-configs create` | `--target-platforms=[TARGET_PLATFORMS,...]` | OPTIONAL FLAGS | List of platforms the site is running on. Default: "app\_engine,compute". |
| `gcloud alpha web-security-scanner scan-configs create` | `--user-agent=USER_AGENT` | OPTIONAL FLAGS | List of user agents to use when crawling. |
| `gcloud alpha web-security-scanner scan-configs create` | `--auth-password=AUTH_PASSWORD` | OPTIONAL FLAGS | Password for the test user. |
| `gcloud alpha web-security-scanner scan-configs create` | `--auth-type=AUTH_TYPE` | OPTIONAL FLAGS | Type of authentication to use. |
| `gcloud alpha web-security-scanner scan-configs create` | `--auth-url=AUTH_URL` | OPTIONAL FLAGS | URL of the login page for your site. |
| `gcloud alpha web-security-scanner scan-configs create` | `--auth-user=AUTH_USER` | OPTIONAL FLAGS | The test user to log in as. |
| `gcloud alpha web-security-scanner scan-configs create` | `--schedule-interval-days=SCHEDULE_INTERVAL_DAYS` | OPTIONAL FLAGS | How frequently the scan should be run automatically (in days). |
| `gcloud alpha web-security-scanner scan-configs create` | `--schedule-next-start=SCHEDULE_NEXT_START` | OPTIONAL FLAGS | When the next automatic scheduled scan should start. |
| `gcloud alpha web-security-scanner scan-configs delete` | `SCAN_CONFIG` | POSITIONAL ARGUMENTS | ID of the scan config or fully qualified identifier for the scan config. |
| `gcloud alpha web-security-scanner scan-configs describe` | `SCAN_CONFIG` | POSITIONAL ARGUMENTS | ID of the scan config or fully qualified identifier for the scan config. |
| `gcloud alpha web-security-scanner scan-configs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha web-security-scanner scan-configs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha web-security-scanner scan-configs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha web-security-scanner scan-configs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha web-security-scanner scan-configs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha web-security-scanner scan-configs update` | `SCAN_CONFIG` | POSITIONAL ARGUMENTS | ID of the scan config or fully qualified identifier for the scan config. |
| `gcloud alpha web-security-scanner scan-configs update` | `--blacklist-patterns=[BLACKLIST_PATTERNS,...]` | FLAGS | List of blacklist URL patterns as described online: https://cloud.google.com/security-scanner/docs/excluded-urls |
| `gcloud alpha web-security-scanner scan-configs update` | `--display-name=DISPLAY_NAME` | FLAGS | A human-readable name for the scan config. |
| `gcloud alpha web-security-scanner scan-configs update` | `--export-to-security-center` | FLAGS | If True, the scanner will export scan results to Cloud Security Command Center. |
| `gcloud alpha web-security-scanner scan-configs update` | `--max-qps=MAX_QPS` | FLAGS | Maximum queries per second (QPS) of the scanners. |
| `gcloud alpha web-security-scanner scan-configs update` | `--risk-level=RISK_LEVEL` | FLAGS | The risk level selected for the scan. Default: "normal". |
| `gcloud alpha web-security-scanner scan-configs update` | `--schedule-interval-days=SCHEDULE_INTERVAL_DAYS` | FLAGS | How frequently the scan should be run automatically (in days). |
| `gcloud alpha web-security-scanner scan-configs update` | `--schedule-next-start=SCHEDULE_NEXT_START` | FLAGS | When the next automatic scheduled scan should start. |
| `gcloud alpha web-security-scanner scan-configs update` | `--starting-urls=[STARTING_URLS,...]` | FLAGS | URLs the scan starts scanning from. |
| `gcloud alpha web-security-scanner scan-configs update` | `--target-platforms=[TARGET_PLATFORMS,...]` | FLAGS | List of platforms the site is running on. Default: "app\_engine,compute". |
| `gcloud alpha web-security-scanner scan-configs update` | `--user-agent=USER_AGENT` | FLAGS | List of user agents to use when crawling. |
| `gcloud alpha web-security-scanner scan-configs update` | `--auth-password=AUTH_PASSWORD` | FLAGS | Password for the test user. |
| `gcloud alpha web-security-scanner scan-configs update` | `--auth-type=AUTH_TYPE` | FLAGS | Type of authentication to use. |
| `gcloud alpha web-security-scanner scan-configs update` | `--auth-url=AUTH_URL` | FLAGS | URL of the login page for your site. |
| `gcloud alpha web-security-scanner scan-configs update` | `--auth-user=AUTH_USER` | FLAGS | The test user to log in as. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `username@gmail.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `username@example.com` for `username@gmail.com`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples and flag descriptions marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/web-security-scanner/scan-configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
