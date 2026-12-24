---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssl-policies/create
---

# gcloud compute ssl-policies create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute ssl-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute ssl-policies create - create a new Compute Engine SSL policy

SYNOPSIS
    gcloud compute ssl-policies create SSL_POLICY
        [--custom-features=[CUSTOM_FEATURES,...]] [--description=DESCRIPTION]
        [--min-tls-version=MIN_TLS_VERSION; default="1.0"]
        [--post-quantum-key-exchange=POST_QUANTUM_KEY_EXCHANGE]
        [--profile=PROFILE; default="COMPATIBLE"] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute ssl-policies create creates a new SSL policy.

    An SSL policy specifies the server-side support for SSL features. An SSL
    policy can be attached to a TargetHttpsProxy or a TargetSslProxy. This
    affects connections between clients and the load balancer. SSL policies do
    not affect the connection between the load balancers and the backends. SSL
    policies are used by Application Load Balancers and proxy Network Load
    Balancers.

EXAMPLES
    To create an SSL policy named my-ssl-policy with a CUSTOM profile, a
    minimum TLS version of 1.2, and specific custom cipher suites, run:

        $ gcloud compute ssl-policies create my-ssl-policy \
            --profile=CUSTOM --min-tls-version=1.2 \
            --custom-features=TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384,TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SSL_POLICY
        Name of the SSL policy to create.

FLAGS
     --custom-features=[CUSTOM_FEATURES,...]
        Comma-separated list of custom SSL/TLS cryptographic features to enable
        for the policy (for example,
        TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384,TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384),
        required when the profile being used is CUSTOM.

        The list of all supported custom features can be obtained using:

            gcloud compute ssl-policies list-available-features

     --description=DESCRIPTION
        An optional, textual description for the SSL policy.

     --min-tls-version=MIN_TLS_VERSION; default="1.0"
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

     --profile=PROFILE; default="COMPATIBLE"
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
          Region of the SSL policy to create. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute ssl-policies create

        $ gcloud beta compute ssl-policies create
```

### gcloud beta compute ssl-policies create

```text
NAME
    gcloud beta compute ssl-policies create - create a new Compute Engine SSL
        policy

SYNOPSIS
    gcloud beta compute ssl-policies create SSL_POLICY
        [--custom-features=[CUSTOM_FEATURES,...]] [--description=DESCRIPTION]
        [--min-tls-version=MIN_TLS_VERSION; default="1.0"]
        [--post-quantum-key-exchange=POST_QUANTUM_KEY_EXCHANGE]
        [--profile=PROFILE; default="COMPATIBLE"] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute ssl-policies create

```text
NAME
    gcloud alpha compute ssl-policies create - create a new Compute Engine SSL
        policy

SYNOPSIS
    gcloud alpha compute ssl-policies create SSL_POLICY
        [--custom-features=[CUSTOM_FEATURES,...]] [--description=DESCRIPTION]
        [--min-tls-version=MIN_TLS_VERSION; default="1.0"]
        [--post-quantum-key-exchange=POST_QUANTUM_KEY_EXCHANGE]
        [--profile=PROFILE; default="COMPATIBLE"] [--tls-mode=TLS_MODE]
        [--tls-settings-subject-alt-names=[SUBJECT_ALT_NAME,...]]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute ssl-policies create` | `SSL_POLICY` | POSITIONAL ARGUMENTS | Name of the SSL policy to create. |
| `gcloud compute ssl-policies create` | `--custom-features=[CUSTOM_FEATURES,...]` | FLAGS | Comma-separated list of custom SSL/TLS cryptographic features to enable for the policy (for example, TLS\_ECDHE\_ECDSA\_WITH\_AES\_256\_GCM\_SHA384,TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384), required when the profile being used is CUSTOM. |
| `gcloud compute ssl-policies create` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the SSL policy. |
| `gcloud compute ssl-policies create` | `--min-tls-version=MIN_TLS_VERSION` | FLAGS | Minimum TLS version. Default: "1.0". |
| `gcloud compute ssl-policies create` | `--post-quantum-key-exchange=POST_QUANTUM_KEY_EXCHANGE` | FLAGS | Whether to use post-quantum key exchange. |
| `gcloud compute ssl-policies create` | `--profile=PROFILE` | FLAGS | SSL policy profile. Default: "COMPATIBLE". |
| `gcloud compute ssl-policies create` | `--global` | FLAGS | If set, the SSL policy is global. |
| `gcloud compute ssl-policies create` | `--region=REGION` | FLAGS | Region of the SSL policy to create. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssl-policies/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
