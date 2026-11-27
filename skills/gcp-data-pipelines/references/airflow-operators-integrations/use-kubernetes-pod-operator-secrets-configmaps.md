---
source: https://docs.cloud.google.com/composer/docs/composer-3/use-kubernetes-pod-operator
---

# Kubernetes Secrets and ConfigMaps for KubernetesPodOperator (Managed Airflow Gen 3)

A Kubernetes Secret holds sensitive data; a ConfigMap holds non-confidential key-value pairs. In Managed Airflow (Gen 3) you create both with Google Cloud CLI, the Cloud Composer API or Terraform (not with the Kubernetes API), then use them from KubernetesPodOperator. Google Cloud CLI and the API take a YAML file in the same format as Kubernetes Secrets and ConfigMaps.

## Signature / Usage

### YAML configuration files

Same as in Kubernetes Secrets, define values in Secrets with their base64 representation. Example YAML for a Kubernetes Secret:

Adapted (not in the official docs): the base64 sample value is re-encoded without the trailing space, `-n` and newline that the source's values carry (see Notes).

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: airflow-secrets
data:
  sql_alchemy_conn: cG9zdGdyZXNxbCtwc3ljb3BnMjovL3Jvb3Q6ZXhhbXBsZS1wYXNzd29yZEAxMjcuMC4wLjE6MzMwNi9leGFtcGxlLWRi
```

Example YAML for a ConfigMap (no base64 needed):

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: example-configmap
data:
  example_key: example_value
```

### Manage Secrets with gcloud

```bash
gcloud beta composer environments user-workloads-secrets create \
  --environment ENVIRONMENT_NAME \
  --location LOCATION \
  --secret-file-path SECRET_FILE
```

```bash
gcloud beta composer environments user-workloads-secrets create \
  --environment example-environment \
  --location us-central1 \
  --secret-file-path ./secrets/example-secret.yaml
```

Update replaces the Secret's contents; the name is taken from `metadata` > `name` in the YAML file:

```bash
gcloud beta composer environments user-workloads-secrets update \
  --environment ENVIRONMENT_NAME \
  --location LOCATION \
  --secret-file-path SECRET_FILE
```

List shows Secrets with key values replaced by asterisks:

```bash
gcloud beta composer environments user-workloads-secrets list \
  --environment ENVIRONMENT_NAME \
  --location LOCATION
```

```bash
gcloud beta composer environments user-workloads-secrets delete \
  SECRET_NAME \
  --environment ENVIRONMENT_NAME \
  --location LOCATION
```

### Manage Secrets with the API

