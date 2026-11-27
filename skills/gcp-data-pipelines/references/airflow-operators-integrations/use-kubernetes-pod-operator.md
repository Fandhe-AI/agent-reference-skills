---
source: https://docs.cloud.google.com/composer/docs/composer-3/use-kubernetes-pod-operator
---

# Use KubernetesPodOperator (Managed Airflow Gen 3)

KubernetesPodOperator launches Kubernetes Pods from Managed Service for Apache Airflow (Managed Airflow (Gen 3)) into the Google Kubernetes Engine cluster that is part of your environment. It suits tasks that need custom Python dependencies not available through public PyPI, or binary dependencies missing from the stock Managed Airflow worker image. The GKE operators, by comparison, run Pods in a specified cluster that can be unrelated to your environment.

## Signature / Usage

### Minimal configuration

Only the Pod's `name`, the `image` and `task_id` are required. `/home/airflow/composer_kube_config` contains credentials to authenticate to GKE.

```text
kubernetes_min_pod = KubernetesPodOperator(
    # The ID specified for the task.
    task_id="pod-ex-minimum",
    # Name of task you want to run, used to generate Pod ID.
    name="pod-ex-minimum",
    # Entrypoint of the container, if not specified the Docker container's
    # entrypoint is used. The cmds parameter is templated.
    cmds=["echo"],
    # The namespace to run within Kubernetes. In Composer 2 environments
    # after December 2022, the default namespace is
    # `composer-user-workloads`. Always use the
    # `composer-user-workloads` namespace with Composer 3.
    namespace="composer-user-workloads",
    # Docker image specified. Defaults to hub.docker.com, but any fully
    # qualified URLs will point to a custom repository. Supports private
    # gcr.io images if the Composer Environment is under the same
    # project-id as the gcr.io images and the service account that Composer
    # uses has permission to access the Google Container Registry
    # (the default service account has permission)
    image="marketplace.gcr.io/google/ubuntu2204",
    # Specifies path to kubernetes config. The config_file is templated.
    config_file="/home/airflow/composer_kube_config",
    # Identifier of connection that should be used
    kubernetes_conn_id="kubernetes_default",
)
```

### Additional configuration

```text
kubernetes_full_pod = KubernetesPodOperator(
    task_id="ex-all-configs",
    name="pi",
    namespace="composer-user-workloads",
    image="perl:5.34.0",
    # Entrypoint of the container, if not specified the Docker container's
    # entrypoint is used. The cmds parameter is templated.
    cmds=["perl"],
    # Arguments to the entrypoint. The Docker image's CMD is used if this
    # is not provided. The arguments parameter is templated.
    arguments=["-Mbignum=bpi", "-wle", "print bpi(2000)"],
    # The secrets to pass to Pod, the Pod will fail to create if the
    # secrets you specify in a Secret object do not exist in Kubernetes.
    secrets=[],
    # Labels to apply to the Pod.
    labels={"pod-label": "label-name"},
    # Timeout to start up the Pod, default is 600.
    startup_timeout_seconds=600,
    # The environment variables to be initialized in the container.
    # The env_vars parameter is templated.
    env_vars={"EXAMPLE_VAR": "/example/value"},
    # If true, logs stdout output of container. Defaults to True.
    get_logs=True,
    # Determines when to pull a fresh image, if 'IfNotPresent' will cause
    # the Kubelet to skip pulling an image if it already exists. If you
    # want to always pull a new image, set it to 'Always'.
    image_pull_policy="Always",
    # Annotations are non-identifying metadata you can attach to the Pod.
    # Can be a large range of data, and can include characters that are not
    # permitted by labels.
    annotations={"key1": "value1"},
    # Optional resource specifications for Pod, this will allow you to
    # set both cpu and memory limits and requirements.
    # Prior to Airflow 2.3 and the cncf providers package 5.0.0
    # resources were passed as a dictionary. This change was made in
    # https://github.com/apache/airflow/pull/27197
    # Additionally, "memory" and "cpu" were previously named
    # "limit_memory" and "limit_cpu"
    # resources={'limit_memory': "250M", 'limit_cpu': "100m"},
    container_resources=k8s_models.V1ResourceRequirements(
        requests={"cpu": "1000m", "memory": "10G", "ephemeral-storage": "10G"},
        limits={"cpu": "1000m", "memory": "10G", "ephemeral-storage": "10G"},
    ),
    # Specifies path to kubernetes config. The config_file is templated.
    config_file="/home/airflow/composer_kube_config",
    # If true, the content of /airflow/xcom/return.json from container will
    # also be pushed to an XCom when the container ends.
    do_xcom_push=False,
    # List of Volume objects to pass to the Pod.
    volumes=[],
    # List of VolumeMount objects to pass to the Pod.
    volume_mounts=[],
    # Identifier of connection that should be used
    kubernetes_conn_id="kubernetes_default",
    # Affinity determines which nodes the Pod can run on based on the
    # config. For more information see:
    # https://kubernetes.io/docs/concepts/configuration/assign-pod-node/
    # Pod affinity with the KubernetesPodOperator
    # is not supported with Composer 2
    # instead, create a cluster and use the GKEStartPodOperator
    # https://cloud.google.com/composer/docs/using-gke-operator
    affinity={},
)
```

