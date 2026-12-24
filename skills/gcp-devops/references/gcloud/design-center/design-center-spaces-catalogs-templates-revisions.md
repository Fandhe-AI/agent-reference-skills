---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/catalogs/templates/revisions
---

# gcloud design-center spaces catalogs templates revisions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces catalogs templates revisions create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_TEMPLATE_ID`, `CATALOG_ID`, `CONNECTION_ID`, `GIT_REPOSITORY_LINK_ID`, `SPACE_ID`, `TEMPLATE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the example URI in the `--oci-repo-uri` description names the project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces catalogs templates revisions create - create a
        new catalog template revision

SYNOPSIS
    gcloud design-center spaces catalogs templates revisions create
        (REVISION : --catalog=CATALOG
          --location=LOCATION --space=SPACE --template=TEMPLATE)
        (--application-template-revision-source=APPLICATION_TEMPLATE_REVISION_SOURCE | --gcs-source-uri=GCS_SOURCE_URI | --developer-connect-repo=DEVELOPER_CONNECT_REPO --developer-connect-repo-dir=DEVELOPER_CONNECT_REPO_DIR --developer-connect-repo-ref=DEVELOPER_CONNECT_REPO_REF | [--git-source-ref-tag=GIT_SOURCE_REF_TAG --git-source-repo=GIT_SOURCE_REPO : --git-source-dir=GIT_SOURCE_DIR] | [--oci-repo-uri=OCI_REPO_URI : --oci-repo-version=OCI_REPO_VERSION])
        [--async] [--description=DESCRIPTION] [--metadata=METADATA]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new catalog template revision.

EXAMPLES
    To create a new catalog template revision named my-revision for the
    template TEMPLATE_ID, within the catalog CATALOG_ID and space SPACE_ID, in
    location us-central1 and project PROJECT_ID, using a Developer Connect
    repository as the source, run:

        $ gcloud design-center spaces catalogs templates revisions create \
             my-revision --project=PROJECT_ID --location=us-central1 \
             --space=SPACE_ID --catalog=CATALOG_ID --template=TEMPLATE_ID \
             --description="My test revision description" \
             --developer-connect-repo=projects/PROJECT_ID/locations/us-central1/connections/CONNECTION_ID/gitRepositoryLinks/GIT_REPOSITORY_LINK_ID \
             --developer-connect-repo-ref=refs/tags/v1.0.0 \
             --developer-connect-repo-dir=modules/my-product

        Or run using the full resource name:

        $ gcloud design-center spaces catalogs templates revisions create \
           projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/catalogs/CATALOG_ID/templates/TEMPLATE_ID/revisions/my-revision \
            --description="My test revision description" \
            --developer-connect-repo=projects/PROJECT_ID/locations/us-central1/connections/CONNECTION_ID/gitRepositoryLinks/GIT_REPOSITORY_LINK_ID \
            --developer-connect-repo-ref=refs/tags/v1.0.0 \
            --developer-connect-repo-dir=modules/my-product

        To create a revision using a metadata file from a local path, run:

        $ gcloud design-center spaces catalogs templates revisions create \
           my-revision --project=PROJECT_ID --location=us-central1 \
           --space=SPACE_ID --catalog=CATALOG_ID --template=TEMPLATE_ID \
           --developer-connect-repo=projects/PROJECT_ID/locations/us-central1/connections/CONNECTION_ID/gitRepositoryLinks/GIT_REPOSITORY_LINK_ID \
            --developer-connect-repo-ref=refs/tags/v1.0.0 \
            --developer-connect-repo-dir=modules/my-product \
            --metadata=/path/to/metadata.yaml

        To create a revision using a Git repository as the source, run:

        $ gcloud design-center spaces catalogs templates revisions create \
           my-revision --project=PROJECT_ID --location=us-central1 \
           --space=SPACE_ID --catalog=CATALOG_ID --template=TEMPLATE_ID \
           --git-source-repo=GoogleCloudPlatform/terraform-google-cloud-run --git-source-ref-tag=v1.0.0 \
            --git-source-dir=modules/my-product

        To create a revision using a Google Cloud Storage URI as the source, run:

        $ gcloud design-center spaces catalogs templates revisions create \
           my-revision --project=PROJECT_ID --location=us-central1 \
           --space=SPACE_ID --catalog=CATALOG_ID --template=TEMPLATE_ID \
           --gcs-source-uri=gs://my-bucket/my-template

        To create a revision using an OCI repository as the source, run:

        $ gcloud design-center spaces catalogs templates revisions create \
           my-revision --project=PROJECT_ID --location=us-central1 \
           --space=SPACE_ID --catalog=CATALOG_ID --template=TEMPLATE_ID \
           --oci-repo-uri=oci://us-west1-docker.pkg.dev/PROJECT_ID/my-repo/my-chart --oci-repo-version=1.0.0

        To create a revision using an Application Template Revision as the source, run:

        $ gcloud design-center spaces catalogs templates revisions create \
           my-revision --project=PROJECT_ID --location=us-central1 \
           --space=SPACE_ID --catalog=CATALOG_ID --template=TEMPLATE_ID \
           --application-template-revision-source=projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/applicationTemplates/APPLICATION_TEMPLATE_ID/revisions/a1

        To create a revision using Git source and a metadata file from a local path, run:

        $ gcloud design-center spaces catalogs templates revisions create \
           my-revision --project=PROJECT_ID --location=us-central1 \
           --space=SPACE_ID --catalog=CATALOG_ID --template=TEMPLATE_ID \
           --git-source-repo=GoogleCloudPlatform/terraform-google-cloud-run --git-source-ref-tag=v1.0.0 \
            --git-source-dir=modules/my-product \
            --metadata=/path/to/metadata.yaml

