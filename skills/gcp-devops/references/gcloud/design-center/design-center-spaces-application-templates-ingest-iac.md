---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/application-templates/ingest-iac
---

# gcloud design-center spaces application-templates ingest-iac

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha design-center spaces application-templates ingest-iac

Adapted (not in the official docs): in this help text, the `ingest-iac` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_TEMPLATE_ID`, `CONNECTION_ID`, `GIT_REPOSITORY_LINK_ID`, `SPACE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha design-center spaces application-templates ingest-iac - ingest
        Infrastructure as Code (IaC) for an application template

SYNOPSIS
    gcloud alpha design-center spaces application-templates ingest-iac
        (APPLICATION_TEMPLATE : --location=LOCATION --space=SPACE)
        (--gcs-uri=GCS_URI | --iac-module-from-file=PATH_TO_FILE
          | --developer-connect-dir=DEVELOPER_CONNECT_DIR
          --developer-connect-repo-uri=DEVELOPER_CONNECT_REPO_URI
          (--developer-connect-branch=DEVELOPER_CONNECT_BRANCH
          | --developer-connect-commit-sha=DEVELOPER_CONNECT_COMMIT_SHA
          | --developer-connect-ref-tag=DEVELOPER_CONNECT_REF_TAG)
          | [--git-source-ref-tag=GIT_SOURCE_REF_TAG
          --git-source-repo=GIT_SOURCE_REPO : --git-source-dir=GIT_SOURCE_DIR])
        [--async] [--raw-terraform-import-enabled]
        [--validate-catalog-compatibility] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To ingest IaC from a Cloud Storage URI into the application template
    APPLICATION_TEMPLATE_ID in space SPACE_ID and location us-central1, run:

        $ gcloud alpha design-center spaces application-templates \
            ingest-iac APPLICATION_TEMPLATE_ID --space=SPACE_ID --location=us-central1 \
            --gcs-uri=gs://my-bucket/iac \
            --project=PROJECT_ID

    To ingest IaC from a local YAML file named iac_module.yaml as raw
    Terraform, run:

        $ gcloud alpha design-center spaces application-templates \
            ingest-iac APPLICATION_TEMPLATE_ID --space=SPACE_ID --location=us-central1 \
            --iac-module-from-file=iac_module.yaml \
            --raw-terraform-import-enabled \
            --project=PROJECT_ID

    To ingest IaC from the main branch of a Developer Connect repository, run:

        $ gcloud alpha design-center spaces application-templates \
            ingest-iac APPLICATION_TEMPLATE_ID --space=SPACE_ID --location=us-central1 \
            --developer-connect-repo-uri=projects/PROJECT_ID/locations/us-central1/connections/CONNECTION_ID/gitRepositoryLinks/GIT_REPOSITORY_LINK_ID \
            --developer-connect-dir=infra --developer-connect-branch=main \
            --project=PROJECT_ID

    To return immediately without waiting for the operation to complete, run:

        $ gcloud alpha design-center spaces application-templates \
            ingest-iac APPLICATION_TEMPLATE_ID --space=SPACE_ID --location=us-central1 \
            --gcs-uri=gs://my-bucket/iac --async \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `APPLICATION_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the application\_template or fully qualified identifier for the application\_template. |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the application\_template. |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--space=SPACE` | POSITIONAL ARGUMENTS | The ID of the space. |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--gcs-uri=GCS_URI` | REQUIRED FLAGS | The Cloud Storage URI of the Terraform code (e.g., gs://my-bucket/iac). |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--iac-module-from-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a local YAML or JSON file containing the IaC module definition. |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--developer-connect-dir=DEVELOPER_CONNECT_DIR` | REQUIRED FLAGS | The directory, relative to the repository root, to read the IaC from (e.g., dir1/dir2). |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--developer-connect-repo-uri=DEVELOPER_CONNECT_REPO_URI` | REQUIRED FLAGS | The Developer Connect Git repository link, formatted as projects/{project}/locations/{location}/connections/{connection}/gitRepositoryLinks/{gitRepositoryLink}. |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--developer-connect-branch=DEVELOPER_CONNECT_BRANCH` | REQUIRED FLAGS | The branch to read the IaC from (e.g., main). |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--developer-connect-commit-sha=DEVELOPER_CONNECT_COMMIT_SHA` | REQUIRED FLAGS | The full SHA of the commit to read the IaC from. |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--developer-connect-ref-tag=DEVELOPER_CONNECT_REF_TAG` | REQUIRED FLAGS | The tag to read the IaC from (e.g., v1.2.3). |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--git-source-ref-tag=GIT_SOURCE_REF_TAG` | REQUIRED FLAGS | The Git reference tag to read the IaC from. |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--git-source-repo=GIT_SOURCE_REPO` | REQUIRED FLAGS | The HTTPS URL of the public Git repository (e.g., https://github.com/my-org/my-repo). |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--git-source-dir=GIT_SOURCE_DIR` | REQUIRED FLAGS | The directory, relative to the repository root, to read from. |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--raw-terraform-import-enabled` | OPTIONAL FLAGS | If set, ingest the IaC as raw Terraform without converting it to application template components. |
| `gcloud alpha design-center spaces application-templates ingest-iac` | `--validate-catalog-compatibility` | OPTIONAL FLAGS | If set, validate that the IaC is compatible with the catalog. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `ingest-iac` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_TEMPLATE_ID`, `CONNECTION_ID`, `GIT_REPOSITORY_LINK_ID`, `SPACE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/application-templates/ingest-iac (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
