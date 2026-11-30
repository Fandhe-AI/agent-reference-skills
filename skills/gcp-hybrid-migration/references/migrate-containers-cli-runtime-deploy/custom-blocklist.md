---
source: https://docs.cloud.google.com/migrate/containers/docs/custom-blocklist
---

# Custom services blocklist

By default, Migrate to Containers disables unneeded services on a VM when you migrate it to a container, because they can cause issues in the migrated container or are not needed in a container context. A custom blocklist lets you also specify one or more services to disable. Add the custom blocklist to a container after migrating the source VM to a container; it is applied when you deploy the container. Migrate to Containers version 1.7 added support for defining custom blocklists by editing the migration plan, and that is now recommended instead of this page's method.

## Signature / Usage

### Define the blocklist

Define the blocklist in a `.yaml` file in this form (groups collect similar services under any string group name; the service name is the service to disable in the migrated container):

Adapted (not in the official docs): the `<var>` markup around the placeholders is removed and `ervice-name` is written `service-name`.

```yaml
service_list:
  - name: group-name-1
    services:
      - service-name
  - name: group-name-2
    services:
      - service-name
      - service-name
```

For example, `my-blocklist.yaml`:

```yaml
service_list:
  - name: lvm-related
    services:
      - lvm2-lvmetad
  - name: hardware-related
    services:
      - microcode
      - microcode.ctl
```

Apply the blocklist either with a Kubernetes `configmap` added to the deployment spec (no rebuild, but the `configmap` must be recreated on every cluster that hosts the container) or by editing the Dockerfile and rebuilding the image (no cluster configuration needed).

### Using a configmap

Migrate the source VM, create the blocklist file, then create a `configmap` from it:

```bash
kubectl create configmap configmap-name --from-file=path-to-yaml
```

For example, a `configmap` called `blocklistcm`:

```bash
kubectl create configmap blocklistcm --from-file=./my-blocklist.yaml
```

```bash
kubectl describe configmaps
```

Edit the `deployment_spec.yaml` created when you migrated the container. Add a volume for the `configmap` under `volumes` (in the Pod template, `spec.template.spec.volumes`, of the Deployment or StatefulSet in the file; the fragments below show only the keys to add).

Adapted (not in the official docs): corrected the indentation so `name: blocklistvol` is a sibling of `configMap`; the source indents it one column off.

```yaml
volumes:
- configMap:
    name: blocklistcm # Name of the config map you created above.
  name: blocklistvol # Name of the configmap volume.
```

Add a volume mount for the configmap to the container (`spec.template.spec.containers[].volumeMounts`; the `spec` of the fragment is the Pod template spec):

Adapted (not in the official docs): `volumeMounts` is placed in a list item of `containers`, as in the `env` and `image` fragments on this page.

```yaml
spec:
  containers:
  - volumeMounts:
    - mountPath: /etc/bl # Mount path for the configmap volume.
      name: blocklistvol # Name of the configmap volume.
```

Add an environment variable named `HC_CUSTOM_SERVICE_BLOCKLIST` (the name is required) with the path to the blocklist file (the `mountPath` of the configmap plus the file name `my-blocklist.yaml`):

```yaml
containers:
 - image: container-image-location
   env:
   - name: HC_CUSTOM_SERVICE_BLOCKLIST
     value: "/etc/bl/my-blocklist.yaml"
```

Save the file and deploy the container:

```bash
kubectl apply -f deployment_spec.yaml
```

### Editing the Dockerfile

Migrate the source VM and open the generated Dockerfile. Add a `COPY` command for the blocklist file; the destination can be any path within the container:

```text
COPY src dest
```

```text
COPY my-blocklist.yaml /etc/mybl/my-blocklist.yaml
```

Add an environment variable named `HC_CUSTOM_SERVICE_BLOCKLIST` (the name is required) with the path based on the `COPY` destination:

```text
ENV HC_CUSTOM_SERVICE_BLOCKLIST /file-path
```

```text
ENV HC_CUSTOM_SERVICE_BLOCKLIST /etc/mybl/my-blocklist.yaml
```

Update the container image (build it with `gcloud` and push it to an Artifact Registry repository, or build it with `docker build`), set the new image location in `deployment_spec.yaml` (an Artifact Registry path such as `LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY/IMAGE:TAG`; the source's example is `gcr.io/my-project/my-new-image:v1.0`), then deploy:

```yaml
spec:
  containers:
  - image: new-image-location
```

```bash
kubectl apply -f deployment_spec.yaml
```

### Verify

After the container is deployed, examine it to ensure that the services are not running (the last step is OS dependent):

Adapted (not in the official docs): the `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are; the last command runs inside the container shell that `kubectl exec` opens.

```bash
# Get pod name.
kubectl get pod
# Connect to pod.
kubectl exec -it POD_NAME -- /bin/bash
# View running services. This step is OS dependent. For example:
service --status-all
```

## Notes

- The environment variable name `HC_CUSTOM_SERVICE_BLOCKLIST` is required for both methods.
- Corrected from the official docs: the volume fragment was `volumes:\n- configMap: \n     name: blocklistcm ...\n   name: blocklistvol ...` with `name: blocklistvol` indented one column off the other keys of the list item.
- Corrected from the official docs: the blocklist form shows `<var>` markup around the placeholders (`<var>group-name-1</var>`, `<var>service-name</var>`) and the typo `<var>ervice-name</var>`; the volumeMounts fragment nests `volumeMounts` directly under `containers:` without a list item (`containers:` is a list, as the page's `env` fragment `containers:` / `- image: container-image-location` shows).
- Adapted from the official docs: the verification commands are written with a leading `$ ` shell prompt in the source; the prompt is removed.
- The configmap section of the source ends its verification block with a stray closing fence marker after `service --status-all`; the clean copy from the Dockerfile section is used here.
- Try the deployment and `kubectl exec` steps in a disposable cluster first.
- Corrected from the official docs: the image update step says to upload the image to the Container Registry, with the example location `gcr.io/my-project/my-new-image:v1.0`; the text names Artifact Registry and its Docker path `LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY/IMAGE:TAG` (https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling, `gcp-devops`) instead.
- Deprecated: the source's image update step names Container Registry and `gcr.io/my-project/my-new-image:v1.0`, but "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr.md.txt). The successor is Artifact Registry (`gcp-devops`).
- Distance line: `gcp-gke` holds GKE and `kubectl` cluster operations; `gcp-devops` holds Artifact Registry (including the Container Registry transition) / Cloud Build.
- Source: https://docs.cloud.google.com/migrate/containers/docs/custom-blocklist (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [services-config.md](./services-config.md)
- [post-migration-image-updates.md](./post-migration-image-updates.md)
