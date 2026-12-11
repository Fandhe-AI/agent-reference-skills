---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/keys/versions
---

# gcloud kms keys versions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms keys versions create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keys versions create - create a new version

SYNOPSIS
    gcloud kms keys versions create
        [--ekm-connection-key-path=EKM_CONNECTION_KEY_PATH]
        [--external-key-uri=EXTERNAL_KEY_URI] [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--primary] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a new version within the given key.

EXAMPLES
    The following command creates a new version within the frodo key,
    fellowship keyring, and global location and sets it as the primary version:

        $ gcloud kms keys versions create --location=global \
            --keyring=fellowship --key=frodo --primary \
            --project=PROJECT_ID

    The following command creates a new version within the legolas key,
    fellowship keyring, us-central1 location,
    https://example.kms/v0/some/key/path as the address for its external key,
    and sets it as the key's primary version:

        $ gcloud kms keys versions create --location=us-central1 \
            --keyring=fellowship --key=legolas \
            --external-key-uri=https://example.kms/v0/some/key/path \
            --primary \
            --project=PROJECT_ID

    The following command creates a new version within the bilbo key,
    fellowship keyring, us-central1 location, v0/some/key/path as the ekm
    connection key path for its external key, and sets it as the key's primary
    version:

        $ gcloud kms keys versions create --location=us-central1 \
            --keyring=fellowship --key=bilbo \
            --ekm-connection-key-path=v0/some/key/path --primary \
            --project=PROJECT_ID

FLAGS
     --ekm-connection-key-path=EKM_CONNECTION_KEY_PATH
        The path to the external key material on the EKM for keys with
        protection level external-vpc.

     --external-key-uri=EXTERNAL_KEY_URI
        The URI of the external key for keys with protection level external.

     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --primary
        If specified, immediately makes the new version primary. This should
        only be used with the encryption purpose.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions create

        $ gcloud beta kms keys versions create
```

### gcloud kms keys versions delete

```text
NAME
    gcloud kms keys versions delete - delete a key version

