---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/application-templates/revisions/export
---

# gcloud design-center spaces application-templates revisions export

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha design-center spaces application-templates revisions export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_TEMPLATE_ID`, `CONNECTION_ID`, `GIT_REPOSITORY_LINK_ID`, `REVISION_ID`, `SPACE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha design-center spaces application-templates revisions export -
        export IaC for an application template revision

SYNOPSIS
    gcloud alpha design-center spaces application-templates revisions export
        (REVISION : --application-template=APPLICATION_TEMPLATE --space=SPACE)
        [--async] [--export-iac-config-format=EXPORT_IAC_CONFIG_FORMAT]
        [--location=LOCATION]
        [--artifact-location-gcs-uri=ARTIFACT_LOCATION_GCS_URI
          | [--developer-connect-export-config-dir=DEVELOPER_CONNECT_EXPORT_CONFIG_DIR (--developer-connect-export-config-repo-uri=DEVELOPER_CONNECT_EXPORT_CONFIG_REPO_URI : --connection=CONNECTION) : --developer-connect-export-config-branch=DEVELOPER_CONNECT_EXPORT_CONFIG_BRANCH]]
        [--tf-config-module-git-proxy-enabled
          | --tf-config-module-local-references-enabled] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the application template revision REVISION_ID (in application
    template APPLICATION_TEMPLATE_ID, space SPACE_ID, project PROJECT_ID and location
    us-central1) to a Cloud Storage bucket gs://my-bucket, run:

        $ gcloud alpha design-center spaces application-templates \
            revisions export REVISION_ID \
            --application-template=APPLICATION_TEMPLATE_ID --space=SPACE_ID \
            --project=PROJECT_ID --location=us-central1 \
            --artifact-location-gcs-uri=gs://my-bucket

    Or run using the resource URI:

        $ gcloud alpha design-center spaces application-templates \
            revisions export \
            projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/applicationTemplates/APPLICATION_TEMPLATE_ID/revisions/REVISION_ID \
            --artifact-location-gcs-uri=gs://my-bucket

    To export the application template revision REVISION_ID to a Developer
    Connect repository
    projects/PROJECT_ID/locations/us-central1/connections/CONNECTION_ID/gitRepositoryLinks/GIT_REPOSITORY_LINK_ID
    in directory my-dir on branch main, run:

        $ gcloud alpha design-center spaces application-templates \
            revisions export REVISION_ID \
            --application-template=APPLICATION_TEMPLATE_ID --space=SPACE_ID \
            --project=PROJECT_ID --location=us-central1 \
            --developer-connect-export-config-repo-uri=projects/PROJECT_ID/locations/us-central1/connections/CONNECTION_ID/gitRepositoryLinks/GIT_REPOSITORY_LINK_ID --developer-connect-export-config-dir=my-dir \
            --developer-connect-export-config-branch=main
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha design-center spaces application-templates revisions export` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--application-template=APPLICATION_TEMPLATE` | POSITIONAL ARGUMENTS | The applicationTemplate id of the revision resource. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the revision resource. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--export-iac-config-format=EXPORT_IAC_CONFIG_FORMAT` | FLAGS | IaC format of the export. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--location=LOCATION` | FLAGS | For resources \[revision, developer-connect-export-config-repo-uri\], provides fallback value for resource location attribute. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--artifact-location-gcs-uri=ARTIFACT_LOCATION_GCS_URI` | FLAGS | The Cloud Storage URI for storing the generated IaC. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--developer-connect-export-config-dir=DEVELOPER_CONNECT_EXPORT_CONFIG_DIR` | FLAGS | Directory, relative to the source repo, where content such as Infrastructure as Code (IaC) will be stored. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--developer-connect-export-config-branch=DEVELOPER_CONNECT_EXPORT_CONFIG_BRANCH` | FLAGS | The branch in repo to which the content such as Infrastructure as Code (IaC) should be written to. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--developer-connect-export-config-repo-uri=DEVELOPER_CONNECT_EXPORT_CONFIG_REPO_URI` | FLAGS | ID of the gitRepositoryLink or fully qualified identifier for the gitRepositoryLink. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--connection=CONNECTION` | FLAGS | The connection id of the gitRepositoryLink resource. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--tf-config-module-git-proxy-enabled` | FLAGS | This is typically only valid for 3P components if ingested via devconnect URI. |
| `gcloud alpha design-center spaces application-templates revisions export` | `--tf-config-module-local-references-enabled` | FLAGS | If set, all the dependent modules will be downloaded from the target repository and referenced locally. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_TEMPLATE_ID`, `CONNECTION_ID`, `GIT_REPOSITORY_LINK_ID`, `REVISION_ID`, `SPACE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/application-templates/revisions/export (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
