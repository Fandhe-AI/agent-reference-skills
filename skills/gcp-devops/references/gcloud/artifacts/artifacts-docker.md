---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/docker
---

# gcloud artifacts docker

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts docker images delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts docker images delete - delete an Artifact Registry
        container image

SYNOPSIS
    gcloud artifacts docker images delete IMAGE [--async] [--delete-tags]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    A valid container image has the format of

        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE

    A valid container image that can be referenced by tag or digest, has the
    format of

        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE:tag
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE@sha256:digest

    This command can fail for the following reasons:
      o Trying to delete an image by digest when the image is still tagged.
        Add --delete-tags to delete the digest and the tags.
      o Trying to delete an image by tag when the image has other tags. Add
        --delete-tags to delete all tags.
      o A valid repository format was not provided.
      o The specified image does not exist.
      o The active account does not have permission to delete images.

EXAMPLES
    To delete image busy-box in us-west1 and all of its digests and tags:

        $ gcloud artifacts docker images delete \
          us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box \
          --project=PROJECT_ID

    To delete image digest abcxyz under image busy-box:

        $ gcloud artifacts docker images delete \
          us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box@sha256:abcxyz \
          --project=PROJECT_ID

    To delete image digest abcxyz under image busy-box while there're other
    tags associate with the digest:

        $ gcloud artifacts docker images delete \
          us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box@sha256:abcxyz --delete-tags \
          --project=PROJECT_ID

    To delete an image digest and its only tag my-tag under image busy-box:

        $ gcloud artifacts docker images delete \
          us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box:my-tag \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     IMAGE
        A container image.

        A valid container image has the format of
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE

        A valid container image that can be referenced by tag or digest, has
        the format of
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE:tag
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE@sha256:digest

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --delete-tags
        If specified, all tags associated with the image are deleted.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha artifacts docker images delete

        $ gcloud beta artifacts docker images delete
```

### gcloud artifacts docker images describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts docker images describe - describe an Artifact Registry
        container image

SYNOPSIS
    gcloud artifacts docker images describe IMAGE
        [--metadata-filter=METADATA_FILTER] [--show-all-metadata]
        [--show-build-details] [--show-deployment] [--show-image-basis]
        [--show-package-vulnerability] [--show-provenance]
        [--show-sbom-references] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Reference an image by tag or digest using the format:

        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE:tag
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE@sha256:digest

    This command can fail for the following reasons:
      o The repository format is invalid.
      o The specified image does not exist.
      o The active account does not have permission to run the command
        (roles/artifactregistry.reader, roles/containeranalysis.admin and
        roles/serviceusage.serviceUsageViewer).

EXAMPLES
    To describe an image digest abcxyz under image busy-box:

        $ gcloud artifacts docker images describe \
          us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box@sha256:abcxyz \
          --project=PROJECT_ID

    To describe an image busy-box with tag my-tag:

        $ gcloud artifacts docker images describe \
          us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box:my-tag \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     IMAGE
        A container image.

        A valid container image has the format of
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE

        A valid container image that can be referenced by tag or digest, has
        the format of
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE:tag
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE@sha256:digest

FLAGS
     --metadata-filter=METADATA_FILTER
        Additional filter to fetch metadata for a given qualified image
        reference.

     --show-all-metadata
        Include all metadata in the output. Metadata will be grouped by Grafeas
        kind, with an additional section for intoto provenance metadata.

     --show-build-details
        Include build metadata in the output.

     --show-deployment
        Include deployment metadata in the output.

     --show-image-basis
        Include base image metadata in the output.

     --show-package-vulnerability
        Include vulnerability metadata in the output.

     --show-provenance
        Include intoto provenance metadata in the output, in the
        provenance_summary section. To see all build metadata in the output,
        use --show-all-metadata or --show-build-details.

     --show-sbom-references
        Include SBOM metadata in the output.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha artifacts docker images describe

        $ gcloud beta artifacts docker images describe
```

### gcloud artifacts docker images get-operation

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts docker images get-operation - get an On-Demand Scanning
        operation

SYNOPSIS
    gcloud artifacts docker images get-operation
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get an On-Demand Scanning operation.

