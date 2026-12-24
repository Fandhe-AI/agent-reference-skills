---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/url-maps/add-path-matcher
---

# gcloud compute url-maps add-path-matcher

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute url-maps add-path-matcher

Adapted (not in the official docs): in this help text, the `add-path-matcher` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute url-maps add-path-matcher - add a path matcher to a URL map

SYNOPSIS
    gcloud compute url-maps add-path-matcher URL_MAP
        --path-matcher-name=PATH_MATCHER_NAME
        (--default-backend-bucket=DEFAULT_BACKEND_BUCKET
          | --default-service=DEFAULT_SERVICE)
        [--backend-bucket-path-rules=PATH=BUCKET,[PATH=BUCKET,...]]
        [--backend-service-path-rules=PATH=SERVICE,[...]]
        [--delete-orphaned-path-matcher] [--description=DESCRIPTION]
        [--path-rules=PATH=SERVICE,[...]]
        [--existing-host=EXISTING_HOST | --new-hosts=NEW_HOST,[NEW_HOST,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute url-maps add-path-matcher is used to add a path matcher to a
    URL map. A path matcher maps HTTP request paths to backend services or
    backend buckets. Each path matcher must be referenced by at least one host
    rule. This command can create a new host rule through the --new-hosts flag
    or it can reconfigure an existing host rule to point to the newly added
    path matcher using --existing-host. In the latter case, if a path matcher
    is orphaned as a result of the operation, this command will fail unless
    --delete-orphaned-path-matcher is provided. Path matcher constraints can be
    found here
    (https://cloud.google.com/load-balancing/docs/url-map-concepts#pm-constraints).

EXAMPLES
    To create a rule for mapping the path /search/* to the hypothetical
    search-service, /static/* to the static-bucket backend bucket and /images/*
    to the images-service under the hosts example.com and *.example.com, run:

        $ gcloud compute url-maps add-path-matcher MY-URL-MAP \
            --path-matcher-name=MY-MATCHER \
            --default-service=MY-DEFAULT-SERVICE \
            --backend-service-path-rules='/search/*=search_service,/images/*=images-service' \
            --backend-bucket-path-rules='/static/*=static-bucket' \
            --new-hosts=example.com '*.example.com' \
            --project=PROJECT_ID

    Note that a default service or default backend bucket must be provided to
    handle paths for which there is no mapping.

POSITIONAL ARGUMENTS
     URL_MAP
        Name of the existing URL map resource to which to add the path matcher.

REQUIRED FLAGS
     --path-matcher-name=PATH_MATCHER_NAME
        The name to assign to the path matcher.

     Exactly one of these must be specified:

       --default-backend-bucket=DEFAULT_BACKEND_BUCKET
          A backend bucket that will be used for requests that the path matcher
          cannot match. Exactly one of --default-service or
          --default-backend-bucket is required.

       --default-service=DEFAULT_SERVICE
          A backend service that will be used for requests that the path
          matcher cannot match. Exactly one of --default-service or
          --default-backend-bucket is required.

OPTIONAL FLAGS
     --backend-bucket-path-rules=PATH=BUCKET,[PATH=BUCKET,...]
        Rules for mapping request paths to backend buckets.

     --backend-service-path-rules=PATH=SERVICE,[...]
        Comma-separated list of rules mapping URL request paths to destination
        backend services, formatted as PATH=SERVICE (for example,
        /video/*=video-service,/audio/*=audio-service). Each path must begin
        with a forward slash (/) and may optionally end with a wildcard (*).

     --delete-orphaned-path-matcher
        If provided and a path matcher is orphaned as a result of this command,
        the command removes the orphaned path matcher instead of failing.

     --description=DESCRIPTION
        An optional, textual description for the path matcher.

     --path-rules=PATH=SERVICE,[...]
        Comma-separated list of rules mapping HTTP request paths to destination
        backend services, formatted as PATH=SERVICE (for example,
        /video/*=video-backend-service,/audio/*=audio-backend-service). Each
        path must begin with a forward slash (/) and may optionally end with a
        wildcard (*).

     At most one of these can be specified:

       --existing-host=EXISTING_HOST
          An existing host rule to tie the new path matcher to. Although host
          rules can contain more than one host, only a single host is needed to
          uniquely identify the host rule.

       --new-hosts=NEW_HOST,[NEW_HOST,...]
          If specified, a new host rule with the given hosts is created and the
          path matcher is tied to the new host rule.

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

        $ gcloud alpha compute url-maps add-path-matcher

        $ gcloud beta compute url-maps add-path-matcher
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud compute url-maps add-path-matcher MY-URL-MAP \
    --path-matcher-name=MY-MATCHER \
    --default-service=MY-DEFAULT-SERVICE \
    --backend-service-path-rules='/search/*=search-service,/images/*=images-service' \
    --backend-bucket-path-rules='/static/*=static-bucket' \
    --new-hosts='example.com,*.example.com' \
    --project=PROJECT_ID
```

### gcloud beta compute url-maps add-path-matcher

```text
NAME
    gcloud beta compute url-maps add-path-matcher - add a path matcher to a URL
        map

SYNOPSIS
    gcloud beta compute url-maps add-path-matcher URL_MAP
        --path-matcher-name=PATH_MATCHER_NAME
        (--default-backend-bucket=DEFAULT_BACKEND_BUCKET
          | --default-service=DEFAULT_SERVICE)
        [--backend-bucket-path-rules=PATH=BUCKET,[PATH=BUCKET,...]]
        [--backend-service-path-rules=PATH=SERVICE,[...]]
        [--delete-orphaned-path-matcher] [--description=DESCRIPTION]
        [--path-rules=PATH=SERVICE,[...]]
        [--existing-host=EXISTING_HOST | --new-hosts=NEW_HOST,[NEW_HOST,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute url-maps add-path-matcher

```text
NAME
    gcloud alpha compute url-maps add-path-matcher - add a path matcher to a
        URL map

SYNOPSIS
    gcloud alpha compute url-maps add-path-matcher URL_MAP
        --path-matcher-name=PATH_MATCHER_NAME
        (--default-backend-bucket=DEFAULT_BACKEND_BUCKET
          | --default-service=DEFAULT_SERVICE)
        [--backend-bucket-path-rules=PATH=BUCKET,[PATH=BUCKET,...]]
        [--backend-service-path-rules=PATH=SERVICE,[...]]
        [--delete-orphaned-path-matcher] [--description=DESCRIPTION]
        [--path-rules=PATH=SERVICE,[...]]
        [--existing-host=EXISTING_HOST | --new-hosts=NEW_HOST,[NEW_HOST,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute url-maps add-path-matcher` | `URL_MAP` | POSITIONAL ARGUMENTS | Name of the existing URL map resource to which to add the path matcher. |
| `gcloud compute url-maps add-path-matcher` | `--path-matcher-name=PATH_MATCHER_NAME` | REQUIRED FLAGS | The name to assign to the path matcher. |
| `gcloud compute url-maps add-path-matcher` | `--default-backend-bucket=DEFAULT_BACKEND_BUCKET` | REQUIRED FLAGS | A backend bucket that will be used for requests that the path matcher cannot match. |
| `gcloud compute url-maps add-path-matcher` | `--default-service=DEFAULT_SERVICE` | REQUIRED FLAGS | A backend service that will be used for requests that the path matcher cannot match. |
| `gcloud compute url-maps add-path-matcher` | `--backend-bucket-path-rules=PATH=BUCKET,[PATH=BUCKET,...]` | OPTIONAL FLAGS | Rules for mapping request paths to backend buckets. |
| `gcloud compute url-maps add-path-matcher` | `--backend-service-path-rules=PATH=SERVICE,[...]` | OPTIONAL FLAGS | Comma-separated list of rules mapping URL request paths to destination backend services, formatted as PATH=SERVICE (for example, /video/\*=video-service,/audio/\*=audio-service). |
| `gcloud compute url-maps add-path-matcher` | `--delete-orphaned-path-matcher` | OPTIONAL FLAGS | If provided and a path matcher is orphaned as a result of this command, the command removes the orphaned path matcher instead of failing. |
| `gcloud compute url-maps add-path-matcher` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the path matcher. |
| `gcloud compute url-maps add-path-matcher` | `--path-rules=PATH=SERVICE,[...]` | OPTIONAL FLAGS | Comma-separated list of rules mapping HTTP request paths to destination backend services, formatted as PATH=SERVICE (for example, /video/\*=video-backend-service,/audio/\*=audio-backend-service). |
| `gcloud compute url-maps add-path-matcher` | `--existing-host=EXISTING_HOST` | OPTIONAL FLAGS | An existing host rule to tie the new path matcher to. |
| `gcloud compute url-maps add-path-matcher` | `--new-hosts=NEW_HOST,[NEW_HOST,...]` | OPTIONAL FLAGS | If specified, a new host rule with the given hosts is created and the path matcher is tied to the new host rule. |
| `gcloud compute url-maps add-path-matcher` | `--global` | OPTIONAL FLAGS | If set, the URL map is global. |
| `gcloud compute url-maps add-path-matcher` | `--region=REGION` | OPTIONAL FLAGS | Region of the URL map to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-path-matcher` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example passes the second host as a separate argument (`--new-hosts=example.com '*.example.com'`), so `*.example.com` becomes an extra positional argument; `--new-hosts` takes a comma-separated list (`--new-hosts=NEW_HOST,[NEW_HOST,...]`), so the runnable form uses `--new-hosts='example.com,*.example.com'`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example text names the backend service "search-service" but the path rule uses `search_service`; the runnable form uses `search-service`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/url-maps/add-path-matcher (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
