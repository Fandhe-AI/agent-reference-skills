---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apigee/apis
---

# gcloud apigee apis

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apigee apis delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apigee apis delete - delete an Apigee API proxy

SYNOPSIS
    gcloud apigee apis delete (API : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Apigee API proxy.

    gcloud apigee apis delete deletes an API proxy and all of its revisions.

    The API proxy must not have any deployed revisions. To undeploy a revision,
    run gcloud apigee apis undeploy. Deleting an API proxy cannot be undone.

EXAMPLES
    To delete an API proxy called API_ID given that its matching Cloud
    Platform project has been set in gcloud settings, run:

        $ gcloud apigee apis delete API_ID \
            --project=PROJECT_ID

    To delete an API proxy called API_ID in an organization called ORGANIZATION_ID,
    run:

        $ gcloud apigee apis delete API_ID --organization=ORGANIZATION_ID \
            --project=PROJECT_ID

    To delete an API proxy called API_ID without prompting for confirmation,
    run:

        $ gcloud apigee apis delete API_ID --quiet \
            --project=PROJECT_ID

    To delete an API proxy called API_ID and print the deleted proxy as a
    JSON object, run:

        $ gcloud apigee apis delete API_ID --format=json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     API proxy resource - API proxy to be deleted. To get a list of available
     API proxies, run gcloud apigee apis list. The arguments in this group can
     be used to specify the attributes of this resource.

     This must be specified.

       API
          ID of the API proxy or fully qualified identifier for the API proxy.

          To set the api attribute:
          + provide the argument API on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          Apigee organization containing the API proxy. If unspecified, the
          Cloud Platform project's associated organization will be used.

          To set the organization attribute:
          + provide the argument API on the command line with a fully
            specified name;
          + provide the argument --organization on the command line;
          + set the property [project] or provide the argument [--project] on
            the command line, using a Cloud Platform project with an associated
            Apigee organization.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha apigee apis delete

        $ gcloud beta apigee apis delete
```

### gcloud apigee apis deploy

Adapted (not in the official docs): in this help text, the `deploy` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apigee apis deploy - deploy an Apigee API proxy to an environment

SYNOPSIS
    gcloud apigee apis deploy
        [[REVISION]
          --api=API --environment=ENVIRONMENT --organization=ORGANIZATION]
        [--override] [--service-account=SERVICE_ACCOUNT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deploy an Apigee API proxy to an environment.

    gcloud apigee apis deploy installs an API proxy revision in an Apigee
    runtime environment.

    By default, the API proxy's base path must not already be in use by a
    deployed proxy in the target environment. To allow Apigee to undeploy any
    conflicting API proxy as part of the deployment, use the --override
    command.

    Once a particular revision of an API proxy has been deployed, that revision
    can no longer be modified. Any updates to the API proxy must be saved as a
    new revision.

EXAMPLES
    To deploy the latest revision of the API proxy named demo to the test
    environment, given that the API proxy and environment's matching Cloud
    Platform project has been set in gcloud settings, run:

        $ gcloud apigee apis deploy --environment=test --api=demo \
            --project=PROJECT_ID

    To deploy revision 3 of that proxy, owned by an organization named my-org,
    run, and replace any conflicting deployment that might already exist, run:

        $ gcloud apigee apis deploy 3 --organization=my-org \
            --environment=test --api=demo --override \
            --project=PROJECT_ID

    To deploy that proxy and print the resulting deployment as a JSON object,
    run:

        $ gcloud apigee apis deploy 3 --organization=my-org \
            --environment=test --api=demo --format=json \
            --project=PROJECT_ID

    To deploy an API proxy with permission to act as a service account, run:

        $ gcloud apigee apis deploy \
            organizations/my-org/environments/test/apis/demo \
            --service-account=my-service-account@my-project.iam.gserviceaccount.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Revision resource - API proxy revision to be deployed and environment in
     which to deploy it. Revisions can either be a positive revision number, or
     the special value latest, which will deploy the latest revision of the API
     proxy. If revision is unspecified, the default is latest. The arguments in
     this group can be used to specify the attributes of this resource.

     [REVISION]
        ID of the revision or fully qualified identifier for the revision.

        To set the revision attribute:
        * provide the argument REVISION on the command line;
        * leave the argument unspecified for it to be chosen automatically.

     --api=API
        API proxy to be deployed. To get a list of available API proxies, run
        gcloud apigee apis list.

        To set the api attribute:
        * provide the argument REVISION on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --api on the command line.

     --environment=ENVIRONMENT
        Environment in which to deploy the API proxy. To get a list of
        available environments, run gcloud apigee environments list.

        To set the environment attribute:
        * provide the argument REVISION on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --environment on the command line.

     --organization=ORGANIZATION
        Apigee organization of the proxy and environment. If unspecified, the
        Cloud Platform project's associated organization will be used.

        To set the organization attribute:
        * provide the argument REVISION on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --organization on the command line;
        * set the property [project] or provide the argument [--project] on
          the command line, using a Cloud Platform project with an associated
          Apigee organization.

FLAGS
     --override
        Force the deployment of the new revision, overriding any currently
        deployed revision that would conflict with it.

        If an existing API proxy revision is deployed, set this flag to ensure
        seamless deployment with zero downtime. In this case, the existing
        revision remains deployed until the new revision is fully deployed.

        If unset, gcloud apigee apis deploy will fail unless all conflicting
        API proxies are first undeployed from the environment. To do this, run
        gcloud apigee apis undeploy on the conflicting deployment.

     --service-account=SERVICE_ACCOUNT
        Service account in whose name the deployed proxy will run. Used for
        proxy policies that rely on authenticating with other Google services.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha apigee apis deploy

        $ gcloud beta apigee apis deploy
```

### gcloud apigee apis describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apigee apis describe - describe an Apigee API proxy

SYNOPSIS
    gcloud apigee apis describe (API : --organization=ORGANIZATION) [--verbose]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Apigee API proxy.

    gcloud apigee apis describe shows metadata about an API proxy and its
    revisions.

EXAMPLES
    To describe an API proxy called proxy-name given that its matching Cloud
    Platform project has been set in gcloud settings, run:

        $ gcloud apigee apis describe proxy-name \
            --project=PROJECT_ID

    To describe an API proxy called other-proxy-name in another project whose
    Apigee organization is named org-name, run:

        $ gcloud apigee apis describe other-proxy-name \
          --organization=org-name \
          --project=PROJECT_ID

    To describe an API proxy called proxy-name and include details on its
    revisions, run:

        $ gcloud apigee apis describe proxy-name --verbose \
            --project=PROJECT_ID

    To describe an API proxy called proxy-name as a JSON object, run:

        $ gcloud apigee apis describe proxy-name --format=json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     API proxy resource - API proxy to be described. To get a list of available
     API proxies, run gcloud apigee apis list. The arguments in this group can
     be used to specify the attributes of this resource.

     This must be specified.

       API
          ID of the API proxy or fully qualified identifier for the API proxy.

          To set the api attribute:
          + provide the argument API on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          Apigee organization containing the API proxy. If unspecified, the
          Cloud Platform project's associated organization will be used.

          To set the organization attribute:
          + provide the argument API on the command line with a fully
            specified name;
          + provide the argument --organization on the command line;
          + set the property [project] or provide the argument [--project] on
            the command line, using a Cloud Platform project with an associated
            Apigee organization.

FLAGS
     --verbose
        Include proxy revision info in the description.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha apigee apis describe

        $ gcloud beta apigee apis describe
```

### gcloud apigee apis import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apigee apis import - import an Apigee API proxy from local files

SYNOPSIS
    gcloud apigee apis import (API : --organization=ORGANIZATION)
        (--from-bundle=BUNDLE_PATH | --from-template=TEMPLATE_PATH)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import an Apigee API proxy from local files.

    gcloud apigee apis import uploads local files describing an API proxy to
    Apigee. If an API proxy with the given name already exists, a new revision
    is created; otherwise, a new API proxy is created.

    The API proxy source is provided in exactly one of two formats.

    Use --from-bundle to upload a standard Apigee API proxy bundle ZIP, which
    stores the proxy configuration under an apiproxy/ directory.

    Use --from-template to build the API proxy from an Apigee Feature Template:
    a YAML file that composes one or more reusable feature files into an API
    proxy. The template is compiled into a bundle locally before being
    uploaded.

    When using --from-template, feature file paths in the template are resolved
    relative to the directory that contains the template file.

    For an overview of defining an API proxy in YAML, see Configuring a proxy
    with YAML
    (https://cloud.google.com/apigee/docs/api-platform/fundamentals/configure-proxy-with-yaml).
    For the complete set of fields supported in templates, features, and
    proxies, see the API proxy YAML configuration reference
    (https://cloud.google.com/apigee/docs/api-platform/reference/api-proxy-yaml-configuration-reference).

    To use this command, the active Google Cloud project must have an
    associated Apigee organization, or an organization must be specified with
    --organization or by providing the fully qualified name (FQN) of the API
    proxy as the API proxy name (for example,
    organizations/my-org/apis/helloworld).

EXAMPLES
    To import an API proxy named helloworld from a local bundle ZIP, given that
    the matching Google Cloud project has been set in gcloud settings, run:

        $ gcloud apigee apis import helloworld --from-bundle=./helloworld.zip \
            --project=PROJECT_ID

    To import an API proxy named helloworld from an Apigee Feature Template,
    run:

        $ gcloud apigee apis import helloworld \
            --from-template=./helloworld.yaml \
            --project=PROJECT_ID

    To import that API proxy into an organization named ORGANIZATION_ID, run:

        $ gcloud apigee apis import helloworld --organization=ORGANIZATION_ID \
            --from-template=./helloworld.yaml \
            --project=PROJECT_ID

    Alternatively, the organization can be specified by providing the fully
    qualified name of the API proxy:

        $ gcloud apigee apis import organizations/my-org/apis/helloworld \
            --from-bundle=./helloworld.zip \
            --project=PROJECT_ID

    To import that API proxy and print the resulting revision as a JSON object,
    run:

        $ gcloud apigee apis import helloworld \
            --from-template=./helloworld.yaml --format=json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     API proxy resource - API proxy to import or update. If an API proxy with
     this name already exists in the organization, a new revision is created.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       API
          ID of the API proxy or fully qualified identifier for the API proxy.

          To set the api attribute:
          + provide the argument API on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          Apigee organization containing the API proxy. If unspecified, the
          Cloud Platform project's associated organization will be used.

          To set the organization attribute:
          + provide the argument API on the command line with a fully
            specified name;
          + provide the argument --organization on the command line;
          + set the property [project] or provide the argument [--project] on
            the command line, using a Cloud Platform project with an associated
            Apigee organization.

REQUIRED FLAGS
     Source from which to import the API proxy.

     Exactly one of these must be specified:

       --from-bundle=BUNDLE_PATH
          Path to an Apigee API proxy bundle ZIP file to import the API proxy
          from.

          The ZIP file must contain the API proxy configuration under an
          apiproxy/ directory.

       --from-template=TEMPLATE_PATH
          Path to an Apigee Feature Template YAML file to import the API proxy
          from.

          The template composes one or more reusable feature files into an API
          proxy. Feature file paths in the template are resolved relative to
          the directory that contains the template file.

          The template is compiled into an API proxy bundle locally before
          being uploaded to Apigee.

          For an overview of defining an API proxy in YAML, see Configuring a
          proxy with YAML
          (https://cloud.google.com/apigee/docs/api-platform/fundamentals/configure-proxy-with-yaml).
          For the complete set of fields supported in templates, features, and
          proxies, see the API proxy YAML configuration reference
          (https://cloud.google.com/apigee/docs/api-platform/reference/api-proxy-yaml-configuration-reference).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

GUIDANCE
  Prerequisites
    Requires permission to create API proxies in the target Apigee organization
    (for example, roles/apigee.apiAdmin), and an active Google Cloud project
    associated with that organization.

  Working with templates
    When using --from-template, each feature path in the template's features
    list is resolved relative to the directory that contains the template file.
    Feature files can be in that directory or in a subdirectory, for example
    ./features/spike-arrest.yaml.

  After importing
    Each import creates a new API proxy revision rather than overwriting an
    existing one. Deploy the new revision to an environment with gcloud apigee
    apis deploy.

  Troubleshooting
    If the command cannot find an Apigee organization for the active project,
    that project has no associated Apigee organization. Pass --organization,
    set the active project to one that has an Apigee organization, or give the
    full API proxy name (for example, organizations/my-org/apis/helloworld).

    If the command fails with a permissions error, the account cannot create
    API proxies. Grant a role such as roles/apigee.apiAdmin on the
    organization.

    If --from-template cannot read a feature file, the path in the template's
    features list doesn't resolve relative to the template's directory. Fix the
    path, for example ./features/spike-arrest.yaml for a feature in a features
    subdirectory next to the template.

    If --from-template fails with "Failed to parse YAML" or a schema error (for
    example, "missing required top-level 'gateway' field"), the template or a
    feature file is not valid. Set the required gateway and schemaVersion
    fields to supported values (for example, gateway: apigee and schemaVersion:
    1.0.0), and remove fields that are not in the schema.

    If --from-bundle reports an invalid bundle, the ZIP does not contain the
    proxy configuration under an apiproxy/ directory. Repackage the ZIP so that
    the apiproxy/ directory is at the root.

NOTES
    These variants are also available:

        $ gcloud alpha apigee apis import

        $ gcloud beta apigee apis import
```

### gcloud apigee apis list

```text
NAME
    gcloud apigee apis list - list Apigee API proxies

SYNOPSIS
    gcloud apigee apis list [--organization=ORGANIZATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Apigee API proxies.

EXAMPLES
    To list all API proxies for the active Cloud Platform project, run:

        $ gcloud apigee apis list

    To list all API proxies in an organization called my-org, run:

        $ gcloud apigee apis list --organization=my-org

    To list all API proxies in an organization called my-org, formatted as a
    JSON array, run:

        $ gcloud apigee apis list --organization=my-org --format=json

FLAGS
     Organization resource - Apigee organization whose API proxies should be
     listed. If unspecified, the Cloud Platform project's associated
     organization will be used. This represents a Cloud resource.

     --organization=ORGANIZATION
        ID of the organization or fully qualified identifier for the
        organization.

        To set the organization attribute:
        * provide the argument --organization on the command line;
        * set the property [project] or provide the argument [--project] on
          the command line, using a Cloud Platform project with an associated
          Apigee organization.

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

NOTES
    These variants are also available:

        $ gcloud alpha apigee apis list

        $ gcloud beta apigee apis list
```

### gcloud apigee apis undeploy

Adapted (not in the official docs): in this help text, the `undeploy` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apigee apis undeploy - undeploy an Apigee API proxy from an
        environment

SYNOPSIS
    gcloud apigee apis undeploy
        [[REVISION]
          --api=API --environment=ENVIRONMENT --organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Undeploy an Apigee API proxy from an environment.

EXAMPLES
    To undeploy an API proxy called my-api from the test environment of the
    active Cloud Platform project, run:

        $ gcloud apigee apis undeploy --environment=test --api=my-api \
            --project=PROJECT_ID

    To undeploy revision 3 of an my-api from the test environment of the
    organization named test-org, run:

        $ gcloud apigee apis undeploy 3 --organization=test-org \
            --environment=test --api=my-api \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Revision resource - API proxy revision to be undeployed and environment
     from which it should be removed.

     Revisions can either be a positive revision number, or the special value
     auto, which will undeploy whatever revision is currently deployed. If
     revision is unspecified, the default is auto. The arguments in this group
     can be used to specify the attributes of this resource.

     [REVISION]
        ID of the revision or fully qualified identifier for the revision.

        To set the revision attribute:
        * provide the argument REVISION on the command line;
        * leave the argument unspecified for it to be chosen automatically.

     --api=API
        API proxy to be undeployed. Must currently be deployed. To get a list
        of available deployed proxies, run gcloud apigee deployments list
        --environment=ENV.

        To set the api attribute:
        * provide the argument REVISION on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --api on the command line.

     --environment=ENVIRONMENT
        Environment from which to undeploy the API proxy. To get a list of
        available environments, run gcloud apigee environments list.

        To set the environment attribute:
        * provide the argument REVISION on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --environment on the command line.

     --organization=ORGANIZATION
        Apigee organization of the proxy and environment.

        To set the organization attribute:
        * provide the argument REVISION on the command line with a fully
          specified name;
        * leave the argument unspecified for it to be chosen automatically
          with a fully specified name;
        * provide the argument --organization on the command line;
        * set the property [project] or provide the argument [--project] on
          the command line, using a Cloud Platform project with an associated
          Apigee organization.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha apigee apis undeploy

        $ gcloud beta apigee apis undeploy
```

### gcloud beta apigee apis delete

```text
NAME
    gcloud beta apigee apis delete - delete an Apigee API proxy

SYNOPSIS
    gcloud beta apigee apis delete (API : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta apigee apis deploy

```text
NAME
    gcloud beta apigee apis deploy - deploy an Apigee API proxy to an
        environment

SYNOPSIS
    gcloud beta apigee apis deploy
        [[REVISION]
          --api=API --environment=ENVIRONMENT --organization=ORGANIZATION]
        [--override] [--service-account=SERVICE_ACCOUNT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta apigee apis describe

```text
NAME
    gcloud beta apigee apis describe - describe an Apigee API proxy

SYNOPSIS
    gcloud beta apigee apis describe (API : --organization=ORGANIZATION)
        [--verbose] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta apigee apis import

```text
NAME
    gcloud beta apigee apis import - import an Apigee API proxy from local
        files

SYNOPSIS
    gcloud beta apigee apis import (API : --organization=ORGANIZATION)
        (--from-bundle=BUNDLE_PATH | --from-template=TEMPLATE_PATH)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta apigee apis list

```text
NAME
    gcloud beta apigee apis list - list Apigee API proxies

SYNOPSIS
    gcloud beta apigee apis list [--organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta apigee apis undeploy

```text
NAME
    gcloud beta apigee apis undeploy - undeploy an Apigee API proxy from an
        environment

SYNOPSIS
    gcloud beta apigee apis undeploy
        [[REVISION]
          --api=API --environment=ENVIRONMENT --organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee apis delete

```text
NAME
    gcloud alpha apigee apis delete - delete an Apigee API proxy

SYNOPSIS
    gcloud alpha apigee apis delete (API : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee apis deploy

```text
NAME
    gcloud alpha apigee apis deploy - deploy an Apigee API proxy to an
        environment

SYNOPSIS
    gcloud alpha apigee apis deploy
        [[REVISION]
          --api=API --environment=ENVIRONMENT --organization=ORGANIZATION]
        [--override] [--service-account=SERVICE_ACCOUNT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee apis describe

```text
NAME
    gcloud alpha apigee apis describe - describe an Apigee API proxy

SYNOPSIS
    gcloud alpha apigee apis describe (API : --organization=ORGANIZATION)
        [--revision=REVISION] [--verbose] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee apis import

```text
NAME
    gcloud alpha apigee apis import - import an Apigee API proxy from local
        files

SYNOPSIS
    gcloud alpha apigee apis import (API : --organization=ORGANIZATION)
        (--from-bundle=BUNDLE_PATH | --from-template=TEMPLATE_PATH)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee apis list

```text
NAME
    gcloud alpha apigee apis list - list Apigee API proxies

SYNOPSIS
    gcloud alpha apigee apis list [--organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee apis undeploy

```text
NAME
    gcloud alpha apigee apis undeploy - undeploy an Apigee API proxy from an
        environment

SYNOPSIS
    gcloud alpha apigee apis undeploy
        [[REVISION]
          --api=API --environment=ENVIRONMENT --organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apigee apis delete` | `API` | POSITIONAL ARGUMENTS | ID of the API proxy or fully qualified identifier for the API proxy. |
| `gcloud apigee apis delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the API proxy. |
| `gcloud apigee apis deploy` | `[REVISION]` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud apigee apis deploy` | `--api=API` | POSITIONAL ARGUMENTS | API proxy to be deployed. |
| `gcloud apigee apis deploy` | `--environment=ENVIRONMENT` | POSITIONAL ARGUMENTS | Environment in which to deploy the API proxy. |
| `gcloud apigee apis deploy` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization of the proxy and environment. |
| `gcloud apigee apis deploy` | `--override` | FLAGS | Force the deployment of the new revision, overriding any currently deployed revision that would conflict with it. |
| `gcloud apigee apis deploy` | `--service-account=SERVICE_ACCOUNT` | FLAGS | Service account in whose name the deployed proxy will run. |
| `gcloud apigee apis describe` | `API` | POSITIONAL ARGUMENTS | ID of the API proxy or fully qualified identifier for the API proxy. |
| `gcloud apigee apis describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the API proxy. |
| `gcloud apigee apis describe` | `--verbose` | FLAGS | Include proxy revision info in the description. |
| `gcloud apigee apis import` | `API` | POSITIONAL ARGUMENTS | ID of the API proxy or fully qualified identifier for the API proxy. |
| `gcloud apigee apis import` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the API proxy. |
| `gcloud apigee apis import` | `--from-bundle=BUNDLE_PATH` | REQUIRED FLAGS | Path to an Apigee API proxy bundle ZIP file to import the API proxy from. |
| `gcloud apigee apis import` | `--from-template=TEMPLATE_PATH` | REQUIRED FLAGS | Path to an Apigee Feature Template YAML file to import the API proxy from. |
| `gcloud apigee apis list` | `--organization=ORGANIZATION` | FLAGS | ID of the organization or fully qualified identifier for the organization. |
| `gcloud apigee apis list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apigee apis list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apigee apis list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apigee apis list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apigee apis list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud apigee apis undeploy` | `[REVISION]` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud apigee apis undeploy` | `--api=API` | POSITIONAL ARGUMENTS | API proxy to be undeployed. |
| `gcloud apigee apis undeploy` | `--environment=ENVIRONMENT` | POSITIONAL ARGUMENTS | Environment from which to undeploy the API proxy. |
| `gcloud apigee apis undeploy` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization of the proxy and environment. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `deploy` / `import` / `undeploy` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`API_ID`, `ORGANIZATION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apigee/apis (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
