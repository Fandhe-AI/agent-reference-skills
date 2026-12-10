---
source: https://docs.cloud.google.com/sdk/gcloud/reference/privateca/templates
---

# gcloud privateca templates

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud privateca templates add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca templates add-iam-policy-binding - add IAM policy binding
        for a certificate template

SYNOPSIS
    gcloud privateca templates add-iam-policy-binding
        (CERTIFICATE_TEMPLATE : --location=LOCATION) --member=PRINCIPAL
        --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of a certificate template. One
    binding consists of a member and a role.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

EXAMPLES
    To add an IAM policy binding for the role of 'roles/privateca.templateUser'
    for the user 'PRINCIPAL_EMAIL' on the certificate template
    'mtls-template' with the location 'us-west1', run:

        $ gcloud privateca templates add-iam-policy-binding mtls-template \
            --location='us-west1' --member='user:PRINCIPAL_EMAIL' \
            --role='roles/privateca.templateUser' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Certificate Template resource - The certificate template for which to add
     the IAM policy binding. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument certificate_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE_TEMPLATE
          ID of the Certificate Template or fully qualified identifier for the
          Certificate Template.

          To set the certificate_template attribute:
          + provide the argument certificate_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Certificate Template.

          To set the location attribute:
          + provide the argument certificate_template on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to add the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        Role name to assign to the principal. The role name is the complete
        path of a predefined role, such as roles/logging.viewer, or the role ID
        for a custom role, such as
        organizations/{ORGANIZATION_ID}/roles/logging.viewer.

OPTIONAL FLAGS
     At most one of these can be specified:

       --condition=[KEY=VALUE,...]
          A condition to include in the binding. When the condition is
          explicitly specified as None (--condition=None), a binding without a
          condition is added. When the condition is specified and is not None,
          --role cannot be a basic role. Basic roles are roles/editor,
          roles/owner, and roles/viewer. For more on conditions, refer to the
          conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the privateca/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/
