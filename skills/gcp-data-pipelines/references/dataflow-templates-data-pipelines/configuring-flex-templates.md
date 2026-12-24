---
source: https://docs.cloud.google.com/dataflow/docs/guides/templates/configuring-flex-templates
---

# Build a Flex Template

A Flex Template packages an Apache Beam pipeline so it can run as a Dataflow job without a development environment. It consists of a container image in Artifact Registry (which launches the Dataflow job) and a JSON specification file in Cloud Storage (a pointer to the image plus other metadata). The program that constructs the pipeline must exit after `run` is called: do not call `waitUntilFinish` (Java) or `wait_until_finish` (Python), because they block and prevent the Flex Template from running.

## Signature / Usage

### Template metadata file (Java sample)

Pass the file with `--metadata-file`; its contents are merged into the template specification file.

```json
{
  "name": "Streaming Beam SQL",
  "description": "An Apache Beam streaming pipeline that reads JSON encoded messages from Pub/Sub, uses Beam SQL to transform the message data, and writes the results to a BigQuery",
  "parameters": [
    {
      "name": "inputSubscription",
      "label": "Pub/Sub input subscription.",
      "helpText": "Pub/Sub subscription to read from.",
      "regexes": [
        "[a-zA-Z][-_.~+%a-zA-Z0-9]{2,}"
      ]
    },
    {
      "name": "outputTable",
      "label": "BigQuery output table",
      "helpText": "BigQuery table spec to write to, in the form 'project:dataset.table'.",
      "isOptional": true,
      "regexes": [
        "[^:]+:[^.]+[.].+"
      ]
    }
  ]
}
```

### Template metadata file (Python sample)

```json
{
  "name": "Streaming beam Python flex template",
  "description": "Streaming beam example for python flex template.",
  "parameters": [
    {
      "name": "input_subscription",
      "label": "Input PubSub subscription.",
      "helpText": "Name of the input PubSub subscription to consume from.",
      "regexes": [
        "projects/[^/]+/subscriptions/[a-zA-Z][-_.~+%a-zA-Z0-9]{2,}"
      ]
    },
    {
      "name": "output_table",
      "label": "BigQuery output table name.",
      "helpText": "Name of the BigQuery output table name.",
      "isOptional": true,
      "regexes": [
        "([^:]+:)?[^.]+[.].+"
      ]
    }
  ]
}
```

### Build with a Google-provided base image (Java)

```bash
gcloud dataflow flex-template build gs://BUCKET_NAME/TEMPLATE_FILE_NAME \
  --image-gcr-path "LOCATION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG" \
  --sdk-language "JAVA" \
  --flex-template-base-image "BASE_IMAGE" \
  --metadata-file "METADATA_FILE" \
  --jar "JAR_FILE" \
  --env "FLEX_TEMPLATE_JAVA_MAIN_CLASS=JAVA_MAIN_CLASS"
```

### Build with a Google-provided base image (Python)

```bash
gcloud dataflow flex-template build gs://BUCKET_NAME/TEMPLATE_FILE_NAME \
  --image-gcr-path "LOCATION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG" \
  --sdk-language "PYTHON" \
  --flex-template-base-image "BASE_IMAGE" \
  --metadata-file "METADATA_FILE" \
  --py-path "PYTHON_FILE_PATH" \
  --env "FLEX_TEMPLATE_PYTHON_PY_FILE=PYTHON_FILE"
```

### Build from a custom image (Java and Python)

```bash
gcloud dataflow flex-template build gs://BUCKET_NAME/TEMPLATE_FILE_NAME \
  --image "CUSTOM_IMAGE" \
  --sdk-language "JAVA" \
  --metadata-file "METADATA_FILE"
```

```bash
gcloud dataflow flex-template build gs://BUCKET_NAME/TEMPLATE_FILE_NAME \
  --image "CUSTOM_IMAGE" \
  --sdk-language "PYTHON" \
  --metadata-file "METADATA_FILE"
```

### Dockerfile for a custom Flex Template image (Python)

Adapted (not in the official docs): the Apache Beam SDK image is `apache/beam_python3.11_sdk:2.78.0` instead of `apache/beam_python3.10_sdk:2.78.0`, which doesn't exist (see Notes).