EXAMPLES
    The following command gets an On-Demand Scanning operation.

        $ gcloud artifacts docker images get-operation \
            projects/my-project/locations/europe/operations/ddf40882-0d55-4214-a619-c1c36df5040c

POSITIONAL ARGUMENTS
     Operation resource - The scan operation to get. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Cloud multi-region.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the ondemandscanning/v1 API. The full documentation for
    this API can be found at:
    https://cloud.google.com/container-analysis/docs/on-demand-scanning/

NOTES
    This variant is also available:

        $ gcloud beta artifacts docker images get-operation
```

### gcloud artifacts docker images list

```text
NAME
    gcloud artifacts docker images list - list Artifact Registry container
        images

SYNOPSIS
    gcloud artifacts docker images list [IMAGE_PATH] [--include-tags]
        [--occurrence-filter=OCCURRENCE_FILTER; default='kind="BUILD"
          OR kind="IMAGE" OR kind="DISCOVERY" OR kind="SBOM_REFERENCE"']
        [--show-occurrences]
        [--show-occurrences-from=SHOW_OCCURRENCES_FROM; default=10]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Artifact Registry container images in the specified repository or
    image path.

    A valid Docker repository has the format of
    LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID

    A valid image has the format of
    LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE_PATH

    To specify the maximum number of images to list, use the --limit flag.

EXAMPLES
    To list images in the default repository, as specified by the core/project,
    artifacts/location, and artifacts/repository properties:

        $ gcloud artifacts docker images list

    To list images with tags in the default repository:

        $ gcloud artifacts docker images list --include-tags

    To list images under repository my-repo, project my-project, in
    us-central1:

        $ gcloud artifacts docker images list \
          us-central1-docker.pkg.dev/my-project/my-repo

    The following command lists a maximum of five images:

        $ gcloud artifacts docker images list \
          us-central1-docker.pkg.dev/my-project/my-repo --limit=5

POSITIONAL ARGUMENTS
     [IMAGE_PATH]
        An Artifact Registry repository or a container image. If not specified,
        the values of the core/project, artifacts/location, and
        artifacts/repository properties are used.

        A valid docker repository has the format of
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID

        A valid image has the format of
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE_PATH

FLAGS
     --include-tags
        If specified, tags associated with each image digest are displayed up
        to a maximum of 100 tags per version.

     --occurrence-filter=OCCURRENCE_FILTER; default='kind="BUILD" OR kind="IMAGE" OR kind="DISCOVERY" OR kind="SBOM_REFERENCE"'
        A filter for the occurrences which will be summarized.

     --show-occurrences
        Show summaries of the various occurrence types.

     --show-occurrences-from=SHOW_OCCURRENCES_FROM; default=10
        The number of the most recent images for which to summarize
        occurrences.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha artifacts docker images list

        $ gcloud beta artifacts docker images list
```

### gcloud artifacts docker images list-vulnerabilities

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts docker images list-vulnerabilities - list On-Demand
        Scanning vulnerabilities

SYNOPSIS
    gcloud artifacts docker images list-vulnerabilities
        (SCAN : --location=LOCATION) [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List On-Demand Scanning vulnerabilities from a completed scan.

EXAMPLES
    The following command lists vulnerabilities from a completed On-Demand
    Scanning scan.

        $ gcloud artifacts docker images list-vulnerabilities \
            projects/my-project/locations/europe/scans/fff66882-0z55-4333-l619-z1z00df6040c

POSITIONAL ARGUMENTS
     Scan resource - The scan resource to list vulnerabilites for. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument scan on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCAN
          ID of the scan or fully qualified identifier for the scan.

          To set the scan attribute:
          + provide the argument scan on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Cloud multi-region.

          To set the location attribute:
          + provide the argument scan on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

LIST COMMAND FLAGS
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the ondemandscanning/v1 API. The full documentation for
    this API can be found at:
    https://cloud.google.com/container-analysis/docs/on-demand-scanning/

NOTES
    This variant is also available:

        $ gcloud beta artifacts docker images list-vulnerabilities
```

### gcloud artifacts docker images scan

Adapted (not in the official docs): in this help text, the `scan` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts docker images scan - perform a vulnerability scan on a
        container image

SYNOPSIS
    gcloud artifacts docker images scan RESOURCE_URI
        [--additional-package-types=[ADDITIONAL_PACKAGE_TYPES,...]] [--async]
        [--location=LOCATION; default="us"] [--remote]
        [--skip-package-types=[SKIP_PACKAGE_TYPES,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    You can scan a container image in a Google Cloud registry (Artifact
    Registry or Container Registry), or a local container image.

    Reference an image by tag or digest using any of the formats:

        Artifact Registry:
          LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE[:tag]
          LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE@sha256:digest

        Container Registry:
          [LOCATION.]gcr.io/PROJECT-ID/REPOSITORY-ID/IMAGE[:tag]
          [LOCATION.]gcr.io/PROJECT-ID/REPOSITORY-ID/IMAGE@sha256:digest

        Local:
          IMAGE[:tag]

EXAMPLES
    Start a scan of a container image stored in Artifact Registry:

        $ gcloud artifacts docker images scan \
          us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box@sha256:abcxyz --remote \
          --project=PROJECT_ID

    Start a scan of a container image stored in the Container Registry, and
    perform the analysis in Europe:

        $ gcloud artifacts docker images scan \
          eu.gcr.io/PROJECT_ID/my-repository/my-image:latest --remote \
          --location=europe \
          --project=PROJECT_ID

    Start a scan of a container image stored locally, and perform the analysis
    in Asia:

        $ gcloud artifacts docker images scan ubuntu:latest --location=asia \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESOURCE_URI
        A container image in a Google Cloud registry (Artifact Registry or
        Container Registry), or a local container image.

FLAGS
     --additional-package-types=[ADDITIONAL_PACKAGE_TYPES,...]
        (DEPRECATED) A comma-separated list of package types to scan in
        addition to OS packages.

        This flag is deprecated as scanning for all package types is now the
        default. To skip scanning for specific package types, use
        --skip-package-types. ADDITIONAL_PACKAGE_TYPES must be one of:

         COMPOSER
            PHP Composer package.
         GO
            Go standard library and third party packages.
         MAVEN
            Maven package.
         NPM
            NPM package.
         NUGET
            NuGet package.
         PYTHON
            Python package.
         RUBYGEMS
            RubyGems package.
         RUST
            Rust package.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --location=LOCATION; default="us"
        The API location in which to perform package analysis. Consider
        choosing a location closest to where you are located. Proximity to the
        container image does not affect response time. LOCATION must be one of:

         asia
            Perform analysis in Asia
         europe
            Perform analysis in Europe
         us
            Perform analysis in the US

     --remote
        Whether the container image is located remotely or on your local
        machine.

     --skip-package-types=[SKIP_PACKAGE_TYPES,...]
        A comma-separated list of package types to skip when scanning.
        SKIP_PACKAGE_TYPES must be one of:

         COMPOSER
            PHP Composer package.
         GO
            Go standard library and third party packages.
         MAVEN
            Maven package.
         NPM
            NPM package.
         NUGET
            NuGet package.
         PYTHON
            Python package.
         RUBYGEMS
            RubyGems package.
         RUST
            Rust package.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta artifacts docker images scan
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud artifacts docker images scan us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box@sha256:0000000000000000000000000000000000000000000000000000000000000000 \
    --remote \
    --project=PROJECT_ID
```

### gcloud artifacts docker tags add

Adapted (not in the official docs): in this help text, the `add` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts docker tags add - add a tag to a container image in
        Artifact Registry

SYNOPSIS
    gcloud artifacts docker tags add DOCKER_IMAGE DOCKER_TAG
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create or update a tag for a container image in Artifact Registry.

    A valid Docker tag has the format of

        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE:tag

    A valid container image that can be referenced by tag or digest, has the
    format of

        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE:tag
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE@sha256:digest

EXAMPLES
    To add tag my-tag to image busy-box referenced by digest abcxyz in
    us-west1:

        $ gcloud artifacts docker tags add \
            us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box@sha256:abcxyz \
            us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box:my-tag \
            --project=PROJECT_ID

    To add tag my-tag to image busy-box referenced by tag latest in us-west1:

        $ gcloud artifacts docker tags add \
            us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box:latest \
            us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box:my-tag \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DOCKER_IMAGE
        Docker image - The container image that you want to tag.

        A valid container image can be referenced by tag or digest, has the
        format of LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE:tag
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE@sha256:digest

     DOCKER_TAG
        Image tag - The container image tag.

        A valid Docker tag has the format of
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE:tag

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha artifacts docker tags add

        $ gcloud beta artifacts docker tags add
```

### gcloud artifacts docker tags delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts docker tags delete - delete a tag from a container image
        in Artifact Registry

SYNOPSIS
    gcloud artifacts docker tags delete DOCKER_TAG [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    A valid Docker tag has the format of

        [<location>-]docker.pkg.dev/PROJECT_ID/REPOSITORY-ID/IMAGE_PATH:tag

EXAMPLES
    To delete tag my-tag from image busy-box in us-west1:

        $ gcloud artifacts docker tags delete \
            us-west1-docker.pkg.dev/PROJECT_ID/my-repository/busy-box:my-tag \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DOCKER_TAG
        Image tag - The container image tag.

        A valid Docker tag has the format of
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE:tag

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha artifacts docker tags delete

        $ gcloud beta artifacts docker tags delete
```

### gcloud artifacts docker tags list

```text
NAME
    gcloud artifacts docker tags list - list all tags associated with a
        container image in Artifact Registry

SYNOPSIS
    gcloud artifacts docker tags list [IMAGE_PATH] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    A valid Docker top layer image has the format of

        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE_PATH

    A valid container image can be referenced by tag or digest, has the format
    of

        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE_PATH:tag
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE_PATH@sha256:digest

    To specify the maximum number of tags to list, use the --limit flag.

EXAMPLES
    To list all tags in the default repository, as specified by the
    core/project, artifacts/location, and artifacts/repository properties:

        $ gcloud artifacts docker tags list

    To list all tags in repository my-repository in us-west1:

        $ gcloud artifacts docker tags list \
            us-west1-docker.pkg.dev/my-project/my-repository

    To list tags for image busy-box in us-west1:

        $ gcloud artifacts docker tags list \
            us-west1-docker.pkg.dev/my-project/my-repository/busy-box

POSITIONAL ARGUMENTS
     [IMAGE_PATH]
        An Artifact Registry repository or a container image. If not specified,
        the values of the core/project, artifacts/location, and
        artifacts/repository properties are used.

        A valid docker repository has the format of
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID

        A valid image has the format of
        LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY-ID/IMAGE_PATH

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha artifacts docker tags list

        $ gcloud beta artifacts docker tags list
```

### gcloud artifacts docker upgrade migrate

Adapted (not in the official docs): in this help text, the `migrate` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts docker upgrade migrate - migrate projects from Container
        Registry to Artifact Registry

SYNOPSIS
    gcloud artifacts docker upgrade migrate [--canary-reads=PERCENT]
        [--copy-only] [--from-gcr=GCR_HOST/PROJECT_ID]
        [--input-iam-policy-dir=DIRECTORY] [--last-uploaded-versions=N]
        [--max-threads=MAX_THREADS; default=8]
        [--output-iam-policy-dir=DIRECTORY]
        [--pkg-dev-location=PKG_DEV_LOCATION] [--projects=PROJECTS]
        [--recent-images=NUM_DAYS] [--skip-iam-update] [--skip-pre-copy]
        [--to-pkg-dev=PROJECT_ID/REPOSITORY_ID] [--no-use-analyze-iam]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Migrate projects from Container Registry to Artifact Registry

EXAMPLES
    To migrate a project PROJECT_ID using gcr.io repositories:

        $ gcloud artifacts docker upgrade migrate --projects=PROJECT_ID \
            --project=PROJECT_ID

    To migrate several projects using gcr.io repositories:

        $ gcloud artifacts docker upgrade migrate \
           --projects=PROJECT_ID1,PROJECT_ID2,PROJECT_ID3 \
           --project=PROJECT_ID

    To migrate a project using pkg.dev repositories:

        $ gcloud artifacts docker upgrade migrate \
           --from-gcr=gcr.io/PROJECT_ID --to-pkg-dev=PROJECT_ID/REPOSITORY_ID \
           --project=PROJECT_ID

FLAGS
     --canary-reads=PERCENT
        Send only a percent of reads to Artifact Registry. The rest of reads
        and all writes are sent to Container Registry.

     --copy-only
        Only perform image copying

     --from-gcr=GCR_HOST/PROJECT_ID
        Container Registry host + project to copy from. This flag is only used
        when migrating to pkg.dev repos. Example: gcr.io/my-project

     --input-iam-policy-dir=DIRECTORY
        During the IAM update step, the tool applies all iam policies in the
        given directory.

     --last-uploaded-versions=N
        Only copy the N most recently uploaded versions of each image. More
        than N images may be copied if new images are uploaded during
        migration.

     --max-threads=MAX_THREADS; default=8
        Max number of images to copy simultaneously. Consider quota usage when
        increasing this

     --output-iam-policy-dir=DIRECTORY
        Outputs Artifact Registry-equivalent bindings to this directory during
        IAM update step and then exits the tool. After any neccesary
        modifications are made, the tool can be rerun with
        --input-iam-policy-dir to continue migration with the generated
        bindings.

     --pkg-dev-location=PKG_DEV_LOCATION
        The location of the pkg-dev repository you are migrating to. If not
        specified, migration is always done to the same multi-region as GCR.
        Setting this flag can cause cross-regional copying and lead to billing
        charges.

     --projects=PROJECTS
        Comma seperated list of Container Registry projects to migrate to
        Artifact Registry gcr.io repositories.

     --recent-images=NUM_DAYS
        Only copy images pulled or pushed in the last NUM_DAYS days. NUM_DAYS
        must be between 30 and 90 inclusive.

     --skip-iam-update
        Migrate without changing iam-policy. Users without Artifact Registry
        permissions will not have access to migrated images.

     --skip-pre-copy
        Skip the initial copy of recent images before enabling redirection.

     --to-pkg-dev=PROJECT_ID/REPOSITORY_ID
        Artifact Registry pkg.dev project ID and repository ID to copy to.
        Example: my-project/my-repo

     --use-analyze-iam
        Use analyzeIAMPolicy to get IAM bindings. If false, tooling iterates
        through IAM bindings itself, which is slower, but doesn't require
        anlayzeIAMPolicy quota. Enabled by default, use --no-use-analyze-iam to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/
```

### gcloud beta artifacts docker images delete

```text
NAME
    gcloud beta artifacts docker images delete - delete an Artifact Registry
        container image

SYNOPSIS
    gcloud beta artifacts docker images delete IMAGE [--async] [--delete-tags]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts docker images describe

```text
NAME
    gcloud beta artifacts docker images describe - describe an Artifact
        Registry container image

SYNOPSIS
    gcloud beta artifacts docker images describe IMAGE
        [--metadata-filter=METADATA_FILTER] [--show-all-metadata]
        [--show-build-details] [--show-deployment] [--show-image-basis]
        [--show-package-vulnerability] [--show-provenance]
        [--show-sbom-references] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts docker images get-operation

```text
NAME
    gcloud beta artifacts docker images get-operation - get an On-Demand
        Scanning operation

SYNOPSIS
    gcloud beta artifacts docker images get-operation
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts docker images list

```text
NAME
    gcloud beta artifacts docker images list - list Artifact Registry container
        images

SYNOPSIS
    gcloud beta artifacts docker images list [IMAGE_PATH] [--include-tags]
        [--occurrence-filter=OCCURRENCE_FILTER; default='kind="BUILD"
          OR kind="IMAGE" OR kind="DISCOVERY" OR kind="SBOM_REFERENCE"']
        [--show-occurrences]
        [--show-occurrences-from=SHOW_OCCURRENCES_FROM; default=10]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts docker images list-vulnerabilities

```text
NAME
    gcloud beta artifacts docker images list-vulnerabilities - list On-Demand
        Scanning vulnerabilities

SYNOPSIS
    gcloud beta artifacts docker images list-vulnerabilities
        (SCAN : --location=LOCATION) [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts docker images scan

```text
NAME
    gcloud beta artifacts docker images scan - perform a vulnerability scan on
        a container image

SYNOPSIS
    gcloud beta artifacts docker images scan RESOURCE_URI
        [--additional-package-types=[ADDITIONAL_PACKAGE_TYPES,...]] [--async]
        [--location=LOCATION; default="us"] [--remote]
        [--skip-package-types=[SKIP_PACKAGE_TYPES,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts docker tags add

```text
NAME
    gcloud beta artifacts docker tags add - add a tag to a container image in
        Artifact Registry

SYNOPSIS
    gcloud beta artifacts docker tags add DOCKER_IMAGE DOCKER_TAG
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts docker tags delete

```text
NAME
    gcloud beta artifacts docker tags delete - delete a tag from a container
        image in Artifact Registry

SYNOPSIS
    gcloud beta artifacts docker tags delete DOCKER_TAG [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts docker tags list

```text
NAME
    gcloud beta artifacts docker tags list - list all tags associated with a
        container image in Artifact Registry

SYNOPSIS
    gcloud beta artifacts docker tags list [IMAGE_PATH] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts docker upgrade print-iam-policy

Adapted (not in the official docs): in this help text, the example repeats `upgrade print-iam-policy` after the command name, which the SYNOPSIS (one `DOMAIN` argument) does not accept; the repeated words are removed; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta artifacts docker upgrade print-iam-policy - print an Artifact
        Registry IAM policy for Container Registry to Artifact Registry upgrade

SYNOPSIS
    gcloud beta artifacts docker upgrade print-iam-policy DOMAIN
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To print an equivalent Artifact Registry IAM policy for
    'gcr.io/my-project':

        $ gcloud beta artifacts docker upgrade print-iam-policy gcr.io \
          --project=my-project
```

### gcloud alpha artifacts docker images delete

```text
NAME
    gcloud alpha artifacts docker images delete - delete an Artifact Registry
        container image

SYNOPSIS
    gcloud alpha artifacts docker images delete IMAGE [--async] [--delete-tags]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts docker images describe

```text
NAME
    gcloud alpha artifacts docker images describe - describe an Artifact
        Registry container image

SYNOPSIS
    gcloud alpha artifacts docker images describe IMAGE
        [--metadata-filter=METADATA_FILTER] [--show-all-metadata]
        [--show-build-details] [--show-deployment] [--show-image-basis]
        [--show-package-vulnerability] [--show-provenance]
        [--show-sbom-references] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts docker images list

```text
NAME
    gcloud alpha artifacts docker images list - list Artifact Registry
        container images

SYNOPSIS
    gcloud alpha artifacts docker images list [IMAGE_PATH] [--include-tags]
        [--occurrence-filter=OCCURRENCE_FILTER; default='kind="BUILD"
          OR kind="IMAGE" OR kind="DISCOVERY" OR kind="SBOM_REFERENCE"']
        [--show-occurrences]
        [--show-occurrences-from=SHOW_OCCURRENCES_FROM; default=10]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts docker tags add

```text
NAME
    gcloud alpha artifacts docker tags add - add a tag to a container image in
        Artifact Registry

SYNOPSIS
    gcloud alpha artifacts docker tags add DOCKER_IMAGE DOCKER_TAG
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts docker tags delete

```text
NAME
    gcloud alpha artifacts docker tags delete - delete a tag from a container
        image in Artifact Registry

SYNOPSIS
    gcloud alpha artifacts docker tags delete DOCKER_TAG [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts docker tags list

```text
NAME
    gcloud alpha artifacts docker tags list - list all tags associated with a
        container image in Artifact Registry

SYNOPSIS
    gcloud alpha artifacts docker tags list [IMAGE_PATH] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts docker images delete` | `IMAGE` | POSITIONAL ARGUMENTS | A container image. |
| `gcloud artifacts docker images delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud artifacts docker images delete` | `--delete-tags` | FLAGS | If specified, all tags associated with the image are deleted. |
| `gcloud artifacts docker images describe` | `IMAGE` | POSITIONAL ARGUMENTS | A container image. |
| `gcloud artifacts docker images describe` | `--metadata-filter=METADATA_FILTER` | FLAGS | Additional filter to fetch metadata for a given qualified image reference. |
| `gcloud artifacts docker images describe` | `--show-all-metadata` | FLAGS | Include all metadata in the output. |
| `gcloud artifacts docker images describe` | `--show-build-details` | FLAGS | Include build metadata in the output. |
| `gcloud artifacts docker images describe` | `--show-deployment` | FLAGS | Include deployment metadata in the output. |
| `gcloud artifacts docker images describe` | `--show-image-basis` | FLAGS | Include base image metadata in the output. |
| `gcloud artifacts docker images describe` | `--show-package-vulnerability` | FLAGS | Include vulnerability metadata in the output. |
| `gcloud artifacts docker images describe` | `--show-provenance` | FLAGS | Include intoto provenance metadata in the output, in the provenance\_summary section. |
| `gcloud artifacts docker images describe` | `--show-sbom-references` | FLAGS | Include SBOM metadata in the output. |
| `gcloud artifacts docker images get-operation` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud artifacts docker images get-operation` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud multi-region. |
| `gcloud artifacts docker images list` | `[IMAGE_PATH]` | POSITIONAL ARGUMENTS | An Artifact Registry repository or a container image. (When it is omitted, the help says: "If not specified, the values of the core/project, artifacts/location, and artifacts/repository properties are used.") |
| `gcloud artifacts docker images list` | `--include-tags` | FLAGS | If specified, tags associated with each image digest are displayed up to a maximum of 100 tags per version. |
| `gcloud artifacts docker images list` | `--occurrence-filter=OCCURRENCE_FILTER` | FLAGS | A filter for the occurrences which will be summarized. Default: 'kind="BUILD" OR kind="IMAGE" OR kind="DISCOVERY" OR kind="SBOM\_REFERENCE"'. |
| `gcloud artifacts docker images list` | `--show-occurrences` | FLAGS | Show summaries of the various occurrence types. |
| `gcloud artifacts docker images list` | `--show-occurrences-from=SHOW_OCCURRENCES_FROM` | FLAGS | The number of the most recent images for which to summarize occurrences. Default: 10. |
| `gcloud artifacts docker images list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud artifacts docker images list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud artifacts docker images list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud artifacts docker images list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud artifacts docker images list-vulnerabilities` | `SCAN` | POSITIONAL ARGUMENTS | ID of the scan or fully qualified identifier for the scan. |
| `gcloud artifacts docker images list-vulnerabilities` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud multi-region. |
| `gcloud artifacts docker images list-vulnerabilities` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud artifacts docker images list-vulnerabilities` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud artifacts docker images scan` | `RESOURCE_URI` | POSITIONAL ARGUMENTS | A container image in a Google Cloud registry (Artifact Registry or Container Registry), or a local container image. |
| `gcloud artifacts docker images scan` | `--additional-package-types=[ADDITIONAL_PACKAGE_TYPES,...]` | FLAGS | (DEPRECATED) A comma-separated list of package types to scan in addition to OS packages. |
| `gcloud artifacts docker images scan` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud artifacts docker images scan` | `--location=LOCATION` | FLAGS | The API location in which to perform package analysis. Default: "us". |
| `gcloud artifacts docker images scan` | `--remote` | FLAGS | Whether the container image is located remotely or on your local machine. |
| `gcloud artifacts docker images scan` | `--skip-package-types=[SKIP_PACKAGE_TYPES,...]` | FLAGS | A comma-separated list of package types to skip when scanning. |
| `gcloud artifacts docker tags add` | `DOCKER_IMAGE` | POSITIONAL ARGUMENTS | Docker image - The container image that you want to tag. |
| `gcloud artifacts docker tags add` | `DOCKER_TAG` | POSITIONAL ARGUMENTS | Image tag - The container image tag. |
| `gcloud artifacts docker tags delete` | `DOCKER_TAG` | POSITIONAL ARGUMENTS | Image tag - The container image tag. |
| `gcloud artifacts docker tags list` | `[IMAGE_PATH]` | POSITIONAL ARGUMENTS | An Artifact Registry repository or a container image. (When it is omitted, the help says: "If not specified, the values of the core/project, artifacts/location, and artifacts/repository properties are used.") |
| `gcloud artifacts docker tags list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud artifacts docker tags list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud artifacts docker tags list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud artifacts docker tags list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud artifacts docker upgrade migrate` | `--canary-reads=PERCENT` | FLAGS | Send only a percent of reads to Artifact Registry. |
| `gcloud artifacts docker upgrade migrate` | `--copy-only` | FLAGS | Only perform image copying |
| `gcloud artifacts docker upgrade migrate` | `--from-gcr=GCR_HOST/PROJECT_ID` | FLAGS | Container Registry host + project to copy from. |
| `gcloud artifacts docker upgrade migrate` | `--input-iam-policy-dir=DIRECTORY` | FLAGS | During the IAM update step, the tool applies all iam policies in the given directory. |
| `gcloud artifacts docker upgrade migrate` | `--last-uploaded-versions=N` | FLAGS | Only copy the N most recently uploaded versions of each image. |
| `gcloud artifacts docker upgrade migrate` | `--max-threads=MAX_THREADS` | FLAGS | Max number of images to copy simultaneously. Default: 8. |
| `gcloud artifacts docker upgrade migrate` | `--output-iam-policy-dir=DIRECTORY` | FLAGS | Outputs Artifact Registry-equivalent bindings to this directory during IAM update step and then exits the tool. |
| `gcloud artifacts docker upgrade migrate` | `--pkg-dev-location=PKG_DEV_LOCATION` | FLAGS | The location of the pkg-dev repository you are migrating to. |
| `gcloud artifacts docker upgrade migrate` | `--projects=PROJECTS` | FLAGS | Comma seperated list of Container Registry projects to migrate to Artifact Registry gcr.io repositories. |
| `gcloud artifacts docker upgrade migrate` | `--recent-images=NUM_DAYS` | FLAGS | Only copy images pulled or pushed in the last NUM\_DAYS days. |
| `gcloud artifacts docker upgrade migrate` | `--skip-iam-update` | FLAGS | Migrate without changing iam-policy. |
| `gcloud artifacts docker upgrade migrate` | `--skip-pre-copy` | FLAGS | Skip the initial copy of recent images before enabling redirection. |
| `gcloud artifacts docker upgrade migrate` | `--to-pkg-dev=PROJECT_ID/REPOSITORY_ID` | FLAGS | Artifact Registry pkg.dev project ID and repository ID to copy to. |
| `gcloud artifacts docker upgrade migrate` | `--use-analyze-iam` | FLAGS | Use analyzeIAMPolicy to get IAM bindings. |
| `gcloud beta artifacts docker upgrade print-iam-policy` | `DOMAIN` | POSITIONAL ARGUMENTS | A Container Registry domain. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add` / `delete` / `migrate` / `scan` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (target in the resource URI): in the `delete` / `describe` / `scan` / `tags add` / `tags delete` / `migrate` examples (and the `sbom` / `vulnerabilities` examples that pass a `--uri`), the project of the resource is named inside the URI or in `--projects` / `--from-gcr` / `--to-pkg-dev`, which `--project` does not override, so only changing `--project` would still act on the project named there; the examples here also write that project as `PROJECT_ID` (`PROJECT_ID1,PROJECT_ID2,PROJECT_ID3` for several, `REPOSITORY_ID` for the target repository). Replace all of them with your values.
- Corrected from the official docs: the `beta ... docker upgrade print-iam-policy` example in `gcloud help` repeats `upgrade print-iam-policy` after the command name, which does not match the SYNOPSIS (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud artifacts docker images scan --additional-package-types`: "This flag is deprecated as scanning for all package types is now the default. To skip scanning for specific package types, use --skip-package-types.".
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `images scan ... --remote` example passes the digest `sha256:abcxyz`, which is not a SHA-256 digest; gcloud 593.0.0 rejects it before scanning ("Extraction failed: could not parse the resource URI"); the runnable form uses a 64-digit placeholder digest (replace it with the digest of your image). The scan itself still needs the image, credentials and, for local images, Docker.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/docker (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
