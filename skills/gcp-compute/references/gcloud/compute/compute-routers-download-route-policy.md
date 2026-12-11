---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/download-route-policy
---

# gcloud compute routers download-route-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers download-route-policy

Adapted (not in the official docs): in this help text, the `download-route-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute routers download-route-policy - download a route policy from
        a Compute Engine router

SYNOPSIS
    gcloud compute routers download-route-policy NAME --file-name=FILE_NAME
        --policy-name=POLICY_NAME [--file-format=FILE_FORMAT] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routers download-route-policy downloads a route policy from
    a Compute Engine router.

EXAMPLES
    To download a route policy my-export-policy to a file my-export-policy.yaml
    from a router NAME_ID in region us-central1, run:

        $ gcloud compute routers download-route-policy NAME_ID \
            --region=us-central1 --policy-name=my-export-policy \
            --project=PROJECT_ID \
            --file-name=my-export-policy.yaml"

POSITIONAL ARGUMENTS
     NAME
        Name of the router to export.

REQUIRED FLAGS
     --file-name=FILE_NAME
        The name of the file to download the route policy config to.

     --policy-name=POLICY_NAME
        Name of the route policy to download.

OPTIONAL FLAGS
     --file-format=FILE_FORMAT
        Format of the file passed to --file-name. FILE_FORMAT must be one of:
        json, yaml.

     --region=REGION
        Region of the router to export. If not specified, you might be prompted
        to select a region (interactive mode only).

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

        $ gcloud alpha compute routers download-route-policy

        $ gcloud beta compute routers download-route-policy
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute routers download-route-policy NAME_ID \
    --region=us-central1 \
    --policy-name=my-export-policy \
    --file-name=my-export-policy.yaml \
    --project=PROJECT_ID
```

### gcloud beta compute routers download-route-policy

```text
NAME
    gcloud beta compute routers download-route-policy - download a route policy
        from a Compute Engine router

SYNOPSIS
    gcloud beta compute routers download-route-policy NAME
        --file-name=FILE_NAME --policy-name=POLICY_NAME
        [--file-format=FILE_FORMAT] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers download-route-policy

```text
NAME
    gcloud alpha compute routers download-route-policy - download a route
        policy from a Compute Engine router

SYNOPSIS
    gcloud alpha compute routers download-route-policy NAME
        --file-name=FILE_NAME --policy-name=POLICY_NAME
        [--file-format=FILE_FORMAT] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routers download-route-policy` | `NAME` | POSITIONAL ARGUMENTS | Name of the router to export. |
| `gcloud compute routers download-route-policy` | `--file-name=FILE_NAME` | REQUIRED FLAGS | The name of the file to download the route policy config to. |
| `gcloud compute routers download-route-policy` | `--policy-name=POLICY_NAME` | REQUIRED FLAGS | Name of the route policy to download. |
| `gcloud compute routers download-route-policy` | `--file-format=FILE_FORMAT` | OPTIONAL FLAGS | Format of the file passed to --file-name. |
| `gcloud compute routers download-route-policy` | `--region=REGION` | OPTIONAL FLAGS | Region of the router to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `download-route-policy` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example ends with a stray unmatched `"` after `--file-name=my-export-policy.yaml`; the runnable form drops it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/download-route-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
