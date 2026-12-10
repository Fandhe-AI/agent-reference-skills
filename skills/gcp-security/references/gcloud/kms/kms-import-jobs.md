---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/import-jobs
---

# gcloud kms import-jobs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms import-jobs add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms import-jobs add-iam-policy-binding - add IAM policy binding to a
        KMS import job

SYNOPSIS
    gcloud kms import-jobs add-iam-policy-binding
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of a KMS import job. One binding
    consists of a member and a role.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on the import job frodo with the keyring fellowship
    and location global, run:

        $ gcloud kms import-jobs add-iam-policy-binding frodo \
            --keyring='fellowship' --location='global' \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Import job resource - The import job to add the IAM policy binding to. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument import_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       IMPORT_JOB
          ID of the import job or fully qualified identifier for the import
          job.

          To set the import_job attribute:
          + provide the argument import_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --keyring=KEYRING
          The containing keyring.

          To set the keyring attribute:
          + provide the argument import_job on the command line with a fully
            specified name;
          + provide the argument --keyring on the command line.

       --location=LOCATION
          The location of the resource.

          To set the location attribute:
          + provide the argument import_job on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudkms/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/kms/

NOTES
    These variants are also available:

        $ gcloud alpha kms import-jobs add-iam-policy-binding

        $ gcloud beta kms import-jobs add-iam-policy-binding
```

### gcloud kms import-jobs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms import-jobs create - create a new import job

SYNOPSIS
    gcloud kms import-jobs create IMPORT_JOB --import-method=IMPORT_METHOD
        --protection-level=PROTECTION_LEVEL [--keyring=KEYRING]
        [--location=LOCATION]
        [--single-tenant-hsm-instance=SINGLE_TENANT_HSM_INSTANCE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a new import job within the given keyring.

EXAMPLES
    The following command creates a new import job named strider within the
    fellowship keyring, and us-central1 location:

        $ gcloud kms import-jobs create strider --location=us-central1 \
            --keyring=fellowship \
            --import-method=rsa-oaep-3072-sha256-aes-256 \
            --protection-level=hsm \
            --project=PROJECT_ID

    The following command creates a new import job named strider within the
    fellowship keyring, and us-central1 location:

        $ gcloud kms import-jobs create strider --location=us-central1 \
            --keyring=fellowship \
            --import-method=rsa-oaep-3072-sha256-aes-256 \
            --protection-level=hsm-single-tenant \
            --single-tenant-hsm-instance=my_sthi \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     IMPORT_JOB
        Name of the import job to create.

REQUIRED FLAGS
     --import-method=IMPORT_METHOD
        The wrapping method to be used for incoming key material. For more
        information about choosing an import method, see
        https://cloud.google.com/kms/docs/key-wrapping. IMPORT_METHOD must be
        one of: hpke-kem-ml-kem-1024-hkdf-sha256-aes-256-gcm,
        hpke-kem-ml-kem-768-hkdf-sha256-aes-256-gcm,
        hpke-kem-xwing-hkdf-sha256-aes-256-gcm, rsa-oaep-3072-sha1-aes-256,
        rsa-oaep-3072-sha256, rsa-oaep-3072-sha256-aes-256,
        rsa-oaep-4096-sha1-aes-256, rsa-oaep-4096-sha256,
        rsa-oaep-4096-sha256-aes-256.

     --protection-level=PROTECTION_LEVEL
        Protection level of the import job. PROTECTION_LEVEL must be one of:
        software, hsm, hsm-single-tenant.

OPTIONAL FLAGS
     --keyring=KEYRING
        Key ring of the import job.

     --location=LOCATION
        Location of the import job.

     --single-tenant-hsm-instance=SINGLE_TENANT_HSM_INSTANCE
        The single tenant HSM instance to use for the import job.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms import-jobs create

        $ gcloud beta kms import-jobs create
```

### gcloud kms import-jobs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms import-jobs describe - get metadata for a given import job

SYNOPSIS
    gcloud kms import-jobs describe IMPORT_JOB
        [--attestation-file=ATTESTATION_FILE] [--keyring=KEYRING]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns metadata for the given import job.

    The optional flag --attestation-file specifies file to write the
    attestation into. The attestation enables the user to verify the integrity
    and provenance of the key. See https://cloud.google.com/kms/docs/attest-key
    for more information about attestations.

