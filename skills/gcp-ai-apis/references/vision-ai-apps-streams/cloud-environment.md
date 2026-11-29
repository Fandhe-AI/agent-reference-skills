---
source: https://docs.cloud.google.com/vision-ai/docs/cloud-environment
---

# Set up the project and the Agent Platform Vision SDK

How to set up a Google Cloud project for Gemini Enterprise Agent Platform Vision and install the SDK: the `vaictl` command-line tool (Debian package or Docker image), the Python SDK package and the C++ SDK. The SDK code is open source on GitHub.

## Signature / Usage

### Install the `vaictl` Debian package

Remove prior versions first (optional), download, install and verify:

```bash
sudo apt-get remove visionai
```

```bash
wget https://github.com/google/visionai/releases/download/v0.0.5/visionai_0.0-5_amd64.deb
```

```bash
sudo apt install ./visionai_0.0-5_amd64.deb
```

```bash
vaictl --help
```

### Use the Docker image

```bash
docker pull gcr.io/visionai-public-images/vaictl
```

```bash
docker run -it --rm gcr.io/visionai-public-images/vaictl /bin/bash
```

```bash
vaictl --help
```

### Install the Python SDK

```bash
wget https://github.com/google/visionai/releases/download/v0.0.5/visionai-0.0.5-py3-none-any.whl
```

Optional virtual environment:

```bash
python3 -m venv vaivenv
source vaivenv/bin/activate
```

```bash
pip3 install visionai-0.0.5-py3-none-any.whl
```

Optional check:

```bash
python3
```

```python
import visionai
```

```bash
deactivate
```

### Build-from-source dependencies (Ubuntu 20.04)

```bash
apt-get install -y --no-install-recommends \
    autoconf \
    automake \
    build-essential \
    ca-certificates \
    flex \
    bison \
    python3 \
    nasm \
    libjpeg-dev
```

## Notes

- The GitHub link `https://github.com/googleapis/googleapis/tree/master/google/cloud/visionai/v1` is the source's own link to the repository's default branch (`master`), not to a commit or tag; no commit is pinned here, so the linked files can change after the retrieval date (2026-11-28).
- Supported platforms: only x86 machines running a Debian-based Linux distribution are directly supported; a Docker image with the tools already built and installed is offered for other platforms. Direct `vaictl` installations support only Debian/Ubuntu distributions (OS: Debian GNU/Linux, CPU architecture: x86_64).
- Package versions in the source: `v0.0.5` (`visionai_0.0-5_amd64.deb`, `visionai-0.0.5-py3-none-any.whl`). The Docker image is `gcr.io/visionai-public-images/vaictl`, downloaded from Container Registry as the source writes it.
- Python SDK: the pip package installs all of its dependencies automatically; the Python installation must be Python >= 3.8. Building the SDK from source needs Bazel and, on Ubuntu 20.04, the system packages above.
- C++ SDK: the public SDK is in `visionai/public/streams.h`; reference: https://docs.cloud.google.com/vision-ai/docs/reference/cpp. Python SDK reference: https://docs.cloud.google.com/vision-ai/docs/reference/python/visionai.
- Roles: the source says "Depending on your use case, the `project.editor` role may be more appropriate. If you grant the `visionai.editor` role alone to your policy binding, you need to grant additional roles for certain operations. For example, you need to add `bigquery.dataEditor` to use a BigQuery connector, `cloudfunctions.developer` to use Cloud Run functions, etc." The role IDs are `roles/visionai.editor` (VisionAI Editor), `roles/bigquery.dataEditor` and `roles/cloudfunctions.developer`; `project.editor` corresponds to the basic role `roles/editor` (Editor (Legacy)), which grants edit access to resources across the whole project, far beyond Agent Platform Vision. See `gcp-foundation` for IAM in general.
- SDK code: https://github.com/google/visionai (releases: https://github.com/google/visionai/releases); the service API definitions are in the `googleapis` repository (https://github.com/googleapis/googleapis/tree/master/google/cloud/visionai/v1).
- Inspect the downloaded `.deb` / `.whl` package before installing it; the source downloads and installs in separate steps, as shown above.
- Related guides named in the source: building and testing with the C++ SDK (https://docs.cloud.google.com/vision-ai/docs/build-test-cpp), the Face blur with the Python SDK tutorial (https://docs.cloud.google.com/vision-ai/docs/face-blur-python), connecting app output to a data destination (https://docs.cloud.google.com/vision-ai/docs/connect-data-destination), and searching Warehouse data in the console (https://docs.cloud.google.com/vision-ai/docs/search-streaming-warehouse).
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- Source: https://docs.cloud.google.com/vision-ai/docs/cloud-environment (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-manage-streams.md](./create-manage-streams.md)
- [build-app.md](./build-app.md)
- [read-stream.md](./read-stream.md)
