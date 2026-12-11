---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/single-tenant-hsm/proposal
---

# gcloud kms single-tenant-hsm proposal

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms single-tenant-hsm proposal approve

Adapted (not in the official docs): in this help text, the `approve` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms single-tenant-hsm proposal approve - approve a single tenant HSM
        instance proposal

SYNOPSIS
    gcloud kms single-tenant-hsm proposal approve
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        (--quorum-challenge-replies=QUORUM_CHALLENGE_REPLIES
          --required-challenge-replies=REQUIRED_CHALLENGE_REPLIES)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command approves a single tenant HSM instance proposal with
    quorum challenge replies:

        $ gcloud kms single-tenant-hsm proposal approve \
            projects/PROJECT_ID/locations/us-east1/singleTenantHsmInstances/ my_sthi/proposals/my_proposal \
            --quorum-challenge-replies="[('signed_challenge_1.txt','public_key_1.pem'),
    ('signed_challenge_2.txt','public_key_2.pem'),
    ('signed_challenge_3.txt','public_key_3.pem')]"

    To approve a proposal with required challenges and quorum challenges:

        $ gcloud kms single-tenant-hsm proposal approve \
            projects/PROJECT_ID/locations/us-east1/singleTenantHsmInstances/ my_sthi/proposals/my_proposal \
            --required-challenge-replies="[('required_challenge.txt','public_key_1.pem')]" \
            --quorum-challenge-replies="[('quorum_challenge_1.txt','public_key_2.pem'),
    ('quorum_challenge_2.txt','public_key_3.pem')]"

POSITIONAL ARGUMENTS
     SingleTenantHsmInstanceProposal resource - The KMS single tenant HSM
     instance proposal resource. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument single_tenant_hsm_instance_proposal on the
        command line with a fully specified name;
      * set the property core/project.

     This must be specified.

       SINGLE_TENANT_HSM_INSTANCE_PROPOSAL
          ID of the singleTenantHsmInstanceProposal or fully qualified
          identifier for the singleTenantHsmInstanceProposal.

          To set the proposal attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Google Cloud location for the singleTenantHsmInstanceProposal.

          To set the location attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE
          The KMS single tenant HSM instance of the
          singleTenantHsmInstanceProposal.

          To set the single_tenant_hsm_instance attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line with a fully specified name;
          + provide the argument --single_tenant_hsm_instance on the command
            line.

REQUIRED FLAGS
     Approval payload for the proposal.

     At least one of these must be specified:

       --quorum-challenge-replies=QUORUM_CHALLENGE_REPLIES
          The challenge replies to approve the proposal. Challenge replies can
          be sent across multiple requests. Each tuple should be
          ("signed_challenge_file", "public_key_file").

       --required-challenge-replies=REQUIRED_CHALLENGE_REPLIES
          A list of tuples, each containing the file paths for a required
          challenge reply. Each tuple should be ("signed_challenge_file",
          "public_key_file").

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms single-tenant-hsm proposal approve

        $ gcloud beta kms single-tenant-hsm proposal approve
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud kms single-tenant-hsm proposal approve projects/PROJECT_ID/locations/us-east1/singleTenantHsmInstances/SINGLE_TENANT_HSM_INSTANCE_ID/proposals/my_proposal \
    --quorum-challenge-replies="[('signed_challenge_1.txt','public_key_1.pem'), ('signed_challenge_2.txt','public_key_2.pem'), ('signed_challenge_3.txt','public_key_3.pem')]"

gcloud kms single-tenant-hsm proposal approve projects/PROJECT_ID/locations/us-east1/singleTenantHsmInstances/SINGLE_TENANT_HSM_INSTANCE_ID/proposals/my_proposal \
    --required-challenge-replies="[('required_challenge.txt','public_key_1.pem')]" \
    --quorum-challenge-replies="[('quorum_challenge_1.txt','public_key_2.pem'), ('quorum_challenge_2.txt','public_key_3.pem')]"