POSITIONAL ARGUMENTS
     Revision resource - The revision to create. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument revision on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument revision on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --catalog=CATALOG
          The ID of the catalog.

          To set the catalog attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

       --location=LOCATION
          The Cloud location for the revision.

          To set the location attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --space=SPACE
          The ID of the space.

          To set the space attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --space on the command line.

       --template=TEMPLATE
          The ID of the template.

          To set the template attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --template on the command line.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --application-template-revision-source=APPLICATION_TEMPLATE_REVISION_SOURCE
          Application template revision to use as source. Example:
          projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog/templates/my-template/revisions/r1

       --gcs-source-uri=GCS_SOURCE_URI
          Google Cloud Storage URI for source. Example:
          gs://my-bucket/my-template.

       Or at least one of these can be specified:

         Flags for Developer Connect source.

         --developer-connect-repo=DEVELOPER_CONNECT_REPO
            The Developer Connect repository to use as a source. Example:
            projects/my-project/locations/us-central1/connections/my-connection/gitRepositoryLinks/my-repo

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --developer-connect-repo-dir=DEVELOPER_CONNECT_REPO_DIR
            The directory within the repository to use. Example:
            "modules/my-product"

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --developer-connect-repo-ref=DEVELOPER_CONNECT_REPO_REF
            The Git ref (branch or tag) within the repository to use. Example:
            "refs/tags/v1.0.0" or "refs/heads/main" or
            "refs/commits/269b518b99d06b31ff938a2d182e75f5e41941c7".

            This flag argument must be specified if any of the other arguments
            in this group are specified.

       Or at least one of these can be specified:

         Flags for Git source.

         --git-source-ref-tag=GIT_SOURCE_REF_TAG
            Git reference tag for Git source. Example: "v1.0.0"

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --git-source-repo=GIT_SOURCE_REPO
            Git repository for Git source. Example:
            GoogleCloudPlatform/terraform-google-cloud-run

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --git-source-dir=GIT_SOURCE_DIR
            Git directory for Git source. Example: "modules/my-product". This
            field is optional.

       Or at least one of these can be specified:

         Flags for OCI Repo source.

         --oci-repo-uri=OCI_REPO_URI
            OCI Repo URI for OCI Repo source. Example:
            oci://us-west1-docker.pkg.dev/PROJECT_ID/my-repo/my-chart

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --oci-repo-version=OCI_REPO_VERSION
            OCI Repo version for OCI Repo source. Example: "1.0.0". This field
            is optional.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A description for the revision.

     --metadata=METADATA
        Path to a local YAML file containing the template metadata. Example:
        "path/to/metadata.yaml".

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the designcenter/v1alpha API. The full documentation for
    this API can be found at:
    http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center spaces catalogs templates revisions \
            create
