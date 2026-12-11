---
source: https://docs.cloud.google.com/sdk/gcloud/reference/run/compose
---

# gcloud run compose

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud run compose up

Adapted (not in the official docs): in this help text, the `up` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run compose up - deploy to Cloud Run from compose specification

SYNOPSIS
    gcloud run compose up [COMPOSE_FILE] [--[no-]allow-unauthenticated]
        [--dry-run] [--region=REGION] [--build | --no-build]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deploy to Cloud Run from compose specification.

    The below attribute in the Compose file specifies the service to be used as
    the ingress container in Cloud Run. Only one service can be designated as
    the ingress container.

        x-google-cloudrun:
          ingress-container: true

EXAMPLES
    To deploy a container from the source Compose file on Cloud Run:

        $ gcloud run compose up compose.yaml \
            --project=PROJECT_ID

    To deploy to Cloud Run with unauthenticated access:

        $ gcloud run compose up compose.yaml --allow-unauthenticated \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [COMPOSE_FILE]
        The compose yaml file to deploy from a Compose directory to Cloud Run.

FLAGS
     --[no-]allow-unauthenticated
        Whether to enable allowing unauthenticated access to the service. This
        may take a few moments to take effect. Use --allow-unauthenticated to
        enable and --no-allow-unauthenticated to disable.

     --dry-run
        If set to true, only validates the configuration. The configuration is
        not applied.

     --region=REGION
        Region in which the resource can be found. Alternatively, set the
        property [run/region].

     At most one of these can be specified:

       --build
          Force build of images.

       --no-build
          Skip building from source if applicable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha run compose up

        $ gcloud beta run compose up
```

### gcloud beta run compose up

```text
NAME
    gcloud beta run compose up - deploy to Cloud Run from compose specification

SYNOPSIS
    gcloud beta run compose up [COMPOSE_FILE] [--[no-]allow-unauthenticated]
        [--dry-run] [--region=REGION] [--build | --no-build]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run compose up

```text
NAME
    gcloud alpha run compose up - deploy to Cloud Run from compose
        specification

SYNOPSIS
    gcloud alpha run compose up [COMPOSE_FILE] [--[no-]allow-unauthenticated]
        [--dry-run] [--region=REGION] [--build | --no-build]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud run compose up` | `[COMPOSE_FILE]` | POSITIONAL ARGUMENTS | The compose yaml file to deploy from a Compose directory to Cloud Run. |
| `gcloud run compose up` | `--[no-]allow-unauthenticated` | FLAGS | Whether to enable allowing unauthenticated access to the service. |
| `gcloud run compose up` | `--dry-run` | FLAGS | If set to true, only validates the configuration. |
| `gcloud run compose up` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud run compose up` | `--build` | FLAGS | Force build of images. |
| `gcloud run compose up` | `--no-build` | FLAGS | Skip building from source if applicable. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `up` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Public access: `--allow-unauthenticated` lets anyone on the internet invoke the deployed services (see https://docs.cloud.google.com/run/docs/authenticating/public); use it only for intentionally public services and omit it otherwise.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/compose (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