SYNOPSIS
    gcloud kms keys versions delete VERSION [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    The following command deletes version 9 of key frodo within keyring
    fellowship and location us-east1 for destruction:

        $ gcloud kms keys versions delete 9 --location=us-east1 \
            --keyring=fellowship --key=frodo

POSITIONAL ARGUMENTS
     VERSION
        Name of the version to delete.

FLAGS
     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions delete

        $ gcloud beta kms keys versions delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders (including `--key`, `--keyring` and `--location`, which a short version ID needs to locate its parent), and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud kms keys versions delete VERSION_ID \
    --key=KEY \
    --keyring=KEYRING \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud kms keys versions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VERSION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keys versions describe - get metadata for a given version

SYNOPSIS
    gcloud kms keys versions describe VERSION
        [--attestation-file=ATTESTATION_FILE] [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns metadata for the given version.

    The optional flag attestation-file specifies file to write the attestation
    object into. The attestation object enables the user to verify the
    integrity and provenance of the key. See
    https://cloud.google.com/kms/docs/attest-key for more information about
    attestations.

EXAMPLES
    The following command returns metadata for version VERSION_ID within key frodo
    within the keyring fellowship in the location us-east1:

        $ gcloud kms keys versions describe VERSION_ID --key=frodo \
            --keyring=fellowship --location=us-east1 \
            --project=PROJECT_ID

    For key versions with protection level HSM, use the --attestation-file flag
    to save the attestation to a local file.

        $ gcloud kms keys versions describe VERSION_ID --key=frodo \
            --keyring=fellowship --location=us-east1 \
            --attestation-file=path/to/attestation.dat \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSION
        Name of the version to describe.

FLAGS
     --attestation-file=ATTESTATION_FILE
        Path to the output attestation file.

     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions describe

        $ gcloud beta kms keys versions describe
```

### gcloud kms keys versions destroy

Adapted (not in the official docs): in this help text, the `destroy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keys versions destroy - schedule a version to be destroyed

SYNOPSIS
    gcloud kms keys versions destroy VERSION [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Schedules the given version for destruction in 24 hours.

    After that time period passes it is automatically destroyed. Once
    destroyed, the key material is removed but the version number can not be
    reused.

    Only versions which are Enabled or Disabled can be Scheduled for
    destruction.

EXAMPLES
    The following command schedules version VERSION_ID of key frodo within keyring
    fellowship and location us-east1 for destruction:

        $ gcloud kms keys versions destroy VERSION_ID --location=us-east1 \
            --keyring=fellowship --key=frodo \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSION
        Name of the version to destroy.

FLAGS
     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions destroy

        $ gcloud beta kms keys versions destroy
```

### gcloud kms keys versions disable

Adapted (not in the official docs): in this help text, the `disable` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keys versions disable - disable a given version

SYNOPSIS
    gcloud kms keys versions disable VERSION [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Disables the specified version within the given key.

    Only a version which is Enabled can be Disabled.

EXAMPLES
    The following command disables version VERSION_ID of key frodo within keyring
    fellowship and location us-east1:

        $ gcloud kms keys versions disable VERSION_ID --location=us-east1 \
            --keyring=fellowship --key=frodo \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSION
        Name of the version to disable.

FLAGS
     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions disable

        $ gcloud beta kms keys versions disable
```

### gcloud kms keys versions enable

Adapted (not in the official docs): in this help text, the `enable` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keys versions enable - enable a given version

SYNOPSIS
    gcloud kms keys versions enable VERSION [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enables the specified version within the given key.

    Only a version which is Disabled can be Enabled.

EXAMPLES
    The following command enables version VERSION_ID of key frodo within keyring
    fellowship and location us-east1:

        $ gcloud kms keys versions enable VERSION_ID --location=us-east1 \
            --keyring=fellowship --key=frodo \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSION
        Name of the version to enable.

FLAGS
     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions enable

        $ gcloud beta kms keys versions enable
```

### gcloud kms keys versions export-trusted-key-wrapped

Adapted (not in the official docs): in this help text, the `export-trusted-key-wrapped` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VERSION_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keys versions export-trusted-key-wrapped - export a trusted key
        wrapped CryptoKeyVersion

SYNOPSIS
    gcloud kms keys versions export-trusted-key-wrapped VERSION
        --wrapping-key-version=WRAPPING_KEY_VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION]
        [--wrapped-key-file=WRAPPED_KEY_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Exports a trusted key wrapped version.

EXAMPLES
    The following command exports the trusted key wrapped version VERSION_ID of the key
    frodo wrapped by the key version VERSION_ID of samwise:

        $ gcloud kms keys versions export-trusted-key-wrapped VERSION_ID \
            --key=frodo --keyring=fellowship --location=us-east1 \
            --wrapping-key-version=projects/PROJECT_ID/locations/us-east1/keyRings/fellowship/cryptoKeys/samwise/cryptoKeyVersions/VERSION_ID \
            --wrapped-key-file=/tmp/my/public_key.file \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSION
        Name of the version to export.

REQUIRED FLAGS
     --wrapping-key-version=WRAPPING_KEY_VERSION
        The resource name of the CryptoKeyVersion to use as a wrapping key.

OPTIONAL FLAGS
     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --wrapped-key-file=WRAPPED_KEY_FILE
        Path to the RSA/RSA+AES wrapped key file to store the wrapped key
        material.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions export-trusted-key-wrapped

        $ gcloud beta kms keys versions export-trusted-key-wrapped
```

### gcloud kms keys versions get-certificate-chain

```text
NAME
    gcloud kms keys versions get-certificate-chain - get a certificate chain
        for a given version

SYNOPSIS
    gcloud kms keys versions get-certificate-chain VERSION
        [--certificate-chain-type=CERTIFICATE_CHAIN_TYPE; default="all"]
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--output-file=OUTPUT_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns the PEM-format certificate chain for the specified key version. The
    optional flag output-file indicates the path to store the PEM. If not
    specified, the PEM will be printed to stdout.

EXAMPLES
    The following command saves the Cavium certificate chain for CryptoKey
    frodo Version 2 to /tmp/my/cavium.pem:

        $ gcloud kms keys versions get-certificate-chain 2 --key=frodo \
            --keyring=fellowship --location=us-east1 \
            --certificate-chain-type=cavium --output-file=/tmp/my/cavium.pem

POSITIONAL ARGUMENTS
     VERSION
        Name of the version from which to get the certificate chain.

FLAGS
     --certificate-chain-type=CERTIFICATE_CHAIN_TYPE; default="all"
        Certificate chain to retrieve. CERTIFICATE_CHAIN_TYPE must be one of:
        all, cavium, google-card, google-partition.

     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --output-file=OUTPUT_FILE
        Path to the output file to store PEM.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions get-certificate-chain

        $ gcloud beta kms keys versions get-certificate-chain
```

### gcloud kms keys versions get-public-key

```text
NAME
    gcloud kms keys versions get-public-key - get the public key for a given
        version

SYNOPSIS
    gcloud kms keys versions get-public-key VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [--output-file=OUTPUT_FILE]
        [--public-key-format=PUBLIC_KEY_FORMAT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns the public key of the given asymmetric key version in the specified
    format.

    The optional flag output-file indicates the path to store the public key.
    If not specified, the public key will be printed to stdout.

    The optional flag public-key-format indicates the format in which the
    public key will be returned. For the NIST PQC algorithms, this must be
    specified and set to nist-pqc. For kem-xwing this must be specified and set
    to xwing-raw-bytes. For all other algorithms, this flag is optional and can
    be either pem or der; the default value is pem. See "Retrieve a public key"
    in the Cloud KMS documentation
    (https://cloud.google.com/kms/help/get-public-key) for more information
    about the supported formats.

EXAMPLES
    The following command saves the public key for CryptoKey frodo Version 2 to
    '/tmp/my/public_key.file':

        $ gcloud kms keys versions get-public-key 2 --key=frodo \
            --keyring=fellowship --location=us-east1 \
            --public-key-format=pem --output-file=/tmp/my/public_key.file

POSITIONAL ARGUMENTS
     VERSION
        Name of the version to get public key.

FLAGS
     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --output-file=OUTPUT_FILE
        Path to the output file to store public key.

     --public-key-format=PUBLIC_KEY_FORMAT
        The format in which the public key will be returned.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions get-public-key

        $ gcloud beta kms keys versions get-public-key
```

### gcloud kms keys versions import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keys versions import - import a version into an existing crypto
        key

SYNOPSIS
    gcloud kms keys versions import --algorithm=ALGORITHM
        --import-job=IMPORT_JOB [--hsm-trusted-wrapping] [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION]
        [--public-key-file=PUBLIC_KEY_FILE] [--target-key-file=TARGET_KEY_FILE]
        [--version=VERSION] [--wrapped-key-file=WRAPPED_KEY_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Imports wrapped key material into a new version within an existing crypto
    key following the import procedure documented at
    https://cloud.google.com/kms/docs/importing-a-key.

EXAMPLES
    The following command will read the files 'path/to/ephemeral/key' and
    'path/to/target/key' and use them to create a new version with algorithm
    'google-symmetric-encryption' within the 'frodo' crypto key, 'fellowship'
    keyring, and 'us-central1' location using import job 'strider' to unwrap
    the provided key material.

        $ gcloud kms keys versions import --location=global \
            --keyring=fellowship --key=frodo --import-job=strider \
            --wrapped-key-file=path/to/target/key \
            --algorithm=google-symmetric-encryption \
            --project=PROJECT_ID

REQUIRED FLAGS
     --algorithm=ALGORITHM
        The algorithm to assign to the new key version. For more information
        about supported algorithms, see
        https://cloud.google.com/kms/docs/algorithms. ALGORITHM must be one of:
        aes-128-cbc, aes-128-ctr, aes-128-gcm, aes-256-cbc, aes-256-ctr,
        aes-256-gcm, aes-256-kwp, ec-sign-ed25519, ec-sign-p256-sha256,
        ec-sign-p384-sha384, ec-sign-secp256k1-sha256,
        google-symmetric-encryption, hmac-sha1, hmac-sha224, hmac-sha256,
        hmac-sha384, hmac-sha512, kem-ecdh-p256, kem-ecdh-p384, kem-xwing,
        ml-kem-1024, ml-kem-768, pq-sign-hash-slh-dsa-sha2-128s-sha256,
        pq-sign-ml-dsa-44, pq-sign-ml-dsa-44-external-mu, pq-sign-ml-dsa-65,
        pq-sign-ml-dsa-65-external-mu, pq-sign-ml-dsa-87,
        pq-sign-ml-dsa-87-external-mu, pq-sign-slh-dsa-sha2-128s,
        rsa-decrypt-oaep-2048-sha1, rsa-decrypt-oaep-2048-sha256,
        rsa-decrypt-oaep-3072-sha1, rsa-decrypt-oaep-3072-sha256,
        rsa-decrypt-oaep-4096-sha1, rsa-decrypt-oaep-4096-sha256,
        rsa-decrypt-oaep-4096-sha512, rsa-sign-pkcs1-2048-sha256,
        rsa-sign-pkcs1-3072-sha256, rsa-sign-pkcs1-4096-sha256,
        rsa-sign-pkcs1-4096-sha512, rsa-sign-pss-2048-sha256,
        rsa-sign-pss-3072-sha256, rsa-sign-pss-4096-sha256,
        rsa-sign-pss-4096-sha512, rsa-sign-raw-pkcs1-2048,
        rsa-sign-raw-pkcs1-3072, rsa-sign-raw-pkcs1-4096.

     --import-job=IMPORT_JOB
        Name of the import job to import from.

OPTIONAL FLAGS
     --hsm-trusted-wrapping
        Enable HSM trusted wrapping capabilities for the key.

     --key=KEY
        The containing key to import into.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --public-key-file=PUBLIC_KEY_FILE
        Path to the public key of the ImportJob, used to wrap the key for
        import. If missing, the public key will be fetched on your behalf.

     --target-key-file=TARGET_KEY_FILE
        Path to the unwrapped target key to import into a Cloud KMS key
        version. If specified, the key will be securely wrapped before
        transmission to Google.

     --version=VERSION
        Version to re-import into. Omit this field for first-time import.

     --wrapped-key-file=WRAPPED_KEY_FILE
        Path to the RSA/RSA+AES wrapped key file to import.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions import

        $ gcloud beta kms keys versions import
```

### gcloud kms keys versions import-trusted-key-wrapped

Adapted (not in the official docs): in this help text, the `import-trusted-key-wrapped` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VERSION_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keys versions import-trusted-key-wrapped - import a trusted key
        wrapped CryptoKeyVersion

SYNOPSIS
    gcloud kms keys versions import-trusted-key-wrapped --algorithm=ALGORITHM
        --importing-key-version=IMPORTING_KEY_VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [--version=VERSION]
        [--wrapped-key-file=WRAPPED_KEY_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Imports a trusted key wrapped version.

EXAMPLES
    The following command imports a key into version VERSION_ID of frodo:

        $ gcloud kms keys versions import-trusted-key-wrapped --version=VERSION_ID \
            --key=frodo --keyring=fellowship --location=us-east1 \
            --importing-key-version=projects/PROJECT_ID/locations/us-east1/keyRings/fellowship/cryptoKeys/samwise/cryptoKeyVersions/VERSION_ID \
            --algorithm=aes-256-gcm \
            --wrapped-key-file=/tmp/my/wrapped_key.file \
            --project=PROJECT_ID

REQUIRED FLAGS
     --algorithm=ALGORITHM
        The algorithm to assign to the new key version. For more information
        about supported algorithms, see
        https://cloud.google.com/kms/docs/algorithms. ALGORITHM must be one of:
        aes-128-cbc, aes-128-ctr, aes-128-gcm, aes-256-cbc, aes-256-ctr,
        aes-256-gcm, aes-256-kwp, ec-sign-ed25519, ec-sign-p256-sha256,
        ec-sign-p384-sha384, ec-sign-secp256k1-sha256,
        google-symmetric-encryption, hmac-sha1, hmac-sha224, hmac-sha256,
        hmac-sha384, hmac-sha512, kem-ecdh-p256, kem-ecdh-p384, kem-xwing,
        ml-kem-1024, ml-kem-768, pq-sign-hash-slh-dsa-sha2-128s-sha256,
        pq-sign-ml-dsa-44, pq-sign-ml-dsa-44-external-mu, pq-sign-ml-dsa-65,
        pq-sign-ml-dsa-65-external-mu, pq-sign-ml-dsa-87,
        pq-sign-ml-dsa-87-external-mu, pq-sign-slh-dsa-sha2-128s,
        rsa-decrypt-oaep-2048-sha1, rsa-decrypt-oaep-2048-sha256,
        rsa-decrypt-oaep-3072-sha1, rsa-decrypt-oaep-3072-sha256,
        rsa-decrypt-oaep-4096-sha1, rsa-decrypt-oaep-4096-sha256,
        rsa-decrypt-oaep-4096-sha512, rsa-sign-pkcs1-2048-sha256,
        rsa-sign-pkcs1-3072-sha256, rsa-sign-pkcs1-4096-sha256,
        rsa-sign-pkcs1-4096-sha512, rsa-sign-pss-2048-sha256,
        rsa-sign-pss-3072-sha256, rsa-sign-pss-4096-sha256,
        rsa-sign-pss-4096-sha512, rsa-sign-raw-pkcs1-2048,
        rsa-sign-raw-pkcs1-3072, rsa-sign-raw-pkcs1-4096.

     --importing-key-version=IMPORTING_KEY_VERSION
        The resource name of the CryptoKeyVersion to use as an importing key.

OPTIONAL FLAGS
     --key=KEY
        The containing key to import into.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --version=VERSION
        Version to re-import into. Omit this field for first-time import.

     --wrapped-key-file=WRAPPED_KEY_FILE
        Path to the RSA/RSA+AES wrapped key file to import.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions import-trusted-key-wrapped

        $ gcloud beta kms keys versions import-trusted-key-wrapped
```

### gcloud kms keys versions list

```text
NAME
    gcloud kms keys versions list - list the versions within a key

SYNOPSIS
    gcloud kms keys versions list [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all of the versions within the given key.

EXAMPLES
    The following command lists all versions within the key frodo, keyring
    fellowship, and location global:

        $ gcloud kms keys versions list --location=global \
            --keyring=fellowship --key=frodo

FLAGS
     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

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

        $ gcloud alpha kms keys versions list

        $ gcloud beta kms keys versions list
```

### gcloud kms keys versions restore

Adapted (not in the official docs): in this help text, the `restore` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keys versions restore - restore a version scheduled for
        destruction

SYNOPSIS
    gcloud kms keys versions restore VERSION [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Restores the given version that was scheduled to be destroyed.

    This moves the version from Scheduled for destruction to Disabled. Only
    versions which are Scheduled for destruction can be Restored.

EXAMPLES
    The following command restores version VERSION_ID of key frodo within keyring
    fellowship and location us-east1 which was previously scheduled for
    destruction:

        $ gcloud kms keys versions restore VERSION_ID --location=us-east1 \
            --keyring=fellowship --key=frodo \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSION
        Name of the version to restore.

FLAGS
     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions restore

        $ gcloud beta kms keys versions restore
```

### gcloud kms keys versions update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VERSION_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keys versions update - update a key version

SYNOPSIS
    gcloud kms keys versions update VERSION
        [--ekm-connection-key-path=EKM_CONNECTION_KEY_PATH]
        [--external-key-uri=EXTERNAL_KEY_URI] [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--state=STATE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud kms keys versions update can be used to update the key versions. For
    keys of any protection level, you can update the key version's state to
    enable or disable it.

    For external keys, you can update the protection level to transition
    between the external and external-vpc protection levels. For key versions
    with the external protection level, you can also update the external key
    URI. For key versions with the external-vpc protection level, you can also
    update the ekm connection key path or the crypto key backend.

EXAMPLES
    The following command enables the key version VERSION_ID of key frodo within keyring
    fellowship and location us-east1:

        $ gcloud kms keys versions update VERSION_ID --location=us-east1 \
            --keyring=fellowship --key=frodo --state=enabled \
            --project=PROJECT_ID

    The following command disables the key version VERSION_ID of key frodo within
    keyring fellowship and location us-east1:

        $ gcloud kms keys versions update VERSION_ID --location=us-east1 \
            --keyring=fellowship --key=frodo --state=disabled \
            --project=PROJECT_ID

    The following command updates the external key URI of version VERSION_ID of key
    frodo within keyring fellowship and location us-east1:

        $ gcloud kms keys versions update VERSION_ID --location=us-east1 \
            --keyring=fellowship --key=frodo \
            --external-key-uri=https://example.kms/v0/some/key/path \
            --project=PROJECT_ID

    The following command updates the ekm connection key path of version VERSION_ID of
    key bilbo within keyring fellowship and location us-east1:

        $ gcloud kms keys versions update VERSION_ID --location=us-east1 \
            --keyring=fellowship --key=bilbo \
            --ekm-connection-key-path=v0/some/key/path \
            --project=PROJECT_ID

    The following command updates the protection level to external and the
    external key URI of version VERSION_ID of key frodo within keyring fellowship and
    location us-east1:

        $ gcloud kms keys versions update VERSION_ID --location=us-east1 \
            --keyring=fellowship --key=frodo --protection-level=external \
            --external-key-uri=https://example.kms/v0/some/key/path \
            --project=PROJECT_ID

    The following command updates the protection level to external-vpc, sets
    the crypto key backend, and sets the ekm connection key path of version VERSION_ID
    of key bilbo within keyring fellowship and location us-east1:

        $ gcloud kms keys versions update VERSION_ID --location=us-east1 \
            --keyring=fellowship --key=bilbo \
            --protection-level=external-vpc \
            --crypto-key-backend="projects/PROJECT_ID/locations/us-east1/ekmConnections/eagles" \
            --ekm-connection-key-path=v0/some/key/path \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VERSION
        Name of the version to describe.

FLAGS
     --ekm-connection-key-path=EKM_CONNECTION_KEY_PATH
        The path to the external key material on the EKM for keys with
        protection level external-vpc. Required with the --crypto-key-backend
        flag when a key version is updated to the external-vpc protection
        level.

     --external-key-uri=EXTERNAL_KEY_URI
        The URI of the external key for keys with protection level external.

     --key=KEY
        The containing key.

     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the keyring.

     --state=STATE
        State of the key version.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys versions update

        $ gcloud beta kms keys versions update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud beta kms keys versions update VERSION_ID \
    --location=us-east1 \
    --keyring=fellowship \
    --key=frodo \
    --protection-level=external \
    --external-key-uri=https://example.kms/v0/some/key/path \
    --project=PROJECT_ID

gcloud beta kms keys versions update VERSION_ID \
    --location=us-east1 \
    --keyring=fellowship \
    --key=bilbo \
    --protection-level=external-vpc \
    --crypto-key-backend="projects/PROJECT_ID/locations/us-east1/ekmConnections/eagles" \
    --ekm-connection-key-path=v0/some/key/path \
    --project=PROJECT_ID
```

### gcloud beta kms keys versions create

```text
NAME
    gcloud beta kms keys versions create - create a new version

SYNOPSIS
    gcloud beta kms keys versions create
        [--ekm-connection-key-path=EKM_CONNECTION_KEY_PATH]
        [--external-key-uri=EXTERNAL_KEY_URI] [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--primary] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions delete

```text
NAME
    gcloud beta kms keys versions delete - delete a key version

SYNOPSIS
    gcloud beta kms keys versions delete VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions describe

```text
NAME
    gcloud beta kms keys versions describe - get metadata for a given version

SYNOPSIS
    gcloud beta kms keys versions describe VERSION
        [--attestation-file=ATTESTATION_FILE] [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions destroy

```text
NAME
    gcloud beta kms keys versions destroy - schedule a version to be destroyed

SYNOPSIS
    gcloud beta kms keys versions destroy VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions disable

```text
NAME
    gcloud beta kms keys versions disable - disable a given version

SYNOPSIS
    gcloud beta kms keys versions disable VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions enable

```text
NAME
    gcloud beta kms keys versions enable - enable a given version

SYNOPSIS
    gcloud beta kms keys versions enable VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions export-trusted-key-wrapped

```text
NAME
    gcloud beta kms keys versions export-trusted-key-wrapped - export a trusted
        key wrapped CryptoKeyVersion

SYNOPSIS
    gcloud beta kms keys versions export-trusted-key-wrapped VERSION
        --wrapping-key-version=WRAPPING_KEY_VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION]
        [--wrapped-key-file=WRAPPED_KEY_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions get-certificate-chain

```text
NAME
    gcloud beta kms keys versions get-certificate-chain - get a certificate
        chain for a given version

SYNOPSIS
    gcloud beta kms keys versions get-certificate-chain VERSION
        [--certificate-chain-type=CERTIFICATE_CHAIN_TYPE; default="all"]
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--output-file=OUTPUT_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions get-public-key

```text
NAME
    gcloud beta kms keys versions get-public-key - get the public key for a
        given version

SYNOPSIS
    gcloud beta kms keys versions get-public-key VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [--output-file=OUTPUT_FILE]
        [--public-key-format=PUBLIC_KEY_FORMAT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions import

```text
NAME
    gcloud beta kms keys versions import - import a version into an existing
        crypto key

SYNOPSIS
    gcloud beta kms keys versions import --algorithm=ALGORITHM
        --import-job=IMPORT_JOB [--hsm-trusted-wrapping] [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION]
        [--public-key-file=PUBLIC_KEY_FILE] [--target-key-file=TARGET_KEY_FILE]
        [--version=VERSION] [--wrapped-key-file=WRAPPED_KEY_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions import-trusted-key-wrapped

```text
NAME
    gcloud beta kms keys versions import-trusted-key-wrapped - import a trusted
        key wrapped CryptoKeyVersion

SYNOPSIS
    gcloud beta kms keys versions import-trusted-key-wrapped
        --algorithm=ALGORITHM --importing-key-version=IMPORTING_KEY_VERSION
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--version=VERSION] [--wrapped-key-file=WRAPPED_KEY_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions list

```text
NAME
    gcloud beta kms keys versions list - list the versions within a key

SYNOPSIS
    gcloud beta kms keys versions list [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions restore

```text
NAME
    gcloud beta kms keys versions restore - restore a version scheduled for
        destruction

SYNOPSIS
    gcloud beta kms keys versions restore VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keys versions update

```text
NAME
    gcloud beta kms keys versions update - update a key version

SYNOPSIS
    gcloud beta kms keys versions update VERSION
        [--crypto-key-backend=CRYPTO_KEY_BACKEND]
        [--ekm-connection-key-path=EKM_CONNECTION_KEY_PATH]
        [--external-key-uri=EXTERNAL_KEY_URI] [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--protection-level=PROTECTION_LEVEL]
        [--state=STATE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions create

```text
NAME
    gcloud alpha kms keys versions create - create a new version

SYNOPSIS
    gcloud alpha kms keys versions create
        [--ekm-connection-key-path=EKM_CONNECTION_KEY_PATH]
        [--external-key-uri=EXTERNAL_KEY_URI] [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--primary] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions delete

```text
NAME
    gcloud alpha kms keys versions delete - delete a key version

SYNOPSIS
    gcloud alpha kms keys versions delete VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions describe

```text
NAME
    gcloud alpha kms keys versions describe - get metadata for a given version

SYNOPSIS
    gcloud alpha kms keys versions describe VERSION
        [--attestation-file=ATTESTATION_FILE] [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions destroy

```text
NAME
    gcloud alpha kms keys versions destroy - schedule a version to be destroyed

SYNOPSIS
    gcloud alpha kms keys versions destroy VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions disable

```text
NAME
    gcloud alpha kms keys versions disable - disable a given version

SYNOPSIS
    gcloud alpha kms keys versions disable VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions enable

```text
NAME
    gcloud alpha kms keys versions enable - enable a given version

SYNOPSIS
    gcloud alpha kms keys versions enable VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions export-trusted-key-wrapped

```text
NAME
    gcloud alpha kms keys versions export-trusted-key-wrapped - export a
        trusted key wrapped CryptoKeyVersion

SYNOPSIS
    gcloud alpha kms keys versions export-trusted-key-wrapped VERSION
        --wrapping-key-version=WRAPPING_KEY_VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION]
        [--wrapped-key-file=WRAPPED_KEY_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions get-certificate-chain

```text
NAME
    gcloud alpha kms keys versions get-certificate-chain - get a certificate
        chain for a given version

SYNOPSIS
    gcloud alpha kms keys versions get-certificate-chain VERSION
        [--certificate-chain-type=CERTIFICATE_CHAIN_TYPE; default="all"]
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--output-file=OUTPUT_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions get-public-key

```text
NAME
    gcloud alpha kms keys versions get-public-key - get the public key for a
        given version

SYNOPSIS
    gcloud alpha kms keys versions get-public-key VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [--output-file=OUTPUT_FILE]
        [--public-key-format=PUBLIC_KEY_FORMAT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions import

```text
NAME
    gcloud alpha kms keys versions import - import a version into an existing
        crypto key

SYNOPSIS
    gcloud alpha kms keys versions import --algorithm=ALGORITHM
        --import-job=IMPORT_JOB [--hsm-trusted-wrapping] [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION]
        [--public-key-file=PUBLIC_KEY_FILE] [--target-key-file=TARGET_KEY_FILE]
        [--version=VERSION] [--wrapped-key-file=WRAPPED_KEY_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions import-trusted-key-wrapped

```text
NAME
    gcloud alpha kms keys versions import-trusted-key-wrapped - import a
        trusted key wrapped CryptoKeyVersion

SYNOPSIS
    gcloud alpha kms keys versions import-trusted-key-wrapped
        --algorithm=ALGORITHM --importing-key-version=IMPORTING_KEY_VERSION
        [--key=KEY] [--keyring=KEYRING] [--location=LOCATION]
        [--version=VERSION] [--wrapped-key-file=WRAPPED_KEY_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions list

```text
NAME
    gcloud alpha kms keys versions list - list the versions within a key

SYNOPSIS
    gcloud alpha kms keys versions list [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions restore

```text
NAME
    gcloud alpha kms keys versions restore - restore a version scheduled for
        destruction

SYNOPSIS
    gcloud alpha kms keys versions restore VERSION [--key=KEY]
        [--keyring=KEYRING] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys versions update

```text
NAME
    gcloud alpha kms keys versions update - update a key version

SYNOPSIS
    gcloud alpha kms keys versions update VERSION
        [--crypto-key-backend=CRYPTO_KEY_BACKEND]
        [--ekm-connection-key-path=EKM_CONNECTION_KEY_PATH]
        [--external-key-uri=EXTERNAL_KEY_URI] [--key=KEY] [--keyring=KEYRING]
        [--location=LOCATION] [--protection-level=PROTECTION_LEVEL]
        [--state=STATE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms keys versions create` | `--ekm-connection-key-path=EKM_CONNECTION_KEY_PATH` | FLAGS | The path to the external key material on the EKM for keys with protection level external-vpc. |
| `gcloud kms keys versions create` | `--external-key-uri=EXTERNAL_KEY_URI` | FLAGS | The URI of the external key for keys with protection level external. |
| `gcloud kms keys versions create` | `--key=KEY` | FLAGS | The containing key. |
| `gcloud kms keys versions create` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys versions create` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keys versions create` | `--primary` | FLAGS | If specified, immediately makes the new version primary. |
| `gcloud kms keys versions delete` | `VERSION` | POSITIONAL ARGUMENTS | Name of the version to delete. |
| `gcloud kms keys versions delete` | `--key=KEY` | FLAGS | The containing key. |
| `gcloud kms keys versions delete` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys versions delete` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keys versions describe` | `VERSION` | POSITIONAL ARGUMENTS | Name of the version to describe. |
| `gcloud kms keys versions describe` | `--attestation-file=ATTESTATION_FILE` | FLAGS | Path to the output attestation file. |
| `gcloud kms keys versions describe` | `--key=KEY` | FLAGS | The containing key. |
| `gcloud kms keys versions describe` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys versions describe` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keys versions destroy` | `VERSION` | POSITIONAL ARGUMENTS | Name of the version to destroy. |
| `gcloud kms keys versions destroy` | `--key=KEY` | FLAGS | The containing key. |
| `gcloud kms keys versions destroy` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys versions destroy` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keys versions disable` | `VERSION` | POSITIONAL ARGUMENTS | Name of the version to disable. |
| `gcloud kms keys versions disable` | `--key=KEY` | FLAGS | The containing key. |
| `gcloud kms keys versions disable` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys versions disable` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keys versions enable` | `VERSION` | POSITIONAL ARGUMENTS | Name of the version to enable. |
| `gcloud kms keys versions enable` | `--key=KEY` | FLAGS | The containing key. |
| `gcloud kms keys versions enable` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys versions enable` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keys versions export-trusted-key-wrapped` | `VERSION` | POSITIONAL ARGUMENTS | Name of the version to export. |
| `gcloud kms keys versions export-trusted-key-wrapped` | `--wrapping-key-version=WRAPPING_KEY_VERSION` | REQUIRED FLAGS | The resource name of the CryptoKeyVersion to use as a wrapping key. |
| `gcloud kms keys versions export-trusted-key-wrapped` | `--key=KEY` | OPTIONAL FLAGS | The containing key. |
| `gcloud kms keys versions export-trusted-key-wrapped` | `--keyring=KEYRING` | OPTIONAL FLAGS | Key ring of the key. |
| `gcloud kms keys versions export-trusted-key-wrapped` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the keyring. |
| `gcloud kms keys versions export-trusted-key-wrapped` | `--wrapped-key-file=WRAPPED_KEY_FILE` | OPTIONAL FLAGS | Path to the RSA/RSA+AES wrapped key file to store the wrapped key material. |
| `gcloud kms keys versions get-certificate-chain` | `VERSION` | POSITIONAL ARGUMENTS | Name of the version from which to get the certificate chain. |
| `gcloud kms keys versions get-certificate-chain` | `--certificate-chain-type=CERTIFICATE_CHAIN_TYPE` | FLAGS | Certificate chain to retrieve. Default: "all". |
| `gcloud kms keys versions get-certificate-chain` | `--key=KEY` | FLAGS | The containing key. |
| `gcloud kms keys versions get-certificate-chain` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys versions get-certificate-chain` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keys versions get-certificate-chain` | `--output-file=OUTPUT_FILE` | FLAGS | Path to the output file to store PEM. |
| `gcloud kms keys versions get-public-key` | `VERSION` | POSITIONAL ARGUMENTS | Name of the version to get public key. |
| `gcloud kms keys versions get-public-key` | `--key=KEY` | FLAGS | The containing key. |
| `gcloud kms keys versions get-public-key` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys versions get-public-key` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keys versions get-public-key` | `--output-file=OUTPUT_FILE` | FLAGS | Path to the output file to store public key. |
| `gcloud kms keys versions get-public-key` | `--public-key-format=PUBLIC_KEY_FORMAT` | FLAGS | The format in which the public key will be returned. |
| `gcloud kms keys versions import` | `--algorithm=ALGORITHM` | REQUIRED FLAGS | The algorithm to assign to the new key version. |
| `gcloud kms keys versions import` | `--import-job=IMPORT_JOB` | REQUIRED FLAGS | Name of the import job to import from. |
| `gcloud kms keys versions import` | `--hsm-trusted-wrapping` | OPTIONAL FLAGS | Enable HSM trusted wrapping capabilities for the key. |
| `gcloud kms keys versions import` | `--key=KEY` | OPTIONAL FLAGS | The containing key to import into. |
| `gcloud kms keys versions import` | `--keyring=KEYRING` | OPTIONAL FLAGS | Key ring of the key. |
| `gcloud kms keys versions import` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the keyring. |
| `gcloud kms keys versions import` | `--public-key-file=PUBLIC_KEY_FILE` | OPTIONAL FLAGS | Path to the public key of the ImportJob, used to wrap the key for import. |
| `gcloud kms keys versions import` | `--target-key-file=TARGET_KEY_FILE` | OPTIONAL FLAGS | Path to the unwrapped target key to import into a Cloud KMS key version. |
| `gcloud kms keys versions import` | `--version=VERSION` | OPTIONAL FLAGS | Version to re-import into. |
| `gcloud kms keys versions import` | `--wrapped-key-file=WRAPPED_KEY_FILE` | OPTIONAL FLAGS | Path to the RSA/RSA+AES wrapped key file to import. |
| `gcloud kms keys versions import-trusted-key-wrapped` | `--algorithm=ALGORITHM` | REQUIRED FLAGS | The algorithm to assign to the new key version. |
| `gcloud kms keys versions import-trusted-key-wrapped` | `--importing-key-version=IMPORTING_KEY_VERSION` | REQUIRED FLAGS | The resource name of the CryptoKeyVersion to use as an importing key. |
| `gcloud kms keys versions import-trusted-key-wrapped` | `--key=KEY` | OPTIONAL FLAGS | The containing key to import into. |
| `gcloud kms keys versions import-trusted-key-wrapped` | `--keyring=KEYRING` | OPTIONAL FLAGS | Key ring of the key. |
| `gcloud kms keys versions import-trusted-key-wrapped` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the keyring. |
| `gcloud kms keys versions import-trusted-key-wrapped` | `--version=VERSION` | OPTIONAL FLAGS | Version to re-import into. |
| `gcloud kms keys versions import-trusted-key-wrapped` | `--wrapped-key-file=WRAPPED_KEY_FILE` | OPTIONAL FLAGS | Path to the RSA/RSA+AES wrapped key file to import. |
| `gcloud kms keys versions list` | `--key=KEY` | FLAGS | The containing key. |
| `gcloud kms keys versions list` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys versions list` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keys versions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud kms keys versions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud kms keys versions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud kms keys versions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud kms keys versions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud kms keys versions restore` | `VERSION` | POSITIONAL ARGUMENTS | Name of the version to restore. |
| `gcloud kms keys versions restore` | `--key=KEY` | FLAGS | The containing key. |
| `gcloud kms keys versions restore` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys versions restore` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keys versions update` | `VERSION` | POSITIONAL ARGUMENTS | Name of the version to describe. |
| `gcloud kms keys versions update` | `--ekm-connection-key-path=EKM_CONNECTION_KEY_PATH` | FLAGS | The path to the external key material on the EKM for keys with protection level external-vpc. |
| `gcloud kms keys versions update` | `--external-key-uri=EXTERNAL_KEY_URI` | FLAGS | The URI of the external key for keys with protection level external. |
| `gcloud kms keys versions update` | `--key=KEY` | FLAGS | The containing key. |
| `gcloud kms keys versions update` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys versions update` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keys versions update` | `--state=STATE` | FLAGS | State of the key version. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud kms keys versions delete` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud kms keys versions delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `destroy` / `disable` / `enable` / `export-trusted-key-wrapped` / `import` / `import-trusted-key-wrapped` / `restore` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`VERSION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (the help text above differs only where marked Adapted): the `destroy` DESCRIPTION says "Schedules the given version for destruction in 24 hours."; the version stays in the scheduled for destruction state for the scheduled for destruction duration of its key, not a fixed 24 hours. "The default scheduled for destruction duration is 30 days", and a custom duration can be set at key creation (`--destroy-scheduled-duration` of `gcloud kms keys create`); the version can be restored with `gcloud kms keys versions restore` until then (https://docs.cloud.google.com/kms/docs/destroy-restore).
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the external-key `update` examples pass `--protection-level` (and `--crypto-key-backend`), which the GA SYNOPSIS does not list (gcloud 593.0.0: "--protection-level flag is available in one or more alternate release tracks. Try: gcloud alpha kms keys versions update --protection-level gcloud beta kms keys versions update --protection-level"); the `gcloud beta kms keys versions update` SYNOPSIS on this page lists both flags, so the runnable form runs the beta command.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/keys/versions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
