---
source: https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/keys
---

# gcloud recaptcha keys

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud recaptcha keys add-ip-override

Adapted (not in the official docs): in this help text, the `add-ip-override` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha keys add-ip-override - add an IP override to a key

SYNOPSIS
    gcloud recaptcha keys add-ip-override KEY --ip=IP --override=OVERRIDE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IP override to a key.

EXAMPLES
        $ gcloud recaptcha keys add-ip-override test-key --ip=1.2.3.4 \
            --override=allow \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Key resource - The reCAPTCHA key to add the IP override to. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument key on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEY
          ID of the key or fully qualified identifier for the key.

          To set the key attribute:
          + provide the argument key on the command line.

REQUIRED FLAGS
     --ip=IP
        IP address to override for the key.

     --override=OVERRIDE
        If set to allow, the IP address/CIDR range will be allowlisted for the
        key. OVERRIDE must be one of: allow, override-type-unspecified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha keys add-ip-override
```

### gcloud recaptcha keys create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha keys create - create a Key

SYNOPSIS
    gcloud recaptcha keys create --display-name=DISPLAY_NAME
        (--express | --universal | [--android (--allow-all-package-names
          | --package-names=[PACKAGE_NAMES,...])
          : --support-non-google-app-store-distribution]
          | [--ios (--allow-all-bundle-ids | --bundle-ids=[BUNDLE_IDS,...])
          : --key-id=KEY_ID --private-key-file=PATH_TO_FILE --team-id=TEAM_ID]
          | [--web (--allow-all-domains | --domains=[DOMAINS,...])
          : --allow-amp-traffic --integration-type=INTEGRATION_TYPE
          --security-preference=SECURITY_PREFERENCE
          --testing-challenge=TESTING_CHALLENGE
          [--default-score-threshold=DEFAULT_SCORE_THRESHOLD
          : --action-score-thresholds=[ACTION_SCORE_THRESHOLDS,...]]])
        [--labels=[KEY=VALUE,...]] [--testing-score=TESTING_SCORE]
        [--waf-service=WAF_SERVICE : --waf-feature=WAF_FEATURE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a reCAPTCHA Key.

EXAMPLES
    To create a new reCAPTCHA key for websites showing no CAPTCHA challenge,
    run:

        $ gcloud recaptcha keys create --display-name=test-key-name --web \
            --allow-all-domains --integration-type=score \
            --project=PROJECT_ID

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        A human-readable name for the key. Typically a site or app name.

     Exactly one of these must be specified:

       Options for the creation of a site key for Express.

       --express
          Creates a Key configured for Express assessments.

       Options for the creation of a Universal site key.

       --universal
          Creates a Universal site key.

       Options for the creation of a site key for Android.

       --android
          Creates a Key configured for Android devices.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --support-non-google-app-store-distribution
          If set, this key can be used in an Android application that is
          available for download in app stores other than the Google Play
          Store.

          This setting allows your key to accept traffic from devices without
          Google Mobile Services (GMS) installed.

       Exactly one of these must be specified:

         --allow-all-package-names
            If set, package name enforcement will NOT be enabled on this key.

         --package-names=[PACKAGE_NAMES,...]
            Android package names of apps allowed to use the key.

            Example of a valid package name: 'com.companyname.appname'

       Options for the creation of a site key for iOS.

       --ios
          Creates a Key configured for iOS devices.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --allow-all-bundle-ids
            If set, bundle id enforcement will NOT be enabled on this key.

         --bundle-ids=[BUNDLE_IDS,...]
            iOS bundle ids of apps allowed to use the key.

            Example of a valid bundle id: 'com.companyname.productname.appname'

       Fields that are required to perform Apple-specific integrity checks
       (recommended for iOS keys).

       --key-id=KEY_ID
          The Apple developer key ID (10-character string).

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --private-key-file=PATH_TO_FILE
          File path to a private key (downloaded as a text file with a .p8 file
          extension) generated for your Apple Developer account. Ensure that
          DeviceCheck is enabled for the private key. Use a full or relative
          path to a local file containing the value of private_key_file.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --team-id=TEAM_ID
          The Apple team ID (10-character string) owning the provisioning
          profile used to build your application.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Options for the creation of a site key for web.

       --web
          Creates a Key configured for websites.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --allow-amp-traffic
          Whether this key can be used on AMP (Accelerated Mobile Pages)
          websites.

       --integration-type=INTEGRATION_TYPE
          Configures how reCAPTCHA will operate on your site. This only applies
          to 'web' platform. INTEGRATION_TYPE must be one of:

           checkbox
              Renders the classic "I'm not a robot" checkbox, and a captcha
              challenge for low scoring events

           invisible
              Does not display the "I'm not a robot" checkbox, but may show
              CAPTCHA challenges after risk analysis

           policy-based-challenge
              Conditionally displays a challenge based on the score

           score
              Shows no CAPTCHA challenge on the page

       --security-preference=SECURITY_PREFERENCE
          Represents the possible challenge frequency and difficulty
          configurations for a web key. usability: show fewer and easier
          challenges. balance: show balanced (in amount and difficulty)
          challenges. security: show more and harder challenges.

          SECURITY_PREFERENCE must be one of: balance,
          challenge-security-preference-unspecified, security, usability.

       --testing-challenge=TESTING_CHALLENGE
          For CHECKBOX and INVISIBLE Keys only, this option configures whether
          challenges will be issued for execute requests. TESTING_CHALLENGE
          must be one of:

           challenge
              Execute requests for this key will always return an unsolvable
              challenge consisting of a message about this testing key.

           nocaptcha
              Execute requests for this key will always return nocaptcha.

       Exactly one of these must be specified:

         --allow-all-domains
            If set, domain name enforcement will NOT be enabled on this key.

         --domains=[DOMAINS,...]
            Domains or subdomains of websites allowed to use the key. All
            subdomains of an allowed domain are automatically allowed. A valid
            domain requires a host and must not include any path, port, query
            or fragment.

            Examples of valid domains: 'example.com' 'subdomain.example.com'

       Configure if you want to use the POLICY_BASED_CHALLENGE option.

       --default-score-threshold=DEFAULT_SCORE_THRESHOLD
          The global threshold to be used for POLICY_BASED_CHALLENGE if no
          action specific one exists.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --action-score-thresholds=[ACTION_SCORE_THRESHOLDS,...]
          The action to score threshold used for POLICY_BASED_CHALLENGE. For
          example: --action-score-thresholds=login='{"scoreThreshold":
          "0.3"}',signup='{"scoreThreshold": "0.1"}' or
          --action-score-thresholds=file_path.(json|yaml).

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

               scoreThreshold
                  Sets scoreThreshold value.

          Shorthand Example:

              --action-score-thresholds=string={scoreThreshold=float}

          JSON Example:

              --action-score-thresholds='{"string": {"scoreThreshold": float}}'

          File Example:

              --action-score-thresholds=path_to_file.(yaml|json)

OPTIONAL FLAGS
     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --testing-score=TESTING_SCORE
        If set, all assessments for this key will return this score. Must be
        between 0 (likely not legitimate) and 1 (likely legitimate) inclusive.

     Options for the creation of a WAF-enabled key. For more information,
     please refer to
     https://cloud.google.com/recaptcha-enterprise/docs/integration-overview.

     --waf-service=WAF_SERVICE
        The WAF service provider to use. WAF_SERVICE must be one of:

         akamai
            Akamai

         ca
            Cloud Armor

         cloudflare
            Cloudflare

         fastly
            Fastly

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --waf-feature=WAF_FEATURE
        The WAF feature to use. For more information, see
        https://cloud.google.com/recaptcha-enterprise/docs/usecase#comparison_of_features.
        WAF_FEATURE must be one of:

         action-token
            Use reCAPTCHA action-tokens to protect user actions.

         challenge-page
            Redirects suspicious traffic to reCAPTCHA challenge page.

         express
            Assesses requests without tokens or frontend integration. This
            option is deprecated, use --express instead.

         session-token
            Use reCAPTCHA session-tokens to protect the whole user session on
            the site's domain.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha keys create
```

