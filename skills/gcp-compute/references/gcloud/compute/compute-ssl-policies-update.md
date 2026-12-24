---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssl-policies/update
---

# gcloud compute ssl-policies update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute ssl-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SSL_POLICY_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute ssl-policies update - update a Compute Engine SSL policy

SYNOPSIS
    gcloud compute ssl-policies update SSL_POLICY
        [--custom-features=[CUSTOM_FEATURES,...]]
        [--min-tls-version=MIN_TLS_VERSION]
        [--post-quantum-key-exchange=POST_QUANTUM_KEY_EXCHANGE]
        [--profile=PROFILE] [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute ssl-policies update is used to update SSL policies.

    An SSL policy specifies the server-side support for SSL features. An SSL
    policy can be attached to a TargetHttpsProxy or a TargetSslProxy. This
    affects connections between clients and the load balancer. SSL policies do
    not affect the connection between the load balancers and the backends. SSL
    policies are used by Application Load Balancers and proxy Network Load
    Balancers.

EXAMPLES
    To update an SSL policy named SSL_POLICY_ID to use the CUSTOM profile with
    specific custom cipher suites, run:

        $ gcloud compute ssl-policies update SSL_POLICY_ID \
            --profile=CUSTOM \
            --custom-features=TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384,TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SSL_POLICY
        Name of the existing Compute Engine SSL policy to update. This string
        identifier must match an existing SSL policy in the project to apply
        in-place updates (such as changing the minimum TLS version, profile, or
        custom cipher suites) without deleting and recreating the resource.

FLAGS
     --custom-features=[CUSTOM_FEATURES,...]
        Comma-separated list of custom SSL/TLS cryptographic features to enable
        for the policy (for example,
        TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384,TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384),
        required when the profile being used is CUSTOM.

        The list of all supported custom features can be obtained using:

            gcloud compute ssl-policies list-available-features

     --min-tls-version=MIN_TLS_VERSION
        Minimum TLS version. MIN_TLS_VERSION must be one of:

         1.0
            TLS 1.0.
         1.1
            TLS 1.1.
         1.2
            TLS 1.2.
         1.3
            TLS 1.3.

     --post-quantum-key-exchange=POST_QUANTUM_KEY_EXCHANGE
        Whether to use post-quantum key exchange. POST_QUANTUM_KEY_EXCHANGE
        must be one of:

         DEFAULT
            Post-quantum key exchange is disabled until it becomes enabled by
            default on load balancers.
         DEFERRED
            Post-quantum key exchange with clients is temporarily disabled.
         ENABLED
            Post-quantum key exchange is enabled.

     --profile=PROFILE
        SSL policy profile. Changing profile from CUSTOM to
        COMPATIBLE|MODERN|RESTRICTED|FIPS_202205 will clear the custom-features
        field. PROFILE must be one of:

         COMPATIBLE
            Compatible profile. Allows the broadest set of clients, even those
            which support only out-of-date SSL features, to negotiate SSL with
            the load balancer.
         CUSTOM
            Custom profile. Allows customization by selecting only the features
            which are required. The list of all available features can be
            obtained using:

                gcloud compute ssl-policies list-available-features

         FIPS_202205
            FIPS_202205 profile. Supports a reduced set of SSL features,
            intended to meet stricter compliance requirements.
         MODERN
            Modern profile. Supports a wide set of SSL features, allowing
            modern clients to negotiate SSL.
         RESTRICTED
            Restricted profile. Supports a reduced set of SSL features,
            intended to meet stricter compliance requirements.

     At most one of these can be specified:

       --global
          If set, the SSL policy is global.

       --region=REGION
          Region of the SSL policy to patch. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute ssl-policies update

        $ gcloud beta compute ssl-policies update
```

### gcloud beta compute ssl-policies update

```text
NAME
    gcloud beta compute ssl-policies update - update a Compute Engine SSL
        policy

SYNOPSIS
    gcloud beta compute ssl-policies update SSL_POLICY
        [--custom-features=[CUSTOM_FEATURES,...]]
        [--min-tls-version=MIN_TLS_VERSION]
        [--post-quantum-key-exchange=POST_QUANTUM_KEY_EXCHANGE]
        [--profile=PROFILE] [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute ssl-policies update

```text
NAME
    gcloud alpha compute ssl-policies update - update a Compute Engine SSL
        policy

SYNOPSIS
    gcloud alpha compute ssl-policies update SSL_POLICY
        [--custom-features=[CUSTOM_FEATURES,...]]
        [--min-tls-version=MIN_TLS_VERSION]
        [--post-quantum-key-exchange=POST_QUANTUM_KEY_EXCHANGE]
        [--profile=PROFILE] [--tls-mode=TLS_MODE]
        [--tls-settings-subject-alt-names=[SUBJECT_ALT_NAME,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute ssl-policies update` | `SSL_POLICY` | POSITIONAL ARGUMENTS | Name of the existing Compute Engine SSL policy to update. |
| `gcloud compute ssl-policies update` | `--custom-features=[CUSTOM_FEATURES,...]` | FLAGS | Comma-separated list of custom SSL/TLS cryptographic features to enable for the policy (for example, TLS\_ECDHE\_ECDSA\_WITH\_AES\_256\_GCM\_SHA384,TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384), required when the profile being used is CUSTOM. |
| `gcloud compute ssl-policies update` | `--min-tls-version=MIN_TLS_VERSION` | FLAGS | Minimum TLS version. |
| `gcloud compute ssl-policies update` | `--post-quantum-key-exchange=POST_QUANTUM_KEY_EXCHANGE` | FLAGS | Whether to use post-quantum key exchange. |
| `gcloud compute ssl-policies update` | `--profile=PROFILE` | FLAGS | SSL policy profile. |
| `gcloud compute ssl-policies update` | `--global` | FLAGS | If set, the SSL policy is global. |
| `gcloud compute ssl-policies update` | `--region=REGION` | FLAGS | Region of the SSL policy to patch. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SSL_POLICY_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Note on `--custom-features` (not in the help text): it replaces the whole list. "If you update the features, previously enabled features are deleted and replaced with the new features you specify." (https://docs.cloud.google.com/load-balancing/docs/use-ssl-policies). Pass every feature to keep.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssl-policies/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
