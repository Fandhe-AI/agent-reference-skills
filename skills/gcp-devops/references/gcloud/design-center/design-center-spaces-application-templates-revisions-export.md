---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/application-templates/revisions/export
---

# gcloud design-center spaces application-templates revisions export

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces application-templates revisions export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_TEMPLATE_ID`, `CONNECTION_ID`, `GIT_REPOSITORY_LINK_ID`, `REVISION_ID`, `SPACE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces application-templates revisions export - export
        IaC for an application template revision

SYNOPSIS
    gcloud design-center spaces application-templates revisions export
        (REVISION : --application-template=APPLICATION_TEMPLATE --space=SPACE)
        [--async] [--export-iac-config-format=EXPORT_IAC_CONFIG_FORMAT]
        [--location=LOCATION]
        [--artifact-location-gcs-uri=ARTIFACT_LOCATION_GCS_URI
          | [--developer-connect-export-config-dir=DEVELOPER_CONNECT_EXPORT_CONFIG_DIR (--developer-connect-export-config-repo-uri=DEVELOPER_CONNECT_EXPORT_CONFIG_REPO_URI : --connection=CONNECTION) : --developer-connect-export-config-branch=DEVELOPER_CONNECT_EXPORT_CONFIG_BRANCH]]
        [--tf-config-module-git-proxy-enabled
          | --tf-config-module-local-references-enabled] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Exports Terraform files for an application template revision, with options
    to configure module references (such as downloading modules locally).

EXAMPLES
    To export the application template revision REVISION_ID (in application
    template APPLICATION_TEMPLATE_ID, space SPACE_ID, project PROJECT_ID and location
    us-central1) to a Cloud Storage bucket gs://my-bucket, run:

        $ gcloud design-center spaces application-templates revisions \
            export REVISION_ID --application-template=APPLICATION_TEMPLATE_ID \
            --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
            --artifact-location-gcs-uri=gs://my-bucket

    Or run using the resource URI:

        $ gcloud design-center spaces application-templates revisions \
            export \
            projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/applicationTemplates/APPLICATION_TEMPLATE_ID/revisions/REVISION_ID \
            --artifact-location-gcs-uri=gs://my-bucket

    To export the application template revision REVISION_ID to a Developer
    Connect repository
    projects/PROJECT_ID/locations/us-central1/connections/CONNECTION_ID/gitRepositoryLinks/GIT_REPOSITORY_LINK_ID
    in directory my-dir on branch main, run:

        $ gcloud design-center spaces application-templates revisions \
            export REVISION_ID --application-template=APPLICATION_TEMPLATE_ID \
            --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
            --developer-connect-export-config-repo-uri=projects/PROJECT_ID/locations/us-central1/connections/CONNECTION_ID/gitRepositoryLinks/GIT_REPOSITORY_LINK_ID --developer-connect-export-config-dir=my-dir \
            --developer-connect-export-config-branch=main

