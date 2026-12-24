---
source: https://docs.cloud.google.com/composer/docs/composer-3/install-python-dependencies
---

# Install Python dependencies

How to install and manage PyPI packages in a Managed Service for Apache Airflow (Gen 3) environment: preinstalled and custom packages, installing from PyPI, a public repository, Artifact Registry, a private repository or as a local library, shared object libraries, and installation in private IP environments.

## Signature / Usage

### View packages

Returns the result of `python -m pip list` for an Airflow worker (`--tree` returns the result of `python -m pipdeptree --warn`). Replace `ENVIRONMENT_NAME` with the name of the environment and `LOCATION` with the region where it is located.

```bash
gcloud beta composer environments list-packages \
    ENVIRONMENT_NAME \
    --location LOCATION
```

View only the custom PyPI packages:

```bash
gcloud composer environments describe ENVIRONMENT_NAME \
  --location LOCATION \
  --format="value(config.softwareConfig.pypiPackages)"
```

### Install packages from PyPI

The `requirements.txt` file must have each requirement specifier on a separate line:

```text
scipy>=0.13.3
scikit-learn
nltk[machine_learning]
```

Replace all custom packages with the ones in the file (packages that you do not specify are removed):

```bash
gcloud composer environments update ENVIRONMENT_NAME \
    --location LOCATION \
     --update-pypi-packages-from-file requirements.txt
```

Install or update one package (`PACKAGE_NAME` is the package; `EXTRAS_AND_VERSION` is the optional version and extras specifier, empty to omit):

```bash
gcloud composer environments update ENVIRONMENT_NAME \
    --location LOCATION \
     --update-pypi-package PACKAGE_NAMEEXTRAS_AND_VERSION
```

Example (quote the specifier so that characters such as `>` are not interpreted by the shell):

```bash
gcloud composer environments update example-environment \
    --location us-central1 \
    --update-pypi-package "scipy>=0.13.3"
```

Remove packages (`PACKAGE_NAMES` is a comma-separated list):

```bash
gcloud composer environments update ENVIRONMENT_NAME \
    --location LOCATION \
     --remove-pypi-packages PACKAGE_NAMES
```

Example:

```bash
gcloud composer environments update example-environment \
    --location us-central1 \
    --remove-pypi-packages scipy,scikit-learn
```

With the API, construct an `environments.patch` request. The `updateMask` is `config.softwareConfig.pypiPackages` (replace all packages; unspecified packages are deleted) or `config.softwareConfig.pypiPackages.PACKAGE_NAME` (add or update one package; several masks separated by commas). Request body:

```json
{
  "config": {
    "softwareConfig": {
      "pypiPackages": {
        "PACKAGE_NAME": "EXTRAS_AND_VERSION"
      }
    }
  }
}
```

Example from the source. Request line (the source writes it as `//` lines in front of the body):

```text
// PATCH https://composer.googleapis.com/v1/projects/example-project/
// locations/us-central1/environments/example-environment?updateMask=
// config.softwareConfig.pypiPackages.EXAMPLE_PACKAGE,
// config.softwareConfig.pypiPackages.ANOTHER_PACKAGE
```

Request body:

```json
{
  "config": {
    "softwareConfig": {
      "pypiPackages": {
        "EXAMPLE_PACKAGE": "",
        "ANOTHER_PACKAGE": ">=1.10.3"
      }
    }
  }
}
```

### Install from a repository with a public IP address

Upload a `pip.conf` file to the `/config/pip/` folder in the environment's bucket, then install packages with one of the methods above. Example `pip.conf`:

```text
[global]
index-url=https://example.com/
```

### Install from an Artifact Registry repository

For an Artifact Registry repository, append `/simple/` to the repository URL in `index-url` and upload `pip.conf` to `/config/pip/` (for example `gs://us-central1-example-bucket/config/pip/pip.conf`):

```text
[global]
index-url = https://us-central1-python.pkg.dev/example-project/example-repository/simple/
```

### Install from a repository in your project's network

```text
[global]
index-url=https://192.0.2.10/
```

To use a custom certificate, upload the certificate file to `/config/pip/` and name it in the `cert` parameter (do not change the `/etc/pip/` folder):

```text
[global]
cert =/etc/pip/example-certificate.pem
```

### Install a local Python library

Place the dependencies in a subdirectory of the `dags/` folder in the environment's bucket. Each subdirectory in the module's path must contain an `__init__.py` package marker file.

```text
dags/
  use_local_deps.py  # A DAG file.
  dependencies/
    __init__.py
    coin_module.py
```

Import the dependency from the DAG definition file:

```python
from dependencies import coin_module
```

## Options / Props

### Options to manage PyPI packages

| Option | Use if |
|--------|--------|
| Install from PyPI | The default way to install packages in your environment |
| Install from a repository with a public IP address | The package is hosted in a package repository other than PyPI that has a public IP address |
| Install from an Artifact Registry repository | The package is hosted in an Artifact Registry repository |
| Install from a repository in your project's network | The environment does not have access to public internet; the package is hosted in a package repository in your project's network |
| Install as a local Python library | The package cannot be found in PyPI and has no external dependencies, such as `dist-packages` |
| Install a plugin | The package provides plugin-specific functionality, such as modifying the Airflow web interface |
| `PythonVirtualenvOperator` | You do not want the package installed for all Airflow workers, or the dependency conflicts with preinstalled packages; the package is in PyPI and has no external dependencies |
| `KubernetesPodOperator` and GKE operators | You require external dependencies that cannot be installed from `pip` (such as `dist-packages`) or are on an internal pip server; requires more setup and maintenance, consider it only if other options do not work |

### gcloud arguments for custom PyPI packages

