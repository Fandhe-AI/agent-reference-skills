---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/skills/revisions
---

# gcloud agent-registry skills revisions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-registry skills revisions create

Adapted (not in the official docs): in this help text, the `gcloud agent-registry skills revisions create` example adds the arguments that the SYNOPSIS requires (`REVISION --location=LOCATION --skill=SKILL`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry skills revisions create - create a Skill Revision

SYNOPSIS
    gcloud agent-registry skills revisions create
        (REVISION : --location=LOCATION --skill=SKILL) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [--request-id=REQUEST_ID]
        [--payload=PAYLOAD | [--gcs-source-uri=GCS_SOURCE_URI
          : --gcs-source-generation=GCS_SOURCE_GENERATION]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Skill Revision

EXAMPLES
    To create the Skill Revision, run:

        $ gcloud agent-registry skills revisions create REVISION --location=LOCATION --skill=SKILL --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Revision resource - Identifier. Resource name of the SkillRevision.
     Format:
     projects/{project}/locations/{location}/skills/{skill}/revisions/{revision}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument revision on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument revision on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the revision resource.

          To set the location attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --skill=SKILL
          The skill id of the revision resource.

          To set the skill attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --skill on the command line.

FLAGS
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

     --request-id=REQUEST_ID
        Signed UUID request idempotency token.

     Arguments for the source.

     At most one of these can be specified:

       Direct write-only raw archive payload upload.

       --payload=PAYLOAD
          Local path to the ZIP archive payload containing the skill.

       Specifications for Cloud Storage objects.

       --gcs-source-uri=GCS_SOURCE_URI
          Cloud Storage object URI. Format: gs://{bucket_name}/{object_name}

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --gcs-source-generation=GCS_SOURCE_GENERATION
          Cloud Storage object generation ID. If not specified, the latest
          generation is used.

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

        $ gcloud alpha agent-registry skills revisions create
```

### gcloud agent-registry skills revisions delete

Adapted (not in the official docs): in this help text, the `gcloud agent-registry skills revisions delete` example adds the arguments that the SYNOPSIS requires (`REVISION --location=LOCATION --skill=SKILL`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry skills revisions delete - delete skillRevisions

SYNOPSIS
    gcloud agent-registry skills revisions delete
        (REVISION : --location=LOCATION --skill=SKILL) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a skillRevision

EXAMPLES
    To delete the skillRevision, run:

        $ gcloud agent-registry skills revisions delete REVISION --location=LOCATION --skill=SKILL --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Revision resource - Target revision name to remove. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument revision on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument revision on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the revision resource.

          To set the location attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --skill=SKILL
          The skill id of the revision resource.

          To set the skill attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --skill on the command line.

FLAGS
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

     --request-id=REQUEST_ID
        Signed UUID request idempotency token.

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

        $ gcloud alpha agent-registry skills revisions delete
```

### gcloud agent-registry skills revisions describe

Adapted (not in the official docs): in this help text, the `gcloud agent-registry skills revisions describe` example adds the arguments that the SYNOPSIS requires (`REVISION --location=LOCATION --skill=SKILL`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry skills revisions describe - describe skillRevisions

SYNOPSIS
    gcloud agent-registry skills revisions describe
        (REVISION : --location=LOCATION --skill=SKILL)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a skillRevision

EXAMPLES
    To describe the skillRevision, run:

        $ gcloud agent-registry skills revisions describe REVISION --location=LOCATION --skill=SKILL --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Revision resource - Target revision name. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument revision on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument revision on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the revision resource.

          To set the location attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --skill=SKILL
          The skill id of the revision resource.

          To set the skill attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --skill on the command line.

FLAGS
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

        $ gcloud alpha agent-registry skills revisions describe
```

### gcloud agent-registry skills revisions download

Adapted (not in the official docs): in this help text, the `download` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SKILL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry skills revisions download - download the payload of a
        Skill Revision

SYNOPSIS
    gcloud agent-registry skills revisions download
        (REVISION : --location=LOCATION --skill=SKILL)
        --destination=DESTINATION [--allow-overwrite] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Downloads the raw ZIP archive of a skill revision. The skill must be in the
    ACTIVE or DEPRECATED state to download revision content.

EXAMPLES
    To download a revision named 'v1' for a skill named SKILL_ID in us-central1
    to the local path ./my-skill-payload.zip:

        $ gcloud agent-registry skills revisions download v1 \
          --skill=SKILL_ID --location=us-central1 \
          --destination="./my-skill-payload.zip" \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Revision resource - The Skill Revision to download. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument revision on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument revision on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the revision.

          To set the location attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --skill=SKILL
          The Skill ID for the revision.

          To set the skill attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --skill on the command line.

REQUIRED FLAGS
     --destination=DESTINATION
        The path (directory or file) where you want to download the payload.

OPTIONAL FLAGS
     --allow-overwrite
        Overwrite the local file if it already exists.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry skills revisions download
```

### gcloud agent-registry skills revisions list

Adapted (not in the official docs): in this help text, the `gcloud agent-registry skills revisions list` example adds the arguments that the SYNOPSIS requires (`--skill=SKILL --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry skills revisions list - list skillRevisions

SYNOPSIS
    gcloud agent-registry skills revisions list
        (--skill=SKILL : --location=LOCATION) [--endpoint-mode=ENDPOINT_MODE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List skillRevisions

EXAMPLES
    To list all skillRevisions, run:

        $ gcloud agent-registry skills revisions list --skill=SKILL --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Skill resource - Parent logical container name to query. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --skill on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --skill=SKILL
          ID of the skill or fully qualified identifier for the skill.

          To set the skill attribute:
          + provide the argument --skill on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the skill resource.

          To set the location attribute:
          + provide the argument --skill on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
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

        $ gcloud alpha agent-registry skills revisions list
```

### gcloud alpha agent-registry skills revisions create

```text
NAME
    gcloud alpha agent-registry skills revisions create - create skillRevisions

SYNOPSIS
    gcloud alpha agent-registry skills revisions create
        (REVISION : --location=LOCATION --skill=SKILL) [--async]
        [--request-id=REQUEST_ID]
        [--payload=PAYLOAD | [--gcs-source-uri=GCS_SOURCE_URI
          : --gcs-source-generation=GCS_SOURCE_GENERATION]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry skills revisions delete

```text
NAME
    gcloud alpha agent-registry skills revisions delete - delete skillRevisions

SYNOPSIS
    gcloud alpha agent-registry skills revisions delete
        (REVISION : --location=LOCATION --skill=SKILL) [--async]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry skills revisions describe

```text
NAME
    gcloud alpha agent-registry skills revisions describe - describe
        skillRevisions

SYNOPSIS
    gcloud alpha agent-registry skills revisions describe
        (REVISION : --location=LOCATION --skill=SKILL) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry skills revisions download

```text
NAME
    gcloud alpha agent-registry skills revisions download - download the
        payload of a Skill Revision

SYNOPSIS
    gcloud alpha agent-registry skills revisions download
        (REVISION : --location=LOCATION --skill=SKILL)
        --destination=DESTINATION [--allow-overwrite] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry skills revisions list

```text
NAME
    gcloud alpha agent-registry skills revisions list - list skillRevisions

SYNOPSIS
    gcloud alpha agent-registry skills revisions list
        (--skill=SKILL : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud agent-registry skills revisions create` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud agent-registry skills revisions create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the revision resource. |
| `gcloud agent-registry skills revisions create` | `--skill=SKILL` | POSITIONAL ARGUMENTS | The skill id of the revision resource. |
| `gcloud agent-registry skills revisions create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud agent-registry skills revisions create` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-registry skills revisions create` | `--request-id=REQUEST_ID` | FLAGS | Signed UUID request idempotency token. |
| `gcloud agent-registry skills revisions create` | `--payload=PAYLOAD` | FLAGS | Local path to the ZIP archive payload containing the skill. |
| `gcloud agent-registry skills revisions create` | `--gcs-source-uri=GCS_SOURCE_URI` | FLAGS | Cloud Storage object URI. |
| `gcloud agent-registry skills revisions create` | `--gcs-source-generation=GCS_SOURCE_GENERATION` | FLAGS | Cloud Storage object generation ID. |
| `gcloud agent-registry skills revisions delete` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud agent-registry skills revisions delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the revision resource. |
| `gcloud agent-registry skills revisions delete` | `--skill=SKILL` | POSITIONAL ARGUMENTS | The skill id of the revision resource. |
| `gcloud agent-registry skills revisions delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud agent-registry skills revisions delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-registry skills revisions delete` | `--request-id=REQUEST_ID` | FLAGS | Signed UUID request idempotency token. |
| `gcloud agent-registry skills revisions describe` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud agent-registry skills revisions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the revision resource. |
| `gcloud agent-registry skills revisions describe` | `--skill=SKILL` | POSITIONAL ARGUMENTS | The skill id of the revision resource. |
| `gcloud agent-registry skills revisions describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-registry skills revisions download` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud agent-registry skills revisions download` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the revision. |
| `gcloud agent-registry skills revisions download` | `--skill=SKILL` | POSITIONAL ARGUMENTS | The Skill ID for the revision. |
| `gcloud agent-registry skills revisions download` | `--destination=DESTINATION` | REQUIRED FLAGS | The path (directory or file) where you want to download the payload. |
| `gcloud agent-registry skills revisions download` | `--allow-overwrite` | OPTIONAL FLAGS | Overwrite the local file if it already exists. |
| `gcloud agent-registry skills revisions list` | `--skill=SKILL` | REQUIRED FLAGS | ID of the skill or fully qualified identifier for the skill. |
| `gcloud agent-registry skills revisions list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the skill resource. |
| `gcloud agent-registry skills revisions list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-registry skills revisions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud agent-registry skills revisions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud agent-registry skills revisions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud agent-registry skills revisions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud agent-registry skills revisions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `download` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SKILL_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud agent-registry skills revisions create` (added: `REVISION --location=LOCATION --skill=SKILL`); `gcloud agent-registry skills revisions delete` (added: `REVISION --location=LOCATION --skill=SKILL`); `gcloud agent-registry skills revisions describe` (added: `REVISION --location=LOCATION --skill=SKILL`); `gcloud agent-registry skills revisions list` (added: `--skill=SKILL --location=LOCATION`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/skills/revisions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