POSITIONAL ARGUMENTS
     Revision resource - The name of the application template revision. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument revision on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument revision on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument revision on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --application-template=APPLICATION_TEMPLATE
          The applicationTemplate id of the revision resource.

          To set the application-template attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --application-template on the command line.

       --space=SPACE
          The space id of the revision resource.

          To set the space attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --space on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --export-iac-config-format=EXPORT_IAC_CONFIG_FORMAT
        IaC format of the export. Default is [IACFormat.TERRAFORM].
        EXPORT_IAC_CONFIG_FORMAT must be one of:

         helm
            IaC format is HELM.
         terraform
            IaC format is Terraform.

     --location=LOCATION
        For resources [revision, developer-connect-export-config-repo-uri],
        provides fallback value for resource location attribute. When the
        resource's full URI path is not provided, location will fallback to
        this flag value.

     Arguments for the location.

     At most one of these can be specified:

       --artifact-location-gcs-uri=ARTIFACT_LOCATION_GCS_URI
          The Cloud Storage URI for storing the generated IaC.

       Or at least one of these can be specified:

         Through Developer Connect, defines a location where content such as
         Infrastructure as Code (IaC) is stored.

         --developer-connect-export-config-dir=DEVELOPER_CONNECT_EXPORT_CONFIG_DIR
            Directory, relative to the source repo, where content such as
            Infrastructure as Code (IaC) will be stored. This must be a
            relative path.To specify the root directory, use '/'. If the path
            or any subdirectories do not exist, they will be created.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --developer-connect-export-config-branch=DEVELOPER_CONNECT_EXPORT_CONFIG_BRANCH
            The branch in repo to which the content such as Infrastructure as
            Code (IaC) should be written to. If empty, Application Design
            Center will create a branch and push the changes.

         GitRepositoryLink resource - The Developer Connect Git repository
         link, formatted as
         projects/*/locations/*/connections/*/gitRepositoryLinks/*. The
         arguments in this group can be used to specify the attributes of this
         resource. (NOTE) Some attributes are not given arguments in this group
         but can be set in other ways.

         To set the project attribute:
          - provide the argument --developer-connect-export-config-repo-uri
            on the command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument --developer-connect-export-config-repo-uri
            on the command line with a fully specified name;
          - provide the argument --location on the command line.

         This must be specified.

           --developer-connect-export-config-repo-uri=DEVELOPER_CONNECT_EXPORT_CONFIG_REPO_URI
              ID of the gitRepositoryLink or fully qualified identifier for the
              gitRepositoryLink.

              To set the git-repository-link attribute:
              o provide the argument
                --developer-connect-export-config-repo-uri on the command line.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --connection=CONNECTION
              The connection id of the gitRepositoryLink resource.

              To set the connection attribute:
              o provide the argument
                --developer-connect-export-config-repo-uri on the command line
                with a fully specified name;
              o provide the argument --connection on the command line.

     Arguments for the config payload.

     Configuration for exporting a resource as Terraform IAC.

     Configuration on how terraform module should be handled during export.

     Arguments for the source override.

     At most one of these can be specified:

       --tf-config-module-git-proxy-enabled
          This is typically only valid for 3P components if ingested via
          devconnect URI. Typically, for 1P components, since they are sourced
          from public git repos, this field is not applicable.

       --tf-config-module-local-references-enabled
          If set, all the dependent modules will be downloaded from the target
          repository and referenced locally.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the designcenter/v1 API. The full documentation for this
    API can be found at: http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center spaces application-templates \
            revisions export
```

### gcloud alpha design-center spaces application-templates revisions export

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
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces application-templates revisions export` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud design-center spaces application-templates revisions export` | `--application-template=APPLICATION_TEMPLATE` | POSITIONAL ARGUMENTS | The applicationTemplate id of the revision resource. |
| `gcloud design-center spaces application-templates revisions export` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the revision resource. |
| `gcloud design-center spaces application-templates revisions export` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud design-center spaces application-templates revisions export` | `--export-iac-config-format=EXPORT_IAC_CONFIG_FORMAT` | FLAGS | IaC format of the export. |
| `gcloud design-center spaces application-templates revisions export` | `--location=LOCATION` | FLAGS | For resources \[revision, developer-connect-export-config-repo-uri\], provides fallback value for resource location attribute. |
| `gcloud design-center spaces application-templates revisions export` | `--artifact-location-gcs-uri=ARTIFACT_LOCATION_GCS_URI` | FLAGS | The Cloud Storage URI for storing the generated IaC. |
| `gcloud design-center spaces application-templates revisions export` | `--developer-connect-export-config-dir=DEVELOPER_CONNECT_EXPORT_CONFIG_DIR` | FLAGS | Directory, relative to the source repo, where content such as Infrastructure as Code (IaC) will be stored. |
| `gcloud design-center spaces application-templates revisions export` | `--developer-connect-export-config-branch=DEVELOPER_CONNECT_EXPORT_CONFIG_BRANCH` | FLAGS | The branch in repo to which the content such as Infrastructure as Code (IaC) should be written to. |
| `gcloud design-center spaces application-templates revisions export` | `--developer-connect-export-config-repo-uri=DEVELOPER_CONNECT_EXPORT_CONFIG_REPO_URI` | FLAGS | ID of the gitRepositoryLink or fully qualified identifier for the gitRepositoryLink. |
| `gcloud design-center spaces application-templates revisions export` | `--connection=CONNECTION` | FLAGS | The connection id of the gitRepositoryLink resource. |
| `gcloud design-center spaces application-templates revisions export` | `--tf-config-module-git-proxy-enabled` | FLAGS | This is typically only valid for 3P components if ingested via devconnect URI. |
| `gcloud design-center spaces application-templates revisions export` | `--tf-config-module-local-references-enabled` | FLAGS | If set, all the dependent modules will be downloaded from the target repository and referenced locally. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_TEMPLATE_ID`, `CONNECTION_ID`, `GIT_REPOSITORY_LINK_ID`, `REVISION_ID`, `SPACE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/application-templates/revisions/export (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
