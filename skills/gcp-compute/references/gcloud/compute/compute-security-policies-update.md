---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/security-policies/update
---

# gcloud compute security-policies update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute security-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute security-policies update - update a Compute Engine security
        policy

SYNOPSIS
    gcloud compute security-policies update NAME [--description=DESCRIPTION]
        [--enable-layer7-ddos-defense]
        [--json-custom-content-types=[CONTENT_TYPE,...]]
        [--json-parsing=JSON_PARSING]
        [--layer7-ddos-defense-rule-visibility=VISIBILITY_TYPE]
        [--log-level=LOG_LEVEL]
        [--network-ddos-protection=NETWORK_DDOS_PROTECTION]
        [--recaptcha-redirect-site-key=RECAPTCHA_REDIRECT_SITE_KEY]
        [--user-ip-request-headers=[USER_IP_REQUEST_HEADER,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute security-policies update is used to update security
    policies.

EXAMPLES
    To update the description run this:

        $ gcloud compute security-policies update SECURITY_POLICY \
            --description='new description' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the security policy to update.

FLAGS
     --description=DESCRIPTION
        An optional, textual description for the security policy.

     --enable-layer7-ddos-defense
        Whether to enable Cloud Armor Layer 7 DDoS Defense Adaptive Protection.

     --json-custom-content-types=[CONTENT_TYPE,...]
        Comma-separated list of custom HTTP Content-Type header values for
        which Cloud Armor applies JSON parsing to request bodies when
        evaluating preconfigured Web Application Firewall (WAF) rules. When
        configuring a Content-Type header value, specify only the media
        type/subtype (for example, application/vnd.api+json or
        application/graphql+json) and exclude any parameters (such as ;
        charset=utf-8). Only applicable when JSON parsing is enabled, such as
        with --json-parsing=STANDARD.

     --json-parsing=JSON_PARSING
        The JSON parsing behavior for this rule. Must be one of the following
        values: [DISABLED, STANDARD, STANDARD_WITH_GRAPHQL]. JSON_PARSING must
        be one of: DISABLED, STANDARD, STANDARD_WITH_GRAPHQL.

     --layer7-ddos-defense-rule-visibility=VISIBILITY_TYPE
        The visibility type indicates whether the rules are opaque or
        transparent. VISIBILITY_TYPE must be one of: STANDARD, PREMIUM.

     --log-level=LOG_LEVEL
        The level of detail to display for WAF logging. LOG_LEVEL must be one
        of: NORMAL, VERBOSE.

     --network-ddos-protection=NETWORK_DDOS_PROTECTION
        The DDoS protection level for network load balancing and instances with
        external IPs. NETWORK_DDOS_PROTECTION must be one of: STANDARD,
        ADVANCED, ADVANCED_PREVIEW.

     --recaptcha-redirect-site-key=RECAPTCHA_REDIRECT_SITE_KEY
        The reCAPTCHA site key to be used for rules using the redirect action
        and the google-recaptcha redirect type under the security policy.

     --user-ip-request-headers=[USER_IP_REQUEST_HEADER,...]
        A comma-separated list of request header names to use for resolving the
        caller's user IP address.

     At most one of these can be specified:

       --global
          If set, the security policy is global.

       --region=REGION
          Region of the security policy to update. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute security-policies update

        $ gcloud beta compute security-policies update
```

### gcloud beta compute security-policies update

```text
NAME
    gcloud beta compute security-policies update - update a Compute Engine
        security policy

SYNOPSIS
    gcloud beta compute security-policies update NAME
        [--description=DESCRIPTION] [--enable-layer7-ddos-defense]
        [--json-custom-content-types=[CONTENT_TYPE,...]]
        [--json-parsing=JSON_PARSING]
        [--layer7-ddos-defense-auto-deploy-confidence-threshold=LAYER7_DDOS_DEFENSE_AUTO_DEPLOY_CONFIDENCE_THRESHOLD]
        [--layer7-ddos-defense-auto-deploy-expiration-sec=LAYER7_DDOS_DEFENSE_AUTO_DEPLOY_EXPIRATION_SEC]
        [--layer7-ddos-defense-auto-deploy-impacted-baseline-threshold=LAYER7_DDOS_DEFENSE_AUTO_DEPLOY_IMPACTED_BASELINE_THRESHOLD]
        [--layer7-ddos-defense-auto-deploy-load-threshold=LAYER7_DDOS_DEFENSE_AUTO_DEPLOY_LOAD_THRESHOLD]
        [--layer7-ddos-defense-rule-visibility=VISIBILITY_TYPE]
        [--log-level=LOG_LEVEL]
        [--network-ddos-adaptive-protection=NETWORK_DDOS_ADAPTIVE_PROTECTION]
        [--network-ddos-protection=NETWORK_DDOS_PROTECTION]
        [--recaptcha-redirect-site-key=RECAPTCHA_REDIRECT_SITE_KEY]
        [--request-body-inspection-size=REQUEST_BODY_INSPECTION_SIZE]
        [--user-ip-request-headers=[USER_IP_REQUEST_HEADER,...]]
        [--clear-network-ddos-impacted-baseline-threshold
          | --network-ddos-impacted-baseline-threshold=NETWORK_DDOS_IMPACTED_BASELINE_THRESHOLD]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute security-policies update

```text
NAME
    gcloud alpha compute security-policies update - update a Compute Engine
        security policy

SYNOPSIS
    gcloud alpha compute security-policies update NAME
        [--ddos-protection=DDOS_PROTECTION] [--description=DESCRIPTION]
        [--enable-layer7-ddos-defense] [--enable-ml]
        [--json-custom-content-types=[CONTENT_TYPE,...]]
        [--json-parsing=JSON_PARSING]
        [--layer7-ddos-defense-auto-deploy-confidence-threshold=LAYER7_DDOS_DEFENSE_AUTO_DEPLOY_CONFIDENCE_THRESHOLD]
        [--layer7-ddos-defense-auto-deploy-expiration-sec=LAYER7_DDOS_DEFENSE_AUTO_DEPLOY_EXPIRATION_SEC]
        [--layer7-ddos-defense-auto-deploy-impacted-baseline-threshold=LAYER7_DDOS_DEFENSE_AUTO_DEPLOY_IMPACTED_BASELINE_THRESHOLD]
        [--layer7-ddos-defense-auto-deploy-load-threshold=LAYER7_DDOS_DEFENSE_AUTO_DEPLOY_LOAD_THRESHOLD]
        [--layer7-ddos-defense-rule-visibility=VISIBILITY_TYPE]
        [--log-level=LOG_LEVEL]
        [--network-ddos-adaptive-protection=NETWORK_DDOS_ADAPTIVE_PROTECTION]
        [--network-ddos-protection=NETWORK_DDOS_PROTECTION]
        [--recaptcha-redirect-site-key=RECAPTCHA_REDIRECT_SITE_KEY]
        [--request-body-inspection-size=REQUEST_BODY_INSPECTION_SIZE]
        [--user-ip-request-headers=[USER_IP_REQUEST_HEADER,...]]
        [--clear-network-ddos-impacted-baseline-threshold
          | --network-ddos-impacted-baseline-threshold=NETWORK_DDOS_IMPACTED_BASELINE_THRESHOLD]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute security-policies update` | `NAME` | POSITIONAL ARGUMENTS | Name of the security policy to update. |
| `gcloud compute security-policies update` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the security policy. |
| `gcloud compute security-policies update` | `--enable-layer7-ddos-defense` | FLAGS | Whether to enable Cloud Armor Layer 7 DDoS Defense Adaptive Protection. |
| `gcloud compute security-policies update` | `--json-custom-content-types=[CONTENT_TYPE,...]` | FLAGS | Comma-separated list of custom HTTP Content-Type header values for which Cloud Armor applies JSON parsing to request bodies when evaluating preconfigured Web Application Firewall (WAF) rules. |
| `gcloud compute security-policies update` | `--json-parsing=JSON_PARSING` | FLAGS | The JSON parsing behavior for this rule. |
| `gcloud compute security-policies update` | `--layer7-ddos-defense-rule-visibility=VISIBILITY_TYPE` | FLAGS | The visibility type indicates whether the rules are opaque or transparent. |
| `gcloud compute security-policies update` | `--log-level=LOG_LEVEL` | FLAGS | The level of detail to display for WAF logging. |
| `gcloud compute security-policies update` | `--network-ddos-protection=NETWORK_DDOS_PROTECTION` | FLAGS | The DDoS protection level for network load balancing and instances with external IPs. |
| `gcloud compute security-policies update` | `--recaptcha-redirect-site-key=RECAPTCHA_REDIRECT_SITE_KEY` | FLAGS | The reCAPTCHA site key to be used for rules using the redirect action and the google-recaptcha redirect type under the security policy. |
| `gcloud compute security-policies update` | `--user-ip-request-headers=[USER_IP_REQUEST_HEADER,...]` | FLAGS | A comma-separated list of request header names to use for resolving the caller's user IP address. |
| `gcloud compute security-policies update` | `--global` | FLAGS | If set, the security policy is global. |
| `gcloud compute security-policies update` | `--region=REGION` | FLAGS | Region of the security policy to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/security-policies/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
