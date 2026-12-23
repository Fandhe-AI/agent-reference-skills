---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/skill-encryption-spec
---

# gcloud agent-registry skill-encryption-spec

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-registry skill-encryption-spec describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry skill-encryption-spec describe - describe the Skill
        encryption spec of a location

SYNOPSIS
    gcloud agent-registry skill-encryption-spec describe --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe the Skill encryption spec of a project and location. The Skill
    encryption spec holds the Cloud KMS key that is used to encrypt Skills in
    the location.

EXAMPLES
    To describe the Skill encryption spec in location us, run:

        $ gcloud agent-registry skill-encryption-spec describe --location=us \
            --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The location of the Skill encryption spec to describe.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

OPTIONAL FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentregistry/v1 API. The full documentation for this
    API can be found at: https://docs.cloud.google.com/agent-registry/overview

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry skill-encryption-spec describe
```

### gcloud agent-registry skill-encryption-spec update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CRYPTO_KEY_ID`, `KEY_RING_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry skill-encryption-spec update - update the Skill
        encryption spec of a location

SYNOPSIS
    gcloud agent-registry skill-encryption-spec update --kms-key=KMS_KEY
        --location=LOCATION [--async] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set or change the Cloud KMS key that is used to encrypt Skills in a project
    and location.

    The Skill encryption spec can only be updated while no Skills exist in the
    project and location.

    Customer-managed encryption keys are supported only for Skills in the us
    and eu locations. The key must be in the matching Cloud KMS location: us
    for Skills in us, and europe for Skills in eu.

    Before the key is set, the Agent Registry service agent of the project,
    service-PROJECT_NUMBER@gcp-sa-agentregistry.iam.gserviceaccount.com, must
    have the Cloud KMS CryptoKey Encrypter/Decrypter role
    (roles/cloudkms.cryptoKeyEncrypterDecrypter) on the key. The update fails
    if the key doesn't exist, isn't enabled, or can't be used by the service
    agent.

EXAMPLES
    To encrypt Skills in location us with the Cloud KMS key
    projects/PROJECT_ID/locations/us/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID,
    run:

        $ gcloud agent-registry skill-encryption-spec update --location=us \
            --kms-key=projects/PROJECT_ID/locations/us/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID \
            --project=PROJECT_ID

REQUIRED FLAGS
     --kms-key=KMS_KEY
        Resource name of the Cloud KMS key that is used to encrypt Skills in
        the location, in the format
        projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING/cryptoKeys/KEY.

     Location resource - The location of the Skill encryption spec to update.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentregistry/v1 API. The full documentation for this
    API can be found at: https://docs.cloud.google.com/agent-registry/overview

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry skill-encryption-spec update
```

### gcloud alpha agent-registry skill-encryption-spec describe

```text
NAME
    gcloud alpha agent-registry skill-encryption-spec describe - describe the
        Skill encryption spec of a location

SYNOPSIS
    gcloud alpha agent-registry skill-encryption-spec describe
        --location=LOCATION [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry skill-encryption-spec update

```text
NAME
    gcloud alpha agent-registry skill-encryption-spec update - update the Skill
        encryption spec of a location

SYNOPSIS
    gcloud alpha agent-registry skill-encryption-spec update --kms-key=KMS_KEY
        --location=LOCATION [--async] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud agent-registry skill-encryption-spec describe` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud agent-registry skill-encryption-spec describe` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-registry skill-encryption-spec update` | `--kms-key=KMS_KEY` | REQUIRED FLAGS | Resource name of the Cloud KMS key that is used to encrypt Skills in the location, in the format projects/PROJECT\_ID/locations/LOCATION/keyRings/KEY\_RING/cryptoKeys/KEY. |
| `gcloud agent-registry skill-encryption-spec update` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud agent-registry skill-encryption-spec update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud agent-registry skill-encryption-spec update` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CRYPTO_KEY_ID`, `KEY_RING_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/skill-encryption-spec (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
