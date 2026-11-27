---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/url-maps/add-host-rule
---

# gcloud compute url-maps add-host-rule

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute url-maps add-host-rule

Adapted (not in the official docs): in this help text, the `add-host-rule` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute url-maps add-host-rule - add a rule to a URL map to map
        hosts to a path matcher

SYNOPSIS
    gcloud compute url-maps add-host-rule URL_MAP --hosts=HOST,[HOST,...]
        --path-matcher-name=PATH_MATCHER_NAME [--description=DESCRIPTION]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute url-maps add-host-rule is used to add a mapping of hosts to
    a path matcher in a URL map. The mapping will match the host component of
    HTTP requests to path matchers which in turn map the request to a backend
    service. Before adding a host rule, at least one path matcher must exist in
    the URL map to take care of the path component of the requests. gcloud
    compute url-maps add-path-matcher or gcloud compute url-maps edit can be
    used to add path matchers.

EXAMPLES
    To create a host rule mapping the *-foo.example.com and example.com hosts
    to the www path matcher, run:

        $ gcloud compute url-maps add-host-rule MY-URL-MAP \
            --hosts='*-foo.example.com,example.com' --path-matcher-name=www \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     URL_MAP
        Name of the URL map to operate on.

REQUIRED FLAGS
     --hosts=HOST,[HOST,...]
        The set of hosts to match requests against. Each host must be a fully
        qualified domain name (FQDN) with the exception that the host can begin
        with a ``*'' or ``*-''. ``*'' acts as a glob and will match any string
        of atoms to the left where an atom is separated by dots (``.'') or
        dashes (``-'').

     --path-matcher-name=PATH_MATCHER_NAME
        The name of the path matcher to use if a request matches this host
        rule. The path matcher must already exist in the URL map (see gcloud
        compute url-maps add-path-matcher).

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the host rule.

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

        $ gcloud alpha compute url-maps add-host-rule

        $ gcloud beta compute url-maps add-host-rule
```

### gcloud beta compute url-maps add-host-rule

```text
NAME
    gcloud beta compute url-maps add-host-rule - add a rule to a URL map to map
        hosts to a path matcher

SYNOPSIS
    gcloud beta compute url-maps add-host-rule URL_MAP --hosts=HOST,[HOST,...]
        --path-matcher-name=PATH_MATCHER_NAME [--description=DESCRIPTION]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute url-maps add-host-rule

```text
NAME
    gcloud alpha compute url-maps add-host-rule - add a rule to a URL map to
        map hosts to a path matcher

SYNOPSIS
    gcloud alpha compute url-maps add-host-rule URL_MAP --hosts=HOST,[HOST,...]
        --path-matcher-name=PATH_MATCHER_NAME [--description=DESCRIPTION]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-host-rule` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/url-maps/add-host-rule (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