### gcloud recaptcha keys delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha keys delete - delete one or more reCAPTCHA Keys

SYNOPSIS
    gcloud recaptcha keys delete KEY [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete one or more reCAPTCHA Keys from a given cloud project.

EXAMPLES
    To delete a reCAPTCHA key, run:

        $ gcloud recaptcha keys delete test-key \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Key resource - The reCAPTCHA key to delete. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument key on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEY
          ID of the key or fully qualified identifier for the key.

          To set the key attribute:
          + provide the argument key on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha keys delete
```

### gcloud recaptcha keys describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha keys describe - describe reCAPTCHA Key

SYNOPSIS
    gcloud recaptcha keys describe KEY [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the details of a reCAPTCHA Key.

EXAMPLES
    To get details on a reCAPTCHA key, run:

        $ gcloud recaptcha keys describe test-key \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Key resource - The reCAPTCHA key to describe. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument key on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEY
          ID of the key or fully qualified identifier for the key.

          To set the key attribute:
          + provide the argument key on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha keys describe
```

### gcloud recaptcha keys list

```text
NAME
    gcloud recaptcha keys list - list reCAPTCHA Keys

SYNOPSIS
    gcloud recaptcha keys list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all of the reCAPTCHA Keys that exist in a given project.

EXAMPLES
    To list all the reCAPTCHA keys existing for your project, run:

        $ gcloud recaptcha keys list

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
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha keys list
```

### gcloud recaptcha keys list-ip-overrides

```text
NAME
    gcloud recaptcha keys list-ip-overrides - list IP overrides for a key

SYNOPSIS
    gcloud recaptcha keys list-ip-overrides KEY [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List IP overrides for a key.

EXAMPLES
        $ gcloud recaptcha keys list-ip-overrides test-key

POSITIONAL ARGUMENTS
     Key resource - The reCAPTCHA key for which to list the IP overrides. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument key on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEY
          ID of the key or fully qualified identifier for the key.

          To set the key attribute:
          + provide the argument key on the command line.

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
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha keys list-ip-overrides
```

### gcloud recaptcha keys migrate

Adapted (not in the official docs): in this help text, the `migrate` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha keys migrate - migrate a key to reCAPTCHA Enterprise

SYNOPSIS
    gcloud recaptcha keys migrate KEY [--skip-billing-check]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Migrate a key from reCAPTCHA to reCAPTCHA Enterprise.

EXAMPLES
    To migrate a key from reCAPTCHA to reCAPTCHA Enterprise, run:

        $ gcloud recaptcha keys migrate test-key \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Key resource - The reCAPTCHA key to migrate. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument key on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEY
          ID of the key or fully qualified identifier for the key.

          To set the key attribute:
          + provide the argument key on the command line.

FLAGS
     --skip-billing-check
        If true, skips the billing check. If your usage of reCAPTCHA is under
        the free quota, you can safely skip the billing check.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha keys migrate
```

### gcloud recaptcha keys remove-ip-override

Adapted (not in the official docs): in this help text, the `remove-ip-override` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha keys remove-ip-override - remove an IP override from a key

SYNOPSIS
    gcloud recaptcha keys remove-ip-override KEY --ip=IP --override=OVERRIDE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IP override from a key.

EXAMPLES
        $ gcloud recaptcha keys remove-ip-override test-key --ip=1.2.3.4 \
            --override=allow \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Key resource - The reCAPTCHA key from which to remove the IP override.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument key on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEY
          ID of the key or fully qualified identifier for the key.

          To set the key attribute:
          + provide the argument key on the command line.

REQUIRED FLAGS
     --ip=IP
        IP address to override for the key.

     --override=OVERRIDE
        If set to allow, the IP address/CIDR range will be removed from the
        allowlisted IPs. OVERRIDE must be one of: allow,
        override-type-unspecified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha keys remove-ip-override
```

### gcloud recaptcha keys update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud recaptcha keys update - update a Key

SYNOPSIS
    gcloud recaptcha keys update KEY [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]]
        [--express | --universal | --android (--allow-all-package-names
          | --package-names=[PACKAGE_NAMES,...])
          | [--ios : --allow-all-bundle-ids | --bundle-ids=[BUNDLE_IDS,...]
          --key-id=KEY_ID --private-key-file=PATH_TO_FILE --team-id=TEAM_ID]
          | [--web : --allow-amp-traffic
          --security-preference=SECURITY_PREFERENCE
          --action-score-thresholds=[ACTION_SCORE_THRESHOLDS,...]
          --default-score-threshold=DEFAULT_SCORE_THRESHOLD --allow-all-domains
          | --domains=[DOMAINS,...]]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a reCAPTCHA Key.

EXAMPLES
    To update the information of a reCAPTCHA key, run:

        $ gcloud recaptcha keys update test-key --labels="foo=bar" --web \
            --domains=test.com.mx \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Key resource - The reCAPTCHA Key to update. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument key on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEY
          ID of the key or fully qualified identifier for the key.

          To set the key attribute:
          + provide the argument key on the command line.

FLAGS
     --display-name=DISPLAY_NAME
        A human-readable name for the key. Typically a site or app name.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

     At most one of these can be specified:

       Options for an Express site key.

       --express
          Configures the Key for Express assessments.

       Options for a Universal site key.

       --universal
          Configures the Key as Universal.

       Options for an Android site key.

       --android
          Configures the Key for Android devices.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --allow-all-package-names
            If set, package name enforcement will NOT be enabled on this key.

         --package-names=[PACKAGE_NAMES,...]
            Android package names of apps allowed to use the key.

            Example of a valid package name: 'com.companyname.appname'

       Options for an iOS site key.

       --ios
          Configures the Key for iOS devices.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       At most one of these can be specified:

         --allow-all-bundle-ids
            If set, bundle id enforcement will NOT be enabled on this key.

         --bundle-ids=[BUNDLE_IDS,...]
            iOS bundle ids of apps allowed to use the key.

            Example of a valid bundle id: 'com.companyname.productname.appname'

       Fields that are required to perform Apple-specific integrity checks
       (recommended for iOS keys).

       --key-id=KEY_ID
          The Apple developer key ID (10-character string).

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --private-key-file=PATH_TO_FILE
          File path to a private key (downloaded as a text file with a .p8 file
          extension) generated for your Apple Developer account. Ensure that
          DeviceCheck is enabled for the private key. Use a full or relative
          path to a local file containing the value of private_key_file.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --team-id=TEAM_ID
          The Apple team ID (10-character string) owning the provisioning
          profile used to build your application.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Options for a web site key.

       --web
          Configures the Key for websites.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --allow-amp-traffic
          Whether this key can be used on AMP (Accelerated Mobile Pages)
          websites.

       --security-preference=SECURITY_PREFERENCE
          Represents the possible challenge frequency and difficulty
          configurations for a web key. usability: show fewer and easier
          challenges. balance: show balanced (in amount and difficulty)
          challenges. security: show more and harder challenges.

          SECURITY_PREFERENCE must be one of: balance,
          challenge-security-preference-unspecified, security, usability.

       Configure if you want to use the POLICY_BASED_CHALLENGE option.

       --action-score-thresholds=[ACTION_SCORE_THRESHOLDS,...]
          The action to score threshold used for POLICY_BASED_CHALLENGE. For
          example: --action-score-thresholds=login='{"scoreThreshold":
          "0.3"}',signup='{"scoreThreshold": "0.1"}' or
          --action-score-thresholds=file_path.(json|yaml).

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

               scoreThreshold
                  Sets scoreThreshold value.

          Shorthand Example:

              --action-score-thresholds=string={scoreThreshold=float}

          JSON Example:

              --action-score-thresholds='{"string": {"scoreThreshold": float}}'

          File Example:

              --action-score-thresholds=path_to_file.(yaml|json)

       --default-score-threshold=DEFAULT_SCORE_THRESHOLD
          The global threshold to be used for POLICY_BASED_CHALLENGE if no
          action specific one exists.

       At most one of these can be specified:

         --allow-all-domains
            If set, domain name enforcement will NOT be enabled on this key.

         --domains=[DOMAINS,...]
            Domains or subdomains of websites allowed to use the key. All
            subdomains of an allowed domain are automatically allowed. A valid
            domain requires a host and must not include any path, port, query
            or fragment.

            Examples of valid domains: 'example.com' 'subdomain.example.com'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the recaptchaenterprise/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/recaptcha-enterprise/

