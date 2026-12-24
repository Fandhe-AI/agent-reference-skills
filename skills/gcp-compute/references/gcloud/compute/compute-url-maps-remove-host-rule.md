---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/url-maps/remove-host-rule
---

# gcloud compute url-maps remove-host-rule

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute url-maps remove-host-rule

Adapted (not in the official docs): in this help text, the `remove-host-rule` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute url-maps remove-host-rule - remove a host rule from a URL
        map

SYNOPSIS
    gcloud compute url-maps remove-host-rule URL_MAP --host=HOST
        [--delete-orphaned-path-matcher] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute url-maps remove-host-rule is used to remove a host rule from
    a URL map. When a host rule is removed, its path matcher is only removed if
    it is not referenced by any other host rules and
    --delete-orphaned-path-matcher is provided.

EXAMPLES
    To remove a host rule that contains the host example.com from the URL map
    named MY-URL-MAP, you can use this command:

        $ gcloud compute url-maps remove-host-rule MY-URL-MAP \
            --host=example.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     URL_MAP
        Name of the existing URL map resource from which to remove the host
        rule.

REQUIRED FLAGS
     --host=HOST
        One of the hosts in the host rule to remove.

OPTIONAL FLAGS
     --delete-orphaned-path-matcher
        If provided and a path matcher is orphaned as a result of this command,
        the command removes the orphaned path matcher instead of failing.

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

        $ gcloud alpha compute url-maps remove-host-rule

        $ gcloud beta compute url-maps remove-host-rule
```

### gcloud beta compute url-maps remove-host-rule

```text
NAME
    gcloud beta compute url-maps remove-host-rule - remove a host rule from a
        URL map

SYNOPSIS
    gcloud beta compute url-maps remove-host-rule URL_MAP --host=HOST
        [--delete-orphaned-path-matcher] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute url-maps remove-host-rule

```text
NAME
    gcloud alpha compute url-maps remove-host-rule - remove a host rule from a
        URL map

SYNOPSIS
    gcloud alpha compute url-maps remove-host-rule URL_MAP --host=HOST
        [--delete-orphaned-path-matcher] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute url-maps remove-host-rule` | `URL_MAP` | POSITIONAL ARGUMENTS | Name of the existing URL map resource from which to remove the host rule. |
| `gcloud compute url-maps remove-host-rule` | `--host=HOST` | REQUIRED FLAGS | One of the hosts in the host rule to remove. |
| `gcloud compute url-maps remove-host-rule` | `--delete-orphaned-path-matcher` | OPTIONAL FLAGS | If provided and a path matcher is orphaned as a result of this command, the command removes the orphaned path matcher instead of failing. |
| `gcloud compute url-maps remove-host-rule` | `--global` | OPTIONAL FLAGS | If set, the URL map is global. |
| `gcloud compute url-maps remove-host-rule` | `--region=REGION` | OPTIONAL FLAGS | Region of the URL map to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `remove-host-rule` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/url-maps/remove-host-rule (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
