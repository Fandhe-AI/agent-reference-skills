---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/resource-config/terraform
---

# gcloud resource-config terraform

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta resource-config terraform generate-import

Adapted (not in the official docs): in this help text, the `generate-import` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INPUT_PATH_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta resource-config terraform generate-import - generate Terraform
        import script for exported resources

SYNOPSIS
    gcloud beta resource-config terraform generate-import INPUT_PATH
        [--output-dir=OUTPUT_DIR | --output-module-file=OUTPUT_MODULE_FILE
          --output-script-file=OUTPUT_SCRIPT_FILE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To generate an import script named import.sh and a module file named
    modules.tf based on exported files in my-dir/, run:

        $ gcloud beta resource-config terraform generate-import my-dir/ \
            --output-script-file=import.sh --output-module-file=modules.tf \
            --project=PROJECT_ID

    To generate an import script with the default
    terraform_import_YYYYMMDD-HH-MM-SS.cmd and gcloud-export-modules.tf names
    on Windows, based on exported files in INPUT_PATH_ID/, run:

        $ gcloud beta resource-config terraform generate-import INPUT_PATH_ID \
            --project=PROJECT_ID
```

### gcloud alpha resource-config terraform generate-import

```text
NAME
    gcloud alpha resource-config terraform generate-import - generate Terraform
        import script for exported resources

SYNOPSIS
    gcloud alpha resource-config terraform generate-import INPUT_PATH
        [--output-dir=OUTPUT_DIR | --output-module-file=OUTPUT_MODULE_FILE
          --output-script-file=OUTPUT_SCRIPT_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-config terraform init-provider

Adapted (not in the official docs): in this help text, the `init-provider` examples name the target project with the `PROJECT_ID` placeholder, and the second one closes the double quote that the help leaves open after `--zone="us-central1-c`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha resource-config terraform init-provider - generate main.tf
        file to configure Google Cloud Terraform Provider

SYNOPSIS
    gcloud alpha resource-config terraform init-provider [--region=REGION]
        [--zone=ZONE]
        [--use-gcloud-billing-project | [--tf-user-project-override
          : --tf-billing-project=TF_BILLING_PROJECT]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To generate a main.tf file in the current directory using the gcloud
    default values for zone, region and project run:

        $ gcloud alpha resource-config terraform init-provider \
            --project=PROJECT_ID

    To generate a main.tf file in the current directory using the user
    suppplied values for zone, region and project run:

        $ gcloud alpha resource-config terraform init-provider \
            --project=PROJECT_ID --region="us-central1" \
            --zone="us-central1-c"

    To generate a main.tf file in the current directory using the gcloud
    default billing_project run:

        $ gcloud alpha resource-config terraform init-provider \
            --use-gcloud-billing-project \
            --project=PROJECT_ID

    To generate a main.tf file in the current directory using user specified
    billing_project value run:

        $ gcloud alpha resource-config terraform init-provider \
            --tf-user-project-override \
            --tf-billing-project="my-other-project-id" \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta resource-config terraform generate-import` | `INPUT_PATH` | POSITIONAL ARGUMENTS | Path to a Terrafrom formatted (.tf) resource file or directory of files exported via. gcloud alpha resource-config bulk-export or resource surface specific config export command. |
| `gcloud beta resource-config terraform generate-import` | `--output-dir=OUTPUT_DIR` | OUTPUT DESTINATION FLAGS | Specify the output directory only for the generated import script. |
| `gcloud beta resource-config terraform generate-import` | `--output-module-file=OUTPUT_MODULE_FILE` | OUTPUT DESTINATION FLAGS | Specify the full path path for generated terraform module file. |
| `gcloud beta resource-config terraform generate-import` | `--output-script-file=OUTPUT_SCRIPT_FILE` | OUTPUT DESTINATION FLAGS | Specify the full path path for generated import script. |
| `gcloud alpha resource-config terraform init-provider` | `--region=REGION` | FLAGS | Default Google Cloud Region for Regional Resources. |
| `gcloud alpha resource-config terraform init-provider` | `--zone=ZONE` | FLAGS | Default Google Cloud Zone for Zonal Resources. |
| `gcloud alpha resource-config terraform init-provider` | `--use-gcloud-billing-project` | FLAGS | If specified, will set user\_project\_override value in the Terrafom provider config to true and set billing\_project to the current gcloud billing/quota\_project property. |
| `gcloud alpha resource-config terraform init-provider` | `--tf-user-project-override` | FLAGS | If specified, sets the user\_project\_override value in the Terraform provider config to true. |
| `gcloud alpha resource-config terraform init-provider` | `--tf-billing-project=TF_BILLING_PROJECT` | FLAGS | If specified, sets the billing\_project value in the Terraform provider config. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `generate-import` / `init-provider` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INPUT_PATH_ID`), also in their descriptions.
- Corrected from the official docs: the second `init-provider` example in `gcloud help` leaves the double quote after `--zone="us-central1-c` open and names the project `"my-project-id"`; this page closes the quote (`--zone="us-central1-c"`) and uses `--project=PROJECT_ID` (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/resource-config/terraform (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