```text
# Flex Template base image. Used here to get the launcher binary.
FROM gcr.io/dataflow-templates-base/IMAGE_NAME:TAG as template_launcher

# Apache Beam SDK image. This is the base image for the pipeline job.
FROM apache/beam_python3.11_sdk:2.78.0

# Customize the image for your pipeline.
# [...]

# Configure the Flex Template.
COPY --from=template_launcher /opt/google/dataflow/python_template_launcher /opt/google/dataflow/python_template_launcher
COPY my_pipeline.py /template/
ENV FLEX_TEMPLATE_PYTHON_PY_FILE="/template/my_pipeline.py"
```

### Prepackage Python dependencies with a requirements file

```dockerfile
COPY requirements.txt /template/
ENV FLEX_TEMPLATE_PYTHON_REQUIREMENTS_FILE="/template/requirements.txt"
```

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```dockerfile
RUN pip install --no-cache-dir -r "${FLEX_TEMPLATE_PYTHON_REQUIREMENTS_FILE}"
```

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```dockerfile
RUN pip download --no-cache-dir --dest /tmp/dataflow-requirements-cache -r "${FLEX_TEMPLATE_PYTHON_REQUIREMENTS_FILE}"
```

### Preinstall dependencies in a custom container (no runtime install)

```dockerfile
FROM gcr.io/dataflow-templates-base/python3-template-launcher-base
ENV FLEX_TEMPLATE_PYTHON_PY_FILE="/template/main.py"
COPY . /template
# If you use a requirements file, pre-install the requirements.txt.
RUN pip install --no-cache-dir -r /template/requirements.txt
# If you supply the pipeline in a package, pre-install the local package and its dependencies.
RUN pip install -e /template
```

For Apache Beam SDK 2.49.0 or earlier, add `sdk_location="container"` in the pipeline launcher:

```python
options = PipelineOptions(beam_args, save_main_session=True, streaming=True, sdk_location="container")
```

Set `sdk_container_image` when running the template:

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```bash
gcloud dataflow flex-template run "${JOB_NAME}" \
   --region="${REGION}" \
   --template-file-gcs-location="${TEMPLATE_PATH}" \
   --parameters=sdk_container_image="${CUSTOM_CONTAINER_IMAGE}" \
   --additional-experiments=use_runner_v2
```

### Build from a private Docker registry