```

### gcloud kms single-tenant-hsm proposal create

```text
NAME
    gcloud kms single-tenant-hsm proposal create - create a single tenant HSM
        instance proposal

SYNOPSIS
    gcloud kms single-tenant-hsm proposal create
        (SINGLE_TENANT_HSM_INSTANCE : --location=LOCATION)
        --operation-type=OPERATION_TYPE
        [--crypto-key-version-name=CRYPTO_KEY_VERSION_NAME]
        [--member-public-key-pem=MEMBER_PUBLIC_KEY_PEM]
        [--required-approver-count=REQUIRED_APPROVER_COUNT]
        [--single-tenant-hsm-instance-proposal-id=SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID]
        [--two-factor-public-key-pem=TWO_FACTOR_PUBLIC_KEY_PEM]
        [--two-factor-public-key-pems=[PEM_FILE_PATH,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
        $ gcloud kms single-tenant-hsm proposal create
          my_stchi
          --location=us-central1 \
          --required-approver-count=1  \
          --two-factor-public-key-pems=public_key_1.pem,public_key_2.pem

POSITIONAL ARGUMENTS
     SingleTenantHsmInstance resource - The KMS single tenant HSM instance
     resource. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument single_tenant_hsm_instance on the command line
        with a fully specified name;
      * set the property core/project.

     This must be specified.

       SINGLE_TENANT_HSM_INSTANCE
          ID of the singleTenantHsmInstance or fully qualified identifier for
          the singleTenantHsmInstance.

          To set the single_tenant_hsm_instance attribute:
          + provide the argument single_tenant_hsm_instance on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Google Cloud location for the singleTenantHsmInstance.

          To set the location attribute:
          + provide the argument single_tenant_hsm_instance on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --operation-type=OPERATION_TYPE
        The type of operation for the single tenant HSM instance proposal.

OPTIONAL FLAGS
     --crypto-key-version-name=CRYPTO_KEY_VERSION_NAME
        ID to use for the crypto key version. This field is required for
        upgrade_key_trust operation type.

     --member-public-key-pem=MEMBER_PUBLIC_KEY_PEM
        The PEM file containing the public key of the quorum member to add or
        remove. This field is required for add_quorum_member and
        remove_quorum_member operation types.

     --required-approver-count=REQUIRED_APPROVER_COUNT
        The number of approvers required for the single tenant HSM instance.
        This is the M value used for M of N quorum. Must be greater than or
        equal to 1 and less than or equal to the total approver count of the
        single tenant HSM instance minus 1. This field is required for the
        register_2fa_keys operation type.

     --single-tenant-hsm-instance-proposal-id=SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID
        The ID to use for the single tenant HSM instance proposal, which will
        become the final component of the single tenant HSM instance resource
        name.

     --two-factor-public-key-pem=TWO_FACTOR_PUBLIC_KEY_PEM
        PEM file containing the two-factor public key. This field is required
        for upgrade_key_trust operation type.

     --two-factor-public-key-pems=[PEM_FILE_PATH,...]
        The PEM files containing the two factor public keys 2FA keys for M of N
        quorum auth tenant HSM instance. This field is required for
        register_2fa_keys operation type.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms single-tenant-hsm proposal create

        $ gcloud beta kms single-tenant-hsm proposal create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud kms single-tenant-hsm proposal create SINGLE_TENANT_HSM_INSTANCE_ID \
    --location=LOCATION \
    --operation-type=OPERATION_TYPE \
    --project=PROJECT_ID
```

### gcloud kms single-tenant-hsm proposal delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms single-tenant-hsm proposal delete - delete a single tenant HSM
        instance proposal

SYNOPSIS
    gcloud kms single-tenant-hsm proposal delete
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command deletes a single tenant HSM instance proposal:

        $ gcloud kms single-tenant-hsm proposal delete \
            projects/PROJECT_ID/locations/us-east1/singleTenantHsmInstances/ my_sthi/proposals/my_proposal

POSITIONAL ARGUMENTS
     SingleTenantHsmInstanceProposal resource - The KMS single tenant HSM
     instance proposal resource. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument single_tenant_hsm_instance_proposal on the
        command line with a fully specified name;
      * set the property core/project.

     This must be specified.

       SINGLE_TENANT_HSM_INSTANCE_PROPOSAL
          ID of the singleTenantHsmInstanceProposal or fully qualified
          identifier for the singleTenantHsmInstanceProposal.

          To set the proposal attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Google Cloud location for the singleTenantHsmInstanceProposal.

          To set the location attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE
          The KMS single tenant HSM instance of the
          singleTenantHsmInstanceProposal.

          To set the single_tenant_hsm_instance attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line with a fully specified name;
          + provide the argument --single_tenant_hsm_instance on the command
            line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms single-tenant-hsm proposal delete

        $ gcloud beta kms single-tenant-hsm proposal delete
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud kms single-tenant-hsm proposal delete projects/PROJECT_ID/locations/us-east1/singleTenantHsmInstances/SINGLE_TENANT_HSM_INSTANCE_ID/proposals/my_proposal
```

### gcloud kms single-tenant-hsm proposal describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms single-tenant-hsm proposal describe - get metadata for a single
        tenant HSM instance proposal

SYNOPSIS
    gcloud kms single-tenant-hsm proposal describe
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command returns the metadata for the single tenant HSM
    instance proposal with the name my_proposal, of the instance my_sthi, and
    in the location us-east1 using the fully specified resource name.

        $ gcloud kms single-tenant-hsm proposal describe \
            projects/PROJECT_ID/locations/us-east1/singleTenantHsmInstances/my_sthi/proposals/my_proposal

    The following command returns the metadata for the single tenant HSM
    instance proposal with the name SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID, of the instance my_sthi, and
    in the location us-east1 using the location, instance id, and proposal id.

        $ gcloud kms single-tenant-hsm proposal describe SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID \
            --single_tenant_hsm_instance=my_sthi --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SingleTenantHsmInstanceProposal resource - The KMS single tenant HSM
     instance proposal resource. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument single_tenant_hsm_instance_proposal on the
        command line with a fully specified name;
      * set the property core/project.

     This must be specified.

       SINGLE_TENANT_HSM_INSTANCE_PROPOSAL
          ID of the singleTenantHsmInstanceProposal or fully qualified
          identifier for the singleTenantHsmInstanceProposal.

          To set the proposal attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Google Cloud location for the singleTenantHsmInstanceProposal.

          To set the location attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE
          The KMS single tenant HSM instance of the
          singleTenantHsmInstanceProposal.

          To set the single_tenant_hsm_instance attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line with a fully specified name;
          + provide the argument --single_tenant_hsm_instance on the command
            line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms single-tenant-hsm proposal describe

        $ gcloud beta kms single-tenant-hsm proposal describe
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud kms single-tenant-hsm proposal describe projects/PROJECT_ID/locations/us-east1/singleTenantHsmInstances/SINGLE_TENANT_HSM_INSTANCE_ID/proposals/my_proposal

gcloud kms single-tenant-hsm proposal describe SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID \
    --single_tenant_hsm_instance=my-sthi \
    --location=us-east1 \
    --project=PROJECT_ID
```

### gcloud kms single-tenant-hsm proposal execute

Adapted (not in the official docs): in this help text, the `execute` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms single-tenant-hsm proposal execute - executes a single tenant
        HSM proposal

SYNOPSIS
    gcloud kms single-tenant-hsm proposal execute
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Executes a single tenant HSM proposal. The proposal must be in an approved
    state.

EXAMPLES
    The following command executes a single tenant HSM proposal named
    my_proposal associated with the single tenant HSM instance my_sthi within
    the location us-central1 with the fully specified name.

        $ gcloud kms single-tenant-hsm proposal execute \
            projects/PROJECT_ID/locations/us-central1/singleTenantHsmInstances/ my_sthi/proposals/my_proposal

    The following command executes a single tenant HSM proposal named
    SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID associated with the single tenant HSM instance my_sthi within
    the location us-central1 using the location, single-tenant-hsm-instance,
    and proposal id.

        $ gcloud kms single-tenant-hsm proposal execute SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID \
            --location=us-central1 --single_tenant_hsm_instance=my_sthi \
            proposal_id=my_proposal \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SingleTenantHsmInstanceProposal resource - The KMS single tenant HSM
     instance proposal resource. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument single_tenant_hsm_instance_proposal on the
        command line with a fully specified name;
      * set the property core/project.

     This must be specified.

       SINGLE_TENANT_HSM_INSTANCE_PROPOSAL
          ID of the singleTenantHsmInstanceProposal or fully qualified
          identifier for the singleTenantHsmInstanceProposal.

          To set the proposal attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Google Cloud location for the singleTenantHsmInstanceProposal.

          To set the location attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE
          The KMS single tenant HSM instance of the
          singleTenantHsmInstanceProposal.

          To set the single_tenant_hsm_instance attribute:
          + provide the argument single_tenant_hsm_instance_proposal on the
            command line with a fully specified name;
          + provide the argument --single_tenant_hsm_instance on the command
            line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms single-tenant-hsm proposal execute

        $ gcloud beta kms single-tenant-hsm proposal execute
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud kms single-tenant-hsm proposal execute projects/PROJECT_ID/locations/us-central1/singleTenantHsmInstances/SINGLE_TENANT_HSM_INSTANCE_ID/proposals/my_proposal

gcloud kms single-tenant-hsm proposal execute SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID \
    --location=us-central1 \
    --single_tenant_hsm_instance=my-sthi \
    --project=PROJECT_ID
```

### gcloud kms single-tenant-hsm proposal list

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms single-tenant-hsm proposal list - list single tenant HSM
        instance proposals within a single tenant HSM instance

SYNOPSIS
    gcloud kms single-tenant-hsm proposal list
        (SINGLE_TENANT_HSM_INSTANCE : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all single tenant HSM instance proposals in a single tenant
    instance using the single tenant HSM instance name my_sthi and the location
    us-east1:

        $ gcloud kms single-tenant-hsm proposal list my_sthi \
            --location=us-east1

    To list all single tenant HSM instance proposals in a single tenant
    instance using the single tenant HSM instance name my_sthi and the location
    us-east1 with the full single tenant HSM instance resource name:

        $ gcloud kms single-tenant-hsm proposal list \
            projects/my-project/locations/us-east1/singleTenantHsmInstances/my_sthi

POSITIONAL ARGUMENTS
     SingleTenantHsmInstance resource - The KMS single tenant HSM instance
     resource. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument single_tenant_hsm_instance on the command line
        with a fully specified name;
      * set the property core/project.

     This must be specified.

       SINGLE_TENANT_HSM_INSTANCE
          ID of the singleTenantHsmInstance or fully qualified identifier for
          the singleTenantHsmInstance.

          To set the single_tenant_hsm_instance attribute:
          + provide the argument single_tenant_hsm_instance on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Google Cloud location for the singleTenantHsmInstance.

          To set the location attribute:
          + provide the argument single_tenant_hsm_instance on the command
            line with a fully specified name;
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

        $ gcloud alpha kms single-tenant-hsm proposal list

        $ gcloud beta kms single-tenant-hsm proposal list
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud kms single-tenant-hsm proposal list my-sthi \
    --location=us-east1

gcloud kms single-tenant-hsm proposal list projects/my-project/locations/us-east1/singleTenantHsmInstances/my-sthi
```

### gcloud beta kms single-tenant-hsm proposal approve

```text
NAME
    gcloud beta kms single-tenant-hsm proposal approve - approve a single
        tenant HSM instance proposal

SYNOPSIS
    gcloud beta kms single-tenant-hsm proposal approve
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        (--quorum-challenge-replies=QUORUM_CHALLENGE_REPLIES
          --required-challenge-replies=REQUIRED_CHALLENGE_REPLIES)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms single-tenant-hsm proposal create

```text
NAME
    gcloud beta kms single-tenant-hsm proposal create - create a single tenant
        HSM instance proposal

SYNOPSIS
    gcloud beta kms single-tenant-hsm proposal create
        (SINGLE_TENANT_HSM_INSTANCE : --location=LOCATION)
        --operation-type=OPERATION_TYPE
        [--crypto-key-version-name=CRYPTO_KEY_VERSION_NAME]
        [--member-public-key-pem=MEMBER_PUBLIC_KEY_PEM]
        [--required-approver-count=REQUIRED_APPROVER_COUNT]
        [--single-tenant-hsm-instance-proposal-id=SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID]
        [--two-factor-public-key-pem=TWO_FACTOR_PUBLIC_KEY_PEM]
        [--two-factor-public-key-pems=[PEM_FILE_PATH,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms single-tenant-hsm proposal delete

```text
NAME
    gcloud beta kms single-tenant-hsm proposal delete - delete a single tenant
        HSM instance proposal

SYNOPSIS
    gcloud beta kms single-tenant-hsm proposal delete
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms single-tenant-hsm proposal describe

```text
NAME
    gcloud beta kms single-tenant-hsm proposal describe - get metadata for a
        single tenant HSM instance proposal

SYNOPSIS
    gcloud beta kms single-tenant-hsm proposal describe
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms single-tenant-hsm proposal execute

```text
NAME
    gcloud beta kms single-tenant-hsm proposal execute - executes a single
        tenant HSM proposal

SYNOPSIS
    gcloud beta kms single-tenant-hsm proposal execute
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms single-tenant-hsm proposal list

```text
NAME
    gcloud beta kms single-tenant-hsm proposal list - list single tenant HSM
        instance proposals within a single tenant HSM instance

SYNOPSIS
    gcloud beta kms single-tenant-hsm proposal list
        (SINGLE_TENANT_HSM_INSTANCE : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms single-tenant-hsm proposal approve

```text
NAME
    gcloud alpha kms single-tenant-hsm proposal approve - approve a single
        tenant HSM instance proposal

SYNOPSIS
    gcloud alpha kms single-tenant-hsm proposal approve
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        (--quorum-challenge-replies=QUORUM_CHALLENGE_REPLIES
          --required-challenge-replies=REQUIRED_CHALLENGE_REPLIES)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms single-tenant-hsm proposal create

```text
NAME
    gcloud alpha kms single-tenant-hsm proposal create - create a single tenant
        HSM instance proposal

SYNOPSIS
    gcloud alpha kms single-tenant-hsm proposal create
        (SINGLE_TENANT_HSM_INSTANCE : --location=LOCATION)
        --operation-type=OPERATION_TYPE
        [--crypto-key-version-name=CRYPTO_KEY_VERSION_NAME]
        [--member-public-key-pem=MEMBER_PUBLIC_KEY_PEM]
        [--required-approver-count=REQUIRED_APPROVER_COUNT]
        [--single-tenant-hsm-instance-proposal-id=SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID]
        [--two-factor-public-key-pem=TWO_FACTOR_PUBLIC_KEY_PEM]
        [--two-factor-public-key-pems=[PEM_FILE_PATH,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms single-tenant-hsm proposal delete

```text
NAME
    gcloud alpha kms single-tenant-hsm proposal delete - delete a single tenant
        HSM instance proposal

SYNOPSIS
    gcloud alpha kms single-tenant-hsm proposal delete
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms single-tenant-hsm proposal describe

```text
NAME
    gcloud alpha kms single-tenant-hsm proposal describe - get metadata for a
        single tenant HSM instance proposal

SYNOPSIS
    gcloud alpha kms single-tenant-hsm proposal describe
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms single-tenant-hsm proposal execute

```text
NAME
    gcloud alpha kms single-tenant-hsm proposal execute - executes a single
        tenant HSM proposal

SYNOPSIS
    gcloud alpha kms single-tenant-hsm proposal execute
        (SINGLE_TENANT_HSM_INSTANCE_PROPOSAL : --location=LOCATION
          --single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms single-tenant-hsm proposal list

```text
NAME
    gcloud alpha kms single-tenant-hsm proposal list - list single tenant HSM
        instance proposals within a single tenant HSM instance

SYNOPSIS
    gcloud alpha kms single-tenant-hsm proposal list
        (SINGLE_TENANT_HSM_INSTANCE : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms single-tenant-hsm proposal approve` | `SINGLE_TENANT_HSM_INSTANCE_PROPOSAL` | POSITIONAL ARGUMENTS | ID of the singleTenantHsmInstanceProposal or fully qualified identifier for the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal approve` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal approve` | `--single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE` | POSITIONAL ARGUMENTS | The KMS single tenant HSM instance of the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal approve` | `--quorum-challenge-replies=QUORUM_CHALLENGE_REPLIES` | REQUIRED FLAGS | The challenge replies to approve the proposal. |
| `gcloud kms single-tenant-hsm proposal approve` | `--required-challenge-replies=REQUIRED_CHALLENGE_REPLIES` | REQUIRED FLAGS | A list of tuples, each containing the file paths for a required challenge reply. |
| `gcloud kms single-tenant-hsm proposal create` | `SINGLE_TENANT_HSM_INSTANCE` | POSITIONAL ARGUMENTS | ID of the singleTenantHsmInstance or fully qualified identifier for the singleTenantHsmInstance. |
| `gcloud kms single-tenant-hsm proposal create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the singleTenantHsmInstance. |
| `gcloud kms single-tenant-hsm proposal create` | `--operation-type=OPERATION_TYPE` | REQUIRED FLAGS | The type of operation for the single tenant HSM instance proposal. |
| `gcloud kms single-tenant-hsm proposal create` | `--crypto-key-version-name=CRYPTO_KEY_VERSION_NAME` | OPTIONAL FLAGS | ID to use for the crypto key version. |
| `gcloud kms single-tenant-hsm proposal create` | `--member-public-key-pem=MEMBER_PUBLIC_KEY_PEM` | OPTIONAL FLAGS | The PEM file containing the public key of the quorum member to add or remove. |
| `gcloud kms single-tenant-hsm proposal create` | `--required-approver-count=REQUIRED_APPROVER_COUNT` | OPTIONAL FLAGS | The number of approvers required for the single tenant HSM instance. |
| `gcloud kms single-tenant-hsm proposal create` | `--single-tenant-hsm-instance-proposal-id=SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID` | OPTIONAL FLAGS | The ID to use for the single tenant HSM instance proposal, which will become the final component of the single tenant HSM instance resource name. |
| `gcloud kms single-tenant-hsm proposal create` | `--two-factor-public-key-pem=TWO_FACTOR_PUBLIC_KEY_PEM` | OPTIONAL FLAGS | PEM file containing the two-factor public key. |
| `gcloud kms single-tenant-hsm proposal create` | `--two-factor-public-key-pems=[PEM_FILE_PATH,...]` | OPTIONAL FLAGS | The PEM files containing the two factor public keys 2FA keys for M of N quorum auth tenant HSM instance. |
| `gcloud kms single-tenant-hsm proposal delete` | `SINGLE_TENANT_HSM_INSTANCE_PROPOSAL` | POSITIONAL ARGUMENTS | ID of the singleTenantHsmInstanceProposal or fully qualified identifier for the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal delete` | `--single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE` | POSITIONAL ARGUMENTS | The KMS single tenant HSM instance of the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal describe` | `SINGLE_TENANT_HSM_INSTANCE_PROPOSAL` | POSITIONAL ARGUMENTS | ID of the singleTenantHsmInstanceProposal or fully qualified identifier for the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal describe` | `--single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE` | POSITIONAL ARGUMENTS | The KMS single tenant HSM instance of the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal execute` | `SINGLE_TENANT_HSM_INSTANCE_PROPOSAL` | POSITIONAL ARGUMENTS | ID of the singleTenantHsmInstanceProposal or fully qualified identifier for the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal execute` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal execute` | `--single_tenant_hsm_instance=SINGLE_TENANT_HSM_INSTANCE` | POSITIONAL ARGUMENTS | The KMS single tenant HSM instance of the singleTenantHsmInstanceProposal. |
| `gcloud kms single-tenant-hsm proposal list` | `SINGLE_TENANT_HSM_INSTANCE` | POSITIONAL ARGUMENTS | ID of the singleTenantHsmInstance or fully qualified identifier for the singleTenantHsmInstance. |
| `gcloud kms single-tenant-hsm proposal list` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the singleTenantHsmInstance. |
| `gcloud kms single-tenant-hsm proposal list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud kms single-tenant-hsm proposal list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud kms single-tenant-hsm proposal list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud kms single-tenant-hsm proposal list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud kms single-tenant-hsm proposal list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud kms single-tenant-hsm proposal create` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud kms single-tenant-hsm proposal create`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `approve` / `delete` / `execute` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID` (the `approve` / `delete` examples name the project only inside the full resource names of their arguments, so `PROJECT_ID` replaces the project in each of those names, `projects/PROJECT_ID/...`, instead). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SINGLE_TENANT_HSM_INSTANCE_ID`, `SINGLE_TENANT_HSM_INSTANCE_PROPOSAL_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (the help text above is verbatim): the `proposal create` example omits `--operation-type`, which the SYNOPSIS requires in every release track (REQUIRED FLAGS), and it also has no `\` after `create`. The example passes `--required-approver-count` and `--two-factor-public-key-pems`, which this page says are required for the `register_2fa_keys` operation type (in Google Cloud CLI 593.0.0, `gcloud kms single-tenant-hsm proposal create` accepts `register_2fa_keys`, `disable_sthi`, `enable_sthi`, `delete_sthi`, `add_quorum_member`, `remove_quorum_member`, `upgrade_key_trust` and `refresh_sthi`, per its error message "The operation type must be one of ..."; the release notes that added the command list the same types without `upgrade_key_trust`). The instance ID `my_stchi` contains `_`, which the `--single-tenant-hsm-instance-id` description of `gcloud kms single-tenant-hsm create` does not allow (`[a-zA-Z0-9-]{1,63}`), so the corrected form uses `my-stchi`. Adapted (not in the official docs): `gcloud kms single-tenant-hsm proposal create my-stchi --location=us-central1 --operation-type=register_2fa_keys --required-approver-count=1 --two-factor-public-key-pems=public_key_1.pem,public_key_2.pem`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `approve`, `delete` and `execute` examples write the proposal name as `projects/my-project/locations/.../singleTenantHsmInstances/ my_sthi/proposals/my_proposal`, with a space that splits it into two arguments (gcloud 593.0.0: "unrecognized arguments: my_sthi/proposals/my_proposal"); the runnable form removes the space.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `execute` example that gives the proposal ID with `--location` and `--single_tenant_hsm_instance` ends with `proposal_id=my_proposal`, an extra positional argument (gcloud 593.0.0: "unrecognized arguments: proposal_id=my_proposal"); the proposal is already given as `my_proposal`, so the runnable form drops it.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the examples use the instance ID `my_sthi`, but the `--single-tenant-hsm-instance-id` description of `gcloud kms single-tenant-hsm create` says the ID must "match the regular expression [a-zA-Z0-9-]{1,63}", which does not allow `_`; the runnable forms use `my-sthi`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/single-tenant-hsm/proposal (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
