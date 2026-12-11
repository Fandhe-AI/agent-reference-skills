---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/alloydb/connect
---

# gcloud alloydb connect

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta alloydb connect

Adapted (not in the official docs): in this help text, the `connect` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta alloydb connect - connect to an AlloyDB instance using the
        AlloyDB Auth Proxy

SYNOPSIS
    gcloud beta alloydb connect INSTANCE --cluster=CLUSTER --region=REGION
        [--database=DATABASE, -d DATABASE] [--port=PORT; default=9471]
        [--auto-iam-authn | --user=USER, -u USER] [--psc | --public-ip]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To connect to an AlloyDB instance using the postgres user and database over
    private IP, run:

        $ gcloud beta alloydb connect INSTANCE_ID --cluster=my-cluster \
            --region=us-central1 \
            --project=PROJECT_ID

    To connect over public IP, run:

        $ gcloud beta alloydb connect INSTANCE_ID --cluster=my-cluster \
            --region=us-central1 --public-ip \
            --project=PROJECT_ID

    To connect over Private Service Connect, run:

        $ gcloud beta alloydb connect INSTANCE_ID --cluster=my-cluster \
            --region=us-central1 --psc \
            --project=PROJECT_ID

    To connect with a particular user and database, run:

        $ gcloud beta alloydb connect INSTANCE_ID --cluster=my-cluster \
            --region=us-central1 --user mydbuser --database mydatabase \
            --project=PROJECT_ID

    To connect with Auto IAM Authentication using your authenticated gcloud
    user, run

        $ gcloud beta alloydb connect INSTANCE_ID --cluster=my-cluster \
            --region=us-central1 --auto-iam-authn \
            --project=PROJECT_ID

    To use an impersonated service account with the AlloyDB Auth Proxy, run:

        $ gcloud beta alloydb connect INSTANCE_ID --cluster=my-cluster \
            --region=us-central1 \
            --impersonate-service-account \
            impersonated@myproject.iam.gserviceaccount.com \
            --project=PROJECT_ID

    NOTE: the impersonated service account will be used by the Auth Proxy to
    retrieve connection info, but will not be used for authenticating to the
    database. To also authenticate to the database as the impersonated user,
    add the --auto-iam-authn flag.

    To use an impersonated service account with the AlloyDB Auth Proxy and
    authenticate to your database with the same impersonated user, run:

        $ gcloud beta alloydb connect INSTANCE_ID --cluster=my-cluster \
            --region=us-central1 \
            --impersonate-service-account \
            impersonated@myproject.iam.gserviceaccount.com --auto-iam-authn \
            --project=PROJECT_ID
```

### gcloud alpha alloydb connect

```text
NAME
    gcloud alpha alloydb connect - connect to an AlloyDB instance using the
        AlloyDB Auth Proxy

SYNOPSIS
    gcloud alpha alloydb connect INSTANCE --cluster=CLUSTER --region=REGION
        [--database=DATABASE, -d DATABASE] [--port=PORT; default=9471]
        [--auto-iam-authn | --user=USER, -u USER] [--psc | --public-ip]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta alloydb connect` | `INSTANCE` | POSITIONAL ARGUMENTS | AlloyDB instance ID |
| `gcloud beta alloydb connect` | `--cluster=CLUSTER` | REQUIRED FLAGS | AlloyDB cluster ID |
| `gcloud beta alloydb connect` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud beta alloydb connect` | `--database=DATABASE, -d DATABASE` | OPTIONAL FLAGS | The AlloyDB database to connect to |
| `gcloud beta alloydb connect` | `--port=PORT` | OPTIONAL FLAGS | Port number used by the AlloyDB Auth Proxy to start a localhost listener. Default: 9471. |
| `gcloud beta alloydb connect` | `--auto-iam-authn` | OPTIONAL FLAGS | Enables Auto IAM authentication |
| `gcloud beta alloydb connect` | `--user=USER, -u USER` | OPTIONAL FLAGS | Built-in database user to connect to the database as |
| `gcloud beta alloydb connect` | `--psc` | OPTIONAL FLAGS | Connect to the AlloyDB instance using Private Service Connect. |
| `gcloud beta alloydb connect` | `--public-ip` | OPTIONAL FLAGS | Connect to the AlloyDB instance with Public IP |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `connect` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/alloydb/connect (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
