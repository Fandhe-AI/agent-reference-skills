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
        Name of the existing URL map resource to which to add the host rule.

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

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute url-maps add-host-rule` | `URL_MAP` | POSITIONAL ARGUMENTS | Name of the existing URL map resource to which to add the host rule. |
| `gcloud compute url-maps add-host-rule` | `--hosts=HOST,[HOST,...]` | REQUIRED FLAGS | The set of hosts to match requests against. |
| `gcloud compute url-maps add-host-rule` | `--path-matcher-name=PATH_MATCHER_NAME` | REQUIRED FLAGS | The name of the path matcher to use if a request matches this host rule. |
| `gcloud compute url-maps add-host-rule` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the host rule. |
| `gcloud compute url-maps add-host-rule` | `--global` | OPTIONAL FLAGS | If set, the URL map is global. |
| `gcloud compute url-maps add-host-rule` | `--region=REGION` | OPTIONAL FLAGS | Region of the URL map to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-host-rule` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/url-maps/add-host-rule (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