```

### gcloud privateca templates create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca templates create - create a new certificate template

SYNOPSIS
    gcloud privateca templates create
        (CERTIFICATE_TEMPLATE : --location=LOCATION) --copy-sans --copy-subject
        [--description=DESCRIPTION]
        [--identity-cel-expression=IDENTITY_CEL_EXPRESSION]
        [--labels=[KEY=VALUE,...]] [--maximum-lifetime=MAXIMUM_LIFETIME]
        [--predefined-values-file=PREDEFINED_VALUES_FILE]
        [--copy-all-requested-extensions
          | --copy-extensions-by-oid=[OBJECT_ID,...]
          --copy-known-extensions=[KNOWN_EXTENSIONS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a certificate template that enforces policy restrictions on
    certificate requestors. Using a certificate template, you can define
    restrictions on the kinds of Subjects/SANs and x509 extensions allowed from
    certificate requestors as well as a default set of x509 extensions that
    should be applied to all certificates using that template. These templates
    can be binded to IAM identities such that certain groups of requestors must
    use particular templates, allowing for fine-grained policy enforcements
    based on identity.

    For more information and examples, see
    https://cloud.google.com/certificate-authority-service/docs/creating-certificate-template.

EXAMPLES
    To create a template that prohibits any x509 extension from a requester,
    but permits custom subjects/SANs and defines the default x509 extensions,
    run:

        $ gcloud privateca templates create restricted-template \
            --location=us-west1 --copy-subject --copy-sans \
            --predefined-values-file=x509_parameters.yaml \
            --project=PROJECT_ID

    To create a template that allows requesters to specify only DNS names from
    requesters, use a custom CEL expression with a SAN only restriction:

        $ gcloud privateca templates create dns-only-template \
            --location=us-west1 \
            --description="Restricts certificates to DNS SANs." \
            --no-copy-subject --copy-sans \
            --identity-cel-expression="subject_alt_names.all(san, san.type == DNS)" \
            --project=PROJECT_ID

    To create a template that permits a requestor to specify extensions by
    OIDs, and subjects (but not SANs), with default x509 exensions:

        $ gcloud privateca templates create mtls-only-extensions \
            --location=us-west1 --copy-subject --no-copy-sans \
            --predefined-values-file=mtls_cert_exts.yaml \
            --copy-extensions-by-oid=1.3.6.1.5.5.7.3.2,1.3.6.1.5.5.7.3.1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CERTIFICATE TEMPLATE resource - The template to create. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument CERTIFICATE_TEMPLATE on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE_TEMPLATE
          ID of the CERTIFICATE_TEMPLATE or fully qualified identifier for the
          CERTIFICATE_TEMPLATE.

          To set the certificate template attribute:
          + provide the argument CERTIFICATE_TEMPLATE on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CERTIFICATE_TEMPLATE.

          To set the location attribute:
          + provide the argument CERTIFICATE_TEMPLATE on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

REQUIRED FLAGS
     --copy-sans
        If this is specified, the Subject Alternative Name extension from the
        certificate request will be copied into the signed certificate. Specify
        --no-copy-sans to drop any caller-specified SANs in the certificate
        request.

     --copy-subject
        If this is specified, the Subject from the certificate request will be
        copied into the signed certificate. Specify --no-copy-subject to drop
        any caller-specified subjects from the certificate request.

OPTIONAL FLAGS
     --description=DESCRIPTION
        A text description for the Certificate Template.

     --identity-cel-expression=IDENTITY_CEL_EXPRESSION
        A CEL expression that will be evaluated against the identity in the
        certificate before it is issued, and returns a boolean signifying
        whether the request should be allowed.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --maximum-lifetime=MAXIMUM_LIFETIME
        If this is set, then issued certificate's lifetime will be truncated to
        the value provided. If the issuing CaPool's IssuancePolicy specifies a
        maximum lifetime the minimum of the two durations will be the maximum
        lifetime for the issued certificate. Note that if the issuing
        CertificateAuthority expires before a Certificate's requested
        maximum_lifetime, the effective lifetime will be explicitly truncated
        to match it.

     --predefined-values-file=PREDEFINED_VALUES_FILE
        A YAML file describing any predefined X.509 values set by this
        template. The provided extensions will be copied over to any
        certificate requests that use this template, taking precedent over any
        allowed extensions in the certificate request. The format of this file
        should be a YAML representation of the X509Parameters message, which is
        defined here:
        https://cloud.google.com/certificate-authority-service/docs/reference/rest/v1/X509Parameters.
        Some examples can be found here:
        https://cloud.google.com/certificate-authority-service/docs/creating-certificate-template

     Constraints on requested X.509 extensions. If unspecified, all extensions
     from certificate request will be ignored when signing the certificate.

     At most one of these can be specified:

       --copy-all-requested-extensions
          If this is set, all extensions specified in the certificate request
          will be copied into the signed certificate.

       Or at least one of these can be specified:

         Specify exact x509 extensions to copy by OID or known extension.

         --copy-extensions-by-oid=[OBJECT_ID,...]
            If this is set, then extensions with the given OIDs will be copied
            from the certificate request into the signed certificate.

         --copy-known-extensions=[KNOWN_EXTENSIONS,...]
            If this is set, then the given extensions will be copied from the
            certificate request into the signed certificate. KNOWN_EXTENSIONS
            must be one of: base-key-usage, extended-key-usage, ca-options,
            policy-ids, aia-ocsp-servers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud privateca templates delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CERTIFICATE_TEMPLATE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca templates delete - delete a certificate template

SYNOPSIS
    gcloud privateca templates delete
        (CERTIFICATE_TEMPLATE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a certificate template:

        $ gcloud privateca templates delete CERTIFICATE_TEMPLATE_ID --location=us-west1 \
            --project=PROJECT_ID

    To delete a certificate template while skipping the confirmation input:

        $ gcloud privateca templates delete CERTIFICATE_TEMPLATE_ID \
            --location=us-west1 --quiet \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CERTIFICATE TEMPLATE resource - The template to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument CERTIFICATE_TEMPLATE on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE_TEMPLATE
          ID of the CERTIFICATE_TEMPLATE or fully qualified identifier for the
          CERTIFICATE_TEMPLATE.

          To set the certificate template attribute:
          + provide the argument CERTIFICATE_TEMPLATE on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CERTIFICATE_TEMPLATE.

          To set the location attribute:
          + provide the argument CERTIFICATE_TEMPLATE on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud privateca templates describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CERTIFICATE_TEMPLATE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca templates describe - show details about a certificate
        template

SYNOPSIS
    gcloud privateca templates describe
        (CERTIFICATE_TEMPLATE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a certificate template.

EXAMPLES
    To show details about a certificate template, run:

        $ gcloud privateca templates describe CERTIFICATE_TEMPLATE_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Certificate Template resource - The certificate template you want to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument certificate_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE_TEMPLATE
          ID of the Certificate Template or fully qualified identifier for the
          Certificate Template.

          To set the certificate_template attribute:
          + provide the argument certificate_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Certificate Template.

          To set the location attribute:
          + provide the argument certificate_template on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the privateca/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/
```