### Use Jinja templates

Declare `task_id`, `name` and `image` with the operator; all other parameters (`cmds`, `arguments`, `env_vars`, `config_file`) can be templated with Jinja. Without the Airflow variable `my_value`, the `ex-kube-templates` task fails. Create it in the Airflow UI (**Admin** > **Variables**) or with Google Cloud CLI:

```bash
gcloud composer environments run ENVIRONMENT \
    --location LOCATION \
    variables set -- \
    my_value example_value
```

Replace `ENVIRONMENT` with the name of the environment and `LOCATION` with the region where it is located.

```text
kubernetes_template_ex = KubernetesPodOperator(
    task_id="ex-kube-templates",
    name="ex-kube-templates",
    namespace="composer-user-workloads",
    image="bash",
    # All parameters below can be templated with Jinja. For more information
    # and the list of variables available in Airflow, see
    # the Airflow templates reference:
    # https://airflow.apache.org/docs/apache-airflow/stable/templates-ref.html
    # Entrypoint of the container, if not specified the Docker container's
    # entrypoint is used. The cmds parameter is templated.
    cmds=["echo"],
    # DS in Jinja is the execution date as YYYY-MM-DD, this Docker image
    # will echo the execution date. Arguments to the entrypoint. The Docker
    # image's CMD is used if this is not provided. The arguments parameter
    # is templated.
    arguments=["{{ ds }}"],
    # The var template variable allows you to access variables defined in
    # Airflow UI. In this case we are getting the value of my_value and
    # setting the environment variable `MY_VALUE`. The pod will fail if
    # `my_value` is not set in the Airflow UI. The env_vars parameter
    # is templated.
    env_vars={"MY_VALUE": "{{ var.value.my_value }}"},
    # Specifies path to Kubernetes config. The config_file is templated.
    config_file="/home/airflow/composer_kube_config",
    # Identifier of connection that should be used
    kubernetes_conn_id="kubernetes_default",
)
```

## Options / Props

### Resource requirements (Managed Airflow Gen 3)

| Resource | Minimum | Maximum | Step |
|---|---|---|---|
| CPU | 0.25 | 32 | Step values: 0.25, 0.5, 1, 2, 4, 6, 8, 10, ..., 32. Requested values are rounded up to the closest supported step value (for example, 5 to 6). |
| Memory | 2G (GB) | 128G (GB) | Step values: 2, 3, 4, 5, ..., 128. Requested values are rounded up to the closest supported step value (for example, 3.5G to 4G). |
| Storage | - | 100G (GB) | Any value. If more than 100 GB are requested, only 100 GB are provided. |

## Notes