EXAMPLES
    The following command returns metadata for import job 'strider' within the
    keyring 'fellowship' in the location 'us-central1':

        $ gcloud kms import-jobs describe strider --keyring=fellowship \
            --location=us-central1 \
            --project=PROJECT_ID

    For import jobs with protection level HSM, use the --attestation-file flag
    to save the attestation to a local file.

        $ gcloud kms import-jobs describe strider --keyring=fellowship \
            --location=us-central1 \
            --attestation-file=path/to/attestation.dat \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     IMPORT_JOB
        Name of the import job to describe.

FLAGS
     --attestation-file=ATTESTATION_FILE
        Path to the output attestation file.

     --keyring=KEYRING
        Key ring of the import job.

     --location=LOCATION
        Location of the import job.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms import-jobs describe

        $ gcloud beta kms import-jobs describe
```

### gcloud kms import-jobs get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`KEYRING_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms import-jobs get-iam-policy - get the IAM policy for an import
        job

SYNOPSIS
    gcloud kms import-jobs get-iam-policy
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays the IAM policy associated with an import job. If formatted as
    JSON, the output can be edited and used as a policy file for
    set-iam-policy. The output includes an "etag" field identifying the version
    emitted and allowing detection of concurrent policy updates; see $ gcloud
    kms import-jobs set-iam-policy for additional details.

EXAMPLES
    To print the IAM policy for a given import job, run:

        $ gcloud kms import-jobs get-iam-policy --keyring=KEYRING_ID \
            --location=my-location my-importjob \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Import job resource - The import job for which to get the IAM policy
     binding. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument import_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       IMPORT_JOB
          ID of the import job or fully qualified identifier for the import
          job.

          To set the import_job attribute:
          + provide the argument import_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --keyring=KEYRING
          The containing keyring.

          To set the keyring attribute:
          + provide the argument import_job on the command line with a fully
            specified name;
          + provide the argument --keyring on the command line.

       --location=LOCATION
          The location of the resource.

          To set the location attribute:
          + provide the argument import_job on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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
    This command uses the cloudkms/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/kms/

NOTES
    These variants are also available:

        $ gcloud alpha kms import-jobs get-iam-policy

        $ gcloud beta kms import-jobs get-iam-policy
```

### gcloud kms import-jobs list

```text
NAME
    gcloud kms import-jobs list - lists import jobs within a keyring

