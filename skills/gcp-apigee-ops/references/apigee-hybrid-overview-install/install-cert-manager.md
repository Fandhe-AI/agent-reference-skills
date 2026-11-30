---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-cert-manager
---

# Install cert-manager for Apigee hybrid (v1.17)

Step 9 of the Apigee hybrid v1.17 installation: download and install cert-manager, which Apigee hybrid requires to operate. The step is skipped on fresh Google Distributed Cloud (software only) installations.

## Signature / Usage

### Install cert-manager v1.19.2

```bash
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/download/v1.19.2/cert-manager.yaml
```

You should see a response that the cert-manager namespace and several cert-manager resources have been created. For example:

```text
customresourcedefinition.apiextensions.k8s.io/certificaterequests.cert-manager.io configured
customresourcedefinition.apiextensions.k8s.io/certificates.cert-manager.io configured
...
mutatingwebhookconfiguration.admissionregistration.k8s.io/cert-manager-webhook configured
validatingwebhookconfiguration.admissionregistration.k8s.io/cert-manager-webhook configured
```

### Verify the namespace and components

You should see pods for `cert-manager`, `cert-manager-cainjector`, and `cert-manager-webhook`.

```bash
kubectl get all -n cert-manager -o wide
```

## Options / Props

| Platform | cert-manager handling |
|---|---|
| Google Distributed Cloud (software only) on VMware, fresh installation | Not needed. Google Distributed Cloud comes with its own version of cert-manager, which Apigee can use. If it is installed in a namespace other than `cert-manager`, include the namespace with the `certManager.namespace` property in your overrides file. |
| Google Distributed Cloud (software only) on bare metal, fresh installation | Same as above. |
| OpenShift | Install cert-manager by following the Installation instructions in the cert-manager documentation. See the Known Issue about cert-manager version 1.10 on OpenShift. |
| Other platforms | Install with the `kubectl apply` command above. |

## Notes

- Issues with older versions: "Some versions of cert-manager have an issue where the webhook TLS server may fail to automatically renew its CA certificate. To avoid this, Apigee recommends using cert-manager versions 1.16.3+ or 1.17.2+."
- Source inconsistency: the warning above recommends 1.16.3+ or 1.17.2+, but the hybrid 1.17 column of the supported platforms table lists cert-manager 1.17.x to 1.21.x only (no 1.16.x) and recommends 1.17.2+, 1.18.0+, 1.19.0+, 1.20.4+ or 1.21.3+; see [supported-platforms.md](./supported-platforms.md). cert-manager 1.18 and later change the default private key rotation policy and may cause traffic interruptions (Known Issue 465834046).
- Source inconsistency: the command installs v1.19.2, but the source's sample `kubectl get all` output shows `quay.io/jetstack/cert-manager-*:v1.15.1` images. That wide sample output (pods, services, deployments and replicasets) is omitted here; compare against your own installed version.
- The command applies a manifest fetched from GitHub over HTTPS at the pinned release tag v1.19.2, as the source writes it.
- Apply it to a disposable cluster first if you are unsure; the step creates cluster-scoped CRDs and webhooks.
- Distance line: GKE / Google Distributed Cloud cluster operations are in `gcp-gke`; Certificate Manager (the Google Cloud product) and certificate handling are in `gcp-security`, not here.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-cert-manager (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-crds.md](./install-crds.md)
- [supported-platforms.md](./supported-platforms.md)
- [install-enable-control-plane-access.md](./install-enable-control-plane-access.md)
