---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/providers/create-x509
---

# gcloud iam workload-identity-pools providers create-x509

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workload-identity-pools providers create-x509

Adapted (not in the official docs): in this help text, the `create-x509` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROVIDER_ID`), also in its description; the default mapping for AWS providers in the `--attribute-mapping` description writes the value of `"attribute.aws_role"` as one string (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workload-identity-pools providers create-x509 - create a new
        X.509 workload identity pool provider

SYNOPSIS
    gcloud iam workload-identity-pools providers create-x509
        (PROVIDER : --location=LOCATION
          --workload-identity-pool=WORKLOAD_IDENTITY_POOL)
        --trust-store-config-path=TRUST_STORE_CONFIG_PATH
        [--attribute-condition=ATTRIBUTE_CONDITION]
        [--attribute-mapping=[KEY=VALUE,...]] [--description=DESCRIPTION]
        [--disabled] [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new X.509 workload identity pool provider.

EXAMPLES
    The following command creates a disabled X.509 workload identity pool
    provider in the default project with the ID
    PROVIDER_ID. Explicit values for all required and
    optional parameters are provided.

        $ gcloud iam workload-identity-pools providers create-x509 \
            PROVIDER_ID --location="global" \
            --workload-identity-pool="my-workload-identity-pool" \
            --display-name="My workload pool provider" \
            --description="My workload pool provider description" \
            --disabled --attribute-mapping="google.subject=assertion.sub" \
            --attribute-condition="true" \
            --trust-store-config-path="path/to/config/file.yaml" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workload identity pool provider resource - The workload identity pool
     provider to create. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument provider on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PROVIDER
          ID of the workload identity pool provider or fully qualified
          identifier for the workload identity pool provider.

          To set the provider attribute:
          + provide the argument provider on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument provider on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --workload-identity-pool=WORKLOAD_IDENTITY_POOL
          The ID to use for the pool, which becomes the final component of the
          resource name. This value should be 4-32 characters, and may contain
          the characters [a-z0-9-]. The prefix gcp- is reserved for use by
          Google, and may not be specified.

          To set the workload-identity-pool attribute:
          + provide the argument provider on the command line with a fully
            specified name;
          + provide the argument --workload-identity-pool on the command
            line.

REQUIRED FLAGS
     --trust-store-config-path=TRUST_STORE_CONFIG_PATH
        YAML file with configuration metadata for the X.509 identity provider.
        Example file format:            trustStore:
              trustAnchors:
              - pemCertificate: "-----BEGIN CERTIFICATE-----
              <certificate>
              -----END CERTIFICATE-----"
              intermediateCas:
              - pemCertificate: "-----BEGIN CERTIFICATE-----
              <certificate>
              -----END CERTIFICATE-----"

OPTIONAL FLAGS
     --attribute-condition=ATTRIBUTE_CONDITION
        A Common Expression Language (https://opensource.google/projects/cel)
        expression, in plain text, to restrict what otherwise valid
        authentication credentials issued by the provider should not be
        accepted.

        The expression must output a boolean representing whether to allow the
        federation.

        The following keywords may be referenced in the expressions:

        * assertion: JSON representing the authentication credential issued
          by the provider.
        * google: The Google attributes mapped from the assertion in the
          attribute_mappings.
        * attribute: The custom attributes mapped from the assertion in the
          attribute_mappings.

        The maximum length of the attribute condition expression is 4096
        characters. If unspecified, all valid authentication credential are
        accepted.

        The following example shows how to only allow credentials with a mapped
        google.groups value of admins:

            "'admins' in google.groups"

     --attribute-mapping=[KEY=VALUE,...]
        Maps attributes from authentication credentials issued by an external
        identity provider to Google Cloud attributes, such as subject and
        segment.

        Each key must be a string specifying the Google Cloud IAM attribute to
        map to.

        The following keys are supported:

        * google.subject: The principal IAM is authenticating. You can
          reference this value in IAM bindings. This is also the subject that
          appears in Cloud Logging logs. Cannot exceed 127 bytes.

        * google.groups: Groups the external identity belongs to. You can
          grant groups access to resources using an IAM principalSet binding;
          access applies to all members of the group.

        You can also provide custom attributes by specifying
        attribute.{custom_attribute}, where {custom_attribute} is the name of
        the custom attribute to be mapped. You can define a maximum of 50
        custom attributes. The maximum length of a mapped attribute key is 100
        characters, and the key can only contain the characters [a-z0-9_].

        You can reference these attributes in IAM policies to define
        fine-grained access for a workload to Google Cloud resources. For
        example:

        * google.subject:
          principal://iam.googleapis.com/projects/{project}/locations/{location}/workloadIdentityPools/{pool}/subject/{value}

        * google.groups:
          principalSet://iam.googleapis.com/projects/{project}/locations/{location}/workloadIdentityPools/{pool}/group/{value}

        * attribute.{custom_attribute}:
          principalSet://iam.googleapis.com/projects/{project}/locations/{location}/workloadIdentityPools/{pool}/attribute.{custom_attribute}/{value}

        Each value must be a Common Expression Language
        (https://opensource.google/projects/cel) function that maps an identity
        provider credential to the normalized attribute specified by the
        corresponding map key.

        You can use the assertion keyword in the expression to access a JSON
        representation of the authentication credential issued by the provider.

        The maximum length of an attribute mapping expression is 2048
        characters. When evaluated, the total size of all mapped attributes
        must not exceed 8KB.

        For AWS providers, the following rules apply:

        * If no attribute mapping is defined, the following default mapping
          applies:

            {
              "google.subject":"assertion.arn",
              "attribute.aws_role":
                  "assertion.arn.contains('assumed-role') ? assertion.arn.extract('{account_arn}assumed-role/')   + 'assumed-role/'   + assertion.arn.extract('assumed-role/{role_name}/') : assertion.arn",
            }

        * If any custom attribute mappings are defined, they must include a
          mapping to the google.subject attribute.

        For OIDC providers, the following rules apply:

        * Custom attribute mappings must be defined, and must include a
          mapping to the google.subject attribute. For example, the following
          maps the sub claim of the incoming credential to the subject
          attribute on a Google token.

            {"google.subject": "assertion.sub"}

     --description=DESCRIPTION
        A description for the provider. Cannot exceed 256 characters.

     --disabled
        Whether the provider is disabled. You cannot use a disabled provider to
        exchange tokens. However, existing tokens still grant access.

     --display-name=DISPLAY_NAME
        A display name for the provider. Cannot exceed 32 characters.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud iam workload-identity-pools providers create-x509 PROVIDER_ID \
    --location="global" \
    --workload-identity-pool="my-workload-identity-pool" \
    --display-name="My workload pool provider" \
    --description="My workload pool provider description" \
    --disabled \
    --attribute-mapping="google.subject=assertion.subject.dn.cn" \
    --attribute-condition="true" \
    --trust-store-config-path="path/to/config/file.yaml" \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workload-identity-pools providers create-x509` | `PROVIDER` | POSITIONAL ARGUMENTS | ID of the workload identity pool provider or fully qualified identifier for the workload identity pool provider. |
