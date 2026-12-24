---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/vpcsc-config
---

# gcloud artifacts vpcsc-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts vpcsc-config allow

Adapted (not in the official docs): in this help text, the `allow` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts vpcsc-config allow - allow Artifact Registry remote
        repositories inside a service perimeter to retrieve data from their
        upstream sources outside of the perimeter

SYNOPSIS
    gcloud artifacts vpcsc-config allow [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Allow Artifact Registry remote repositories inside a service perimeter to
    retrieve data from their upstream sources outside of the perimeter.

    This command can fail for the following reasons:
      o Lack of Access Context Manager permissions
        (accesscontextmanager.policies.list on the organization and
        accesscontextmanager.policies.update on the organization or applicable
        access policy, included when roles/accesscontextmanager.policyEditor is
        granted on the organization).
      o The resource could be outside of the VPC SC perimeter.
      o Lack of Artifact Registry permission on the project
        (artifactregistry.vpcscconfigs.update, included in
        roles/artifactregistry.admin).

EXAMPLES
    The following command allows remote repositories in the project PROJECT_ID
    and in the region us--west1 to retrieve data from upstream sources outside
    the perimeter:

        $ gcloud artifacts vpcsc-config allow --project=PROJECT_ID \
           --location=us-west1

FLAGS
     Location resource - The Artifact Registry VPC SC config to update. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property artifacts/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property artifacts/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/

NOTES
    These variants are also available:

        $ gcloud alpha artifacts vpcsc-config allow

        $ gcloud beta artifacts vpcsc-config allow
```

### gcloud artifacts vpcsc-config deny

Adapted (not in the official docs): in this help text, the `deny` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts vpcsc-config deny - deny access to upstream sources
        outside the service perimeter for Artifact Registry remote repositories
        inside the perimeter

SYNOPSIS
    gcloud artifacts vpcsc-config deny [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deny access to upstream sources outside the service perimeter for Artifact
    Registry remote repositories inside the perimeter.

    This command can fail for the following reasons:
      o Lack of Access Context Manager permissions
        (accesscontextmanager.policies.list on the organization and
        accesscontextmanager.policies.update on the organization or applicable
        access policy, included when roles/accesscontextmanager.policyEditor is
        granted on the organization).
      o The resource could be outside of the VPC SC perimeter.
      o Lack of Artifact Registry permission on the project
        (artifactregistry.vpcscconfigs.update, included in
        roles/artifactregistry.admin).

EXAMPLES
    The following command denies access to upstream sources outside the service
    perimeter for remote repositories in the project PROJECT_ID and in the
    region us--west1:

        $ gcloud artifacts vpcsc-config deny --project=PROJECT_ID \
           --location=us-west1

FLAGS
     Location resource - The Artifact Registry VPC SC config to update. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property artifacts/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property artifacts/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/

NOTES
    These variants are also available:

        $ gcloud alpha artifacts vpcsc-config deny

        $ gcloud beta artifacts vpcsc-config deny
```

### gcloud artifacts vpcsc-config describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts vpcsc-config describe - describe the current Artifact
        Registry configuration for VPC Service Controls

SYNOPSIS
    gcloud artifacts vpcsc-config describe [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe the current Artifact Registry configuration for VPC Service
    Controls.

    This command can fail for the following reasons:
      o Lack of Access Context Manager permissions
        (accesscontextmanager.policies.list on the organization and
        accesscontextmanager.policies.get on the organization or applicable
        access policy, included when roles/accesscontextmanager.policyReader or
        roles/accesscontextmanager.policyEditor is granted on the
        organization).
      o The resource could be outside of the VPC SC perimeter.
      o Lack of Artifact Registry permission on the project
        (artifactregistry.vpcscconfigs.get, included in
        roles/artifactregistry.reader and roles/artifactregistry.admin).

EXAMPLES
    The following command returns the current VPC Service Controls
    configuration for the project PROJECT_ID and region us-west1:

        $ gcloud artifacts vpcsc-config describe --project=PROJECT_ID \
           --location=us-west1

FLAGS
     Location resource - The Artifact Registry VPC SC configs to describe. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property artifacts/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property artifacts/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/

NOTES
    These variants are also available:

        $ gcloud alpha artifacts vpcsc-config describe

        $ gcloud beta artifacts vpcsc-config describe
```

### gcloud beta artifacts vpcsc-config allow

```text
NAME
    gcloud beta artifacts vpcsc-config allow - allow Artifact Registry remote
        repositories inside a service perimeter to retrieve data from their
        upstream sources outside of the perimeter

SYNOPSIS
    gcloud beta artifacts vpcsc-config allow [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts vpcsc-config deny

```text
NAME
    gcloud beta artifacts vpcsc-config deny - deny access to upstream sources
        outside the service perimeter for Artifact Registry remote repositories
        inside the perimeter

SYNOPSIS
    gcloud beta artifacts vpcsc-config deny [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts vpcsc-config describe

```text
NAME
    gcloud beta artifacts vpcsc-config describe - describe the current Artifact
        Registry configuration for VPC Service Controls

SYNOPSIS
    gcloud beta artifacts vpcsc-config describe [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts vpcsc-config allow

```text
NAME
    gcloud alpha artifacts vpcsc-config allow - allow Artifact Registry remote
        repositories inside a service perimeter to retrieve data from their
        upstream sources outside of the perimeter

SYNOPSIS
    gcloud alpha artifacts vpcsc-config allow [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts vpcsc-config deny

```text
NAME
    gcloud alpha artifacts vpcsc-config deny - deny access to upstream sources
        outside the service perimeter for Artifact Registry remote repositories
        inside the perimeter

SYNOPSIS
    gcloud alpha artifacts vpcsc-config deny [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts vpcsc-config describe

```text
NAME
    gcloud alpha artifacts vpcsc-config describe - describe the current
        Artifact Registry configuration for VPC Service Controls

SYNOPSIS
    gcloud alpha artifacts vpcsc-config describe [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts vpcsc-config allow` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud artifacts vpcsc-config deny` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud artifacts vpcsc-config describe` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `allow` / `deny` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/vpcsc-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
