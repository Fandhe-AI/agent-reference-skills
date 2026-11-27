---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/skills/create
---

# gcloud agent-registry skills create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-registry skills create

Adapted (not in the official docs): in this help text, the `gcloud agent-registry skills create` example adds the arguments that the SYNOPSIS requires (`SKILL --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry skills create - create skills

SYNOPSIS
    gcloud agent-registry skills create SKILL [--async]
        [--default-revision=DEFAULT_REVISION] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--endpoint-mode=ENDPOINT_MODE]
        [--location=LOCATION] [--publisher=PUBLISHER] [--request-id=REQUEST_ID]
        [--scanning-policy=SCANNING_POLICY] [--target-state=TARGET_STATE]
        [--type=TYPE]
        [--initial-revision-name=INITIAL_REVISION_NAME --payload=PAYLOAD
          | [--gcs-source-uri=GCS_SOURCE_URI
          : --gcs-source-generation=GCS_SOURCE_GENERATION]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a skill

EXAMPLES
    To create the skill, run:

        $ gcloud agent-registry skills create SKILL --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Skill resource - Identifier. Resource name of the Skill. Format:
     projects/{project}/locations/{location}/skills/{skill} The {skill} segment
     acts as the resource ID. If the skill is associated with a Publisher, this
     segment typically uses a hyphenated namespace prefix corresponding to the
     publisher (e.g., google-workspace-create-docs). This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument skill on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument skill on the command line with a fully specified
        name;
      * provide the argument --location on the command line.

     This must be specified.

       SKILL
          ID of the skill or fully qualified identifier for the skill.

          To set the skill attribute:
          + provide the argument skill on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Revision resource - The full resource name of the revision currently
     served by default (floating track). Format:
     projects/{project}/locations/{location}/skills/{skill}/revisions/{revision}
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --default-revision on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --default-revision on the command line with a
        fully specified name;
      * provide the argument --location on the command line.

     To set the skill attribute:
      * provide the argument --default-revision on the command line with a
        fully specified name.

     --default-revision=DEFAULT_REVISION
        ID of the revision or fully qualified identifier for the revision.

        To set the revision attribute:
        * provide the argument --default-revision on the command line.

     --description=DESCRIPTION
        Brief summary describing the capabilities of the skill. Maximum length
        is 2048 characters.

     --display-name=DISPLAY_NAME
        Human-readable display name of the skill. Maximum length is 128
        characters.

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

     --location=LOCATION
        For resources [skill, default-revision, publisher], provides fallback
        value for resource location attribute. When the resource's full URI
        path is not provided, location will fallback to this flag value.

     Publisher resource - The publisher resource associated with this skill.
     Format: projects/{project}/locations/{location}/publishers/{publisher} The
     publisher dictates the allowed namespace prefixes for the skill's name and
     logical skill_id (e.g., Publisher google authorizes the google-* prefix).
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --publisher on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --publisher on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     --publisher=PUBLISHER
        ID of the publisher or fully qualified identifier for the publisher.

        To set the publisher attribute:
        * provide the argument --publisher on the command line.

     --request-id=REQUEST_ID
        Signed UUID request idempotency token.

     --scanning-policy=SCANNING_POLICY
        Scanning policy for security analysis. SCANNING_POLICY must be one of:

         disabled
            Bypasses security scanning entirely.
         enabled-blocking
            Scans skills and blocks revision download/promotion if findings are
            detected.
         enabled-nonblocking
            Scans skills and reports findings without blocking
            download/promotion.

     --target-state=TARGET_STATE
        User-managed target state of the skill. TARGET_STATE must be one of:

         active
            The skill is active.
         decommissioned
            The skill is decommissioned.
         deprecated
            The skill is deprecated.
         disabled
            The skill is disabled.
         draft
            The skill is in draft.
         target-state-active
            The skill is active and can be served.
         target-state-decommissioned
            The skill is decommissioned and cannot be served.
         target-state-deprecated
            The skill is deprecated. It can still be served, but emits
            warnings.
         target-state-disabled
            The skill is disabled and cannot be served.
         target-state-draft
            The skill is in draft and cannot be served.

     --type=TYPE
        Structural deployment type (SIMPLE leaf vs COMPOSITE bundle). TYPE must
        be (only one value is supported):

         simple
            A standard, leaf executable skill containing natural language and
            code.

     Represents an immutable, versioned snapshot of a Skill package.

     --initial-revision-name=INITIAL_REVISION_NAME
        Identifier. Resource name of the SkillRevision. Format:
        projects/{project}/locations/{location}/skills/{skill}/revisions/{revision}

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

        $ gcloud alpha agent-registry skills create
```

### gcloud alpha agent-registry skills create

```text
NAME
    gcloud alpha agent-registry skills create - create skills

SYNOPSIS
    gcloud alpha agent-registry skills create SKILL [--async]
        [--default-revision=DEFAULT_REVISION] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--location=LOCATION]
        [--publisher=PUBLISHER] [--request-id=REQUEST_ID]
        [--scanning-policy=SCANNING_POLICY] [--target-state=TARGET_STATE]
        [--type=TYPE]
        [--initial-revision-name=INITIAL_REVISION_NAME --payload=PAYLOAD
          | [--gcs-source-uri=GCS_SOURCE_URI
          : --gcs-source-generation=GCS_SOURCE_GENERATION]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud agent-registry skills create` | `SKILL` | POSITIONAL ARGUMENTS | ID of the skill or fully qualified identifier for the skill. |
| `gcloud agent-registry skills create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud agent-registry skills create` | `--default-revision=DEFAULT_REVISION` | FLAGS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud agent-registry skills create` | `--description=DESCRIPTION` | FLAGS | Brief summary describing the capabilities of the skill. |
| `gcloud agent-registry skills create` | `--display-name=DISPLAY_NAME` | FLAGS | Human-readable display name of the skill. |
| `gcloud agent-registry skills create` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-registry skills create` | `--location=LOCATION` | FLAGS | For resources \[skill, default-revision, publisher\], provides fallback value for resource location attribute. |
| `gcloud agent-registry skills create` | `--publisher=PUBLISHER` | FLAGS | ID of the publisher or fully qualified identifier for the publisher. |
| `gcloud agent-registry skills create` | `--request-id=REQUEST_ID` | FLAGS | Signed UUID request idempotency token. |
| `gcloud agent-registry skills create` | `--scanning-policy=SCANNING_POLICY` | FLAGS | Scanning policy for security analysis. |
| `gcloud agent-registry skills create` | `--target-state=TARGET_STATE` | FLAGS | User-managed target state of the skill. |
| `gcloud agent-registry skills create` | `--type=TYPE` | FLAGS | Structural deployment type (SIMPLE leaf vs COMPOSITE bundle). |
| `gcloud agent-registry skills create` | `--initial-revision-name=INITIAL_REVISION_NAME` | FLAGS | Identifier. |
| `gcloud agent-registry skills create` | `--payload=PAYLOAD` | FLAGS | Local path to the ZIP archive payload containing the skill. |
| `gcloud agent-registry skills create` | `--gcs-source-uri=GCS_SOURCE_URI` | FLAGS | Cloud Storage object URI. |
| `gcloud agent-registry skills create` | `--gcs-source-generation=GCS_SOURCE_GENERATION` | FLAGS | Cloud Storage object generation ID. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples that give only the command): the example of `gcloud agent-registry skills create` (added: `SKILL --location=LOCATION`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Adapted from the official docs: the `gcloud agent-registry skills create` example also passes `--location=LOCATION`. The SYNOPSIS lists it as optional, but with a short resource ID gcloud 593.0.0 fails without it ("Failed to find attribute [location]"); alternatively pass the fully qualified resource name.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/skills/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