Create a Secret with [`environments.userWorkloadsSecrets.create`](https://docs.cloud.google.com/composer/docs/reference/rest/v1beta1/projects.locations.environments.userWorkloadsSecrets/create): in the request body, `name` is the URI for the new Secret and `data` holds keys and base64-encoded values. Optional, beta Cloud Composer API only: `type` is the secret type, `Opaque` (default) or `kubernetes.io/dockerconfigjson`.

```text
// POST https://composer.googleapis.com/v1beta1/projects/example-project/
// locations/us-central1/environments/example-environment/userWorkloadsSecrets
```

Adapted (not in the official docs): the base64 sample value is re-encoded without the trailing space, `-n` and newline that the source's values carry (see Notes).

```json
{
  "name": "projects/example-project/locations/us-central1/environments/example-environment/userWorkloadsSecrets/example-secret",
  "data": {
    "example": "ZXhhbXBsZV92YWx1ZQ=="
  }

}
```

Update a Secret with [`environments.userWorkloadsSecrets.update`](https://docs.cloud.google.com/composer/docs/reference/rest/v1beta1/projects.locations.environments.userWorkloadsSecrets/update): `name` is the URI of the Secret and the values in `data` are replaced.

```text
// PUT https://composer.googleapis.com/v1beta1/projects/example-project/
// locations/us-central1/environments/example-environment/userWorkloadsSecrets/example-secret
```

Adapted (not in the official docs): the base64 sample values are re-encoded without the trailing space, `-n` and newline that the source's values carry (see Notes).

```json
{
  "name": "projects/example-project/locations/us-central1/environments/example-environment/userWorkloadsSecrets/example-secret",
  "data": {
    "example": "ZXhhbXBsZV92YWx1ZQ==",
    "another-example": "YW5vdGhlcl9leGFtcGxlX3ZhbHVl"
  }
}
```

List Secrets (`environments.userWorkloadsSecrets.list`; key values in the output are replaced with asterisks; the request supports pagination):

```text
// GET https://composer.googleapis.com/v1beta1/projects/example-project/
// locations/us-central1/environments/example-environment/userWorkloadsSecrets
```

Get a Secret's details (`environments.userWorkloadsSecrets.get`; key values are replaced with asterisks):

```text
// GET https://composer.googleapis.com/v1beta1/projects/example-project/
// locations/us-central1/environments/example-environment/userWorkloadsSecrets/example-secret
```

Delete a Secret (`environments.userWorkloadsSecrets.delete`):

```text
// DELETE https://composer.googleapis.com/v1beta1/projects/example-project/
// locations/us-central1/environments/example-environment/userWorkloadsSecrets/example-secret
```

### Use Secrets in your DAGs

The first Secret is exposed as the Kubernetes environment variable `SQL_CONN`; the second is mounted as a volume at `/var/secrets/google`.

```text
secret_env = Secret(
    # Expose the secret as environment variable.
    deploy_type="env",
    # The name of the environment variable, since deploy_type is `env` rather
    # than `volume`.
    deploy_target="SQL_CONN",
    # Name of the Kubernetes Secret
    secret="airflow-secrets",
    # Key of a secret stored in this Secret object
    key="sql_alchemy_conn",
)
secret_volume = Secret(
    deploy_type="volume",
    # Path where we mount the secret as volume
    deploy_target="/var/secrets/google",
    # Name of Kubernetes Secret
    secret="service-account",
    # Key in the form of service account file name
    key="service-account.json",
)
```

```text
kubernetes_secret_vars_ex = KubernetesPodOperator(
    task_id="ex-kube-secrets",
    name="ex-kube-secrets",
    namespace="composer-user-workloads",
    image="marketplace.gcr.io/google/ubuntu2204",
    startup_timeout_seconds=300,
    # The secrets to pass to Pod, the Pod will fail to create if the
    # secrets you specify in a Secret object do not exist in Kubernetes.
    secrets=[secret_env, secret_volume],
    # Entrypoint of the container, if not specified the Docker container's
    # entrypoint is used. The cmds parameter is templated.
    cmds=["echo"],
    # env_vars allows you to specify environment variables for your
    # container to use. The env_vars parameter is templated.
    env_vars={
        "EXAMPLE_VAR": "/example/value",
        "GOOGLE_APPLICATION_CREDENTIALS": "/var/secrets/google/service-account.json",
    },
    # Specifies path to kubernetes config. The config_file is templated.
    config_file="/home/airflow/composer_kube_config",
    # Identifier of connection that should be used
    kubernetes_conn_id="kubernetes_default",
)
```

### Manage ConfigMaps with gcloud

```bash
gcloud beta composer environments user-workloads-config-maps create \
  --environment ENVIRONMENT_NAME \
  --location LOCATION \
  --config-map-file-path CONFIG_MAP_FILE
```

```bash
gcloud beta composer environments user-workloads-config-maps delete \
  CONFIG_MAP_NAME \
  --environment ENVIRONMENT_NAME \
  --location LOCATION
```

### Manage ConfigMaps with the API

Create a ConfigMap with [`environments.userWorkloadsConfigMaps.create`](https://docs.cloud.google.com/composer/docs/reference/rest/v1beta1/projects.locations.environments.userWorkloadsConfigMaps/create): `name` is the URI for the new ConfigMap and `data` holds keys and values.

```text
// POST https://composer.googleapis.com/v1beta1/projects/example-project/
// locations/us-central1/environments/example-environment/userWorkloadsConfigMaps
```

```json
{
  "name": "projects/example-project/locations/us-central1/environments/example-environment/userWorkloadsConfigMaps/example-configmap",
  "data": {
    "example_key": "example_value"
  }
}
```

Update a ConfigMap with [`environments.userWorkloadsConfigMaps.update`](https://docs.cloud.google.com/composer/docs/reference/rest/v1beta1/projects.locations.environments.userWorkloadsConfigMaps/update): the values in `data` are replaced.

```text
// PUT https://composer.googleapis.com/v1beta1/projects/example-project/
// locations/us-central1/environments/example-environment/userWorkloadsConfigMaps/example-configmap
```

```json
{
  "name": "projects/example-project/locations/us-central1/environments/example-environment/userWorkloadsConfigMaps/example-configmap",
  "data": {
    "example_key": "example_value",
    "another_key": "another_value"
  }
}
```

List ConfigMaps (`environments.userWorkloadsConfigMaps.list`; key values are displayed as is; the request supports pagination):

```text
// GET https://composer.googleapis.com/v1beta1/projects/example-project/
// locations/us-central1/environments/example-environment/userWorkloadsConfigMaps
```

Get a ConfigMap's details (`environments.userWorkloadsConfigMaps.get`; key values are displayed as is):

```text
// GET https://composer.googleapis.com/v1beta1/projects/example-project/
// locations/us-central1/environments/example-environment/userWorkloadsConfigMaps/example-configmap
```

Delete a ConfigMap (`environments.userWorkloadsConfigMaps.delete`):

```text
// DELETE https://composer.googleapis.com/v1beta1/projects/example-project/
// locations/us-central1/environments/example-environment/userWorkloadsConfigMaps/example-configmap
```

### Use ConfigMaps in your DAGs

All keys of the ConfigMap passed in `configmaps` become environment variables:

```python
import datetime

from airflow import models
from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator

with models.DAG(
    dag_id="composer_kubernetes_pod_configmap",
    schedule=None,
    start_date=datetime.datetime(2024, 1, 1),
) as dag:

  KubernetesPodOperator(
    task_id='kpo_configmap_env_vars',
    image='busybox:1.28',
    cmds=['sh'],
    arguments=[
        '-c',
        'echo "Value: $example_key"',
    ],
    configmaps=["example-configmap"],
    config_file="/home/airflow/composer_kube_config",
  )
```

## Notes

- Values that are base64 encoded are not encrypted, only obscured; the original value can be restored from its base64 representation.
- Corrected from the official docs: the source's base64 sample values `cG9zdGdyZXNxbCtwc3ljb3BnMjovL3Jvb3Q6ZXhhbXBsZS1wYXNzd29yZEAxMjcuMC4wLjE6MzMwNi9leGFtcGxlLWRiIC1uCg==`, `ZXhhbXBsZV92YWx1ZSAtbgo=` and `YW5vdGhlcl9leGFtcGxlX3ZhbHVlIC1uCg==` decode to `postgresql+psycopg2://root:example-password@127.0.0.1:3306/example-db -n`, `example_value -n` and `another_example_value -n`, each followed by a newline. The source's encoding command `echo "postgresql+psycopg2://root:example-password@127.0.0.1:3306/example-db" -n | base64` puts the `-n` option after the quoted string, so `echo` prints `-n` and a newline as part of the value. The values here are the source strings without that suffix, encoded with `printf %s 'VALUE' | base64`: `cG9zdGdyZXNxbCtwc3ljb3BnMjovL3Jvb3Q6ZXhhbXBsZS1wYXNzd29yZEAxMjcuMC4wLjE6MzMwNi9leGFtcGxlLWRi`, `ZXhhbXBsZV92YWx1ZQ==` and `YW5vdGhlcl9leGFtcGxlX3ZhbHVl`. The connection string is the source's sample, with the sample password `example-password`; use a real connection string only in your own Secret file.
- The Secrets and ConfigMaps REST requests use the Cloud Composer API `v1beta1`; each `// METHOD` request line is shown as the source writes it, wrapped over two lines.
- Secrets and ConfigMaps in the source are managed with `gcloud beta composer environments user-workloads-secrets` / `user-workloads-config-maps`; gcloud 593.0.0 help also lists these under GA `gcloud composer environments`. Try deletes in a disposable environment first.
- The source shows the DAG snippets for Secrets as excerpts of a DAG file without their imports, so they are tagged `text` here (they are not runnable on their own); the import of `Secret` is not shown in the source, and the `KubernetesPodOperator` import appears in the source's ConfigMap example.
- The second Secret in the DAG example mounts a service account key file (`service-account.json`) at `/var/secrets/google` and points `GOOGLE_APPLICATION_CREDENTIALS` at it. The source also says Pods in the `composer-user-workloads` namespace access Google Cloud resources in your project with the environment's service account without additional configuration (see [use-kubernetes-pod-operator.md](./use-kubernetes-pod-operator.md)).
- Omitted: the base64 `echo` command, the second YAML Secret example (a `service-account.json` key file whose value contains `...`), the Secret `describe` gcloud command, the ConfigMap `update` / `list` / `describe` gcloud commands, the REST body for the `kubernetes.io/dockerconfigjson` Secret type (its base64 value encodes a sample registry user name and password), Terraform (`google_composer_user_workloads_secret`, `google_composer_user_workloads_config_map`) and the ConfigMap volume-mount DAG.
- Source: https://docs.cloud.google.com/composer/docs/composer-3/use-kubernetes-pod-operator (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The DAG uses the Google-owned image `marketplace.gcr.io/google/ubuntu2204`. Container Registry is shut down: "Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19, as recorded in the gcp-devops skill, which covers Artifact Registry and the transition).

## Related

- [use-kubernetes-pod-operator.md](./use-kubernetes-pod-operator.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/user-workloads-secrets
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/user-workloads-config-maps
