---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/acquire-ssrs-lease
---

# gcloud sql instances acquire-ssrs-lease

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql instances acquire-ssrs-lease

Adapted (not in the official docs): in this help text, the `acquire-ssrs-lease` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql instances acquire-ssrs-lease - acquires a SQL Server Reporting
        Services lease on a Cloud SQL instance

SYNOPSIS
    gcloud sql instances acquire-ssrs-lease INSTANCE
        --report-database=REPORT_DATABASE --service-login=SERVICE_LOGIN
        --setup-login=SETUP_LOGIN [--duration=DURATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Acquire a SQL Server Reporting Services lease on a Cloud SQL instance.

EXAMPLES
    To acquire a SQL Server Reporting Services lease on an instance:

        $ gcloud sql instances acquire-ssrs-lease instance-foo \
            --setup-login=setuplogin --service-login=reportuser \
            --report-database=ReportServer --duration=4h \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

REQUIRED FLAGS
     --report-database=REPORT_DATABASE
        Existing or new report database name in the Cloud SQL for SQL Server
        instance that is used for SSRS setup.

     --service-login=SERVICE_LOGIN
        Existing login in the Cloud SQL for SQL Server instance that is used as
        the service login for SSRS setup.

     --setup-login=SETUP_LOGIN
        Existing login in the Cloud SQL for SQL Server instance that is used as
        the setup login for SSRS setup.

OPTIONAL FLAGS
     --duration=DURATION
        Time duration, in hours, that the lease will be active to allow SSRS
        setup. Default lease duration is 5 hours if this flag is not specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql instances acquire-ssrs-lease` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql instances acquire-ssrs-lease` | `--report-database=REPORT_DATABASE` | REQUIRED FLAGS | Existing or new report database name in the Cloud SQL for SQL Server instance that is used for SSRS setup. |
| `gcloud sql instances acquire-ssrs-lease` | `--service-login=SERVICE_LOGIN` | REQUIRED FLAGS | Existing login in the Cloud SQL for SQL Server instance that is used as the service login for SSRS setup. |
| `gcloud sql instances acquire-ssrs-lease` | `--setup-login=SETUP_LOGIN` | REQUIRED FLAGS | Existing login in the Cloud SQL for SQL Server instance that is used as the setup login for SSRS setup. |
| `gcloud sql instances acquire-ssrs-lease` | `--duration=DURATION` | OPTIONAL FLAGS | Time duration, in hours, that the lease will be active to allow SSRS setup. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `acquire-ssrs-lease` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/acquire-ssrs-lease (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