```

### gcloud design-center spaces catalogs templates revisions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`, `REVISION_ID`, `SPACE_ID`, `TEMPLATE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces catalogs templates revisions delete - delete a
        catalog template revision

SYNOPSIS
    gcloud design-center spaces catalogs templates revisions delete
        (REVISION : --catalog=CATALOG
          --location=LOCATION --space=SPACE --template=TEMPLATE) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a catalog template revision.

EXAMPLES
    To delete the catalog template revision REVISION_ID in template
    TEMPLATE_ID, catalog CATALOG_ID, space SPACE_ID, project PROJECT_ID and
    location us-central1, run:

        $ gcloud design-center spaces catalogs templates revisions delete \
            REVISION_ID --template=TEMPLATE_ID --catalog=CATALOG_ID \
            --space=SPACE_ID --project=PROJECT_ID --location=us-central1

    Or run:

        $ gcloud design-center spaces catalogs templates revisions delete \
            projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/catalogs/CATALOG_ID/templates/TEMPLATE_ID/revisions/REVISION_ID

    To delete the catalog template revision REVISION_ID in template
    TEMPLATE_ID, catalog CATALOG_ID, space SPACE_ID, project PROJECT_ID and
    location us-central1 asynchronously, run:

        $ gcloud design-center spaces catalogs templates revisions delete \
            REVISION_ID --template=TEMPLATE_ID --catalog=CATALOG_ID \
            --space=SPACE_ID --location=us-central1 --async \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Revision resource - The template revision name. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument revision on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument revision on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --catalog=CATALOG
          The catalog id of the revision resource.

          To set the catalog attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

       --location=LOCATION
          The location id of the revision resource.

          To set the location attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --space=SPACE
          The space id of the revision resource.

          To set the space attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --space on the command line.

       --template=TEMPLATE
          The template id of the revision resource.

          To set the template attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --template on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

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

        $ gcloud alpha design-center spaces catalogs templates revisions \
            delete
```

### gcloud design-center spaces catalogs templates revisions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`, `REVISION_ID`, `SPACE_ID`, `TEMPLATE_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces catalogs templates revisions describe -
        describe a catalog template revision

