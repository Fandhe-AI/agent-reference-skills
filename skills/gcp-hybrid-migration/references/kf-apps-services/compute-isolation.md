---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/compute-isolation
---

# Compute isolation with node selectors (Kf 2.11)

Kf Apps can be deployed on dedicated nodes in the cluster, using the Kubernetes `nodeSelector`. Add labels on the nodes or node pools where App Pods should land, then add the same labels on the Kf Space; all Apps in that Space land on nodes with matching labels. Compute isolation is disabled by default.

## Signature / Usage

### Configure nodeSelector in a Kf cluster

Add a label on the node where application pods should land:

```bash
kubectl label nodes nodeid disktype=ssd
```

Labels added to single nodes with `kubectl` may not persist across node upgrades, and the GKE cluster in [install.md](../kf-overview-install/install.md) is created with `--enable-autorepair` and `--enable-autoupgrade`. To keep the label, set it on the node pool with `gcloud container node-pools update NODE_POOL --cluster=CLUSTER_NAME --zone=CLUSTER_LOCATION --node-labels=disktype=ssd`; `--node-labels` replaces all the user-specified Kubernetes labels on the nodes of the pool with the given labels, so list every label the pool needs (`gcp-gke`).

Add the same label on the Kf Space (run the command again to add more labels):

```bash
kf configure-space set-nodeselector space-name disktype ssd
```

Check the label, and delete it from the Space:

```bash
kf configure-space get-nodeselector space-name
```

```bash
kf configure-space unset-nodeselector space-name disktype
```

### Override nodeSelector for Kf stacks

`nodeSelector` values on a stack override the values configured on the Space. Edit the `kfsystem` Custom Resource (the Kf operator updates the `config-defaults` ConfigMap from it):

Adapted (not in the official docs): the stacks are edited in the `kfsystem` Custom Resource instead of directly in the `config-defaults` ConfigMap (`kubectl -n kf edit configmaps config-defaults`).

```bash
kubectl edit kfsystem kfsystem
```

Add `nodeSelector` to the stack definition under `spec.kf.config.spaceStacksV2` (keep the other stacks in the list):

Adapted (not in the official docs): the stack is written as a YAML list entry under `spec.kf.config.spaceStacksV2`, the form the V2 vs V3 buildpacks page ([v2-vs-v3-buildpacks.md](../kf-overview-install/v2-vs-v3-buildpacks.md)) uses for `kfsystem`, instead of the `spaceStacksV2: |` ConfigMap string; the `.....` lines and the irregular indentation are removed.

```yaml
spec:
  kf:
    config:
      spaceStacksV2:
      - name: cflinuxfs3
        image: cloudfoundry/cflinuxfs3
        nodeSelector:
          OS_KERNEL: LINUX_4.4.1
```

### Configure BuildNodeSelectors and a Build node pool

Add labels on the nodes that should run Build pods (same `kubectl label nodes nodeid disktype=ssd` command as above), then patch the KfSystem CR with `key:value` pairs.

Adapted (not in the official docs): valid JSON in `-p` (double-quoted keys and values inside a single-quoted string) and upper-case `KEY` / `VALUE` placeholders instead of `<key>:<value>`, which the shell would read as redirections.

```bash
kubectl patch kfsystem kfsystem --type='json' -p='[{"op": "replace", "path": "/spec/kf/config/buildNodeSelectors", "value": {"KEY":"VALUE"}}]'
```

Adapted (not in the official docs): valid JSON in `-p`, with the JSON keys and values in double quotes inside a single-quoted string.

```bash
kubectl patch kfsystem kfsystem --type='json' -p='[{"op": "replace", "path": "/spec/kf/config/buildNodeSelectors", "value": {"disktype":"ssd"}}]'
```

## Options / Props

| Use case for node isolation |
|---|
| Share the same cluster for different Apps but want dedicated nodes for a particular App. |
| Dedicated nodes for a given organization (Kf Space). |
| Target a specific operating system such as Windows. |
| Co-locate Pods from two different services that frequently communicate. |

| Selector | Scope |
|---|---|
| Space `nodeSelector` | Both App pods and Build pods, if no Build node selectors are set. |
| Stack `nodeSelector` (`spec.kf.config.spaceStacksV2` in `kfsystem`) | Overrides the Space values for Apps built with that stack. |
| KfSystem `buildNodeSelectors` | Only Build pods, not App pods. Both set: App pods get the Space selectors and Build pods get the Build selectors. |

## Notes

- Kf creates a Kubernetes pod to execute each Kf Build; `buildNodeSelectors` lets you, for example, run Build pods on nodes with SSD while App pods run on other nodes.
- Corrected from the official docs: the source writes `-p='[{'op': 'replace', 'path': '/spec/kf/config/buildNodeSelectors', 'value': {<key>:<value>}}]'` and `'value': {"disktype":"ssd"}` with single quotes nested inside the single-quoted string, which is not valid JSON.
- Adapted from the official docs: the source edits `spaceStacksV2: |` directly in the `config-defaults` ConfigMap with `$ kubectl -n kf edit configmaps config-defaults`. The customizing buildpacks page (https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/customizing-buildpacks, retrieved 2026-11-30) says "Modification of the buildpacks and stacks properties should be done at the `kfsystem` Custom Resource, the Kf operator automatically updates the `config-defaults` ConfigMap based on the values set at `kfsystem`.", and the V2 vs V3 buildpacks page (https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/v2-vs-v3-buildpacks, retrieved 2026-11-30) writes `spaceStacksV2` as a YAML list under `spec.kf.config` of `kfsystem`. The step therefore edits `kfsystem` in that form. Not confirmed: no Kf source shows `nodeSelector` on a stack in `kfsystem`, and the `kfsystem` CRD schema was not inspected; the `nodeSelector` key is the one this page writes for the stack definition. After editing, check that the stack in the `config-defaults` ConfigMap carries the `nodeSelector`.
- Source inconsistency: the prose says to add the label `distype=ssd`, while the command in that step uses `disktype=ssd`.
- The source links the Kf stacks CLI reference under the 2.10 path (`https://docs.cloud.google.com/migrate/kf/docs/2.10/cli/kf-stacks`).
- Omitted: the repeated `kubectl label nodes nodeid disktype=ssd` block in the Build node selectors section (identical to the first command).
- Adapted from the official docs: the source labels a single node with `kubectl label nodes`. The GKE node pools page says "Labels added to individual nodes with `kubectl` may not persist across upgrades; apply labels at node pool level." (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/node-pools, `gcp-gke`), and `gcloud container node-pools update --node-labels` "Replaces all the user specified Kubernetes labels on all nodes in an existing node pool with the given labels." (gcloud 593.0.0 help, `gcp-gke`); the node pool form is added to the text.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/compute-isolation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [customizing-features.md](./customizing-features.md)
- [manifest.md](./manifest.md)
