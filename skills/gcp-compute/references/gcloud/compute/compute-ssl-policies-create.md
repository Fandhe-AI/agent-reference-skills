---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssl-policies/create
---

# gcloud compute ssl-policies create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute ssl-policies create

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

POSITIONAL ARGUMENTS
     SSL_POLICY
        Name of the SSL policy to create.

FLAGS
     --custom-features=[CUSTOM_FEATURES,...]
        A comma-separated list of custom features, required when the profile
        being used is CUSTOM.

        Using CUSTOM profile allows customization of the features that are part
        of the SSL policy. This flag allows specifying those custom features.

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

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute ssl-policies create SSL_POLICY_ID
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
| `gcloud compute ssl-policies create` | `--custom-features=[CUSTOM_FEATURES,...]` | FLAGS | A comma-separated list of custom features, required when the profile being used is CUSTOM. |
| `gcloud compute ssl-policies create` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the SSL policy. |
| `gcloud compute ssl-policies create` | `--min-tls-version=MIN_TLS_VERSION` | FLAGS | Minimum TLS version. Default: "1.0". |
| `gcloud compute ssl-policies create` | `--post-quantum-key-exchange=POST_QUANTUM_KEY_EXCHANGE` | FLAGS | Whether to use post-quantum key exchange. |
| `gcloud compute ssl-policies create` | `--profile=PROFILE` | FLAGS | SSL policy profile. Default: "COMPATIBLE". |
| `gcloud compute ssl-policies create` | `--global` | FLAGS | If set, the SSL policy is global. |
| `gcloud compute ssl-policies create` | `--region=REGION` | FLAGS | Region of the SSL policy to create. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute ssl-policies create` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute ssl-policies create`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssl-policies/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
