---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/repositories/create
---

# gcloud artifacts repositories create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts repositories create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CRYPTO_KEY_ID`, `KEY_RING_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts repositories create - create an Artifact Registry
        repository

SYNOPSIS
    gcloud artifacts repositories create (REPOSITORY : --location=LOCATION)
        --repository-format=REPOSITORY_FORMAT [--allow-snapshot-overwrites]
        [--async] [--description=DESCRIPTION] [--disable-remote-validation]
        [--immutable-tags] [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--mode=MODE; default="NONE"] [--remote-apt-repo=REMOTE_APT_REPO]
        [--remote-apt-repo-path=REMOTE_APT_REPO_PATH]
        [--remote-docker-repo=REMOTE_DOCKER_REPO]
        [--remote-go-repo=REMOTE_GO_REPO] [--remote-mvn-repo=REMOTE_MVN_REPO]
        [--remote-npm-repo=REMOTE_NPM_REPO]
        [--remote-password-secret-version=REMOTE_PASSWORD_SECRET_VERSION]
        [--remote-python-repo=REMOTE_PYTHON_REPO]
        [--remote-repo-config-desc=REMOTE_REPO_CONFIG_DESC]
        [--remote-username=REMOTE_USERNAME] [--remote-yum-repo=REMOTE_YUM_REPO]
        [--remote-yum-repo-path=REMOTE_YUM_REPO_PATH] [--severity=SEVERITY]
        [--upstream-policy-file=FILE] [--version-policy=VERSION_POLICY]
        [--allow-vulnerability-scanning | --disable-vulnerability-scanning]
        [--clear-platform-logs | --disable-platform-logs
          | --enable-platform-logs] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Artifact Registry repository.

    This command can fail for the following reasons:
      o A repository with the same name already exists.
      o The active account does not have permission to create repositories.
      o A valid repository format was not provided.

EXAMPLES
    To create a docker repository with the name my-repo in the default project
    and location, run the following command:

        $ gcloud artifacts repositories create my-repo \
            --repository-format=docker \
            --project=PROJECT_ID \
            --location=LOCATION

    To create a docker repository my-repo with a KMS key
    projects/PROJECT_ID/locations/us/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID in the
    default project and location, run the following command:

        $ gcloud artifacts repositories create my-repo \
            --repository-format=docker \
            --kms-key=projects/PROJECT_ID/locations/us/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Repository resource - The Artifact Registry repository to create. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument repository on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the repository. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument repository on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

REQUIRED FLAGS
     --repository-format=REPOSITORY_FORMAT
        Format of the repository. REPOSITORY_FORMAT must be one of:

            apt
               APT package format.
            conda
               Conda package format.
            docker
               Docker image format.
            go
               Go module format.
            kfp
               KFP package format.
            maven
               Maven package format.
            npm
               NPM package format.
            python
               Python package format.
            yum
               YUM package format.

