---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container
---

# Create a Python Training Application for a Prebuilt Container

To run serverless training with a prebuilt container, package your training application as a Python source distribution and upload it to a Cloud Storage bucket that your project can access.

## Signature / Usage

### Recommended application structure

Use a main project directory with `setup.py`, a `trainer/` package whose `task.py` is the entry point (fully qualified module name `trainer.task`), and an `__init__.py` in each subdirectory.

### Minimal setup.py

```python
from setuptools import find_packages
from setuptools import setup

setup(
    name='trainer',
    version='0.1',
    packages=find_packages(),
    include_package_data=True,
    description='My training application.'
)
```

### Build the source distribution

```bash
python setup.py sdist --formats=gztar
```

### Add a standard (PyPI) dependency

```python
from setuptools import find_packages
from setuptools import setup

REQUIRED_PACKAGES = ['some_PyPI_package>=1.0']

setup(
    name='trainer',
    version='0.1',
    install_requires=REQUIRED_PACKAGES,
    packages=find_packages(),
    include_package_data=True,
    description='My training application.'
)
```

### Upload to Cloud Storage

```bash
gcloud storage cp dist/trainer-0.1.tar.gz CLOUD_STORAGE_DIRECTORY
```

Replace `CLOUD_STORAGE_DIRECTORY` with the URI (beginning with `gs://` and ending with `/`) of a Cloud Storage directory in a bucket that your project can access.

### Migrate from python_package_spec to container_spec

Entrypoint script for a custom container that downloads and installs a package from Cloud Storage:

```bash
#!/usr/bin/env bash
set -e

PACKAGE_URI="$1"
MODULE_NAME="$2"
shift 2

gcloud storage cp "${PACKAGE_URI}" ./package.tar.gz
pip install --no-cache-dir ./package.tar.gz
python -m "${MODULE_NAME}" "$@"
```

## Notes

- REST fields of `PythonPackageSpec`:
  - `packageUris`: Cloud Storage URIs of your source distribution(s) and custom dependencies (`.tar.gz` or `.whl`).
  - `pythonModule`: The entry-point module, for example `trainer.task`.
  - `executorImageUri`: Prebuilt training container; only officially supported prebuilt training containers are accepted.
- `setup()` parameters:
  - `name`: Name of the source distribution.
  - `version`: Version number of this build.
  - `install_requires`: Dependencies with version requirements, such as `'docutils>=0.3'`.
  - `packages`: `find_packages()`
  - `include_package_data`: `True`
- Alternatives to manual packaging: the gcloud CLI autopackaging feature (builds a Docker image, pushes to Artifact Registry and creates a `CustomJob` in one command; needs Docker locally; only for `CustomJob`, not `TrainingPipeline` or `HyperparameterTuningJob`), `gcloud ai custom-jobs local-run`, the SDK `CustomJob` / `CustomTrainingJob` classes with a single script, or a custom container.
- Create the bucket in the project where you use Agent Platform and, for best performance, in the location where you use it.
- Agent Platform installs your application on each replica with `pip`. Custom dependencies must be in Cloud Storage; they can have their own standard dependencies in their `setup.py`.
- Migration: `PythonPackageSpec` (`executorImageUri`) only accepts officially supported prebuilt training containers. If your framework or runtime has reached end-of-availability (EOA), such as scikit-learn or XGBoost, or you need newer Python versions (such as Python 3.11+) or external system libraries, migrate to `ContainerSpec`, which has no `package_uris` or `python_module` fields. Either keep packages on Cloud Storage (pass the URI through `args` or `env` to an entrypoint script like the one above) or build the code into the image with `COPY` and `pip install` and set the entrypoint in the image.
- Source inconsistency: one passage of the source says to set the `moduleName` field to `trainer.task`, while another names the `pythonModule` field; the `aiplatform` v1 Discovery document has only `pythonModule` in `PythonPackageSpec`.
- Risk: the entrypoint script above downloads and installs whatever `PACKAGE_URI` points to and runs it; restrict it to Cloud Storage objects you control.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-custom-container.md](./create-custom-container.md)
- [code-requirements.md](./code-requirements.md)
- [create-custom-job.md](./create-custom-job.md)
