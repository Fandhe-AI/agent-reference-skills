---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/update
---

# gcloud iam workload-identity-pools update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workload-identity-pools update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKLOAD_IDENTITY_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workload-identity-pools update - update a workload identity pool

SYNOPSIS
    gcloud iam workload-identity-pools update
        (WORKLOAD_IDENTITY_POOL : --location=LOCATION)
        [--description=DESCRIPTION] [--disabled] [--display-name=DISPLAY_NAME]
        [--inline-trust-config-file=INLINE_TRUST_CONFIG_FILE]
        [--inline-certificate-issuance-config-file=INLINE_CERTIFICATE_ISSUANCE_CONFIG_FILE | --certificate-lifetime=CERTIFICATE_LIFETIME --key-algorithm=KEY_ALGORITHM --rotation-window-percentage=ROTATION_WINDOW_PERCENTAGE --[no-]use-default-shared-ca]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a workload identity pool.

EXAMPLES
    The following command updates the workload identity pool with the ID
    WORKLOAD_IDENTITY_POOL_ID:

        $ gcloud iam workload-identity-pools update \
            WORKLOAD_IDENTITY_POOL_ID --location="global" \
            --display-name="My workload pool" \
            --description="My workload pool description" --disabled \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workload identity pool resource - The workload identity pool to update.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument workload_identity_pool on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WORKLOAD_IDENTITY_POOL
          ID of the workload identity pool or fully qualified identifier for
          the workload identity pool.

          To set the workload_identity_pool attribute:
          + provide the argument workload_identity_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument workload_identity_pool on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --description=DESCRIPTION
        A description of the pool. Cannot exceed 256 characters.

     --disabled
        Whether the pool is disabled. You cannot use a disabled pool to
        exchange tokens, or use existing tokens to access resources. If the
        pool is re-enabled, existing tokens grant access again.

     --display-name=DISPLAY_NAME
        A display name for the pool. Cannot exceed 32 characters.

     --inline-trust-config-file=INLINE_TRUST_CONFIG_FILE
        YAML file with configuration for providing additional trust bundles.
        Example file format:            inlineTrustConfig:
              additionalTrustBundles:
                example.com:
                  trustAnchors:
                  - pemCertificate: "-----BEGIN CERTIFICATE-----
                    <certificate>
                    -----END CERTIFICATE-----"
                  - pemCertificate: "-----BEGIN CERTIFICATE-----
                    <certificate>
                    -----END CERTIFICATE-----"
                myorg.com:
                  trustAnchors:
                  - pemCertificate: "-----BEGIN CERTIFICATE-----
                    <certificate>
                    -----END CERTIFICATE-----"
                  - pemCertificate: "-----BEGIN CERTIFICATE-----
                    <certificate>
                    -----END CERTIFICATE-----"

     At most one of these can be specified:

       --inline-certificate-issuance-config-file=INLINE_CERTIFICATE_ISSUANCE_CONFIG_FILE
          YAML file with configuration for certificate issuance. Example file
          format:              inlineCertificateIssuanceConfig:
                caPools:
                  us-east1: projects/1234/locations/us-east1/caPools/capoolname
                  us-west1: projects/1234/locations/us-west1/caPools/capoolname
                keyAlgorithm: ECDSA_P256
                lifetime: 86400s
                rotationWindowPercentage: 50

       Or at least one of these can be specified:

         --certificate-lifetime=CERTIFICATE_LIFETIME
            Lifetime of the workload certificates issued by the CA pool.

         --key-algorithm=KEY_ALGORITHM
            Key algorithm to use when generating the key pair. This key pair
            will be used to create the certificate. KEY_ALGORITHM must be one
            of: ecdsa-p256, ecdsa-p384, key-algorithm-unspecified, rsa-2048,
            rsa-3072, rsa-4096.

         --rotation-window-percentage=ROTATION_WINDOW_PERCENTAGE
            Rotation window percentage indicating when certificate rotation
            should be initiated based on remaining lifetime.

         --[no-]use-default-shared-ca
            Use the default shared certificate authorities (CAs) to issue
            certificates. If enabled, Google Cloud automatically provisions
            certificates from a default shared CA in the same region as the
            workload. Enabling this flag clears any existing CA pools
            configuration. Use --use-default-shared-ca to enable and
            --no-use-default-shared-ca to disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    These variants are also available:

        $ gcloud alpha iam workload-identity-pools update

        $ gcloud beta iam workload-identity-pools update
```

### gcloud beta iam workload-identity-pools update

```text
NAME
    gcloud beta iam workload-identity-pools update - update a workload identity
        pool

SYNOPSIS
    gcloud beta iam workload-identity-pools update
        (WORKLOAD_IDENTITY_POOL : --location=LOCATION)
        [--description=DESCRIPTION] [--disabled] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workload-identity-pools update

```text
NAME
    gcloud alpha iam workload-identity-pools update - update a workload
        identity pool

SYNOPSIS
    gcloud alpha iam workload-identity-pools update
        (WORKLOAD_IDENTITY_POOL
          : --location=LOCATION --organization=ORGANIZATION)
        [--description=DESCRIPTION] [--disabled] [--display-name=DISPLAY_NAME]
        [--inline-trust-config-file=INLINE_TRUST_CONFIG_FILE]
        [--inline-certificate-issuance-config-file=INLINE_CERTIFICATE_ISSUANCE_CONFIG_FILE | --certificate-lifetime=CERTIFICATE_LIFETIME --key-algorithm=KEY_ALGORITHM --rotation-window-percentage=ROTATION_WINDOW_PERCENTAGE --[no-]use-default-shared-ca]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workload-identity-pools update` | `WORKLOAD_IDENTITY_POOL` | POSITIONAL ARGUMENTS | ID of the workload identity pool or fully qualified identifier for the workload identity pool. |
| `gcloud iam workload-identity-pools update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam workload-identity-pools update` | `--description=DESCRIPTION` | FLAGS | A description of the pool. |
| `gcloud iam workload-identity-pools update` | `--disabled` | FLAGS | Whether the pool is disabled. |
| `gcloud iam workload-identity-pools update` | `--display-name=DISPLAY_NAME` | FLAGS | A display name for the pool. |
| `gcloud iam workload-identity-pools update` | `--inline-trust-config-file=INLINE_TRUST_CONFIG_FILE` | FLAGS | YAML file with configuration for providing additional trust bundles. |
| `gcloud iam workload-identity-pools update` | `--inline-certificate-issuance-config-file=INLINE_CERTIFICATE_ISSUANCE_CONFIG_FILE` | FLAGS | YAML file with configuration for certificate issuance. |
| `gcloud iam workload-identity-pools update` | `--certificate-lifetime=CERTIFICATE_LIFETIME` | FLAGS | Lifetime of the workload certificates issued by the CA pool. |
| `gcloud iam workload-identity-pools update` | `--key-algorithm=KEY_ALGORITHM` | FLAGS | Key algorithm to use when generating the key pair. |
| `gcloud iam workload-identity-pools update` | `--rotation-window-percentage=ROTATION_WINDOW_PERCENTAGE` | FLAGS | Rotation window percentage indicating when certificate rotation should be initiated based on remaining lifetime. |
| `gcloud iam workload-identity-pools update` | `--[no-]use-default-shared-ca` | FLAGS | Use the default shared certificate authorities (CAs) to issue certificates. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`WORKLOAD_IDENTITY_POOL_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
