---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-namespace
---

# Create the Apigee hybrid namespace (v1.17)

Step 3 of the Apigee hybrid v1.17 installation: create the Kubernetes namespace in which the Apigee hybrid components operate. It must match the `namespace` field in `overrides.yaml`; if that field is absent, the default namespace is `apigee`.

## Signature / Usage

### Check whether the namespace exists

```bash
kubectl get namespace APIGEE_NAMESPACE
```

If the namespace exists, your output will include:

```text
NAME     STATUS   AGE
apigee   Active   1d
```

### Create the namespace

```bash
kubectl create namespace APIGEE_NAMESPACE
```

## Options / Props

| Name | Description |
|---|---|
| `APIGEE_NAMESPACE` | Name of your namespace. You can use any namespace; `apigee` is the default. Replace it in the commands. |

## Notes

- Applies to Apigee hybrid v1.17. The next step creates the Google Cloud service accounts and credentials for the runtime components ([install-service-accounts.md](./install-service-accounts.md)).
- If you install the CRDs into a non-default namespace, the same name goes into `apigee-operator/etc/crds/default/kustomization.yaml` ([install-crds.md](./install-crds.md)).
- Kubernetes namespaces on GKE are covered by `gcp-gke`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-namespace (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-service-accounts.md](./install-service-accounts.md)
- [install-crds.md](./install-crds.md)
- [install-create-cluster.md](./install-create-cluster.md)