Adapted (not in the official docs): added the missing `\` line continuations so the command is one shell command.

```bash
gcloud dataflow flex-template build gs://example-bucket/custom-pipeline-private-repo.json \
--sdk-language=JAVA \
--image="gcp.repository.example.com:9082/registry/example/image:latest" \
--image-repository-username-secret-id="projects/example-project/secrets/username-secret" \
--image-repository-password-secret-id="projects/example-project/secrets/password-secret/versions/latest" \
--image-repository-cert-path="gs://example-bucket/self-signed.crt" \
--metadata-file=metadata.json
```

## Options / Props

### Metadata parameters

| Parameter key |   | Required | Description of the value |
|---|---|---|---|
| **`name`** |   | Yes | The name of your template. |
| **`description`** |   | No | A short paragraph of text describing the template. |
| **`streaming`** |   | No | If `true`, this template supports streaming. The default value is `false`. |
| **`supportsAtLeastOnce`** |   | No | If `true`, this template supports at-least-once processing. The default value is `false`. Set this parameter to `true` if the template is designed to work with [at-least-once streaming mode](https://docs.cloud.google.com/dataflow/docs/guides/streaming-modes). |
| **`supportsExactlyOnce`** |   | No | If `true`, this template supports [exactly-once processing](https://docs.cloud.google.com/dataflow/docs/concepts/exactly-once). The default value is `true`. |
| **`defaultStreamingMode`** |   | No | The default streaming mode, for templates that support both at-least-once mode and exactly-once mode. Use one of the following values: `"AT_LEAST_ONCE"`, `"EXACTLY_ONCE"`. If unspecified, the default streaming mode is exactly-once. |
| **`parameters`** |   | No | An array of additional parameters that the template uses. An empty array is used by default. |
| **`parameters`** | **`name`** | Yes | The name of the parameter that is used in your template. |
| **`parameters`** | **`label`** | Yes | A human readable string that is used in the Google Cloud console to label the parameter. |
| **`parameters`** | **`helpText`** | Yes | A short paragraph of text that describes the parameter. |
| **`parameters`** | **`isOptional`** | No | `false` if the parameter is required and `true` if the parameter is optional. Unless set with a value, `isOptional` defaults to `false`. If you do not include this parameter key for your metadata, the metadata becomes a required parameter. |
| **`parameters`** | **`regexes`** | No | An array of POSIX-egrep regular expressions in string form that is used to validate the value of the parameter. For example, `["^[a-zA-Z][a-zA-Z0-9]+"]` is a single regular expression that validates that the value starts with a letter and then has one or more characters. An empty array is used by default. |

### Environment variables (Java; `--env` flag, or Dockerfile for custom images)

| ENV | Description | Required |
|---|---|---|
| `FLEX_TEMPLATE_JAVA_MAIN_CLASS` | Specifies which Java class to run in order to launch the Flex Template. | YES |
| `FLEX_TEMPLATE_JAVA_CLASSPATH` | Specifies the location of class files. | YES |
| `FLEX_TEMPLATE_JAVA_OPTIONS` | Specifies the Java options to be passed while launching the Flex Template. | NO |

### Environment variables (Python; `--env` flag, or Dockerfile for custom images)

| ENV | Description | Required |
|---|---|---|
| `FLEX_TEMPLATE_PYTHON_PY_FILE` | Specifies which Python file to run to launch the Flex Template. | YES |
| `FLEX_TEMPLATE_PYTHON_REQUIREMENTS_FILE` | Specifies the requirements file with pipeline dependencies. For more information, see [PyPI dependencies](https://beam.apache.org/documentation/sdks/python-pipeline-dependencies/#pypi-dependencies) in the Apache Beam documentation. | NO |
| `FLEX_TEMPLATE_PYTHON_SETUP_FILE` | Specifies the path to the pipeline package \`setup.py\` file. For more information, see [Multiple File Dependencies](https://beam.apache.org/documentation/sdks/python-pipeline-dependencies/#multiple-file-dependencies) in the Apache Beam documentation. | NO |
| `FLEX_TEMPLATE_PYTHON_EXTRA_PACKAGES` | Specifies the packages that are not available publicly. For information on how using extra packages, read [Local or non-PyPI Dependencies](https://beam.apache.org/documentation/sdks/python-pipeline-dependencies/#local-or-nonpypi). | NO |
| `FLEX_TEMPLATE_PYTHON_PY_OPTIONS` | Specifies the Python options to be passed while launching the Flex Template. | NO |

### Environment variables (Go; `--env` flag, or Dockerfile for custom images)

| ENV | Description | Required |
|---|---|---|
| `FLEX_TEMPLATE_GO_BINARY` | Specifies the Go binary file to run. | YES |

### Private registry options

| Parameter | Description |
|---|---|
| `image` | The address of the registry. For example: `gcp.repository.example.com:9082/registry/example/image:latest`. |
| `image-repository-username-secret-id` | The Secret Manager secret ID for the username to authenticate to the private registry. For example: `projects/example-project/secrets/username-secret`. |
| `image-repository-password-secret-id` | The Secret Manager secret ID for the password to authenticate to the private registry. For example: `projects/example-project/secrets/password-secret/versions/latest`. |
| `image-repository-cert-path` | The full Cloud Storage URL for a self-signed certificate for the private registry. This value is only required if the registry uses a self-signed certificate. For example: `gs://example-bucket/self-signed.crt`. |

## Notes

- Launcher binary paths in Google-provided base images:
  - Java: `/opt/google/dataflow/java_template_launcher`
  - Python: `/opt/google/dataflow/python_template_launcher`
  - Go: `/opt/google/dataflow/go_template_launcher`
- Placeholders in `gcloud dataflow flex-template build`:
  - `BASE_IMAGE`: A predefined label (such as "JAVA17", "PYTHON3", "GO") or the full `gcr.io` path `gcr.io/dataflow-templates-base/IMAGE:TAG`
  - `TAG` (Dockerfile): Version tag from the Flex Templates base images list; avoid `latest` and pin a specific version tag
  - `JAR_FILE`: Local path to the JAR file; multiple files as a comma-separated list or separate `--jar` flags
  - `PYTHON_FILE_PATH`: Local path to the Python files and dependent files; comma-separated list or separate `--py-path` flags