| `gcloud iam workload-identity-pools providers create-x509` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam workload-identity-pools providers create-x509` | `--workload-identity-pool=WORKLOAD_IDENTITY_POOL` | POSITIONAL ARGUMENTS | The ID to use for the pool, which becomes the final component of the resource name. |
| `gcloud iam workload-identity-pools providers create-x509` | `--trust-store-config-path=TRUST_STORE_CONFIG_PATH` | REQUIRED FLAGS | YAML file with configuration metadata for the X.509 identity provider. |
| `gcloud iam workload-identity-pools providers create-x509` | `--attribute-condition=ATTRIBUTE_CONDITION` | OPTIONAL FLAGS | A Common Expression Language (https://opensource.google/projects/cel) expression, in plain text, to restrict what otherwise valid authentication credentials issued by the provider should not be accepted. |
| `gcloud iam workload-identity-pools providers create-x509` | `--attribute-mapping=[KEY=VALUE,...]` | OPTIONAL FLAGS | Maps attributes from authentication credentials issued by an external identity provider to Google Cloud attributes, such as subject and segment. |
| `gcloud iam workload-identity-pools providers create-x509` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A description for the provider. |
| `gcloud iam workload-identity-pools providers create-x509` | `--disabled` | OPTIONAL FLAGS | Whether the provider is disabled. |
| `gcloud iam workload-identity-pools providers create-x509` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | A display name for the provider. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create-x509` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PROVIDER_ID`), also in their descriptions.
- Corrected from the official docs: the default attribute mapping for AWS providers in the `--attribute-mapping` description (a JSON block in the flag definition, `command_lib/iam/flags.yaml` of Google Cloud CLI 593.0.0) writes the value of `"attribute.aws_role"` as five adjacent string literals on separate lines (`"assertion.arn.contains('assumed-role')"`, `" ? assertion.arn.extract('{account_arn}assumed-role/')"`, `"   + 'assumed-role/'"`, `"   + assertion.arn.extract('assumed-role/{role_name}/')"` and `" : assertion.arn"`), which neither `json.loads` nor `googlecloudsdk.core.yaml.load` of Google Cloud CLI 593.0.0 can parse ("Expecting ',' delimiter"; "while parsing a flow mapping"). This page writes them as one string, their concatenation with the spaces inside the literals (Adapted); the comma before `}` is left as in the help, which `googlecloudsdk.core.yaml.load` reads. The block shows the mapping that applies when no attribute mapping is defined; it is not a file that this command reads, and `--attribute-mapping` itself takes `KEY=VALUE` pairs (`[KEY=VALUE,...]`).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the X.509 example maps `google.subject=assertion.sub`, which is the OIDC claim form; X.509 mappings use certificate attributes, so the runnable form uses `google.subject=assertion.subject.dn.cn` (the default mapping for X.509 providers).
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the provider ID `my-workload-identity-pool-provider` (34 characters) exceeds the 4-32 character limit of a provider ID, so the runnable form uses `my-provider`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/providers/create-x509 (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