- Differences from Managed Airflow (Gen 2): custom namespaces are not possible (Pods always run in the `composer-user-workloads` namespace, even if a different one is specified); multiple additional sidecar containers are not possible (a single sidecar is allowed if it is named `airflow-xcom-sidecar`); Kubernetes Secrets and ConfigMaps can't be created with the Kubernetes API (use Google Cloud CLI, Terraform or the Cloud Composer API, see [use-kubernetes-pod-operator-secrets-configmaps.md](./use-kubernetes-pod-operator-secrets-configmaps.md)); custom workloads can't be deployed (only Secrets and ConfigMaps can be modified); resource requirements must use the supported values above; Pod affinity is not available (use the GKE operators to launch Pods in a different cluster).
- Pods access project resources and your VPC network (if enabled) without additional configuration, using your environment's service account; a different service account can't be specified. The environment's cluster is in the tenant project and can't be configured.
- Resource usage: the environment's cluster scales automatically and extra workloads scale independently from the environment. Pricing follows the Managed Airflow (Gen 3) pricing model and uses Managed Airflow (Gen 3) SKUs. Gen 3 uses Autopilot clusters and supports only the `general-purpose` compute class (the default if no class is selected); Pods in that class can use up to 110 GiB of memory.
- KubernetesPodOperator is implemented in the `apache-airflow-providers-cncf-kubernetes` provider.
- The source shows the operator snippets as excerpts of a DAG file without their imports, so they are tagged `text` here (they are not runnable on their own). The import of the operator appears in the source's ConfigMap examples: `from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator`. The additional-configuration excerpt also uses `k8s_models.V1ResourceRequirements` without defining `k8s_models`; the source's ConfigMap volume example imports the same module as `from kubernetes.client import models as k8s`.
- Troubleshooting: check Airflow task logs, then Airflow scheduler logs (**Logs** tab), then User Workloads logs (**Monitoring** > **User Workloads**). The container entry point's return code decides success; non-zero means failure, and the source recommends `set -e` at the top of shell-script entry points. When many KubernetesPodOperator or KubernetesExecutor tasks run at once, Managed Airflow (Gen 3) doesn't accept new tasks until some finish. Pod timeouts can also come from missing IAM permissions on the environment's service account.
- Source inconsistency: the Troubleshooting section says "The default timeout for KubernetesPodOperator is 120 seconds, which can result in timeouts occurring before larger images download. You can increase the timeout by altering the `startup_timeout_seconds` parameter", while the additional-configuration example comment says "Timeout to start up the Pod, default is 600."
- The `ex-kube-templates` task fails until the Airflow variable `my_value` exists. The source also shows the Airflow UI steps for creating it, Console log navigation and a Pod-timeout log excerpt.
- Source: https://docs.cloud.google.com/composer/docs/composer-3/use-kubernetes-pod-operator (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The DAG comments mention private `gcr.io` images and "the Google Container Registry" (kept verbatim). Container Registry is shut down: "Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19, as recorded in the gcp-devops skill, which covers Artifact Registry and the transition). The example image `marketplace.gcr.io/google/ubuntu2204` is a Google-owned image; push your own images to Artifact Registry.
- Source inconsistency: the Managed Airflow (Gen 3) page on writing DAGs says "we don't recommend launching pods into an environment's cluster, because this can lead to resource competition" (https://docs.cloud.google.com/composer/docs/composer-3/write-dags, retrieved 2026-11-28), while this page launches Pods into the environment's cluster and says that the extra workloads "scale independently from your environment". Both are kept as written. Use the GKE operators (`GKEStartPodOperator`) when the Pods must run in a separate cluster.

## Related

- [use-kubernetes-pod-operator-secrets-configmaps.md](./use-kubernetes-pod-operator-secrets-configmaps.md)
- [launch-dataflow-pipelines.md](./launch-dataflow-pipelines.md)
- [run-dataproc-workloads.md](./run-dataproc-workloads.md)
- [orchestrate-dags.md](./orchestrate-dags.md)