SYNOPSIS
    gcloud design-center spaces catalogs templates revisions describe
        (REVISION : --catalog=CATALOG
          --location=LOCATION --space=SPACE --template=TEMPLATE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a catalog template revision.

EXAMPLES
    To describe the catalog template revision REVISION_ID in template
    TEMPLATE_ID, catalog CATALOG_ID, space SPACE_ID, project PROJECT_ID and
    location us-central1, run:

        $ gcloud design-center spaces catalogs templates revisions \
            describe REVISION_ID --template=TEMPLATE_ID \
            --catalog=CATALOG_ID --space=SPACE_ID --project=PROJECT_ID \
            --location=us-central1

    Or run:

        $ gcloud design-center spaces catalogs templates revisions \
            describe \
            projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/catalogs/CATALOG_ID/templates/TEMPLATE_ID/revisions/REVISION_ID

POSITIONAL ARGUMENTS
     Revision resource - The catalog template revisions name. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument revision on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument revision on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --catalog=CATALOG
          The catalog id of the revision resource.

          To set the catalog attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

       --location=LOCATION
          The location id of the revision resource.

          To set the location attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --space=SPACE
          The space id of the revision resource.

          To set the space attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --space on the command line.

       --template=TEMPLATE
          The template id of the revision resource.

          To set the template attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --template on the command line.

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

        $ gcloud alpha design-center spaces catalogs templates revisions \
            describe
```

### gcloud design-center spaces catalogs templates revisions list

```text
NAME
    gcloud design-center spaces catalogs templates revisions list - list
        catalog template revisions

SYNOPSIS
    gcloud design-center spaces catalogs templates revisions list
        (--template=TEMPLATE
          : --catalog=CATALOG --location=LOCATION --space=SPACE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List catalog template revisions in a given template.

EXAMPLES
    To list all catalog template revisions in template my-template, catalog
    my-catalog, space my-space, project my-project and location us-central1,
    run:

        $ gcloud design-center spaces catalogs templates revisions list \
            --template=my-template --catalog=my-catalog --space=my-space \
            --project=my-project --location=us-central1

    To list up to 10 catalog template revisions in template my-template,
    catalog my-catalog, space my-space, project my-project and location
    us-central1, run:

        $ gcloud design-center spaces catalogs templates revisions list \
            --template=my-template --catalog=my-catalog --space=my-space \
            --project=my-project --location=us-central1 --limit=10

REQUIRED FLAGS
     Template resource - The parent resource from which a list of catalog
     template revisions is requested. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --template on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --template=TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument --template on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --catalog=CATALOG
          The catalog id of the template resource.

          To set the catalog attribute:
          + provide the argument --template on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

       --location=LOCATION
          The location id of the template resource.

          To set the location attribute:
          + provide the argument --template on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --space=SPACE
          The space id of the template resource.

          To set the space attribute:
          + provide the argument --template on the command line with a fully
            specified name;
          + provide the argument --space on the command line.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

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

        $ gcloud alpha design-center spaces catalogs templates revisions list
```

### gcloud alpha design-center spaces catalogs templates revisions create

```text
NAME
    gcloud alpha design-center spaces catalogs templates revisions create -
        create a new catalog template revision

SYNOPSIS
    gcloud alpha design-center spaces catalogs templates revisions create
        (REVISION : --catalog=CATALOG
          --location=LOCATION --space=SPACE --template=TEMPLATE)
        (--application-template-revision-source=APPLICATION_TEMPLATE_REVISION_SOURCE | --gcs-source-uri=GCS_SOURCE_URI | --developer-connect-repo=DEVELOPER_CONNECT_REPO --developer-connect-repo-dir=DEVELOPER_CONNECT_REPO_DIR --developer-connect-repo-ref=DEVELOPER_CONNECT_REPO_REF | [--git-source-ref-tag=GIT_SOURCE_REF_TAG --git-source-repo=GIT_SOURCE_REPO : --git-source-dir=GIT_SOURCE_DIR] | [--oci-repo-uri=OCI_REPO_URI : --oci-repo-version=OCI_REPO_VERSION])
        [--async] [--description=DESCRIPTION] [--metadata=METADATA]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha design-center spaces catalogs templates revisions delete

```text
NAME
    gcloud alpha design-center spaces catalogs templates revisions delete -
        delete a catalog template revision

SYNOPSIS
    gcloud alpha design-center spaces catalogs templates revisions delete
        (REVISION : --catalog=CATALOG
          --location=LOCATION --space=SPACE --template=TEMPLATE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha design-center spaces catalogs templates revisions describe

```text
NAME
    gcloud alpha design-center spaces catalogs templates revisions describe -
        describe a catalog template revision

SYNOPSIS
    gcloud alpha design-center spaces catalogs templates revisions describe
        (REVISION : --catalog=CATALOG
          --location=LOCATION --space=SPACE --template=TEMPLATE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha design-center spaces catalogs templates revisions fetch-assessment-report

```text
NAME
    gcloud alpha design-center spaces catalogs templates revisions
        fetch-assessment-report - fetch the assessment report of a catalog
        template revision

SYNOPSIS
    gcloud alpha design-center spaces catalogs templates revisions
        fetch-assessment-report
        (REVISION : --catalog=CATALOG
          --location=LOCATION --space=SPACE --template=TEMPLATE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To fetch the assessment report of catalog template revision my-revision for
    template my-template, catalog my-catalog in space my-space, location
    us-central1, run:

        $ gcloud alpha design-center spaces catalogs templates revisions \
            fetch-assessment-report my-revision --template=my-template \
            --catalog=my-catalog --space=my-space --location=us-central1
```

### gcloud alpha design-center spaces catalogs templates revisions list

```text
NAME
    gcloud alpha design-center spaces catalogs templates revisions list - list
        catalog template revisions

SYNOPSIS
    gcloud alpha design-center spaces catalogs templates revisions list
        (--template=TEMPLATE
          : --catalog=CATALOG --location=LOCATION --space=SPACE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces catalogs templates revisions create` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud design-center spaces catalogs templates revisions create` | `--catalog=CATALOG` | POSITIONAL ARGUMENTS | The ID of the catalog. |
| `gcloud design-center spaces catalogs templates revisions create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the revision. |
| `gcloud design-center spaces catalogs templates revisions create` | `--space=SPACE` | POSITIONAL ARGUMENTS | The ID of the space. |
| `gcloud design-center spaces catalogs templates revisions create` | `--template=TEMPLATE` | POSITIONAL ARGUMENTS | The ID of the template. |
| `gcloud design-center spaces catalogs templates revisions create` | `--application-template-revision-source=APPLICATION_TEMPLATE_REVISION_SOURCE` | REQUIRED FLAGS | Application template revision to use as source. |
| `gcloud design-center spaces catalogs templates revisions create` | `--gcs-source-uri=GCS_SOURCE_URI` | REQUIRED FLAGS | Google Cloud Storage URI for source. |
| `gcloud design-center spaces catalogs templates revisions create` | `--developer-connect-repo=DEVELOPER_CONNECT_REPO` | REQUIRED FLAGS | The Developer Connect repository to use as a source. |
| `gcloud design-center spaces catalogs templates revisions create` | `--developer-connect-repo-dir=DEVELOPER_CONNECT_REPO_DIR` | REQUIRED FLAGS | The directory within the repository to use. |
| `gcloud design-center spaces catalogs templates revisions create` | `--developer-connect-repo-ref=DEVELOPER_CONNECT_REPO_REF` | REQUIRED FLAGS | The Git ref (branch or tag) within the repository to use. |
| `gcloud design-center spaces catalogs templates revisions create` | `--git-source-ref-tag=GIT_SOURCE_REF_TAG` | REQUIRED FLAGS | Git reference tag for Git source. |
| `gcloud design-center spaces catalogs templates revisions create` | `--git-source-repo=GIT_SOURCE_REPO` | REQUIRED FLAGS | Git repository for Git source. |
| `gcloud design-center spaces catalogs templates revisions create` | `--git-source-dir=GIT_SOURCE_DIR` | REQUIRED FLAGS | Git directory for Git source. |
| `gcloud design-center spaces catalogs templates revisions create` | `--oci-repo-uri=OCI_REPO_URI` | REQUIRED FLAGS | OCI Repo URI for OCI Repo source. |
| `gcloud design-center spaces catalogs templates revisions create` | `--oci-repo-version=OCI_REPO_VERSION` | REQUIRED FLAGS | OCI Repo version for OCI Repo source. |
| `gcloud design-center spaces catalogs templates revisions create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud design-center spaces catalogs templates revisions create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A description for the revision. |
| `gcloud design-center spaces catalogs templates revisions create` | `--metadata=METADATA` | OPTIONAL FLAGS | Path to a local YAML file containing the template metadata. |
| `gcloud design-center spaces catalogs templates revisions delete` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud design-center spaces catalogs templates revisions delete` | `--catalog=CATALOG` | POSITIONAL ARGUMENTS | The catalog id of the revision resource. |
| `gcloud design-center spaces catalogs templates revisions delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the revision resource. |
| `gcloud design-center spaces catalogs templates revisions delete` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the revision resource. |
| `gcloud design-center spaces catalogs templates revisions delete` | `--template=TEMPLATE` | POSITIONAL ARGUMENTS | The template id of the revision resource. |
| `gcloud design-center spaces catalogs templates revisions delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud design-center spaces catalogs templates revisions describe` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud design-center spaces catalogs templates revisions describe` | `--catalog=CATALOG` | POSITIONAL ARGUMENTS | The catalog id of the revision resource. |
| `gcloud design-center spaces catalogs templates revisions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the revision resource. |
| `gcloud design-center spaces catalogs templates revisions describe` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the revision resource. |
| `gcloud design-center spaces catalogs templates revisions describe` | `--template=TEMPLATE` | POSITIONAL ARGUMENTS | The template id of the revision resource. |
| `gcloud design-center spaces catalogs templates revisions list` | `--template=TEMPLATE` | REQUIRED FLAGS | ID of the template or fully qualified identifier for the template. |
| `gcloud design-center spaces catalogs templates revisions list` | `--catalog=CATALOG` | REQUIRED FLAGS | The catalog id of the template resource. |
| `gcloud design-center spaces catalogs templates revisions list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the template resource. |
| `gcloud design-center spaces catalogs templates revisions list` | `--space=SPACE` | REQUIRED FLAGS | The space id of the template resource. |
| `gcloud design-center spaces catalogs templates revisions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud design-center spaces catalogs templates revisions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud design-center spaces catalogs templates revisions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud design-center spaces catalogs templates revisions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud design-center spaces catalogs templates revisions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha design-center spaces catalogs templates revisions fetch-assessment-report` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud alpha design-center spaces catalogs templates revisions fetch-assessment-report` | `--catalog=CATALOG` | POSITIONAL ARGUMENTS | The catalog id of the revision resource. |
| `gcloud alpha design-center spaces catalogs templates revisions fetch-assessment-report` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the revision resource. |
| `gcloud alpha design-center spaces catalogs templates revisions fetch-assessment-report` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the revision resource. |
| `gcloud alpha design-center spaces catalogs templates revisions fetch-assessment-report` | `--template=TEMPLATE` | POSITIONAL ARGUMENTS | The template id of the revision resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_TEMPLATE_ID`, `CATALOG_ID`, `CONNECTION_ID`, `GIT_REPOSITORY_LINK_ID`, `REVISION_ID`, `SPACE_ID`, `TEMPLATE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Corrected from the official docs: the example URI in the `--oci-repo-uri` description of `create` names the project `my-project`; this page writes `PROJECT_ID` there (Adapted). Replace it with your project ID.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/catalogs/templates/revisions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
