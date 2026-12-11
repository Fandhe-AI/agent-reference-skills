---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/software-delivery-trust/authorities
---

# gcloud software-delivery-trust authorities

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha software-delivery-trust authorities add-key

Adapted (not in the official docs): in this help text, the `add-key` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTHORITY_ID`, `CRYPTO_KEY_ID`, `KEY_RING_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust authorities add-key - add a public key
        to an existing Software Delivery Trust verification authority

SYNOPSIS
    gcloud alpha software-delivery-trust authorities add-key
        (AUTHORITY : --location=LOCATION)
        (--kms-key-version=KMS_KEY_VERSION
          | --pkix-public-key-file=PKIX_PUBLIC_KEY_FILE
          --signature-algorithm=SIGNATURE_ALGORITHM)
        [--endpoint-mode=ENDPOINT_MODE] [--key-id=KEY_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To add a Cloud KMS public key to authority 'AUTHORITY_ID':

        $ gcloud alpha software-delivery-trust authorities add-key \
            AUTHORITY_ID --location=us-central1 \
            --kms-key-version="projects/PROJECT_ID/locations/us-central1/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID/cryptoKeyVersions/2" \
            --project=PROJECT_ID

    To add a local PKIX public key file to authority 'AUTHORITY_ID':

        $ gcloud alpha software-delivery-trust authorities add-key \
            AUTHORITY_ID --location=us-central1 \
            --pkix-public-key-file=my_key.pem \
            --signature-algorithm=ec-sign-p256-sha256 --key-id=key-2026-q4 \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust authorities create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CRYPTO_KEY_ID`, `KEY_RING_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust authorities create - create a Software
        Delivery Trust verification authority

SYNOPSIS
    gcloud alpha software-delivery-trust authorities create
        (AUTHORITY : --location=LOCATION) [--description=DESCRIPTION]
        [--endpoint-mode=ENDPOINT_MODE] [--key-id=KEY_ID]
        [--kms-key-version=KMS_KEY_VERSION
          | --pkix-public-key-file=PKIX_PUBLIC_KEY_FILE
          --signature-algorithm=SIGNATURE_ALGORITHM] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an empty authority 'my-authority' in location 'us-central1':

        $ gcloud alpha software-delivery-trust authorities create \
            my-authority --location=us-central1 \
            --description="Production GitHub Actions builder" \
            --project=PROJECT_ID

    To create an authority with an initial Cloud KMS public key:

        $ gcloud alpha software-delivery-trust authorities create \
            my-authority --location=us-central1 \
            --description="Authority backed by Cloud KMS asymmetric signing key" \
            --kms-key-version="projects/PROJECT_ID/locations/us-central1/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID/cryptoKeyVersions/1" \
            --project=PROJECT_ID

    To create an authority with an initial local PKIX public key file:

        $ gcloud alpha software-delivery-trust authorities create \
            my-authority --location=us-central1 \
            --description="Authority for CI/CD workload" --key-id="v1" \
            --pkix-public-key-file="./public_key.pem" \
            --signature-algorithm=ec-sign-p256-sha256 \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust authorities delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTHORITY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust authorities delete - delete a Software
        Delivery Trust verification authority

SYNOPSIS
    gcloud alpha software-delivery-trust authorities delete
        (AUTHORITY : --location=LOCATION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete authority 'AUTHORITY_ID' in location 'us-central1':

        $ gcloud alpha software-delivery-trust authorities delete \
            AUTHORITY_ID --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust authorities describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTHORITY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust authorities describe - retrieve
        details of a Software Delivery Trust verification authority

SYNOPSIS
    gcloud alpha software-delivery-trust authorities describe
        (AUTHORITY : --location=LOCATION) [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To retrieve details of authority 'AUTHORITY_ID' in location 'us-central1':

        $ gcloud alpha software-delivery-trust authorities describe \
            AUTHORITY_ID --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust authorities list

```text
NAME
    gcloud alpha software-delivery-trust authorities list - list all Software
        Delivery Trust verification authorities in a given location

SYNOPSIS
    gcloud alpha software-delivery-trust authorities list --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all authorities in location 'us-central1':

        $ gcloud alpha software-delivery-trust authorities list \
            --location=us-central1
```

### gcloud alpha software-delivery-trust authorities remove-key

Adapted (not in the official docs): in this help text, the `remove-key` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTHORITY_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust authorities remove-key - remove a
        public key from an existing Software Delivery Trust verification
        authority

SYNOPSIS
    gcloud alpha software-delivery-trust authorities remove-key
        (AUTHORITY : --location=LOCATION)
        (--fingerprint=FINGERPRINT | --key-id=KEY_ID)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To remove a public key by its key ID from authority 'AUTHORITY_ID':

        $ gcloud alpha software-delivery-trust authorities remove-key \
            AUTHORITY_ID --location=us-central1 --key-id=key-2026-q4 \
            --project=PROJECT_ID

    To remove a public key by its cryptographic fingerprint from authority
    'AUTHORITY_ID':

        $ gcloud alpha software-delivery-trust authorities remove-key \
            AUTHORITY_ID --location=us-central1 \
            --fingerprint="ni:///sha-256;f4OxZX_x_FO5LcGBSKHWXfwtSx-j1ncoSt3SABJtkGk" \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust authorities update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTHORITY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust authorities update - update a Software
        Delivery Trust verification authority

SYNOPSIS
    gcloud alpha software-delivery-trust authorities update
        (AUTHORITY : --location=LOCATION) [--description=DESCRIPTION]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the description of authority 'AUTHORITY_ID' in location
    'us-central1':

        $ gcloud alpha software-delivery-trust authorities update \
            AUTHORITY_ID --location=us-central1 \
            --description="Updated production signing authority" \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha software-delivery-trust authorities add-key` | `AUTHORITY` | POSITIONAL ARGUMENTS | ID of the authority or fully qualified identifier for the authority. |
| `gcloud alpha software-delivery-trust authorities add-key` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the authority. |
| `gcloud alpha software-delivery-trust authorities add-key` | `--kms-key-version=KMS_KEY_VERSION` | REQUIRED FLAGS | The Cloud KMS CryptoKeyVersion resource name. |
| `gcloud alpha software-delivery-trust authorities add-key` | `--pkix-public-key-file=PKIX_PUBLIC_KEY_FILE` | REQUIRED FLAGS | Path to a local file containing the PEM-encoded PKIX SubjectPublicKeyInfo public key. |
| `gcloud alpha software-delivery-trust authorities add-key` | `--signature-algorithm=SIGNATURE_ALGORITHM` | REQUIRED FLAGS | The signature and digest algorithm used with the local public key. |
| `gcloud alpha software-delivery-trust authorities add-key` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha software-delivery-trust authorities add-key` | `--key-id=KEY_ID` | OPTIONAL FLAGS | Optional key slot identifier or signer key hint (max 512 characters). |
| `gcloud alpha software-delivery-trust authorities create` | `AUTHORITY` | POSITIONAL ARGUMENTS | ID of the authority or fully qualified identifier for the authority. |
| `gcloud alpha software-delivery-trust authorities create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the authority. |
| `gcloud alpha software-delivery-trust authorities create` | `--description=DESCRIPTION` | FLAGS | Human-readable description of the authority. |
| `gcloud alpha software-delivery-trust authorities create` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha software-delivery-trust authorities create` | `--key-id=KEY_ID` | FLAGS | Optional key slot identifier or signer key hint (max 512 characters). |
| `gcloud alpha software-delivery-trust authorities create` | `--kms-key-version=KMS_KEY_VERSION` | FLAGS | The Cloud KMS CryptoKeyVersion resource name. |
| `gcloud alpha software-delivery-trust authorities create` | `--pkix-public-key-file=PKIX_PUBLIC_KEY_FILE` | FLAGS | Path to a local file containing the PEM-encoded PKIX SubjectPublicKeyInfo public key. |
| `gcloud alpha software-delivery-trust authorities create` | `--signature-algorithm=SIGNATURE_ALGORITHM` | FLAGS | The signature and digest algorithm used with the local public key. |
| `gcloud alpha software-delivery-trust authorities delete` | `AUTHORITY` | POSITIONAL ARGUMENTS | ID of the authority or fully qualified identifier for the authority. |
| `gcloud alpha software-delivery-trust authorities delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the authority. |
| `gcloud alpha software-delivery-trust authorities delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha software-delivery-trust authorities delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha software-delivery-trust authorities describe` | `AUTHORITY` | POSITIONAL ARGUMENTS | ID of the authority or fully qualified identifier for the authority. |
| `gcloud alpha software-delivery-trust authorities describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the authority. |
| `gcloud alpha software-delivery-trust authorities describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha software-delivery-trust authorities list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha software-delivery-trust authorities list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha software-delivery-trust authorities list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha software-delivery-trust authorities list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha software-delivery-trust authorities list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha software-delivery-trust authorities list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha software-delivery-trust authorities list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha software-delivery-trust authorities remove-key` | `AUTHORITY` | POSITIONAL ARGUMENTS | ID of the authority or fully qualified identifier for the authority. |
| `gcloud alpha software-delivery-trust authorities remove-key` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the authority. |
| `gcloud alpha software-delivery-trust authorities remove-key` | `--fingerprint=FINGERPRINT` | REQUIRED FLAGS | The RFC 6920 Named Information URI (SPKI SHA-256 fingerprint) of the key to remove. |
| `gcloud alpha software-delivery-trust authorities remove-key` | `--key-id=KEY_ID` | REQUIRED FLAGS | The key identifier of the public key to remove from the authority. |
| `gcloud alpha software-delivery-trust authorities remove-key` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha software-delivery-trust authorities update` | `AUTHORITY` | POSITIONAL ARGUMENTS | ID of the authority or fully qualified identifier for the authority. |
| `gcloud alpha software-delivery-trust authorities update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the authority. |
| `gcloud alpha software-delivery-trust authorities update` | `--description=DESCRIPTION` | FLAGS | Human-readable description of the authority. |
| `gcloud alpha software-delivery-trust authorities update` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-key` / `create` / `delete` / `remove-key` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`AUTHORITY_ID`, `CRYPTO_KEY_ID`, `KEY_RING_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/software-delivery-trust/authorities (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