### gcloud privateca templates get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca templates get-iam-policy - get the IAM policy for a
        certificate template

SYNOPSIS
    gcloud privateca templates get-iam-policy
        (CERTIFICATE_TEMPLATE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for the given certificate template.

        Returns an empty policy if the resource does not have a policy
        set.

EXAMPLES
    To get the IAM policy for the certificate template 'mtls-template' with the
    location 'us-west1', run:

        $ gcloud privateca templates get-iam-policy mtls-template \
            --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Certificate Template resource - The certificate template for which to
     display the IAM policy. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument certificate_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE_TEMPLATE
          ID of the Certificate Template or fully qualified identifier for the
          Certificate Template.

          To set the certificate_template attribute:
          + provide the argument certificate_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Certificate Template.

          To set the location attribute:
          + provide the argument certificate_template on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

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

API REFERENCE
    This command uses the privateca/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/
```

### gcloud privateca templates list

```text
NAME
    gcloud privateca templates list - list certificate templates within a
        project

SYNOPSIS
    gcloud privateca templates list [--location=LOCATION; default="-"]
        [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100]
        [--sort-by=[FIELD,...]; default="name"] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List certificate templates.

EXAMPLES
    To list all certificate templates in a project across all locations, run:

        $ gcloud privateca templates list

    To list all certificate templates in a project and location 'us-central1',
    run:

        $ gcloud privateca templates list --location=us-central1

FLAGS
     --location=LOCATION; default="-"
        The location you want to list the certificate templates for. Set this
        to "-" to list certificate templates across all locations.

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

     --page-size=PAGE_SIZE; default=100
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is 100.
        Paging may be applied before or after --filter and --limit depending on
        the service.

     --sort-by=[FIELD,...]; default="name"
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit. The
        default is name.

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
```

### gcloud privateca templates remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`CERTIFICATE_TEMPLATE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca templates remove-iam-policy-binding - remove IAM policy
        binding for a certificate template

SYNOPSIS
    gcloud privateca templates remove-iam-policy-binding
        (CERTIFICATE_TEMPLATE : --location=LOCATION) --member=PRINCIPAL
        --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding to the IAM policy of a certificate template. One
    binding consists of a member and a role.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

EXAMPLES
    To remove an IAM policy binding for the role of
    'roles/privateca.templateUser' for the user 'PRINCIPAL_EMAIL' on the
    certificate template 'CERTIFICATE_TEMPLATE_ID' with the location 'us-west1', run:

        $ gcloud privateca templates remove-iam-policy-binding CERTIFICATE_TEMPLATE_ID \
            --location=us-west1 --member='user:PRINCIPAL_EMAIL' \
            --role='roles/privateca.templateUser' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Certificate Template resource - The certificate template for which to
     remove the IAM policy binding. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument certificate_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE_TEMPLATE
          ID of the Certificate Template or fully qualified identifier for the
          Certificate Template.

          To set the certificate_template attribute:
          + provide the argument certificate_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Certificate Template.

          To set the location attribute:
          + provide the argument certificate_template on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to remove the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Deleted principals have an additional deleted: prefix and a ?uid=UID
        suffix, where UID is a unique identifier for the principal. Example:
        deleted:user:test-user@example.com?uid=123456789012345678901.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        The role to remove the principal from.

OPTIONAL FLAGS
     At most one of these can be specified:

       --all
          Remove all bindings with this role and principal, irrespective of any
          conditions.

       --condition=[KEY=VALUE,...]
          The condition of the binding that you want to remove. When the
          condition is explicitly specified as None (--condition=None), a
          binding without a condition is removed. Otherwise, only a binding
          with a condition that exactly matches the specified condition
          (including the optional description) is removed. For more on
          conditions, refer to the conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the privateca/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/
```

### gcloud privateca templates replicate

Adapted (not in the official docs): in this help text, the `replicate` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CERTIFICATE_TEMPLATE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca templates replicate - replicate a certificate template to
        multiple locations

SYNOPSIS
    gcloud privateca templates replicate
        (CERTIFICATE_TEMPLATE : --location=LOCATION)
        (--all-locations | --target-locations=[LOCATION,...])
        [--continue-on-error] [--overwrite] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Replicate a certificate template to multiple locations.

EXAMPLES
    To replicate a certificate templates to all supported locations, run:

        $ gcloud privateca templates replicate CERTIFICATE_TEMPLATE_ID \
            --location=us-west1 --all-locations \
            --project=PROJECT_ID

    To replicate a certificate template to 'us-west2' and 'us-east1', run:

        $ gcloud privateca templates replicate CERTIFICATE_TEMPLATE_ID \
            --location=us-west1 --target-locations=us-west2,us-east1 \
            --project=PROJECT_ID

    To overwrite existing templates with the same resource ID in the target
    locations, use the --overwrite flag:

        $ gcloud privateca templates replicate CERTIFICATE_TEMPLATE_ID \
            --location=us-west1 --target-locations=us-west2,us-east1 \
            --overwrite \
            --project=PROJECT_ID

    To continue replicating templates in other locations in the event of a
    failure in one or more locations, use the --continue-on-error flag:

        $ gcloud privateca templates replicate CERTIFICATE_TEMPLATE_ID \
            --location=us-west1 --all-locations --continue-on-error \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CERTIFICATE TEMPLATE resource - The template to replicate. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument CERTIFICATE_TEMPLATE on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE_TEMPLATE
          ID of the CERTIFICATE_TEMPLATE or fully qualified identifier for the
          CERTIFICATE_TEMPLATE.

          To set the certificate template attribute:
          + provide the argument CERTIFICATE_TEMPLATE on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CERTIFICATE_TEMPLATE.

          To set the location attribute:
          + provide the argument CERTIFICATE_TEMPLATE on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

REQUIRED FLAGS
     Specify where the certificate template should be replicated.

     Exactly one of these must be specified:

       --all-locations
          Replicate this template to all supported locations.

       --target-locations=[LOCATION,...]
          Replicate this template to the given locations.

OPTIONAL FLAGS
     --continue-on-error
        Continue replicating the template to other locations even if an error
        is encountered. If this is set, an error in one location will be logged
        but will not prevent replication to other locations.

     --overwrite
        Overwrite any existing templates with the same name, if they exist.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud privateca templates set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca templates set-iam-policy - set the IAM policy for a
        certificate template

SYNOPSIS
    gcloud privateca templates set-iam-policy
        (CERTIFICATE_TEMPLATE : --location=LOCATION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given certificate template as defined in a JSON
    or YAML file.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Certificate Template resource - The certificate template for which to
     update the IAM policy. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument certificate_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE_TEMPLATE
          ID of the Certificate Template or fully qualified identifier for the
          Certificate Template.

          To set the certificate_template attribute:
          + provide the argument certificate_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Certificate Template.

          To set the location attribute:
          + provide the argument certificate_template on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the privateca/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud privateca templates get-iam-policy CERTIFICATE_TEMPLATE_ID \
    --location=us-west1 \
    --project=PROJECT_ID
```

### gcloud privateca templates update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`CERTIFICATE_TEMPLATE_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca templates update - update a certificate template

SYNOPSIS
    gcloud privateca templates update
        (CERTIFICATE_TEMPLATE : --location=LOCATION) [--copy-sans]
        [--copy-subject] [--description=DESCRIPTION]
        [--identity-cel-expression=IDENTITY_CEL_EXPRESSION]
        [--predefined-values-file=PREDEFINED_VALUES_FILE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--copy-all-requested-extensions
          | --copy-extensions-by-oid=[OBJECT_ID,...] | --drop-oid-extensions
          --copy-known-extensions=[KNOWN_EXTENSIONS,...]
          | --drop-known-extensions] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a certificate template.

EXAMPLES
    To update a template named "dns-restricted" with new default x509
    extensions:

        $ gcloud privateca templates update dns-restricted \
            --location=us-west1 \
            --predefined-values-file=x509_parameters.yaml \
            --project=PROJECT_ID

    To update a template named "dns-restricted" to allow requestors to specify
    subject:

        $ gcloud privateca templates update dns-restricted \
            --location=us-west1 --copy-subject \
            --project=PROJECT_ID

    To update a template named "dns-restricted" with allowed extension
    'base-key-usage' to allow requestors to specify additional x509 extension
    'extended-key-usage':

        $ gcloud privateca templates update dns-restricted \
            --location=us-west1 \
            --copy-known-extensions=base-key-usage,extended-key-usage \
            --project=PROJECT_ID

    To update a template named "mtls-restricted" with allowed OID '1.1' to
    allow requestors to specify alternative OIDS '2.2,3.3':

        $ gcloud privateca templates update mtls-restricted \
            --location=us-west1 --copy-extensions-by-oid=2.2,3.3 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CERTIFICATE TEMPLATE resource - The template to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument CERTIFICATE_TEMPLATE on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CERTIFICATE_TEMPLATE
          ID of the CERTIFICATE_TEMPLATE or fully qualified identifier for the
          CERTIFICATE_TEMPLATE.

          To set the certificate template attribute:
          + provide the argument CERTIFICATE_TEMPLATE on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CERTIFICATE_TEMPLATE.

          To set the location attribute:
          + provide the argument CERTIFICATE_TEMPLATE on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

FLAGS
     --copy-sans
        If this is specified, the Subject Alternative Name extension from the
        certificate request will be copied into the signed certificate. Specify
        --no-copy-sans to drop any caller-specified SANs in the certificate
        request.

     --copy-subject
        If this is specified, the Subject from the certificate request will be
        copied into the signed certificate. Specify --no-copy-subject to drop
        any caller-specified subjects from the certificate request.

     --description=DESCRIPTION
        A text description for the Certificate Template.

     --identity-cel-expression=IDENTITY_CEL_EXPRESSION
        A CEL expression that will be evaluated against the identity in the
        certificate before it is issued, and returns a boolean signifying
        whether the request should be allowed.

     --predefined-values-file=PREDEFINED_VALUES_FILE
        A YAML file describing any predefined X.509 values set by this
        template. The provided extensions will be copied over to any
        certificate requests that use this template, taking precedent over any
        allowed extensions in the certificate request. The format of this file
        should be a YAML representation of the X509Parameters message, which is
        defined here:
        https://cloud.google.com/certificate-authority-service/docs/reference/rest/v1/X509Parameters.
        Some examples can be found here:
        https://cloud.google.com/certificate-authority-service/docs/creating-certificate-template

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud privateca templates update CERTIFICATE_TEMPLATE_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud privateca templates update CERTIFICATE_TEMPLATE_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     Constraints on requested X.509 extensions.

     At most one of these can be specified:

       --copy-all-requested-extensions
          If this is set, all extensions, whether known or specified by OID,
          that are specified in the certificate request will be copied into the
          signed certificate.

       Or at least one of these can be specified:

         Specify exact x509 extensions to copy by OID or known extension.

         Constraints on unknown extensions by their OIDs.

         At most one of these can be specified:

           --copy-extensions-by-oid=[OBJECT_ID,...]
              If this is set, then extensions with the given OIDs will be
              copied from the certificate request into the signed certificate.

           --drop-oid-extensions
              If this is set, then all existing OID extensions will be removed
              from the template, prohibiting any extensions specified by OIDs
              to be specified by the requester.

         Constraints on known extensions.

         At most one of these can be specified:

           --copy-known-extensions=[KNOWN_EXTENSIONS,...]
              If this is set, then the given extensions will be copied from the
              certificate request into the signed certificate. KNOWN_EXTENSIONS
              must be one of: base-key-usage, extended-key-usage, ca-options,
              policy-ids, aia-ocsp-servers.

           --drop-known-extensions
              If this is set, then all known extensions will be removed from
              the template, prohibiting any known x509 extensions to be
              specified by the requester.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud privateca templates add-iam-policy-binding` | `CERTIFICATE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the Certificate Template or fully qualified identifier for the Certificate Template. |
| `gcloud privateca templates add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Certificate Template. |
| `gcloud privateca templates add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud privateca templates add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud privateca templates add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud privateca templates add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud privateca templates create` | `CERTIFICATE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the CERTIFICATE\_TEMPLATE or fully qualified identifier for the CERTIFICATE\_TEMPLATE. |
| `gcloud privateca templates create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CERTIFICATE\_TEMPLATE. |
| `gcloud privateca templates create` | `--copy-sans` | REQUIRED FLAGS | If this is specified, the Subject Alternative Name extension from the certificate request will be copied into the signed certificate. |
| `gcloud privateca templates create` | `--copy-subject` | REQUIRED FLAGS | If this is specified, the Subject from the certificate request will be copied into the signed certificate. |
| `gcloud privateca templates create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A text description for the Certificate Template. |
| `gcloud privateca templates create` | `--identity-cel-expression=IDENTITY_CEL_EXPRESSION` | OPTIONAL FLAGS | A CEL expression that will be evaluated against the identity in the certificate before it is issued, and returns a boolean signifying whether the request should be allowed. |
| `gcloud privateca templates create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud privateca templates create` | `--maximum-lifetime=MAXIMUM_LIFETIME` | OPTIONAL FLAGS | If this is set, then issued certificate's lifetime will be truncated to the value provided. |
| `gcloud privateca templates create` | `--predefined-values-file=PREDEFINED_VALUES_FILE` | OPTIONAL FLAGS | A YAML file describing any predefined X.509 values set by this template. |
| `gcloud privateca templates create` | `--copy-all-requested-extensions` | OPTIONAL FLAGS | If this is set, all extensions specified in the certificate request will be copied into the signed certificate. |
| `gcloud privateca templates create` | `--copy-extensions-by-oid=[OBJECT_ID,...]` | OPTIONAL FLAGS | If this is set, then extensions with the given OIDs will be copied from the certificate request into the signed certificate. |
| `gcloud privateca templates create` | `--copy-known-extensions=[KNOWN_EXTENSIONS,...]` | OPTIONAL FLAGS | If this is set, then the given extensions will be copied from the certificate request into the signed certificate. |
| `gcloud privateca templates delete` | `CERTIFICATE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the CERTIFICATE\_TEMPLATE or fully qualified identifier for the CERTIFICATE\_TEMPLATE. |
| `gcloud privateca templates delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CERTIFICATE\_TEMPLATE. |
| `gcloud privateca templates describe` | `CERTIFICATE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the Certificate Template or fully qualified identifier for the Certificate Template. |
| `gcloud privateca templates describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Certificate Template. |
| `gcloud privateca templates get-iam-policy` | `CERTIFICATE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the Certificate Template or fully qualified identifier for the Certificate Template. |
| `gcloud privateca templates get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Certificate Template. |
| `gcloud privateca templates get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud privateca templates get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud privateca templates get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud privateca templates get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud privateca templates list` | `--location=LOCATION` | FLAGS | The location you want to list the certificate templates for. Default: "-". |
| `gcloud privateca templates list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud privateca templates list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud privateca templates list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 100. |
| `gcloud privateca templates list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. Default: "name". |
| `gcloud privateca templates list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud privateca templates remove-iam-policy-binding` | `CERTIFICATE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the Certificate Template or fully qualified identifier for the Certificate Template. |
| `gcloud privateca templates remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Certificate Template. |
| `gcloud privateca templates remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud privateca templates remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud privateca templates remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud privateca templates remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud privateca templates remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud privateca templates replicate` | `CERTIFICATE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the CERTIFICATE\_TEMPLATE or fully qualified identifier for the CERTIFICATE\_TEMPLATE. |
| `gcloud privateca templates replicate` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CERTIFICATE\_TEMPLATE. |
| `gcloud privateca templates replicate` | `--all-locations` | REQUIRED FLAGS | Replicate this template to all supported locations. |
| `gcloud privateca templates replicate` | `--target-locations=[LOCATION,...]` | REQUIRED FLAGS | Replicate this template to the given locations. |
| `gcloud privateca templates replicate` | `--continue-on-error` | OPTIONAL FLAGS | Continue replicating the template to other locations even if an error is encountered. |
| `gcloud privateca templates replicate` | `--overwrite` | OPTIONAL FLAGS | Overwrite any existing templates with the same name, if they exist. |
| `gcloud privateca templates set-iam-policy` | `CERTIFICATE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the Certificate Template or fully qualified identifier for the Certificate Template. |
| `gcloud privateca templates set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Certificate Template. |
| `gcloud privateca templates set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud privateca templates update` | `CERTIFICATE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the CERTIFICATE\_TEMPLATE or fully qualified identifier for the CERTIFICATE\_TEMPLATE. |
| `gcloud privateca templates update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CERTIFICATE\_TEMPLATE. |
| `gcloud privateca templates update` | `--copy-sans` | FLAGS | If this is specified, the Subject Alternative Name extension from the certificate request will be copied into the signed certificate. |
| `gcloud privateca templates update` | `--copy-subject` | FLAGS | If this is specified, the Subject from the certificate request will be copied into the signed certificate. |
| `gcloud privateca templates update` | `--description=DESCRIPTION` | FLAGS | A text description for the Certificate Template. |
| `gcloud privateca templates update` | `--identity-cel-expression=IDENTITY_CEL_EXPRESSION` | FLAGS | A CEL expression that will be evaluated against the identity in the certificate before it is issued, and returns a boolean signifying whether the request should be allowed. |
| `gcloud privateca templates update` | `--predefined-values-file=PREDEFINED_VALUES_FILE` | FLAGS | A YAML file describing any predefined X.509 values set by this template. |
| `gcloud privateca templates update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud privateca templates update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud privateca templates update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud privateca templates update` | `--copy-all-requested-extensions` | FLAGS | If this is set, all extensions, whether known or specified by OID, that are specified in the certificate request will be copied into the signed certificate. |
| `gcloud privateca templates update` | `--copy-extensions-by-oid=[OBJECT_ID,...]` | FLAGS | If this is set, then extensions with the given OIDs will be copied from the certificate request into the signed certificate. |
| `gcloud privateca templates update` | `--drop-oid-extensions` | FLAGS | If this is set, then all existing OID extensions will be removed from the template, prohibiting any extensions specified by OIDs to be specified by the requester. |
| `gcloud privateca templates update` | `--copy-known-extensions=[KNOWN_EXTENSIONS,...]` | FLAGS | If this is set, then the given extensions will be copied from the certificate request into the signed certificate. |
| `gcloud privateca templates update` | `--drop-known-extensions` | FLAGS | If this is set, then all known extensions will be removed from the template, prohibiting any known x509 extensions to be specified by the requester. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`CERTIFICATE_TEMPLATE_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `replicate` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CERTIFICATE_TEMPLATE_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud privateca templates update` (added: `CERTIFICATE_TEMPLATE_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/privateca/templates (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
