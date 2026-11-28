---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container
---

# Create a Custom Container Image for Training

A custom container image gives the most flexibility for training: any dependencies and any programming language. This guide covers writing a Dockerfile, building and running the image locally, and pushing it to Artifact Registry.

## Signature / Usage

### Dockerfile shape

```dockerfile
# Specifies base image and tag
FROM image:tag
WORKDIR /root

# Installs additional packages
RUN pip install pkg1 pkg2 pkg3

# Downloads training data
RUN curl https://example-url/path-to-data/data-filename --output /root/data-filename

# Copies the trainer code to the docker image.
COPY your-path-to/model.py /root/model.py
COPY your-path-to/task.py /root/task.py

# Sets up the entry point to invoke the trainer.
ENTRYPOINT ["python", "task.py"]
```

### Build the image

Adapted (not in the official docs): quote the shell variables (`"us-central1-docker.pkg.dev/${PROJECT_ID}/..."` and `"${IMAGE_URI}"`) so that their values are not split into words or expanded as file name patterns.

```bash
export PROJECT_ID=$(gcloud config list project --format "value(core.project)")
export REPO_NAME=REPOSITORY_NAME
export IMAGE_NAME=IMAGE_NAME
export IMAGE_TAG=IMAGE_TAG
export IMAGE_URI="us-central1-docker.pkg.dev/${PROJECT_ID}/${REPO_NAME}/${IMAGE_NAME}:${IMAGE_TAG}"

docker build -f Dockerfile -t "${IMAGE_URI}" ./
```

Replace `REPOSITORY_NAME` with the Artifact Registry repository you created, `IMAGE_NAME` with a name of your choice and `IMAGE_TAG` with a tag of your choice.

### Run locally (optional)

Adapted (not in the official docs): quote the shell variables (`"${IMAGE_URI}"`).

```bash
docker run "${IMAGE_URI}" --epochs 1
```

### Push to Artifact Registry

Run `gcloud auth configure-docker us-central1-docker.pkg.dev` first if you have not done so, then:

Adapted (not in the official docs): quote the shell variables (`"${IMAGE_URI}"`).

```bash
docker push "${IMAGE_URI}"
```

## Options / Props

| Dockerfile command | Description | Example(s) |
|---|---|---|
| `FROM image:tag` | Specifies a basic image and its tag. | `pytorch/pytorch:latest`, `tensorflow/tensorflow:nightly`, `python:2.7.15-jessie`, `nvidia/cuda:9.0-cudnn7-runtime` |
| `WORKDIR /path/to/directory` | Directory on the image where subsequent instructions are run. | `/root` |
| `RUN pip install pkg1 pkg2 pkg3` | Installs additional packages with `pip`; if the base image has no `pip`, install it first. | `google-cloud-storage`, `cloudml-hypertune`, `pandas` |
| `COPY src/training-app.py dest/training-app.py` | Copies the training application code into the image. | `model.py`, `task.py`, `data_utils.py` |
| `ENTRYPOINT ["exec", "file"]` | Entry point that invokes your training code. Override it at job start with the `command` field of `ContainerSpec`; `args` provides extra arguments and overrides the image's `CMD` instruction. | `["python", "task.py"]` |

## Notes

- Agent Platform supports container images on Artifact Registry or Docker Hub; this guide uses Artifact Registry. Before you begin, follow Artifact Registry's Docker quickstart: choose a shell, create a Docker repository and configure authentication.
- Two workflows: `gcloud ai custom-jobs local-run` builds and tests an image without writing a Dockerfile, or you write a Dockerfile yourself.
- For TPU VMs the Dockerfile must install specially built versions of the `tensorflow` and `libtpu` libraries (see the training compute page).
- Run the local container on a smaller dataset or fewer iterations than you plan to use on Agent Platform.
- Cross-project images: if the image is in Artifact Registry in a different project, grant the Agent Platform Service Agent of your Agent Platform project permission to pull it. Same-project images need no extra permissions (see `gcp-devops` for Artifact Registry).
- Source text, verbatim: "Models, prediction containers, and training containers are code. It's important to isolate less trusted code from sensitive models and data. Deploy endpoints and training stages in their own projects, use a dedicated service account with very limited permissions, and use VPC Service Controls to isolate them and reduce the impact of access granted to such containers and models."
- The Dockerfile example downloads training data with `curl` at build time; the example base images (for example `python:2.7.15-jessie`) are reproduced as listed in the source.
- Adapted from the official docs: the source writes the shell variables unquoted (`export IMAGE_URI=us-central1-docker.pkg.dev/${PROJECT_ID}/${REPO_NAME}/${IMAGE_NAME}:${IMAGE_TAG}`, `docker build -f Dockerfile -t ${IMAGE_URI} ./`, `docker run ${IMAGE_URI} --epochs 1`, `docker push ${IMAGE_URI}`); they are double-quoted here.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-python-pre-built-container.md](./create-python-pre-built-container.md)
- [code-requirements.md](./code-requirements.md)
- [create-custom-job.md](./create-custom-job.md)
