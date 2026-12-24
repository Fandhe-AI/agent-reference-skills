---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/url-maps/set-default-service
---

# gcloud compute url-maps set-default-service

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute url-maps set-default-service

```text
NAME
    gcloud compute url-maps set-default-service - change the default service or
        default bucket of a URL map

SYNOPSIS
    gcloud compute url-maps set-default-service URL_MAP
        (--default-backend-bucket=DEFAULT_BACKEND_BUCKET
          | --default-service=DEFAULT_SERVICE) [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute url-maps set-default-service is used to change the default
    service or default bucket of a URL map. The default service or default
    bucket is used for any requests for which there is no mapping in the URL
    map.

POSITIONAL ARGUMENTS
     URL_MAP
        Name of the existing URL map resource on which to update the default
        service or default backend bucket.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --default-backend-bucket=DEFAULT_BACKEND_BUCKET
          A backend bucket that will be used for requests for which this URL
          map has no mappings.

       --default-service=DEFAULT_SERVICE
          A backend service that will be used for requests for which this URL
          map has no mappings.

OPTIONAL FLAGS
     At most one of these can be specified:

       --global
          If set, the URL map is global.

       --region=REGION
          Region of the URL map to operate on. If not specified, you might be
          prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute url-maps set-default-service

        $ gcloud beta compute url-maps set-default-service
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; for each required choice it uses the first alternative (`--default-backend-bucket=DEFAULT_BACKEND_BUCKET`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute url-maps set-default-service URL_MAP_ID \
    --default-backend-bucket=DEFAULT_BACKEND_BUCKET
```

### gcloud beta compute url-maps set-default-service

```text
NAME
    gcloud beta compute url-maps set-default-service - change the default
        service or default bucket of a URL map

SYNOPSIS
    gcloud beta compute url-maps set-default-service URL_MAP
        (--default-backend-bucket=DEFAULT_BACKEND_BUCKET
          | --default-service=DEFAULT_SERVICE) [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute url-maps set-default-service

```text
NAME
    gcloud alpha compute url-maps set-default-service - change the default
        service or default bucket of a URL map

SYNOPSIS
    gcloud alpha compute url-maps set-default-service URL_MAP
        (--default-backend-bucket=DEFAULT_BACKEND_BUCKET
          | --default-service=DEFAULT_SERVICE) [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute url-maps set-default-service` | `URL_MAP` | POSITIONAL ARGUMENTS | Name of the existing URL map resource on which to update the default service or default backend bucket. |
| `gcloud compute url-maps set-default-service` | `--default-backend-bucket=DEFAULT_BACKEND_BUCKET` | REQUIRED FLAGS | A backend bucket that will be used for requests for which this URL map has no mappings. |
| `gcloud compute url-maps set-default-service` | `--default-service=DEFAULT_SERVICE` | REQUIRED FLAGS | A backend service that will be used for requests for which this URL map has no mappings. |
| `gcloud compute url-maps set-default-service` | `--global` | OPTIONAL FLAGS | If set, the URL map is global. |
| `gcloud compute url-maps set-default-service` | `--region=REGION` | OPTIONAL FLAGS | Region of the URL map to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute url-maps set-default-service` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute url-maps set-default-service`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/url-maps/set-default-service (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
