---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apigee/products
---

# gcloud apigee products

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apigee products create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apigee products create - create an Apigee API product

SYNOPSIS
    gcloud apigee products create [INTERNAL_NAME : --organization=ORGANIZATION]
        [--attributes=[NAME=VALUE,...]] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--manual-approval]
        [--oauth-scopes=[SCOPE,...]]
        [--all-environments | --environments=ENVIRONMENT,[ENVIRONMENT,...]]
        [--all-proxies | --apis=[API,...] --resources=RESOURCE#[RESOURCE#...]]
        [--internal-access | --private-access | --public-access]
        [--quota=QUOTA --quota-interval=QUOTA_INTERVAL --quota-unit=QUOTA_UNIT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an Apigee API product.

    gcloud apigee products create publishes a collection of API proxy resources
    as an API product.

    API products combine their underlying API proxies with quota settings and
    metadata, to deliver customized and productized API bundles to the
    developer community.

    API products enable the repackaging of APIs on-the-fly, without having to
    do any additional coding or configuration. Apigee recommends starting with
    a simple API product including only required elements, and then
    provisioning credentials to apps to enable them to start testing those
    APIs.

    At minimum, a new API product requires an internal name, access policy, and
    declaration of what environments and API proxies to include in the product.
    If these aren't provided, interactive calls will prompt for the missing
    values, and non-interactive calls will fail.

EXAMPLES
    To create a basic API product in the active Cloud Platform project by
    answering interactive prompts, run:

        $ gcloud apigee products create \
            --project=PROJECT_ID

    To create an API product that publicly exposes all API proxies deployed to
    the prod environment, run:

        $ gcloud apigee products create kitchen-sink --environments=prod \
          --all-proxies --public-access \
          --project=PROJECT_ID

    To require manual approval of developers before they can access the new API
    product, run:

        $ gcloud apigee products create kitchen-sink --environments=prod \
          --all-proxies --public-access --manual-approval \
          --project=PROJECT_ID

    To hide the new API product while still making it accessible to developers,
    run:

        $ gcloud apigee products create kitchen-sink --environments=prod \
          --all-proxies --private-access \
          --project=PROJECT_ID

    To restrict the new API product to internal users only, run:

        $ gcloud apigee products create kitchen-sink --environments=prod \
          --all-proxies --internal-access \
          --project=PROJECT_ID

    To expose all API proxies that are deployed to a URI fragment beginning
    with /v1 or /v0, run:

        $ gcloud apigee products create legacy --all-environments \
          --resources="/v0/**#/v1/**" --public-access \
          --project=PROJECT_ID

    To expose a few specific API proxies on all URI paths where they're
    deployed, run:

        $ gcloud apigee products create consumer --environments=prod \
          --apis=menu,cart,delivery-tracker --public-access \
          --project=PROJECT_ID

    To expose only those API calls that match both a set of API proxies and a
    set of API resources, run:

        $ gcloud apigee products create legacy-consumer \
          --environments=prod --apis=menu,cart,delivery-tracker \
          --resources="/v0/**#/v1/**" --public-access \
          --project=PROJECT_ID

    To impose a quota of 50 calls per half-hour on a new all-inclusive API
    product, and output the new API product as a JSON object, run:

        $ gcloud apigee products create kitchen-sink --environments=prod \
          --all-proxies --public-access --quota=50 --quota-interval=30 \
          --quota-unit=minute --format=json \
          --project=PROJECT_ID

    To specify a human-friendly display name and description for the product,
    run:

        $ gcloud apigee products create consumer --environments=prod \
          --apis=menu,cart,delivery-tracker --public-access \
          --display-name="Consumer APIs" \
          --description="APIs for the consumer side of the delivery \
        network: ordering food and tracking deliveries." \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     API product resource - API product to be created. Characters in a
     product's internal name are restricted to: A-Za-z0-9._-$ %. The arguments
     in this group can be used to specify the attributes of this resource.

     INTERNAL_NAME
        ID of the API product or fully qualified identifier for the API
        product.

        To set the product attribute:
        * provide the argument INTERNAL_NAME on the command line.

        This positional argument must be specified if any of the other
        arguments in this group are specified.

     --organization=ORGANIZATION
        Apigee organization containing the API product. If unspecified, the
        Cloud Platform project's associated organization will be used.

        To set the organization attribute:
        * provide the argument INTERNAL_NAME on the command line with a fully
          specified name;
        * provide the argument --organization on the command line.

FLAGS
     --attributes=[NAME=VALUE,...]
        Key-value attribute pairs that may be used to extend the default API
        product profile with customer-specific metadata. Up to 17 attributes
        can be specified.

     --description=DESCRIPTION
        Overview of the API product. Include key information about the API
        product that is not captured by other fields.

     --display-name=DISPLAY_NAME
        Name to be displayed in the UI or developer portal to developers
        registering for API access.

     --manual-approval
        Require manual approval of developer requests to access this API
        product before their consumer keys can be used. If unset, the consumer
        key is generated in an "approved" state and can be used immediately.

     --oauth-scopes=[SCOPE,...]
        Comma-separated list of OAuth scopes that are validated at runtime.
        Apigee validates that the scopes in any access token presented match
        the scopes defined in the OAuth policy assoicated with the API product.

     At most one of these can be specified:

       --all-environments
          Make all environments accessible through this API product.

       --environments=ENVIRONMENT,[ENVIRONMENT,...]
          Environments to which the API product is bound. Requests to
          environments that are not listed are rejected, preventing developers
          from accessing those resources through API Proxies deployed in
          another environment.

          For example, this can prevent resources associated with API proxies
          in a prod environment from also granting access to matching API
          proxies deployed in a test environment.

          To get a list of available environments, run:

              $ gcloud apigee environments list

     Arguments specifying which API proxies and resources to expose.

     At most one of these can be specified:

       --all-proxies
          Expose all available API proxies and their resources. Must be
          explicitly specified if neither --apis nor --resources is provided.

       Or at least one of these can be specified:

         Arguments that restrict exposed API proxies. One or both of these may
         be specified if --all-proxies is not:

         --apis=[API,...]
            Comma-separated names of API proxies to which this API product is
            bound. Only those API proxies will be accessible through the new
            API product.

            If not provided, all deployed API proxies will be included in the
            product, so long as they match the other parameters.

            The API proxy names must already be deployed to the bound
            environments, or creation of the API product will fail. To get a
            list of deployed API proxies, run:

                $ gcloud apigee deployments list

            To deploy an API proxy, run:

                $ gcloud apigee apis deploy

         --resources=RESOURCE#[RESOURCE#...]
            API resources to be bundled in the API product, separated by #
            signs.

            By default, the resource paths are mapped from the proxy.pathsuffix
            variable.

            The proxy path suffix is defined as the URI fragment following the
            ProxyEndpoint base path. For example, if /forecastrss is given as
            an element of this list, and the base path defined for the API
            proxy is /weather, then only requests to /weather/forecastrss are
            permitted by the API product.

            Proxy paths can use asterisks as wildcards; /** indicates that all
            sub-URIs are included, whereas a single asterisk indicates that
            only URIs one level down are included.

            By default, / supports the same resources as /** as well as the
            base path defined by the API proxy.

            For example, if the base path of the API proxy is
            /v1/weatherapikey, then the API product supports requests to
            /v1/weatherapikey and to any sub-URIs, such as
            /v1/weatherapikey/forecastrss, /v1/weatherapikey/region/CA, and so
            on.

            If not provided, all deployed API resources will be included in the
            product, so long as they match the other parameters.

            The API proxy resources must already be deployed to the bound
            environments, or creation of the API product will fail.

     At most one of these can be specified:

       --internal-access
          Prevent external access to this API product.

       --private-access
          Hide this API product in the developer portal but make it accessible
          by external developers.

       --public-access
          Make this API product visible to developers in the Apigee developer
          portal.

     To impose a quota limit on calls to the API product, specify all of the
     following:

     --quota=QUOTA
        Number of request messages permitted per app by this API product for
        the specified --quota-interval and --quota-unit.

        For example, to create an API product that allows 50 requests every
        twelve hours to every deployed API proxy, run:

            $ gcloud apigee products create PRODUCT --all-environments \
              --all-proxies --public-access --quota=50 --quota-interval=12 \
              --quota-unit=hour

        If specified, --quota-interval and --quota-unit must be specified too.

     --quota-interval=QUOTA_INTERVAL
        Time interval over which the number of request messages is calculated.

        If specified, --quota and --quota-unit must be specified too.

     --quota-unit=QUOTA_UNIT
        Time unit for --quota-interval.

        If specified, --quota and --quota-interval must be specified too.

        QUOTA_UNIT must be one of: minute, hour, day, month.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha apigee products create

        $ gcloud beta apigee products create
```

### gcloud apigee products delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apigee products delete - delete an Apigee API product

SYNOPSIS
    gcloud apigee products delete (PRODUCT : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Apigee API product.

EXAMPLES
    To delete an API product called product-name from the active Cloud Platform
    project, run:

        $ gcloud apigee products delete product-name \
            --project=PROJECT_ID

    To delete an API product called other-product from an Apigee organization
    called org-name, run:

        $ gcloud apigee products delete other-product --organization=org-name \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     API product resource - API product to be deleted. To get a list of
     available API products, run:

         $ gcloud apigee products list

         The arguments in this group can be used to specify the attributes of this resource.

     This must be specified.

       PRODUCT
          ID of the API product or fully qualified identifier for the API
          product.

          To set the product attribute:
          + provide the argument PRODUCT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          Apigee organization containing the API product. If unspecified, the
          Cloud Platform project's associated organization will be used.

          To set the organization attribute:
          + provide the argument PRODUCT on the command line with a fully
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

        $ gcloud alpha apigee products delete

        $ gcloud beta apigee products delete
```

### gcloud apigee products describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apigee products describe - describe an Apigee API product

SYNOPSIS
    gcloud apigee products describe (PRODUCT : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Apigee API product.

EXAMPLES
    To describe an API product called product-name in the active Cloud Platform
    project, run:

        $ gcloud apigee products describe product-name \
            --project=PROJECT_ID

    To describe an API product called other-product in an Apigee organization
    called org-name, run:

        $ gcloud apigee products describe other-product \
          --organization=org-name \
          --project=PROJECT_ID

    To describe an API product called product-name as a JSON object, run:

        $ gcloud apigee products describe product-name --format=json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     API product resource - API product to be described. To get a list of
     available API products, run:

         $ gcloud apigee products list

         The arguments in this group can be used to specify the attributes of this resource.

     This must be specified.

       PRODUCT
          ID of the API product or fully qualified identifier for the API
          product.

          To set the product attribute:
          + provide the argument PRODUCT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          Apigee organization containing the API product. If unspecified, the
          Cloud Platform project's associated organization will be used.

          To set the organization attribute:
          + provide the argument PRODUCT on the command line with a fully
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

        $ gcloud alpha apigee products describe

        $ gcloud beta apigee products describe
```

### gcloud apigee products list

```text
NAME
    gcloud apigee products list - list Apigee API products

SYNOPSIS
    gcloud apigee products list [--organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Apigee API products.

EXAMPLES
    To list all API products for the active Cloud Platform project, run:

        $ gcloud apigee products list

    To get a JSON array of all the API products in an organization named
    my-org, run:

        $ gcloud apigee products list --organization=my-org --format=json

FLAGS
     Organization resource - Apigee organization whose products should be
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

        $ gcloud alpha apigee products list

        $ gcloud beta apigee products list
```

### gcloud apigee products update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRODUCT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apigee products update - update an existing Apigee API product

SYNOPSIS
    gcloud apigee products update (PRODUCT : --organization=ORGANIZATION)
        [--display-name=SET_DISPLAYNAME]
        [--all-apis | --add-api=[API,...] --remove-api=[API,...]]
        [--all-environments | --add-environment=[ENVIRONMENT,...]
          --remove-environment=[ENVIRONMENT,...]]
        [--all-resources
          | --add-resource=[RESOURCE#...] --remove-resource=[RESOURCE#...]]
        [--automatic-approval | --manual-approval]
        [--clear-attributes
          | --add-attribute=[NAME=VALUE,...] --remove-attribute=[NAME,...]]
        [--clear-description | --description=SET_DESCRIPTION]
        [--clear-oauth-scopes | --add-oauth-scope=[OAUTH-SCOPE,...]
          --remove-oauth-scope=[OAUTH-SCOPE,...]]
        [--clear-quota | --quota=QUOTA
          --quota-interval=QUOTA_INTERVAL --quota-unit=QUOTA_UNIT]
        [--internal-access | --private-access | --public-access]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing Apigee API product.

    gcloud apigee products update applies a set of modifications to an existing
    API product.

    To create a new API product, run:

        $ gcloud apigee products create

EXAMPLES
    To update the display name of the API product with the internal name
    PRODUCT_ID, run:

        $ gcloud apigee products update PRODUCT_ID \
          --display-name="Example Project" \
          --project=PROJECT_ID

    To update the description of the API product, run:

        $ gcloud apigee products update PRODUCT_ID \
          --description="This API is famous for appearing in a YouTube \
        video." \
          --project=PROJECT_ID

    To remove the API product's description, run:

        $ gcloud apigee products update PRODUCT_ID --clear-description \
            --project=PROJECT_ID

    To remove manual approval requirements from the API and change its access
    level to public, run:

        $ gcloud apigee products update PRODUCT_ID --public-access \
          --automatic-approval \
          --project=PROJECT_ID

    To impose a quota of 45 calls per minute per application on the API
    product, run:

        $ gcloud apigee products update PRODUCT_ID --quota=45 \
          --quota-interval=1 --quota-unit=minute \
          --project=PROJECT_ID

    To remove a quota on the API product and switch it to unlisted access with
    manual approval, run:

        $ gcloud apigee products update PRODUCT_ID --manual-approval \
          --private-access --clear-quota \
          --project=PROJECT_ID

    To set the API product's custom attribute foo to the value bar, updating
    that attribute if it exists and creating it if it doesn't, and remove the
    attribute baz if it exists, run:

        $ gcloud apigee products update PRODUCT_ID --add-attribute="foo=bar" \
          --remove-attribute=baz \
          --project=PROJECT_ID

    To update the list of API proxies included in the API product, run:

        $ gcloud apigee products update PRODUCT_ID --add-api=NEW_ONE,NEW_TWO \
          --remove-api=OLD_ONE,OLD_TWO \
          --project=PROJECT_ID

    To switch the API product to including all test environment APIs no matter
    what API proxy or resource they expose, run:

        $ gcloud apigee products update PRODUCT_ID --add-environment=test \
          --all-apis --all-resources \
          --project=PROJECT_ID

    To update the list of API resources included in the API product, and output
    the updated API product as a JSON object, run:

        $ gcloud apigee products update PRODUCT_ID \
          --add-resource="NEW_ONE#NEW_TWO" \
          --remove-resource="OLD_ONE#OLD_TWO" --format=json \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     API product resource - API product to be updated. To get a list of
     available API products, run:

         $ gcloud apigee products list

         The arguments in this group can be used to specify the attributes of this resource.

     This must be specified.

       PRODUCT
          ID of the API product or fully qualified identifier for the API
          product.

          To set the product attribute:
          + provide the argument PRODUCT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          Apigee organization containing the API product. If unspecified, the
          Cloud Platform project's associated organization will be used.

          To set the organization attribute:
          + provide the argument PRODUCT on the command line with a fully
            specified name;
          + provide the argument --organization on the command line;
          + set the property [project] or provide the argument [--project] on
            the command line, using a Cloud Platform project with an associated
            Apigee organization.

FLAGS
     --display-name=SET_DISPLAYNAME
        Name to be displayed in the UI or developer portal to developers
        registering for API access.

     At most one of these can be specified:

       --all-apis
          Include all deployed API proxies in the product, so long as they
          match the other parameters.

       Or at least one of these can be specified:

         API proxies to which this API product is bound. Only those API proxies
         will be accessible through the API product.

         The API proxy names must already be deployed to the bound
         environments, or creation of the API product will fail. To get a list
         of deployed API proxies, run:

             $ gcloud apigee deployments list

         To deploy an API proxy, run:

             $ gcloud apigee apis deploy.

         --add-api=[API,...]
            Adds a new API to the set of APIs.

         --remove-api=[API,...]
            Removes an existing API from the set of APIs.

     At most one of these can be specified:

       --all-environments
          Make all environments accessible through this API product.

       Or at least one of these can be specified:

         Environments to which the API product is bound. Requests to
         environments that are not listed are rejected, preventing developers
         from accessing those resources even if they can access the same API
         proxies in another environment.

         For example, this can be used to prevent applications with access to
         production APIs from accessing the alpha or beta versions of those
         APIs.

         To get a list of available environments, run:

             $ gcloud apigee environments list

         --add-environment=[ENVIRONMENT,...]
            Adds a new environment to the set of environments.

         --remove-environment=[ENVIRONMENT,...]
            Removes an existing environment from the set of environments.

     At most one of these can be specified:

       --all-resources
          Include all deployed API resources in the product, so long as they
          match the other parameters.

       Or at least one of these can be specified:

         API resources to be bundled in the API product.

         By default, the resource paths are mapped from the proxy.pathsuffix
         variable.

         The proxy path suffix is defined as the URI fragment following the
         ProxyEndpoint base path. For example, if /forecastrss is given as an
         element of this list, and the base path defined for the API proxy is
         /weather, then only requests to /weather/forecastrss are permitted by
         the API product.

         Proxy paths can use asterisks as wildcards; /** indicates that all
         sub-URIs are included, whereas a single asterisk indicates that only
         URIs one level down are included.

         By default, / supports the same resources as /** as well as the base
         path defined by the API proxy.

         For example, if the base path of the API proxy is /v1/weatherapikey,
         then the API product supports requests to /v1/weatherapikey and to any
         sub-URIs, such as /v1/weatherapikey/forecastrss,
         /v1/weatherapikey/region/CA, and so on.

         The API proxy resources must already be deployed to the bound
         environments, or creation of the API product will fail.

         --add-resource=[RESOURCE#...]
            Adds a new resource to the set of resources.

         --remove-resource=[RESOURCE#...]
            Removes an existing resource from the set of resources.

     At most one of these can be specified:

       --automatic-approval
          Allow developers to generate approved consumer keys without waiting
          for approval.

       --manual-approval
          Require manual approval of developer requests to access this API
          product before their consumer keys can be used.

     At most one of these can be specified:

       --clear-attributes
          Removes all attributes.

       Or at least one of these can be specified:

         Key-value attribute pairs that may be used to extend the default API
         product profile with customer-specific metadata. Up to 17 attributes
         can be specified.

         --add-attribute=[NAME=VALUE,...]
            Adds a new attribute to the set of attributes.

         --remove-attribute=[NAME,...]
            Removes an existing attribute from the set of attributes.

     At most one of these can be specified:

       --clear-description
          Remove the API product's description.

       --description=SET_DESCRIPTION
          Overview of the API product. Include key information about the API
          product that is not captured by other fields.

     At most one of these can be specified:

       --clear-oauth-scopes
          Removes all OAuth scopes.

       Or at least one of these can be specified:

         Comma-separated list of OAuth scopes that are validated at runtime.
         Apigee validates that the scopes in any access token presented match
         the scopes defined in the OAuth policy assoicated with the API
         product.

         --add-oauth-scope=[OAUTH-SCOPE,...]
            Adds a new OAuth scope to the set of OAuth scopes.

         --remove-oauth-scope=[OAUTH-SCOPE,...]
            Removes an existing OAuth scope from the set of OAuth scopes.

     At most one of these can be specified:

       --clear-quota
          Remove any quota currently imposed on the API product.

       Or at least one of these can be specified:

         To impose a quota limit on calls to the API product, specify all of
         the following:

         --quota=QUOTA
            Number of request messages permitted per app by this API product
            for the specified --quota-interval and --quota-unit.

            For example, --quota=50, --quota-interval=12, and --quota-unit=hour
            means 50 requests are allowed every 12 hours.

         --quota-interval=QUOTA_INTERVAL
            Time interval over which the number of request messages is
            calculated.

         --quota-unit=QUOTA_UNIT
            Time unit for --quota-interval. QUOTA_UNIT must be one of: minute,
            hour, day, month.

     At most one of these can be specified:

       --internal-access
          Prevent external access to this API product.

       --private-access
          Hide this API product in the developer portal but make it accessible
          by external developers.

       --public-access
          Make this API product visible to developers in the Apigee developer
          portal.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha apigee products update

        $ gcloud beta apigee products update
```

### gcloud beta apigee products create

```text
NAME
    gcloud beta apigee products create - create an Apigee API product

SYNOPSIS
    gcloud beta apigee products create
        [INTERNAL_NAME : --organization=ORGANIZATION]
        [--attributes=[NAME=VALUE,...]] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--manual-approval]
        [--oauth-scopes=[SCOPE,...]]
        [--all-environments | --environments=ENVIRONMENT,[ENVIRONMENT,...]]
        [--all-proxies | --apis=[API,...] --resources=RESOURCE#[RESOURCE#...]]
        [--internal-access | --private-access | --public-access]
        [--quota=QUOTA --quota-interval=QUOTA_INTERVAL --quota-unit=QUOTA_UNIT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta apigee products delete

```text
NAME
    gcloud beta apigee products delete - delete an Apigee API product

SYNOPSIS
    gcloud beta apigee products delete (PRODUCT : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta apigee products describe

```text
NAME
    gcloud beta apigee products describe - describe an Apigee API product

SYNOPSIS
    gcloud beta apigee products describe
        (PRODUCT : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta apigee products list

```text
NAME
    gcloud beta apigee products list - list Apigee API products

SYNOPSIS
    gcloud beta apigee products list [--organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta apigee products update

```text
NAME
    gcloud beta apigee products update - update an existing Apigee API product

SYNOPSIS
    gcloud beta apigee products update (PRODUCT : --organization=ORGANIZATION)
        [--display-name=SET_DISPLAYNAME]
        [--all-apis | --add-api=[API,...] --remove-api=[API,...]]
        [--all-environments | --add-environment=[ENVIRONMENT,...]
          --remove-environment=[ENVIRONMENT,...]]
        [--all-resources
          | --add-resource=[RESOURCE#...] --remove-resource=[RESOURCE#...]]
        [--automatic-approval | --manual-approval]
        [--clear-attributes
          | --add-attribute=[NAME=VALUE,...] --remove-attribute=[NAME,...]]
        [--clear-description | --description=SET_DESCRIPTION]
        [--clear-oauth-scopes | --add-oauth-scope=[OAUTH-SCOPE,...]
          --remove-oauth-scope=[OAUTH-SCOPE,...]]
        [--clear-quota | --quota=QUOTA
          --quota-interval=QUOTA_INTERVAL --quota-unit=QUOTA_UNIT]
        [--internal-access | --private-access | --public-access]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee products create

```text
NAME
    gcloud alpha apigee products create - create an Apigee API product

SYNOPSIS
    gcloud alpha apigee products create
        [INTERNAL_NAME : --organization=ORGANIZATION]
        [--attributes=[NAME=VALUE,...]] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--manual-approval]
        [--oauth-scopes=[SCOPE,...]]
        [--all-environments | --environments=ENVIRONMENT,[ENVIRONMENT,...]]
        [--all-proxies | --apis=[API,...] --resources=RESOURCE#[RESOURCE#...]]
        [--internal-access | --private-access | --public-access]
        [--quota=QUOTA --quota-interval=QUOTA_INTERVAL --quota-unit=QUOTA_UNIT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee products delete

```text
NAME
    gcloud alpha apigee products delete - delete an Apigee API product

SYNOPSIS
    gcloud alpha apigee products delete (PRODUCT : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee products describe

```text
NAME
    gcloud alpha apigee products describe - describe an Apigee API product

SYNOPSIS
    gcloud alpha apigee products describe
        (PRODUCT : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee products list

```text
NAME
    gcloud alpha apigee products list - list Apigee API products

SYNOPSIS
    gcloud alpha apigee products list [--organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee products update

```text
NAME
    gcloud alpha apigee products update - update an existing Apigee API product

SYNOPSIS
    gcloud alpha apigee products update (PRODUCT : --organization=ORGANIZATION)
        [--display-name=SET_DISPLAYNAME]
        [--all-apis | --add-api=[API,...] --remove-api=[API,...]]
        [--all-environments | --add-environment=[ENVIRONMENT,...]
          --remove-environment=[ENVIRONMENT,...]]
        [--all-resources
          | --add-resource=[RESOURCE#...] --remove-resource=[RESOURCE#...]]
        [--automatic-approval | --manual-approval]
        [--clear-attributes
          | --add-attribute=[NAME=VALUE,...] --remove-attribute=[NAME,...]]
        [--clear-description | --description=SET_DESCRIPTION]
        [--clear-oauth-scopes | --add-oauth-scope=[OAUTH-SCOPE,...]
          --remove-oauth-scope=[OAUTH-SCOPE,...]]
        [--clear-quota | --quota=QUOTA
          --quota-interval=QUOTA_INTERVAL --quota-unit=QUOTA_UNIT]
        [--internal-access | --private-access | --public-access]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apigee products create` | `INTERNAL_NAME` | POSITIONAL ARGUMENTS | ID of the API product or fully qualified identifier for the API product. |
| `gcloud apigee products create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the API product. |
| `gcloud apigee products create` | `--attributes=[NAME=VALUE,...]` | FLAGS | Key-value attribute pairs that may be used to extend the default API product profile with customer-specific metadata. |
| `gcloud apigee products create` | `--description=DESCRIPTION` | FLAGS | Overview of the API product. |
| `gcloud apigee products create` | `--display-name=DISPLAY_NAME` | FLAGS | Name to be displayed in the UI or developer portal to developers registering for API access. |
| `gcloud apigee products create` | `--manual-approval` | FLAGS | Require manual approval of developer requests to access this API product before their consumer keys can be used. |
| `gcloud apigee products create` | `--oauth-scopes=[SCOPE,...]` | FLAGS | Comma-separated list of OAuth scopes that are validated at runtime. |
| `gcloud apigee products create` | `--all-environments` | FLAGS | Make all environments accessible through this API product. |
| `gcloud apigee products create` | `--environments=ENVIRONMENT,[ENVIRONMENT,...]` | FLAGS | Environments to which the API product is bound. |
| `gcloud apigee products create` | `--all-proxies` | FLAGS | Expose all available API proxies and their resources. |
| `gcloud apigee products create` | `--apis=[API,...]` | FLAGS | Comma-separated names of API proxies to which this API product is bound. |
| `gcloud apigee products create` | `--resources=RESOURCE#[RESOURCE#...]` | FLAGS | API resources to be bundled in the API product, separated by # signs. |
| `gcloud apigee products create` | `--internal-access` | FLAGS | Prevent external access to this API product. |
| `gcloud apigee products create` | `--private-access` | FLAGS | Hide this API product in the developer portal but make it accessible by external developers. |
| `gcloud apigee products create` | `--public-access` | FLAGS | Make this API product visible to developers in the Apigee developer portal. |
| `gcloud apigee products create` | `--quota=QUOTA` | FLAGS | Number of request messages permitted per app by this API product for the specified --quota-interval and --quota-unit. |
| `gcloud apigee products create` | `--quota-interval=QUOTA_INTERVAL` | FLAGS | Time interval over which the number of request messages is calculated. |
| `gcloud apigee products create` | `--quota-unit=QUOTA_UNIT` | FLAGS | Time unit for --quota-interval. |
| `gcloud apigee products delete` | `PRODUCT` | POSITIONAL ARGUMENTS | ID of the API product or fully qualified identifier for the API product. |
| `gcloud apigee products delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the API product. |
| `gcloud apigee products describe` | `PRODUCT` | POSITIONAL ARGUMENTS | ID of the API product or fully qualified identifier for the API product. |
| `gcloud apigee products describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the API product. |
| `gcloud apigee products list` | `--organization=ORGANIZATION` | FLAGS | ID of the organization or fully qualified identifier for the organization. |
| `gcloud apigee products list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apigee products list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apigee products list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apigee products list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apigee products list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud apigee products update` | `PRODUCT` | POSITIONAL ARGUMENTS | ID of the API product or fully qualified identifier for the API product. |
| `gcloud apigee products update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the API product. |
| `gcloud apigee products update` | `--display-name=SET_DISPLAYNAME` | FLAGS | Name to be displayed in the UI or developer portal to developers registering for API access. |
| `gcloud apigee products update` | `--all-apis` | FLAGS | Include all deployed API proxies in the product, so long as they match the other parameters. |
| `gcloud apigee products update` | `--add-api=[API,...]` | FLAGS | Adds a new API to the set of APIs. |
| `gcloud apigee products update` | `--remove-api=[API,...]` | FLAGS | Removes an existing API from the set of APIs. |
| `gcloud apigee products update` | `--all-environments` | FLAGS | Make all environments accessible through this API product. |
| `gcloud apigee products update` | `--add-environment=[ENVIRONMENT,...]` | FLAGS | Adds a new environment to the set of environments. |
| `gcloud apigee products update` | `--remove-environment=[ENVIRONMENT,...]` | FLAGS | Removes an existing environment from the set of environments. |
| `gcloud apigee products update` | `--all-resources` | FLAGS | Include all deployed API resources in the product, so long as they match the other parameters. |
| `gcloud apigee products update` | `--add-resource=[RESOURCE#...]` | FLAGS | Adds a new resource to the set of resources. |
| `gcloud apigee products update` | `--remove-resource=[RESOURCE#...]` | FLAGS | Removes an existing resource from the set of resources. |
| `gcloud apigee products update` | `--automatic-approval` | FLAGS | Allow developers to generate approved consumer keys without waiting for approval. |
| `gcloud apigee products update` | `--manual-approval` | FLAGS | Require manual approval of developer requests to access this API product before their consumer keys can be used. |
| `gcloud apigee products update` | `--clear-attributes` | FLAGS | Removes all attributes. |
| `gcloud apigee products update` | `--add-attribute=[NAME=VALUE,...]` | FLAGS | Adds a new attribute to the set of attributes. |
| `gcloud apigee products update` | `--remove-attribute=[NAME,...]` | FLAGS | Removes an existing attribute from the set of attributes. |
| `gcloud apigee products update` | `--clear-description` | FLAGS | Remove the API product's description. |
| `gcloud apigee products update` | `--description=SET_DESCRIPTION` | FLAGS | Overview of the API product. |
| `gcloud apigee products update` | `--clear-oauth-scopes` | FLAGS | Removes all OAuth scopes. |
| `gcloud apigee products update` | `--add-oauth-scope=[OAUTH-SCOPE,...]` | FLAGS | Adds a new OAuth scope to the set of OAuth scopes. |
| `gcloud apigee products update` | `--remove-oauth-scope=[OAUTH-SCOPE,...]` | FLAGS | Removes an existing OAuth scope from the set of OAuth scopes. |
| `gcloud apigee products update` | `--clear-quota` | FLAGS | Remove any quota currently imposed on the API product. |
| `gcloud apigee products update` | `--quota=QUOTA` | FLAGS | Number of request messages permitted per app by this API product for the specified --quota-interval and --quota-unit. |
| `gcloud apigee products update` | `--quota-interval=QUOTA_INTERVAL` | FLAGS | Time interval over which the number of request messages is calculated. |
| `gcloud apigee products update` | `--quota-unit=QUOTA_UNIT` | FLAGS | Time unit for --quota-interval. |
| `gcloud apigee products update` | `--internal-access` | FLAGS | Prevent external access to this API product. |
| `gcloud apigee products update` | `--private-access` | FLAGS | Hide this API product in the developer portal but make it accessible by external developers. |
| `gcloud apigee products update` | `--public-access` | FLAGS | Make this API product visible to developers in the Apigee developer portal. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PRODUCT_ID`), also in their descriptions.
- Corrected from the official docs (the help text above is verbatim): the `--internal-access` description of `gcloud apigee products create` and `gcloud apigee products update` says "Prevent external access to this API product.", and the `create` example "To restrict the new API product to internal users only" uses it, but the access level does not block API calls. The API product documentation (https://docs.cloud.google.com/apigee/docs/api-platform/publish/what-api-product, retrieved 2026-11-30) says "There is no functional difference between `Private` and `Internal only` access levels." (the `--private-access` description above says such a product is "accessible by external developers") and "API key enforcement doesn't happen automatically." ... "If you do not include a credential enforcement policy in your API Proxy, any caller can invoke your APIs." Restrict callers with a VerifyAPIKey policy or the `VerifyAccessToken` operation of the OAuthV2 policy in the API proxies of the product; see [what-api-product.md](../../apigee-publish-products-portal/what-api-product.md).
- Caution (the help text above is verbatim): the `--quota`, `--quota-interval` and `--quota-unit` flags of `gcloud apigee products create` and `gcloud apigee products update` and the quota examples ("To impose a quota of 50 calls per half-hour on a new all-inclusive API product", "To impose a quota of 45 calls per minute per application on the API product") only store the limit on the API product; it is not enforced by itself. The API product documentation (https://docs.cloud.google.com/apigee/docs/api-platform/publish/what-api-product, retrieved 2026-11-30) says "Setting quota limits on an API product does not automatically enforce quotas. It's simply a default limit that can be referenced in quota policies.", and https://docs.cloud.google.com/apigee/docs/api-platform/monetization/enforce-monetization-limits (retrieved 2026-11-30) says "You must also add Quota policies to the API proxies that are referenced by the API product to ensure the quota value defined at the API product-level is enforced." Add a Quota policy with the `<UseQuotaConfigInAPIProduct>` element to those API proxies; see [what-api-product.md](../../apigee-publish-products-portal/what-api-product.md) and [quota-policy.md](../../apigee-policies-quota-spike-arrest/quota-policy.md).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apigee/products (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