| Argument | Effect |
|----------|--------|
| `--update-pypi-packages-from-file` | Replaces all existing custom PyPI packages with the specified packages; packages that you do not specify are removed |
| `--update-pypi-package` | Updates or installs one package |
| `--remove-pypi-packages` | Removes specified packages |
| `--clear-pypi-packages` | Removes all packages |

### Packages in private IP environments

| Situation | Options in the source |
|-----------|-----------------------|
| Private IP environment with public internet access | Install from PyPI (no special configuration); install from a repository with a public IP address; install from a private PyPI repository in your project's network |
| Private IP environment without internet access | Private PyPI repository in your project's network; a proxy server VM in your project's network (proxy address in `/config/pip/pip.conf`); Artifact Registry as the only source (redefine `index-url`); Cloud NAT if your security policy permits access to external IP addresses; Python dependencies in `/dags` as local libraries (may not be good for a large dependency tree) |
| Resource Location Restriction or VPC Service Controls perimeter | Cloud Build cannot be used for package installation; follow the guidance for private IP environments without internet access |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/install-python-dependencies (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Service for Apache Airflow was formerly named Cloud Composer; this is the Managed Airflow (Gen 3) version of the page. By default, a Managed Airflow (Gen 3) environment can access the internet when installing PyPI packages, in all networking types (Private and Public IP).
- Installing packages updates the environment. The source warns that Airflow executes Python code from the installed package, so install only packages from trusted sources. Users with the `composer.environments.update` permission can execute Python code on behalf of the environment's service account when installing packages. The user needs a role that can trigger environment update operations, and the environment's service account needs a role with enough permissions to perform update operations.
- Requirements must follow PEP-508, in lowercase, as the package name with optional extras and version specifiers. You can loosen version constraints (for example `>=1.0.1` instead of `==1.0.1`).
- If a dependency conflict causes the update to fail, the environment continues running with its existing dependencies.
- If the environment is protected by a VPC Service Controls perimeter, grant additional user identities access and enable support for a private PyPI repository before installing PyPI dependencies. If you create the Artifact Registry PyPI repository in VPC mode, follow the procedure for private repositories when assigning permissions.
- `--update-pypi-packages-from-file` replaces all existing custom packages; use `--update-pypi-package` to change one package. Removing all packages with `--clear-pypi-packages` changes the environment; try the commands on a disposable test environment first.
- Artifact Registry: the Cloud Build service account needs permission to read from the repository; if the environment has restricted access to other services, assign permissions to the environment's service account instead and make sure connectivity to the repository is configured.
- Do not upload private keys for a custom certificate; upload only a public certificate bundle in PEM format that contains the correct root CA. Managed Airflow does not support `pip` customization and does not resolve dependencies outside the default `pip` mechanisms.
- `PythonVirtualenvOperator` does not use the environment's `pip.conf`; pass requirements in its `requirements` parameter.
- Shared object libraries: use `KubernetesPodOperator` with a custom image if installation fails on an unmet system dependency; if packages install but fail at runtime, upload the `.so` files to the `/plugins` folder in the bucket and set the environment variable `LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/home/airflow/gcs/plugins`. Files in `plugins/` are synced to the local file system, so large `.so` files can affect performance of the environment and the Airflow web server.
- An import error occurs if an `__init__.py` file is missing; directory and file names must be valid Python identifiers.
- The `--update-pypi-package` examples use the placeholder form `PACKAGE_NAMEEXTRAS_AND_VERSION` as written in the source.
- The source also shows Console steps and Terraform (`pypi_packages` in `software_config`); the Terraform examples are omitted here.
- `gcloud beta composer environments list-packages` is used as written; the command also exists in the GA track in gcloud 593.0.0.

### Source package builds and version specifiers

Applies to Gen 3 builds starting from `composer-3-airflow-3.3.1-build.8`, `composer-3-airflow-3.2.2-build.12` and `composer-3-airflow-2.11.1-build.25`.

- `pip` enforces PEP 440 version specifiers and supports the `.*` wildcard only with `==` and `!=` (for example use `gcsfs>=0.8` instead of `gcsfs>=0.8.*`).
- Isolated source builds: `pip` builds `.tar.gz` source packages in an isolated environment, can't use build tools already installed in the environment (such as `setuptools`) and downloads build dependencies from the configured index. If a private or custom repository is your only index, either make sure it has `.whl` packages for `setuptools` and the other `[build-system] requires` dependencies, or publish your packages as `.whl`.
- As a temporary workaround you can disable build isolation with `no-build-isolation = false` in the `[global]` section of `pip.conf` (despite the name, the value `false` disables isolation). It works only if the build dependencies are already installed in the environment.
- Legacy `pkg_resources` builds: source packages that rely on `pkg_resources` might fail to build, and disabling build isolation doesn't fix this because `pkg_resources` isn't available in the preinstalled `setuptools`. Use later third-party versions that ship `.whl` packages; build your own packages as `.whl` or remove `pkg_resources` from their build scripts.

### Python 3.12 and `PythonVirtualenvOperator`

- Starting from `composer-3-airflow-3.3.1-build.12`, `composer-3-airflow-3.2.2-build.16`, `composer-3-airflow-2.11.1-build.29` and `composer-2.19.0-airflow-2.11.1` (Python 3.12.16), virtual environments don't include `setuptools`; add `setuptools<82` to `requirements` if a virtualenv task needs `pkg_resources`. See [upgrade-environments.md](../airflow-overview-versions/upgrade-environments.md).
- Source: https://docs.cloud.google.com/composer/docs/composer-3/install-python-dependencies (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/composer/docs/release-notes (release note December 2, 2026; retrieved 2026-12-24)

## Related

- [write-dags.md](./write-dags.md)
- [manage-dags.md](./manage-dags.md)
- [manage-airflow-connections.md](./manage-airflow-connections.md)
