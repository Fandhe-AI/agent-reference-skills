---
source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/ingressgateway/api-calls-fail-timeout-errors
---

# API calls fail with timeout errors (Apigee hybrid ingress gateway)

Playbook for client timeouts on Apigee hybrid API calls, and for `helm upgrade` errors while applying `overrides.yaml` during installation. Applicable to Apigee hybrid users only (the page header says Apigee and Apigee hybrid; Apigee Edge is documented separately).

## Signature / Usage

### Symptoms and errors

Client applications get timeout errors on API calls, or one of the following errors appears while applying `overrides.yaml` during installation.

```text
* Connection failed
* connect to 34.84.67.39 port 443 failed: Operation timed out
* Failed to connect to example.apis.com port 443: Operation timed out
* Closing connection 0
curl: (7) Failed to connect to example.apis.com port 443: Operation timed out
```

Error #1 (applying the operator chart; the source shows the same command for error #2). Run the Helm commands on this page from your `APIGEE_HELM_CHARTS_HOME` directory: the chart paths (`apigee-operator/`, `apigee-org/`) are relative to it (see install-helm-charts.md in the `apigee-hybrid-install-helm-charts` category):

```bash
helm upgrade operator apigee-operator/ \
  --install \
  --create-namespace \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f OVERRIDES_FILE
```

```text
...
...
Error from server (Invalid): error when applying patch:
to:
Resource: "batch/v1, Resource=jobs", GroupVersionKind: "batch/v1, Kind=Job"
Name: "istio-init-crd-10-1.4.6", Namespace: "istio-system"
to:
Resource: "batch/v1, Resource=jobs", GroupVersionKind: "batch/v1, Kind=Job"
Name: "istio-init-crd-11-1.4.6", Namespace: "istio-system"
to:
Resource: "batch/v1, Resource=jobs", GroupVersionKind: "batch/v1, Kind=Job"
Name: "istio-init-crd-14-1.4.6", Namespace: "istio-system"
```

Error #2 (same command):

```text
...
...
The Job "apigee-resources-install" is invalid: spec.template: Invalid value:
core.PodTemplateSpec{ObjectMeta:v1.ObjectMeta{Name:"apigee-resources-install",
GenerateName:"", Namespace:"", SelfLink:"", UID:"", ResourceVersion:"",
Generation:0,
```

### Possible cause

These errors can happen if the `istio-ingressgateway` service is in a `pending` state and unable to bind to an external IP address:

```text
kubectl get services -n istio-system
NAME                      TYPE         CLUSTER-IP   EXTERNAL-IP  PORT(S)             AGE
istio-ingressgateway      LoadBalancer 10.198.5.104 <pending>    15020:31927/TCP,    12h
                                                                 80:31381/TCP,
                                                                 443:31391/TCP,
                                                                 31400:31401/TCP,
                                                                 15443:32623/TCP
```

### Cause: jobs in istio-system in erroneous/pending state

Diagnosis: the status of the jobs must be `complete`. If any is `erroneous/pending`, that is the cause.

```bash
kubectl get jobs -n istio-system
```

Resolution: delete the pending or erroneous jobs, then re-run the installation by applying `overrides.yaml`.

```bash
kubectl -n istio-system delete job JOB_NAME_FROM_STEP_1
```

Update `apigee-serving-cert` using Helm (dry run first; include all settings shown, including `--atomic`, so the action rolls back on failure).

Adapted (not in the official docs): added the missing trailing `\` after `apigee-operator/` so the multi-line command continues, and the dry run uses `helm upgrade ... --install` instead of `helm install`, because the `operator` release already exists. Also, `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade operator apigee-operator/ \
--install \
--namespace APIGEE_NAMESPACE \
--atomic \
-f OVERRIDES_FILE \
--dry-run=server \
--hide-secret
```

Adapted (not in the official docs): added the missing trailing `\` after `apigee-operator/`.

```bash
helm upgrade operator apigee-operator/ \
--namespace APIGEE_NAMESPACE \
--atomic \
-f OVERRIDES_FILE
```

### Cause: incorrect IP address range assigned to the external load balancer

Diagnosis: check the IP configured for the load balancer in `istio-operator.yaml`. During the ASM installation, a load balancer is created with the configured IP and wired to the `istio-ingressgateway` service, so the address must be correct and reserved for the load balancer. Engage your network team to verify `loadBalancerIP`; if it is incorrect the service cannot bind and stays `pending` forever.

```text
-name: istio-ingressgateway
  enabled: true
  k8s:
    service:
      type: LoadBalancer
     loadBalancerIP: 10.195.24.23
