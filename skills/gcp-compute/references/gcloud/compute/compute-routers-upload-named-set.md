---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/upload-named-set
---

# gcloud compute routers upload-named-set

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers upload-named-set

Adapted (not in the official docs): in this help text, the `upload-named-set` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute routers upload-named-set - upload a named set into a Compute
        Engine router

SYNOPSIS
    gcloud compute routers upload-named-set NAME --file-name=FILE_NAME
        [--file-format=FILE_FORMAT] [--region=REGION] [--set-name=SET_NAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routers upload-named-set uploads a named set into a Compute
    Engine router.

EXAMPLES
    To upload a named set from YAML file my-set.yaml to router NAME_ID in
    region us-central1, run:

        $ gcloud compute routers upload-named-set NAME_ID \
          --region=us-central1 --file-name=my-set.yaml \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the router to upload the named set to.

REQUIRED FLAGS
     --file-name=FILE_NAME
        Local path to the file defining the named set

OPTIONAL FLAGS
     --file-format=FILE_FORMAT
        Format of the file passed to --file-name. FILE_FORMAT must be one of:
        json, yaml.

     --region=REGION
        Region of the router to upload the named set to. If not specified, you
        might be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --set-name=SET_NAME
        Name of the named set to add/replace.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute routers upload-named-set

        $ gcloud beta compute routers upload-named-set
```

### gcloud beta compute routers upload-named-set

```text
NAME
    gcloud beta compute routers upload-named-set - upload a named set into a
        Compute Engine router

SYNOPSIS
    gcloud beta compute routers upload-named-set NAME --file-name=FILE_NAME
        [--file-format=FILE_FORMAT] [--region=REGION] [--set-name=SET_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers upload-named-set

```text
NAME
    gcloud alpha compute routers upload-named-set - upload a named set into a
        Compute Engine router

SYNOPSIS
    gcloud alpha compute routers upload-named-set NAME --file-name=FILE_NAME
        [--file-format=FILE_FORMAT] [--region=REGION] [--set-name=SET_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routers upload-named-set` | `NAME` | POSITIONAL ARGUMENTS | Name of the router to upload the named set to. |
| `gcloud compute routers upload-named-set` | `--file-name=FILE_NAME` | REQUIRED FLAGS | Local path to the file defining the named set |
| `gcloud compute routers upload-named-set` | `--file-format=FILE_FORMAT` | OPTIONAL FLAGS | Format of the file passed to --file-name. |
| `gcloud compute routers upload-named-set` | `--region=REGION` | OPTIONAL FLAGS | Region of the router to upload the named set to. |
| `gcloud compute routers upload-named-set` | `--set-name=SET_NAME` | OPTIONAL FLAGS | Name of the named set to add/replace. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `upload-named-set` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/upload-named-set (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
