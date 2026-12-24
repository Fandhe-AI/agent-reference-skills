---
source: https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cloud-storage-fuse-csi-driver
---

# About the Cloud Storage FUSE CSI driver for GKE

The Cloud Storage FUSE CSI driver mounts Cloud Storage buckets as local file systems in Pods, with CSI ephemeral volumes or statically provisioned PersistentVolumes. It targets AI/ML training, inference and data analytics workloads.

## Signature / Usage

The source page has no code. Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/update (the add-on value of `--update-addons` that turns the driver on or off):

```text
GcsFuseCsiDriver=ENABLED|DISABLED
```

Supported access modes: `ReadWriteMany`, `ReadOnlyMany` and `ReadWriteOnce`.

Two volume styles: CSI ephemeral volumes (bucket named inline in the Pod spec, no PV/PVC) and PersistentVolumes (static provisioning, Pod references a bound PVC).

### Opt out of gRPC

From GKE 1.37.3-gke.1094000 the driver enables gRPC by default (see Notes). To use HTTP/1.1, set the `client-protocol=http1` mount option:

```yaml
volumes:
- name: gcs-fuse-csi-ephemeral
  csi:
    driver: gcsfuse.csi.storage.gke.io
    volumeAttributes:
      bucketName: BUCKET_NAME
      mountOptions: "implicit-dirs,client-protocol=http1"
```

## Options / Props

### Requirements

| Requirement | Detail |
| --- | --- |
| Cluster | Linux clusters on GKE 1.24 or later. |
| Identity | Workload Identity Federation for GKE and the GKE metadata server enabled. |
| CLI | Latest Google Cloud CLI. |

### Performance features

| Feature | Detail |
| --- | --- |
| Native sidecar | Sidecar container injected into the Pod; CPU/memory and cache/buffer settings are configurable; coexists with Istio. |
| Parallel download | GKE 1.30.3-gke.1571000 and later with Cloud Storage FUSE v2.4.0 and file cache enabled; speeds reads of large files (over 1 GB). |
| Metadata (stat) cache | Enabled by default; size and TTL configurable. |
| File cache | Client-side read cache on Local SSD, Persistent Disk or RAM disk. |
| Node restart support | GKE 1.33.1-gke.1959000 and later: Pods recover after a node restart. With Graceful Node Shutdown the Pod must be managed by a controller (Job, Deployment); standalone Pods restart automatically on nodes without it. Earlier versions require redeploy. |
| Profiles | Pre-defined Cloud Storage FUSE profiles for training, serving and checkpointing. |

### Limitations

| Limitation | Detail |
| --- | --- |
| POSIX differences | Differences in performance, availability, authorization and semantics from a POSIX file system. |
| GKE Sandbox | Not supported. |
| Volume features | No volume snapshots, cloning or expansion. |
| Bucket access | Uniform bucket-level access required for read-write workloads with Workload Identity Federation for GKE. |
| Host network | Before 1.33.3-gke.1226000, `hostNetwork: true` Pods are not supported; on Standard clusters 1.33.3-gke.1226000 or later they can authenticate with their own Kubernetes Service Account. |
| mountOption size | Before 1.32.3-gke.1099000 the encrypted JSON `mountOption` string (bucket name + user mount options + driver options) must be under 500 characters; limit raised to 5,000 bytes in 1.32.3-gke.1099000 or later. |

## Notes

- Does not need privileged access; use Workload Identity Federation for GKE for authentication. This is distinct from Workload Identity Federation for external workloads (AWS / Azure / OIDC), which is in `gcp-foundation`.
- Supported on all GKE accelerators (GPUs and TPUs); volumes can be consumed in init containers; metrics insights are available.
- The Cloud Storage bucket itself and Cloud Storage FUSE (gcsfuse) as a product are covered by `gcp-storage`.
- gRPC default: in GKE 1.37.3-gke.1094000 or later (Cloud Storage FUSE 4.0 or later), gRPC is on by default for all machine types when you create a cluster or newly enable the driver. When a cluster that already has the driver enabled is upgraded to such a version, gRPC becomes the default only on supported high-performance machine types; standard machine types keep HTTP/1.1. Exception: on TPU v6e nodes, gRPC is on by default only with node pool versions 1.34.9-gke.1287000, 1.35.6-gke.1258000, 1.36.0-gke.4681000, 1.37.1-gke.1552000 or later in each minor version.
- With OSS Istio, the gRPC default needs one of these: Istio 1.27 or later in native sidecar mode, the `istio-cni` plugin, or (for non-native sidecars) Pod annotations that exclude outbound port 443 and the metadata server and direct connectivity IP ranges. The exclusions apply to all containers in the Pod and bypass Istio egress controls, mTLS and telemetry for the excluded traffic. Without any of these, the driver defaults to HTTP/1.1. See https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cloud-storage-fuse-csi-driver-sidecar#istio-grpc-default (retrieved 2026-12-24).
- An explicit `client-protocol` mount option takes precedence over the default, except for zonal buckets, which always use gRPC. `disable-autoconfig` doesn't turn gRPC off. If direct connectivity isn't available, Cloud Storage FUSE falls back to HTTP/1.1.
- Smaller machine types with many concurrent mounts can see higher memory use or OOM kills with gRPC: https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/storage#gcsfuse-oom-grpc-default
- Mount deadlocks on nodes with Linux syscall auditing (`auditd`) are fixed by upgrading the control plane to 1.34.13-gke.1430000, 1.35.11-gke.1143000, 1.36.6-gke.1258000 or 1.37.2-gke.1325000 (or later in each minor version).
- The first code block quotes one `--update-addons` value from https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/update; the concept page itself has no code.
- Source: https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cloud-storage-fuse-csi-driver-perf (gRPC section and opt-out example) and https://docs.cloud.google.com/kubernetes-engine/docs/release-notes (2026-12-10 and 2026-12-15 entries; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cloud-storage-fuse-csi-driver (retrieved 2026-11-16; CC BY 4.0, code samples Apache 2.0)

## Related

- [storage-overview.md](./storage-overview.md)
- [persistent-volumes.md](./persistent-volumes.md)