NOTES
    This variant is also available:

        $ gcloud alpha recaptcha keys update
```

### gcloud alpha recaptcha keys add-ip-override

```text
NAME
    gcloud alpha recaptcha keys add-ip-override - add an IP override to a key

SYNOPSIS
    gcloud alpha recaptcha keys add-ip-override KEY --ip=IP --override=OVERRIDE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha keys create

```text
NAME
    gcloud alpha recaptcha keys create - create a Key

SYNOPSIS
    gcloud alpha recaptcha keys create --display-name=DISPLAY_NAME
        (--express | --universal | [--android (--allow-all-package-names
          | --package-names=[PACKAGE_NAMES,...])
          : --support-non-google-app-store-distribution]
          | [--ios (--allow-all-bundle-ids | --bundle-ids=[BUNDLE_IDS,...])
          : --key-id=KEY_ID --private-key-file=PATH_TO_FILE --team-id=TEAM_ID]
          | [--web (--allow-all-domains | --domains=[DOMAINS,...])
          : --allow-amp-traffic --integration-type=INTEGRATION_TYPE
          --security-preference=SECURITY_PREFERENCE
          --testing-challenge=TESTING_CHALLENGE
          [--default-score-threshold=DEFAULT_SCORE_THRESHOLD
          : --action-score-thresholds=[ACTION_SCORE_THRESHOLDS,...]]])
        [--labels=[KEY=VALUE,...]] [--testing-score=TESTING_SCORE]
        [--waf-service=WAF_SERVICE : --waf-feature=WAF_FEATURE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha keys delete

```text
NAME
    gcloud alpha recaptcha keys delete - delete one or more reCAPTCHA Keys

