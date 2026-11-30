---
source: https://docs.cloud.google.com/migrate/containers/docs/mounting-external-volumes
---

# Mount external volumes

How to mount additional volumes to a workload migrated with Migrate to Containers, for example when the workload depends on an external volume that is not copied to a Persistent Volume.

## Signature / Usage

Add the volume to the `StatefulSet` under `spec.template.spec.volumes` and mount it in the container under `spec.template.spec.containers[].volumeMounts` (see [Kubernetes Volumes](https://kubernetes.io/docs/concepts/storage/volumes/)) at the mount point you want; the mount point varies with the container's operating system. The example mounts the volume `emptydir` to `/tmp`:

```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  creationTimestamp: null
  labels:
    app: app-my-vm-instance-1
    migrate-for-anthos-type: workload
  name: app-my-vm-instance-1
spec:
  replicas: 1
  selector:
    matchLabels:
      app: app-my-vm-instance-1
      migrate-for-anthos-type: workload
  serviceName: app-my-vm-instance-1
  template:
    metadata:
      creationTimestamp: null
      labels:
        app: app-my-vm-instance-1
        migrate-for-anthos-type: workload
    spec:
      containers:
      - image: gcr.io/my-project/my-vm-instance-1:v1.0.0
        name: app-my-vm-instance-1
        readinessProbe:
          exec:
            command:
            - /code/ready.sh
        resources: {}
        securityContext:
          privileged: true
        volumeMounts:
        - name: emptydir
          mountPath: /tmp
        - mountPath: /sys/fs/cgroup
          name: cgroups
        - mountPath: /code/config/logs/
          name: logs-config
        - mountPath: /<folder>
          name: pvc-my-vm-instance-1
          subPath: <folder>
      volumes:
      - name: emptydir
        emptyDir: {}
      - hostPath:
          path: /sys/fs/cgroup
          type: Directory
        name: cgroups
      - configMap:
          name: app-my-vm-instance-1
        name: logs-config
      - name: pvc-my-vm-instance-1
        persistentVolumeClaim:
          claimName: pvc-my-vm-instance-1
  updateStrategy: {}
status:
  replicas: 0
```

## Notes

- `<folder>` is a placeholder in the source for the folder name on the Persistent Volume; `/sys/fs/cgroup` with `privileged: true` and `readinessProbe` is the original runtime layout. With the simplified Linux service manager, retain stateful `volumeMounts` but remove the ones for `/sys/fs/cgroup` (see `convert-runtime`).
- The example uses a privileged container with a `hostPath` mount of `/sys/fs/cgroup`, as the source writes it.
- Try the manifest in a disposable cluster first. `gcp-gke` holds GKE volumes and StatefulSets.
- Deprecated: the image path `gcr.io/my-project/my-vm-instance-1:v1.0.0` is written as the source writes it, but "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr). Use the image location that your `deployment_spec.yaml` shows; new images go to Artifact Registry (`gcp-devops`).
- Corrected from the official docs: the source says to "Add the volume to the `StatefulSet` in `spec.containers.volumeMounts`". A StatefulSet has no `spec.containers`; its containers and volumes are in the Pod template, as the source's own example places them (`spec.template.spec.containers[].volumeMounts` and `spec.template.spec.volumes`), so the text names those paths.
- Source: https://docs.cloud.google.com/migrate/containers/docs/mounting-external-volumes (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [convert-runtime.md](./convert-runtime.md)
- [m2c-cli-reference-linux.md](./m2c-cli-reference-linux.md)