```

Resolution: with your network team, set the correct IP in `istio-operator.yaml`, then re-run the installation for the Apigee ingress gateway and apply `overrides.yaml` (`ORG_NAME` is the Helm release name of the `apigee-org` chart, your organization name):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
helm upgrade "${ORG_NAME}" apigee-org/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f OVERRIDES_FILE
```

## Options / Props

| Cause | Description |
|---|---|
| Jobs in erroneous/pending state in `istio-system` namespace | The `incomplete/erroneous` jobs could keep `istio-ingressgateway` in `pending` state forever, unable to bind to an external IP. |
| Incorrect IP address range assigned to external load balancer | An incorrect IP in `istio-operator.yaml` leaves `istio-ingressgateway` in `pending` forever during installation. |

### Must gather diagnostic information

| # | Item |
|---|---|
| 1 | Google Cloud Project ID |
| 2 | Name of the Apigee hybrid organization |
| 3 | Kubernetes cluster name |
| 4 | Google Cloud project name, if the cluster is in a different project |
| 5 | The `overrides.yaml` file |
| 6 | The `Istio-operator .yaml` file used during the ASM installation |
| 7 | Logs of each `istio-ingressgateway` pod in `istio-system` |
| 8 | Description of each pod in `istio-system` |
| 9 | List of services in `istio-system` |

```bash
kubectl logs NAME_OF_ISTIO_INGRESSGATEWAY_POD -n istio-system > /tmp/NAME_OF_ISTIO_INGRESSGATEWAY_POD.log
```

```bash
kubectl describe pod NAME_OF_ISTIO_INGRESSGATEWAY_POD -n istio-system > /tmp/NAME_OF_ISTIO_INGRESSGATEWAY_POD.yaml
```

```bash
kubectl get svc -n istio-system
```

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/ingressgateway/api-calls-fail-timeout-errors (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the `helm install operator apigee-operator/` and `helm upgrade operator apigee-operator/` blocks had no `\` after `apigee-operator/` ("helm install operator apigee-operator/\n--namespace ...").
- Corrected from the official docs: the dry run is `helm install operator apigee-operator/ ... --dry-run=server`, but the `operator` release was installed earlier (the operator chart is applied with `helm upgrade operator apigee-operator/ --install`), and `helm install` refuses a release name that is already in use; the dry run uses `helm upgrade operator apigee-operator/ --install ... --dry-run=server`, as the Helm chart installation page does (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts).
- Adapted from the official docs: the chart paths in the Helm commands are relative; the Helm chart installation page says "navigate into your `APIGEE_HELM_CHARTS_HOME` directory. Run the following commands from that directory." (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts), so the page says where to run them.
- The `istio-operator.yaml` fragment is kept verbatim as `text`: the source has `-name:` without a space and uneven indentation, so it is not valid YAML as written (suspected source error, not corrected).
- Deleting jobs in `istio-system` and reinstalling affects the ingress; try in a disposable cluster first. Attach `overrides.yaml` and logs to support only after masking secrets (overrides can hold service account key paths).
- Contact Google Cloud Customer Care (https://cloud.google.com/support-hub/) if the problem persists. Helm reference: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/helm-reference. GKE / ASM is covered by `gcp-gke`.
- Deprecated: the ASM cause and the `istio-operator.yaml` steps are kept as the source writes them. Anthos Service Mesh is now Cloud Service Mesh (see `gcp-gke`), and the Apigee hybrid release notes list "Support for customer-installed Anthos Service Mesh deprecated" for hybrid v1.9.0 (https://docs.cloud.google.com/apigee/docs/hybrid/release-notes, retrieved 2026-11-30).

## Related

- [troubleshooting-apigee-hybrid.md](./troubleshooting-apigee-hybrid.md)
- [playbooks-introduction.md](./playbooks-introduction.md)