SYNOPSIS
    gcloud kms import-jobs list [--keyring=KEYRING] [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all import jobs within the given keyring.

EXAMPLES
    The following command lists a maximum of five import jobs within the
    keyring 'fellowship' and location 'global':

        $ gcloud kms import-jobs list --keyring=fellowship --location=global

FLAGS
     --keyring=KEYRING
        Key ring of the import job.

     --location=LOCATION
        Location of the import job.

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

        $ gcloud alpha kms import-jobs list

        $ gcloud beta kms import-jobs list
```

### gcloud kms import-jobs remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms import-jobs remove-iam-policy-binding - remove IAM policy
        binding for a KMS import job

SYNOPSIS
    gcloud kms import-jobs remove-iam-policy-binding
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding from the IAM policy of a KMS import job. One
    binding consists of a member and a role.

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on the import job frodo with the keyring fellowship
    and location global, run:

        $ gcloud kms import-jobs remove-iam-policy-binding frodo \
            --keyring='fellowship' --location='global' \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Import job resource - The import job from which to remove the IAM policy
     binding. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument import_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       IMPORT_JOB
          ID of the import job or fully qualified identifier for the import
          job.

          To set the import_job attribute:
          + provide the argument import_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --keyring=KEYRING
          The containing keyring.

          To set the keyring attribute:
          + provide the argument import_job on the command line with a fully
            specified name;
          + provide the argument --keyring on the command line.

       --location=LOCATION
          The location of the resource.

          To set the location attribute:
          + provide the argument import_job on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudkms/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/kms/

NOTES
    These variants are also available:

        $ gcloud alpha kms import-jobs remove-iam-policy-binding

        $ gcloud beta kms import-jobs remove-iam-policy-binding
```

### gcloud kms import-jobs set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms import-jobs set-iam-policy - set the IAM policy binding for a
        KMS import job

SYNOPSIS
    gcloud kms import-jobs set-iam-policy
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given import job as defined in a JSON or YAML
    file.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Import job resource - The import job for which to set the IAM policy
     binding. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument import_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       IMPORT_JOB
          ID of the import job or fully qualified identifier for the import
          job.

          To set the import_job attribute:
          + provide the argument import_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --keyring=KEYRING
          The containing keyring.

          To set the keyring attribute:
          + provide the argument import_job on the command line with a fully
            specified name;
          + provide the argument --keyring on the command line.

       --location=LOCATION
          The location of the resource.

          To set the location attribute:
          + provide the argument import_job on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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
    This command uses the cloudkms/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/kms/

NOTES
    These variants are also available:

        $ gcloud alpha kms import-jobs set-iam-policy

        $ gcloud beta kms import-jobs set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud kms import-jobs get-iam-policy frodo \
    --keyring=fellowship \
    --location=global \
    --project=PROJECT_ID
```

### gcloud beta kms import-jobs add-iam-policy-binding

```text
NAME
    gcloud beta kms import-jobs add-iam-policy-binding - add IAM policy binding
        to a KMS import job

SYNOPSIS
    gcloud beta kms import-jobs add-iam-policy-binding
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms import-jobs create

```text
NAME
    gcloud beta kms import-jobs create - create a new import job

SYNOPSIS
    gcloud beta kms import-jobs create IMPORT_JOB --import-method=IMPORT_METHOD
        --protection-level=PROTECTION_LEVEL [--keyring=KEYRING]
        [--location=LOCATION]
        [--single-tenant-hsm-instance=SINGLE_TENANT_HSM_INSTANCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms import-jobs describe

```text
NAME
    gcloud beta kms import-jobs describe - get metadata for a given import job

SYNOPSIS
    gcloud beta kms import-jobs describe IMPORT_JOB
        [--attestation-file=ATTESTATION_FILE] [--keyring=KEYRING]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms import-jobs get-iam-policy

```text
NAME
    gcloud beta kms import-jobs get-iam-policy - get the IAM policy for an
        import job

SYNOPSIS
    gcloud beta kms import-jobs get-iam-policy
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms import-jobs list

```text
NAME
    gcloud beta kms import-jobs list - lists import jobs within a keyring

SYNOPSIS
    gcloud beta kms import-jobs list [--keyring=KEYRING] [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms import-jobs remove-iam-policy-binding

```text
NAME
    gcloud beta kms import-jobs remove-iam-policy-binding - remove IAM policy
        binding for a KMS import job

SYNOPSIS
    gcloud beta kms import-jobs remove-iam-policy-binding
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms import-jobs set-iam-policy

```text
NAME
    gcloud beta kms import-jobs set-iam-policy - set the IAM policy binding for
        a KMS import job

SYNOPSIS
    gcloud beta kms import-jobs set-iam-policy
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms import-jobs add-iam-policy-binding

```text
NAME
    gcloud alpha kms import-jobs add-iam-policy-binding - add IAM policy
        binding to a KMS import job

SYNOPSIS
    gcloud alpha kms import-jobs add-iam-policy-binding
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms import-jobs create

```text
NAME
    gcloud alpha kms import-jobs create - create a new import job

SYNOPSIS
    gcloud alpha kms import-jobs create IMPORT_JOB
        --import-method=IMPORT_METHOD --protection-level=PROTECTION_LEVEL
        [--keyring=KEYRING] [--location=LOCATION]
        [--single-tenant-hsm-instance=SINGLE_TENANT_HSM_INSTANCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms import-jobs describe

```text
NAME
    gcloud alpha kms import-jobs describe - get metadata for a given import job

SYNOPSIS
    gcloud alpha kms import-jobs describe IMPORT_JOB
        [--attestation-file=ATTESTATION_FILE] [--keyring=KEYRING]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms import-jobs get-iam-policy

```text
NAME
    gcloud alpha kms import-jobs get-iam-policy - get the IAM policy for an
        import job

SYNOPSIS
    gcloud alpha kms import-jobs get-iam-policy
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms import-jobs list

```text
NAME
    gcloud alpha kms import-jobs list - lists import jobs within a keyring

SYNOPSIS
    gcloud alpha kms import-jobs list [--keyring=KEYRING] [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms import-jobs remove-iam-policy-binding

```text
NAME
    gcloud alpha kms import-jobs remove-iam-policy-binding - remove IAM policy
        binding for a KMS import job

SYNOPSIS
    gcloud alpha kms import-jobs remove-iam-policy-binding
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms import-jobs set-iam-policy

```text
NAME
    gcloud alpha kms import-jobs set-iam-policy - set the IAM policy binding
        for a KMS import job

SYNOPSIS
    gcloud alpha kms import-jobs set-iam-policy
        (IMPORT_JOB : --keyring=KEYRING --location=LOCATION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms import-jobs add-iam-policy-binding` | `IMPORT_JOB` | POSITIONAL ARGUMENTS | ID of the import job or fully qualified identifier for the import job. |
| `gcloud kms import-jobs add-iam-policy-binding` | `--keyring=KEYRING` | POSITIONAL ARGUMENTS | The containing keyring. |
| `gcloud kms import-jobs add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resource. |
| `gcloud kms import-jobs add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud kms import-jobs add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud kms import-jobs create` | `IMPORT_JOB` | POSITIONAL ARGUMENTS | Name of the import job to create. |
| `gcloud kms import-jobs create` | `--import-method=IMPORT_METHOD` | REQUIRED FLAGS | The wrapping method to be used for incoming key material. |
| `gcloud kms import-jobs create` | `--protection-level=PROTECTION_LEVEL` | REQUIRED FLAGS | Protection level of the import job. |
| `gcloud kms import-jobs create` | `--keyring=KEYRING` | OPTIONAL FLAGS | Key ring of the import job. |
| `gcloud kms import-jobs create` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the import job. |
| `gcloud kms import-jobs create` | `--single-tenant-hsm-instance=SINGLE_TENANT_HSM_INSTANCE` | OPTIONAL FLAGS | The single tenant HSM instance to use for the import job. |
| `gcloud kms import-jobs describe` | `IMPORT_JOB` | POSITIONAL ARGUMENTS | Name of the import job to describe. |
| `gcloud kms import-jobs describe` | `--attestation-file=ATTESTATION_FILE` | FLAGS | Path to the output attestation file. |
| `gcloud kms import-jobs describe` | `--keyring=KEYRING` | FLAGS | Key ring of the import job. |
| `gcloud kms import-jobs describe` | `--location=LOCATION` | FLAGS | Location of the import job. |
| `gcloud kms import-jobs get-iam-policy` | `IMPORT_JOB` | POSITIONAL ARGUMENTS | ID of the import job or fully qualified identifier for the import job. |
| `gcloud kms import-jobs get-iam-policy` | `--keyring=KEYRING` | POSITIONAL ARGUMENTS | The containing keyring. |
| `gcloud kms import-jobs get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resource. |
| `gcloud kms import-jobs get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud kms import-jobs get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud kms import-jobs get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud kms import-jobs get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud kms import-jobs list` | `--keyring=KEYRING` | FLAGS | Key ring of the import job. |
| `gcloud kms import-jobs list` | `--location=LOCATION` | FLAGS | Location of the import job. |
| `gcloud kms import-jobs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud kms import-jobs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud kms import-jobs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud kms import-jobs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud kms import-jobs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud kms import-jobs remove-iam-policy-binding` | `IMPORT_JOB` | POSITIONAL ARGUMENTS | ID of the import job or fully qualified identifier for the import job. |
| `gcloud kms import-jobs remove-iam-policy-binding` | `--keyring=KEYRING` | POSITIONAL ARGUMENTS | The containing keyring. |
| `gcloud kms import-jobs remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resource. |
| `gcloud kms import-jobs remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud kms import-jobs remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud kms import-jobs set-iam-policy` | `IMPORT_JOB` | POSITIONAL ARGUMENTS | ID of the import job or fully qualified identifier for the import job. |
| `gcloud kms import-jobs set-iam-policy` | `--keyring=KEYRING` | POSITIONAL ARGUMENTS | The containing keyring. |
| `gcloud kms import-jobs set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resource. |
| `gcloud kms import-jobs set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/viewer` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (the help text above differs only where marked Adapted): the `list` example is introduced as listing "a maximum of five import jobs" but passes no `--limit`, whose default on this page is unlimited, so it lists every import job. Adapted (not in the official docs): `gcloud kms import-jobs list --keyring=fellowship --location=global --limit=5`, as in the `list` examples of `gcloud kms keyrings` and `gcloud kms ekm-connections`. The `hsm-single-tenant` `create` example passes `--single-tenant-hsm-instance=my_sthi`, but the `--single-tenant-hsm-instance-id` description of `gcloud kms single-tenant-hsm create` says the instance ID must "match the regular expression [a-zA-Z0-9-]{1,63}", which does not allow `_`, so no instance can have that ID; use an ID such as `my-sthi`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/import-jobs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