OPTIONAL FLAGS
     --allow-snapshot-overwrites
        (Maven only) Allow repository users to publish a snapshot that
        overwrites the same snapshot version in the repository.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description for the repository.

     --disable-remote-validation
        Do not make an HTTP request to validate the remote upstream. Not
        recommended when setting a custom remote upstream unless you are
        absolutely sure your upstream URI and any auth is valid.

     --immutable-tags
        (Docker only) Prevent changes to tagged images in the repository. Tags
        cannot be deleted or moved to a different image digest, and tagged
        images cannot be deleted.

     --kms-key=KMS_KEY
        Name of the encryption key that's used for encrypting the contents of
        the repository.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --mode=MODE; default="NONE"
        Mode is the type of the repository - Standard, Virtual or Remote. MODE
        must be one of:

         connector-repository
            Connector repository mode - fetches data from upstream without
            caching.
         none
            Repository mode not specified.
         remote-repository
            Remote repository mode - fetches data from upstream and caches it.
         standard-repository
            Standard repository mode - should be possible to write/read data to
            this repo.
         virtual-repository
            Virtual repository mode - aggregates data from several upstreams.

     --remote-apt-repo=REMOTE_APT_REPO
        (Apt only) Repository base for apt remote repository. REMOTE_APT_REPO
        must be one of: [debian, debian-snapshot, ubuntu].

     --remote-apt-repo-path=REMOTE_APT_REPO_PATH
        (Apt only) Remaining URL path to apt remote repository.

     --remote-docker-repo=REMOTE_DOCKER_REPO
        (Docker only) Repo upstream for docker remote repository.
        REMOTE_DOCKER_REPO can be either:
        * one of the following enums: [docker-hub].
        * an https custom registry uri (ex: https://my.docker.registry)

     --remote-go-repo=REMOTE_GO_REPO
        (Go only) Repo upstream for Go remote repository.
        "https://proxy.golang.org/" is the only valid value.

     --remote-mvn-repo=REMOTE_MVN_REPO
        (Maven only) Repo upstream for maven remote repository. REMOTE_MVN_REPO
        can be either:
        * one of the following enums: [maven-central].
        * an https custom registry uri (ex: https://my.maven.registry)

     --remote-npm-repo=REMOTE_NPM_REPO
        (Npm only) Repo upstream for npm remote repository. REMOTE_NPM_REPO can
        be either:
        * one of the following enums: [npmjs].
        * an https custom registry uri (ex: https://my.npm.registry)

     --remote-password-secret-version=REMOTE_PASSWORD_SECRET_VERSION
        Secret Manager secret version that contains password for the remote
        repository upstream.

     --remote-python-repo=REMOTE_PYTHON_REPO
        (Python only) Repo upstream for python remote repository.
        REMOTE_PYTHON_REPO can be either:
        * one of the following enums: [pypi].
        * an https custom registry uri (ex: https://my.python.registry)

     --remote-repo-config-desc=REMOTE_REPO_CONFIG_DESC
        The description for the remote repository config.

     --remote-username=REMOTE_USERNAME
        Remote Repository upstream registry username.

     --remote-yum-repo=REMOTE_YUM_REPO
        (Yum only) Repository base for yum remote repository. REMOTE_YUM_REPO
        must be one of: [centos, centos-debug, centos-stream, centos-vault,
        epel, rocky].

     --remote-yum-repo-path=REMOTE_YUM_REPO_PATH
        (Yum only) Remaining URL path to yum remote repository.

     --severity=SEVERITY
        The minimum severity level of logs to generate. This flag is only
        applicable when using --enable-platform-logs. SEVERITY must be one of:

         error
            Log events with severity ERROR or higher.
         info
            Log events with severity INFO or higher.

     --upstream-policy-file=FILE
        (Virtual Repositories only) is the upstreams for the Virtual
        Repository. Example of the file contents: [ { "id": "test1",
        "repository": "projects/p1/locations/us-central1/repositories/repo1",
        "priority": 1 }, { "id": "test2", "repository":
        "projects/p2/locations/us-west2/repositories/repo2", "priority": 2 } ]

     --version-policy=VERSION_POLICY
        (Maven only) The package versions that the repository will store.
        VERSION_POLICY must be one of:

         none
            (Maven only) The repository doesn't validate the version type.
         release
            (Maven only) The repository accepts release versions only.
         snapshot
            (Maven only) The repository accepts snapshot versions only.

     At most one of these can be specified:

       --allow-vulnerability-scanning
          Allow vulnerability scanning on the repository.

       --disable-vulnerability-scanning
          Disable vulnerability scanning on the repository.

     At most one of these can be specified:

       --clear-platform-logs
          Clear platform logging settings for the repository to fall back to
          project settings.

       --disable-platform-logs
          Disable platform logging for the repository.

       --enable-platform-logs
          Enable platform logging for the repository.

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

        $ gcloud alpha artifacts repositories create

        $ gcloud beta artifacts repositories create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud artifacts repositories create my-repo \
    --repository-format=docker \
    --kms-key=projects/PROJECT_ID/locations/us/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID \
    --location=us \
    --project=PROJECT_ID
```

### gcloud beta artifacts repositories create

```text
NAME
    gcloud beta artifacts repositories create - create an Artifact Registry
        repository

SYNOPSIS
    gcloud beta artifacts repositories create
        (REPOSITORY : --location=LOCATION)
        --repository-format=REPOSITORY_FORMAT [--allow-snapshot-overwrites]
        [--async] [--description=DESCRIPTION] [--kms-key=KMS_KEY]
        [--labels=[KEY=VALUE,...]] [--version-policy=VERSION_POLICY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts repositories create

```text
NAME
    gcloud alpha artifacts repositories create - create an Artifact Registry
        repository

SYNOPSIS
    gcloud alpha artifacts repositories create
        (REPOSITORY : --location=LOCATION)
        --repository-format=REPOSITORY_FORMAT [--allow-snapshot-overwrites]
        [--async] [--description=DESCRIPTION] [--kms-key=KMS_KEY]
        [--labels=[KEY=VALUE,...]] [--version-policy=VERSION_POLICY]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts repositories create` | `REPOSITORY` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts repositories create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the repository. |
| `gcloud artifacts repositories create` | `--repository-format=REPOSITORY_FORMAT` | REQUIRED FLAGS | Format of the repository. |
| `gcloud artifacts repositories create` | `--allow-snapshot-overwrites` | OPTIONAL FLAGS | (Maven only) Allow repository users to publish a snapshot that overwrites the same snapshot version in the repository. |
| `gcloud artifacts repositories create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud artifacts repositories create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description for the repository. |
| `gcloud artifacts repositories create` | `--disable-remote-validation` | OPTIONAL FLAGS | Do not make an HTTP request to validate the remote upstream. |
| `gcloud artifacts repositories create` | `--immutable-tags` | OPTIONAL FLAGS | (Docker only) Prevent changes to tagged images in the repository. |
| `gcloud artifacts repositories create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | Name of the encryption key that's used for encrypting the contents of the repository. |
| `gcloud artifacts repositories create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud artifacts repositories create` | `--mode=MODE` | OPTIONAL FLAGS | Mode is the type of the repository - Standard, Virtual or Remote. Default: "NONE". |
| `gcloud artifacts repositories create` | `--remote-apt-repo=REMOTE_APT_REPO` | OPTIONAL FLAGS | (Apt only) Repository base for apt remote repository. |
| `gcloud artifacts repositories create` | `--remote-apt-repo-path=REMOTE_APT_REPO_PATH` | OPTIONAL FLAGS | (Apt only) Remaining URL path to apt remote repository. |
| `gcloud artifacts repositories create` | `--remote-docker-repo=REMOTE_DOCKER_REPO` | OPTIONAL FLAGS | (Docker only) Repo upstream for docker remote repository. |
| `gcloud artifacts repositories create` | `--remote-go-repo=REMOTE_GO_REPO` | OPTIONAL FLAGS | (Go only) Repo upstream for Go remote repository. |
| `gcloud artifacts repositories create` | `--remote-mvn-repo=REMOTE_MVN_REPO` | OPTIONAL FLAGS | (Maven only) Repo upstream for maven remote repository. |
| `gcloud artifacts repositories create` | `--remote-npm-repo=REMOTE_NPM_REPO` | OPTIONAL FLAGS | (Npm only) Repo upstream for npm remote repository. |
| `gcloud artifacts repositories create` | `--remote-password-secret-version=REMOTE_PASSWORD_SECRET_VERSION` | OPTIONAL FLAGS | Secret Manager secret version that contains password for the remote repository upstream. |
| `gcloud artifacts repositories create` | `--remote-python-repo=REMOTE_PYTHON_REPO` | OPTIONAL FLAGS | (Python only) Repo upstream for python remote repository. |
| `gcloud artifacts repositories create` | `--remote-repo-config-desc=REMOTE_REPO_CONFIG_DESC` | OPTIONAL FLAGS | The description for the remote repository config. |
| `gcloud artifacts repositories create` | `--remote-username=REMOTE_USERNAME` | OPTIONAL FLAGS | Remote Repository upstream registry username. |
| `gcloud artifacts repositories create` | `--remote-yum-repo=REMOTE_YUM_REPO` | OPTIONAL FLAGS | (Yum only) Repository base for yum remote repository. |
| `gcloud artifacts repositories create` | `--remote-yum-repo-path=REMOTE_YUM_REPO_PATH` | OPTIONAL FLAGS | (Yum only) Remaining URL path to yum remote repository. |
| `gcloud artifacts repositories create` | `--severity=SEVERITY` | OPTIONAL FLAGS | The minimum severity level of logs to generate. |
| `gcloud artifacts repositories create` | `--upstream-policy-file=FILE` | OPTIONAL FLAGS | (Virtual Repositories only) is the upstreams for the Virtual Repository. |
| `gcloud artifacts repositories create` | `--version-policy=VERSION_POLICY` | OPTIONAL FLAGS | (Maven only) The package versions that the repository will store. |
| `gcloud artifacts repositories create` | `--allow-vulnerability-scanning` | OPTIONAL FLAGS | Allow vulnerability scanning on the repository. |
| `gcloud artifacts repositories create` | `--disable-vulnerability-scanning` | OPTIONAL FLAGS | Disable vulnerability scanning on the repository. |
| `gcloud artifacts repositories create` | `--clear-platform-logs` | OPTIONAL FLAGS | Clear platform logging settings for the repository to fall back to project settings. |
| `gcloud artifacts repositories create` | `--disable-platform-logs` | OPTIONAL FLAGS | Disable platform logging for the repository. |
| `gcloud artifacts repositories create` | `--enable-platform-logs` | OPTIONAL FLAGS | Enable platform logging for the repository. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CRYPTO_KEY_ID`, `KEY_RING_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `--kms-key` example omits `--location` (gcloud 593.0.0: "Error parsing [repository] ... Failed to find attribute [location]"); the runnable form adds `--location=us`, the location of the key in the example.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/repositories/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