SYNOPSIS
    gcloud alpha recaptcha keys delete KEY [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha keys describe

```text
NAME
    gcloud alpha recaptcha keys describe - describe reCAPTCHA Key

SYNOPSIS
    gcloud alpha recaptcha keys describe KEY [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha keys list

```text
NAME
    gcloud alpha recaptcha keys list - list reCAPTCHA Keys

SYNOPSIS
    gcloud alpha recaptcha keys list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha keys list-ip-overrides

```text
NAME
    gcloud alpha recaptcha keys list-ip-overrides - list IP overrides for a key

SYNOPSIS
    gcloud alpha recaptcha keys list-ip-overrides KEY [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha keys migrate

```text
NAME
    gcloud alpha recaptcha keys migrate - migrate a key to reCAPTCHA Enterprise

SYNOPSIS
    gcloud alpha recaptcha keys migrate KEY [--skip-billing-check]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha keys remove-ip-override

```text
NAME
    gcloud alpha recaptcha keys remove-ip-override - remove an IP override from
        a key

SYNOPSIS
    gcloud alpha recaptcha keys remove-ip-override KEY --ip=IP
        --override=OVERRIDE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha recaptcha keys update

```text
NAME
    gcloud alpha recaptcha keys update - update a Key

SYNOPSIS
    gcloud alpha recaptcha keys update KEY [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]]
        [--express | --universal | --android (--allow-all-package-names
          | --package-names=[PACKAGE_NAMES,...])
          | [--ios : --allow-all-bundle-ids | --bundle-ids=[BUNDLE_IDS,...]
          --key-id=KEY_ID --private-key-file=PATH_TO_FILE --team-id=TEAM_ID]
          | [--web : --allow-amp-traffic
          --security-preference=SECURITY_PREFERENCE
          --action-score-thresholds=[ACTION_SCORE_THRESHOLDS,...]
          --default-score-threshold=DEFAULT_SCORE_THRESHOLD --allow-all-domains
          | --domains=[DOMAINS,...]]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud recaptcha keys add-ip-override` | `KEY` | POSITIONAL ARGUMENTS | ID of the key or fully qualified identifier for the key. |
| `gcloud recaptcha keys add-ip-override` | `--ip=IP` | REQUIRED FLAGS | IP address to override for the key. |
| `gcloud recaptcha keys add-ip-override` | `--override=OVERRIDE` | REQUIRED FLAGS | If set to allow, the IP address/CIDR range will be allowlisted for the key. |
| `gcloud recaptcha keys create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | A human-readable name for the key. |
| `gcloud recaptcha keys create` | `--express` | REQUIRED FLAGS | Creates a Key configured for Express assessments. |
| `gcloud recaptcha keys create` | `--universal` | REQUIRED FLAGS | Creates a Universal site key. |
| `gcloud recaptcha keys create` | `--android` | REQUIRED FLAGS | Creates a Key configured for Android devices. |
| `gcloud recaptcha keys create` | `--support-non-google-app-store-distribution` | REQUIRED FLAGS | If set, this key can be used in an Android application that is available for download in app stores other than the Google Play Store. |
| `gcloud recaptcha keys create` | `--allow-all-package-names` | REQUIRED FLAGS | If set, package name enforcement will NOT be enabled on this key. |
| `gcloud recaptcha keys create` | `--package-names=[PACKAGE_NAMES,...]` | REQUIRED FLAGS | Android package names of apps allowed to use the key. |
| `gcloud recaptcha keys create` | `--ios` | REQUIRED FLAGS | Creates a Key configured for iOS devices. |
| `gcloud recaptcha keys create` | `--allow-all-bundle-ids` | REQUIRED FLAGS | If set, bundle id enforcement will NOT be enabled on this key. |
| `gcloud recaptcha keys create` | `--bundle-ids=[BUNDLE_IDS,...]` | REQUIRED FLAGS | iOS bundle ids of apps allowed to use the key. |
| `gcloud recaptcha keys create` | `--key-id=KEY_ID` | REQUIRED FLAGS | The Apple developer key ID (10-character string). |
| `gcloud recaptcha keys create` | `--private-key-file=PATH_TO_FILE` | REQUIRED FLAGS | File path to a private key (downloaded as a text file with a .p8 file extension) generated for your Apple Developer account. |
| `gcloud recaptcha keys create` | `--team-id=TEAM_ID` | REQUIRED FLAGS | The Apple team ID (10-character string) owning the provisioning profile used to build your application. |
| `gcloud recaptcha keys create` | `--web` | REQUIRED FLAGS | Creates a Key configured for websites. |
| `gcloud recaptcha keys create` | `--allow-amp-traffic` | REQUIRED FLAGS | Whether this key can be used on AMP (Accelerated Mobile Pages) websites. |
| `gcloud recaptcha keys create` | `--integration-type=INTEGRATION_TYPE` | REQUIRED FLAGS | Configures how reCAPTCHA will operate on your site. |
| `gcloud recaptcha keys create` | `--security-preference=SECURITY_PREFERENCE` | REQUIRED FLAGS | Represents the possible challenge frequency and difficulty configurations for a web key. usability: show fewer and easier challenges. balance: show balanced (in amount and difficulty) challenges. security: show more and harder challenges. |
| `gcloud recaptcha keys create` | `--testing-challenge=TESTING_CHALLENGE` | REQUIRED FLAGS | For CHECKBOX and INVISIBLE Keys only, this option configures whether challenges will be issued for execute requests. |
| `gcloud recaptcha keys create` | `--allow-all-domains` | REQUIRED FLAGS | If set, domain name enforcement will NOT be enabled on this key. |
| `gcloud recaptcha keys create` | `--domains=[DOMAINS,...]` | REQUIRED FLAGS | Domains or subdomains of websites allowed to use the key. |
| `gcloud recaptcha keys create` | `--default-score-threshold=DEFAULT_SCORE_THRESHOLD` | REQUIRED FLAGS | The global threshold to be used for POLICY\_BASED\_CHALLENGE if no action specific one exists. |
| `gcloud recaptcha keys create` | `--action-score-thresholds=[ACTION_SCORE_THRESHOLDS,...]` | REQUIRED FLAGS | The action to score threshold used for POLICY\_BASED\_CHALLENGE. |
| `gcloud recaptcha keys create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud recaptcha keys create` | `--testing-score=TESTING_SCORE` | OPTIONAL FLAGS | If set, all assessments for this key will return this score. |
| `gcloud recaptcha keys create` | `--waf-service=WAF_SERVICE` | OPTIONAL FLAGS | The WAF service provider to use. |
| `gcloud recaptcha keys create` | `--waf-feature=WAF_FEATURE` | OPTIONAL FLAGS | The WAF feature to use. |
| `gcloud recaptcha keys delete` | `KEY` | POSITIONAL ARGUMENTS | ID of the key or fully qualified identifier for the key. |
| `gcloud recaptcha keys describe` | `KEY` | POSITIONAL ARGUMENTS | ID of the key or fully qualified identifier for the key. |
| `gcloud recaptcha keys list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud recaptcha keys list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud recaptcha keys list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud recaptcha keys list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud recaptcha keys list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud recaptcha keys list-ip-overrides` | `KEY` | POSITIONAL ARGUMENTS | ID of the key or fully qualified identifier for the key. |
| `gcloud recaptcha keys list-ip-overrides` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud recaptcha keys list-ip-overrides` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud recaptcha keys list-ip-overrides` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud recaptcha keys list-ip-overrides` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud recaptcha keys migrate` | `KEY` | POSITIONAL ARGUMENTS | ID of the key or fully qualified identifier for the key. |
| `gcloud recaptcha keys migrate` | `--skip-billing-check` | FLAGS | If true, skips the billing check. |
| `gcloud recaptcha keys remove-ip-override` | `KEY` | POSITIONAL ARGUMENTS | ID of the key or fully qualified identifier for the key. |
| `gcloud recaptcha keys remove-ip-override` | `--ip=IP` | REQUIRED FLAGS | IP address to override for the key. |
| `gcloud recaptcha keys remove-ip-override` | `--override=OVERRIDE` | REQUIRED FLAGS | If set to allow, the IP address/CIDR range will be removed from the allowlisted IPs. |
| `gcloud recaptcha keys update` | `KEY` | POSITIONAL ARGUMENTS | ID of the key or fully qualified identifier for the key. |
| `gcloud recaptcha keys update` | `--display-name=DISPLAY_NAME` | FLAGS | A human-readable name for the key. |
| `gcloud recaptcha keys update` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud recaptcha keys update` | `--express` | FLAGS | Configures the Key for Express assessments. |
| `gcloud recaptcha keys update` | `--universal` | FLAGS | Configures the Key as Universal. |
| `gcloud recaptcha keys update` | `--android` | FLAGS | Configures the Key for Android devices. |
| `gcloud recaptcha keys update` | `--allow-all-package-names` | FLAGS | If set, package name enforcement will NOT be enabled on this key. |
| `gcloud recaptcha keys update` | `--package-names=[PACKAGE_NAMES,...]` | FLAGS | Android package names of apps allowed to use the key. |
| `gcloud recaptcha keys update` | `--ios` | FLAGS | Configures the Key for iOS devices. |
| `gcloud recaptcha keys update` | `--allow-all-bundle-ids` | FLAGS | If set, bundle id enforcement will NOT be enabled on this key. |
| `gcloud recaptcha keys update` | `--bundle-ids=[BUNDLE_IDS,...]` | FLAGS | iOS bundle ids of apps allowed to use the key. |
| `gcloud recaptcha keys update` | `--key-id=KEY_ID` | FLAGS | The Apple developer key ID (10-character string). |
| `gcloud recaptcha keys update` | `--private-key-file=PATH_TO_FILE` | FLAGS | File path to a private key (downloaded as a text file with a .p8 file extension) generated for your Apple Developer account. |
| `gcloud recaptcha keys update` | `--team-id=TEAM_ID` | FLAGS | The Apple team ID (10-character string) owning the provisioning profile used to build your application. |
| `gcloud recaptcha keys update` | `--web` | FLAGS | Configures the Key for websites. |
| `gcloud recaptcha keys update` | `--allow-amp-traffic` | FLAGS | Whether this key can be used on AMP (Accelerated Mobile Pages) websites. |
| `gcloud recaptcha keys update` | `--security-preference=SECURITY_PREFERENCE` | FLAGS | Represents the possible challenge frequency and difficulty configurations for a web key. usability: show fewer and easier challenges. balance: show balanced (in amount and difficulty) challenges. security: show more and harder challenges. |
| `gcloud recaptcha keys update` | `--action-score-thresholds=[ACTION_SCORE_THRESHOLDS,...]` | FLAGS | The action to score threshold used for POLICY\_BASED\_CHALLENGE. |
| `gcloud recaptcha keys update` | `--default-score-threshold=DEFAULT_SCORE_THRESHOLD` | FLAGS | The global threshold to be used for POLICY\_BASED\_CHALLENGE if no action specific one exists. |
| `gcloud recaptcha keys update` | `--allow-all-domains` | FLAGS | If set, domain name enforcement will NOT be enabled on this key. |
| `gcloud recaptcha keys update` | `--domains=[DOMAINS,...]` | FLAGS | Domains or subdomains of websites allowed to use the key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-ip-override` / `create` / `delete` / `migrate` / `remove-ip-override` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/keys (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
