---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/connect
---

# gcloud sql connect

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql connect

Adapted (not in the official docs): in this help text, the `connect` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql connect - connects to a Cloud SQL instance

SYNOPSIS
    gcloud sql connect INSTANCE [--database=DATABASE, -d DATABASE]
        [--debug-logs] [--port=PORT; default=9470] [--run-connection-test]
        [--skip-ssl] [--auto-iam-authn | --user=USER, -u USER]
        [--auto-ip | --private-ip | --psc] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Connects to a Cloud SQL instance.

EXAMPLES
    To connect to a Cloud SQL instance, run:

        $ gcloud sql connect INSTANCE_ID --user=root \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

FLAGS
     --database=DATABASE, -d DATABASE
        The PostgreSQL or SQL Server database to connect to.

     --debug-logs
        Enable verbose debug logs for Cloud SQL Proxy.

     --port=PORT; default=9470
        Port number that gcloud will use to connect to the Cloud SQL Proxy
        through localhost.

     --run-connection-test
        Run connection test for Cloud SQL Proxy.

     --skip-ssl
        Skip SSL certificate verification for MySQL instances.

     User selection settings for Cloud SQL Proxy connection.

     At most one of these can be specified:

       --auto-iam-authn
          Enables IAM database authentication for connections to MySQL and
          Postgres instances.

       --user=USER, -u USER
          Cloud SQL instance user to connect as.

     IP address selection settings for Cloud SQL Proxy connection.

     At most one of these can be specified:

       --auto-ip
          Connect to the Cloud SQL instance with auto IP detection.

       --private-ip
          Connect to the Cloud SQL instance using private IP.

       --psc
          Connect to the Cloud SQL instance using Private Service Connect.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql connect

        $ gcloud beta sql connect
```

### gcloud beta sql connect

```text
NAME
    gcloud beta sql connect - connects to a Cloud SQL instance

SYNOPSIS
    gcloud beta sql connect INSTANCE [--database=DATABASE, -d DATABASE]
        [--debug-logs] [--port=PORT; default=9470] [--run-connection-test]
        [--skip-ssl] [--auto-iam-authn | --user=USER, -u USER]
        [--auto-ip | --private-ip | --psc] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql connect

```text
NAME
    gcloud alpha sql connect - connects to a Cloud SQL instance

SYNOPSIS
    gcloud alpha sql connect INSTANCE [--database=DATABASE, -d DATABASE]
        [--debug-logs] [--port=PORT; default=9470] [--run-connection-test]
        [--skip-ssl] [--auto-iam-authn | --user=USER, -u USER]
        [--auto-ip | --private-ip | --psc] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql connect` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql connect` | `--database=DATABASE, -d DATABASE` | FLAGS | The PostgreSQL or SQL Server database to connect to. |
| `gcloud sql connect` | `--debug-logs` | FLAGS | Enable verbose debug logs for Cloud SQL Proxy. |
| `gcloud sql connect` | `--port=PORT` | FLAGS | Port number that gcloud will use to connect to the Cloud SQL Proxy through localhost. Default: 9470. |
| `gcloud sql connect` | `--run-connection-test` | FLAGS | Run connection test for Cloud SQL Proxy. |
| `gcloud sql connect` | `--skip-ssl` | FLAGS | Skip SSL certificate verification for MySQL instances. |
| `gcloud sql connect` | `--auto-iam-authn` | FLAGS | Enables IAM database authentication for connections to MySQL and Postgres instances. |
| `gcloud sql connect` | `--user=USER, -u USER` | FLAGS | Cloud SQL instance user to connect as. |
| `gcloud sql connect` | `--auto-ip` | FLAGS | Connect to the Cloud SQL instance with auto IP detection. |
| `gcloud sql connect` | `--private-ip` | FLAGS | Connect to the Cloud SQL instance using private IP. |
| `gcloud sql connect` | `--psc` | FLAGS | Connect to the Cloud SQL instance using Private Service Connect. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `connect` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/connect (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