- Required roles to build a Flex Template: Storage Admin (`roles/storage.admin`), Cloud Build Editor (`roles/cloudbuild.builds.editor`), Artifact Registry Writer (`roles/artifactregistry.writer`).
- Changing launch parameters in `metadata.json` might cause the job to ignore, override, or discard the pipeline options passed by the template launcher; the job might fail to launch, or a job that doesn't use the Flex Template might launch.
- Python dependencies in a restricted-internet environment must be prepackaged when you create the template. Using a requirements file or a local package installs dependencies on Dataflow workers at runtime (a console recommendations insight might note this); a custom container that preinstalls everything avoids this and is preferred for environments without internet access. With a custom container, do not use `FLEX_TEMPLATE_PYTHON_REQUIREMENTS_FILE` or `FLEX_TEMPLATE_PYTHON_SETUP_FILE`, and install the same dependencies in both the Flex Template image and the SDK container image.
- For Beam SDK versions 2.74 and later, use `--additional-experiments=enable_portable_runner` instead of `use_runner_v2` in the `flex-template run` command above.
- `ENV PIP_NO_DEPS=True` is set in the source's requirements sample only for Beam 2.37.0 or earlier SDKs to speed up job submission.
- `COPY --from=template_launcher` copies only the launcher binary; OS, JDK or Python runtime vulnerabilities found in a custom image are likely inherited from the second-stage `FROM` base image, not Google's `dataflow-templates-base` image.
- A private registry must use HTTPS and have a valid certificate; secrets may be `projects/{project}/secrets/{secret}/versions/{secret_version}` or `projects/{project}/secrets/{secret}` (latest version used).
- Corrected from the official docs: the private-registry example was shown without `\` line continuations (`gcloud dataflow flex-template build gs://example-bucket/custom-pipeline-private-repo.json` followed by separate `--sdk-language=JAVA` lines), which a shell would run as separate commands.
- Source omitted: the source also shows the Go build commands and Go custom-image build, a pyproject.toml / setup.py package layout example, a full requirements-file Dockerfile sample, and Console details. The Dockerfile sample is in a `text` fence because it contains a `[...]` elision.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/templates/configuring-flex-templates (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes `-r $FLEX_TEMPLATE_PYTHON_REQUIREMENTS_FILE` (both `RUN` lines) and `gcloud dataflow flex-template run $JOB_NAME --region=$REGION --template-file-gcs-location=$TEMPLATE_PATH --parameters=sdk_container_image=$CUSTOM_CONTAINER_IMAGE` without quotes; the variables are quoted as `"${VAR}"` (in a Dockerfile `RUN` line the shell expands them the same way).
- The base images `gcr.io/dataflow-templates-base/...` are Google-owned `gcr.io` images. Container Registry is shut down: "Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19, as recorded in the gcp-devops skill, which covers Artifact Registry and the transition). The Flex Template image itself goes to Artifact Registry, as in the build commands above.
- Corrected from the official docs: the Dockerfile example uses the `apache/beam_python3.10_sdk:2.78.0` image, but the Beam runtime support page lists only Python 3.11 to 3.14 for Apache Beam 2.78.0 (https://docs.cloud.google.com/dataflow/docs/support/beam-runtime-support, retrieved 2026-12-24), and Docker Hub has no `2.78.0` tag for `apache/beam_python3.10_sdk` (checked 2026-12-24). The example here uses `apache/beam_python3.11_sdk:2.78.0`, which exists; use the image for your pipeline's Python and Beam versions.

### Build in a private Cloud Build worker pool

- `gcloud dataflow flex-template build` accepts `--cloud-build-worker-pool` (added to `gcloud beta` in gcloud 595.0.0, GA in 596.0.0), in the format `projects/{project}/locations/{region}/workerPools/{workerPool}`. It applies when the command builds the image (with `--image-gcr-path`). The build is submitted to the worker pool's region and runs on the worker release configured on the pool; if the pool doesn't set one, Cloud Build's default legacy release is used, which can't pull some Flex Template base images. Set it with `gcloud builds worker-pools update POOL --region=REGION --worker-release=stable`. Command reference: [dataflow-flex-template.md](../gcloud/dataflow/dataflow-flex-template.md).
- Source: https://docs.cloud.google.com/sdk/docs/release-notes (retrieved 2026-12-24; 595.0.0 and 596.0.0 entries)

## Related

- [run-flex-templates.md](./run-flex-templates.md)
- [dataflow-templates.md](./dataflow-templates.md)
- [provided-templates.md](./provided-templates.md)
