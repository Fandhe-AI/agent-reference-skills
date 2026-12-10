---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app/create
---

# gcloud app create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app create - create an App Engine app within the current Google
        Cloud Project

SYNOPSIS
    gcloud app create [--region=REGION] [--service-account=SERVICE_ACCOUNT]
        [--ssl-policy=SSL_POLICY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an App Engine app within the current Google Cloud Project.

EXAMPLES
    To create an app with region chosen interactively, run:

        $ gcloud app create \
            --project=PROJECT_ID

    To create an app in the us-central region, run:

        $ gcloud app create --region=us-central \
            --project=PROJECT_ID

    To create an app that with a user-managed service account, run:

        $ gcloud app create --service-account=SERVICE_ACCOUNT \
            --project=PROJECT_ID

    To create an app with minimum SSL policy allowing TLS 1.2 and above, run:

        $ gcloud app create --ssl-policy=TLS_VERSION_1_2 \
            --project=PROJECT_ID

FLAGS
     --region=REGION
        The region to create the app within. Use gcloud app regions list to
        list available regions. If not provided, select region interactively.

     --service-account=SERVICE_ACCOUNT
        The app-level default service account to create the app with. Note that
        you can specify a distinct service account for each App Engine version
        with gcloud app deploy --service-account. However if you do not specify
        a version-level service account, this default will be used. If this
        parameter is not provided for app creation, the app-level default will
        be set to be the out-of-box App Engine Default Service Account,
        https://cloud.google.com/appengine/docs/standard/python3/service-account
        outlines the limitation of that service account.

     --ssl-policy=SSL_POLICY
        The app-level SSL policy to create the app with. SSL_POLICY must be one
        of: TLS_VERSION_1_0, TLS_VERSION_1_2.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app create
```

### gcloud beta app create

```text
NAME
    gcloud beta app create - create an App Engine app within the current Google
        Cloud Project

SYNOPSIS
    gcloud beta app create [--region=REGION]
        [--service-account=SERVICE_ACCOUNT] [--ssl-policy=SSL_POLICY]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app create` | `--region=REGION` | FLAGS | The region to create the app within. |
| `gcloud app create` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The app-level default service account to create the app with. |
| `gcloud app create` | `--ssl-policy=SSL_POLICY` | FLAGS | The app-level SSL policy to create the app with. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
