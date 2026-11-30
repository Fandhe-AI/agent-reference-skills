---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/uninstall
---

# Uninstall Apigee hybrid

This page applies to Apigee hybrid v1.17 installations managed with Helm. It removes the hybrid runtime releases, the operator, the Apigee CRDs and, optionally, the `apigee-ca` certificate and secret from cert-manager. Uninstalling is destructive: try it in a disposable cluster first.

## Signature / Usage

### Uninstall the runtime

Uninstall the releases in your Apigee namespace:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
helm uninstall -n APIGEE_NAMESPACE ENV_GROUP_RELEASE_NAME ENV_RELEASE_NAME "${ORG_NAME}" ingress-manager telemetry redis datastore
```

If `helm list -n APIGEE_NAMESPACE` also shows a `valkey` release (hybrid 1.17.4 and later install the `apigee-valkey` chart under the release name `valkey`; see upgrade-install-runtime.md), uninstall it as well. The source does not list it, so it does not say where it goes in the order:

Adapted (not in the official docs): a separate step for the `valkey` release; the source does not list it.

```bash
helm uninstall -n APIGEE_NAMESPACE valkey
```

Uninstall `apigee-operator`:

```bash
helm uninstall -n APIGEE_NAMESPACE operator
```

Delete the Apigee CRDs (run the command from your `APIGEE_HELM_CHARTS_HOME` directory, because the path `apigee-operator/etc/crds/default/` is relative):

```bash
kubectl delete -k  apigee-operator/etc/crds/default/
```

### Remove cert-manager resources

Delete the `apigee-ca` certificate.

Adapted (not in the official docs): the command deleted a secret in the Apigee namespace (`kubectl delete secret -n APIGEE_NAMESPACE apigee-ca`) although this step, its sample output and the verification step are about the `apigee-ca` certificate in the cert-manager namespace; it now deletes the certificate in `cert-manager`.

```bash
kubectl delete certificate -n cert-manager apigee-ca
```

The output should look similar to:

```text
certificate.cert-manager.io "apigee-ca" deleted
```

Verify that the certificate was deleted by getting all certificates:

```bash
kubectl get certificates -A
```

Delete the `apigee-ca` secret and verify that it was deleted:

```bash
kubectl -n cert-manager delete secret apigee-ca
```

```bash
kubectl get secrets -n cert-manager
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `ENV_GROUP_RELEASE_NAME` | Name with which you previously installed the `apigee-virtualhost` chart. In hybrid v1.10 usually `apigee-virtualhost-ENV_GROUP`; in hybrid v1.11 and newer usually `ENV_GROUP`. |
| `ENV_RELEASE_NAME` | Name with which you previously installed the `apigee-env` chart. In hybrid v1.10 usually `apigee-env-ENV_NAME`; in hybrid v1.11 and newer usually `ENV_NAME`. |
| `ORG_NAME` | Name with which you previously installed the `apigee-org` chart, usually your organization name; you can use the `ORG_NAME` environment variable if you defined one. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/uninstall (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the certificate deletion step read `kubectl delete secret -n APIGEE_NAMESPACE apigee-ca`.
- These commands are for hybrid installations managed with Helm. For an earlier version managed with `apigeectl`, the source points to "Uninstall hybrid runtime" in the hybrid v1.11 documentation (https://docs.cloud.google.com/apigee/docs/hybrid/v1.11/uninstall#apigeectl-installations).
- Destructive: `helm uninstall` removes the runtime releases, and `kubectl delete -k apigee-operator/etc/crds/default/` deletes the Apigee CRDs. The source does not say whether data is kept; back up Cassandra first (see Cassandra backup and recovery in the v1.17 docs) and try this in a disposable cluster first.
- Adapted from the official docs: the source's `helm uninstall` command lists `redis` and does not list a `valkey` release, although hybrid 1.17.4 and later install the `apigee-valkey` chart with the release name `valkey` (`helm upgrade valkey apigee-valkey/` in https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade); a conditional `helm uninstall ... valkey` step is added. It is kept out of the one-line command because installs before 1.17.4 have no such release.
- Removing cert-manager resources permanently removes the `apigee-ca` certificate and secret from the cert-manager namespace. If you run cert-manager in a custom namespace, replace `cert-manager` with that namespace (see Install cert-manager in a custom namespace in the v1.17 docs). After the certificate is deleted it is not recreated and the secret remains until you delete it. The source shows the sample output of the verification commands.
- For a multi-region installation where you want to install Apigee hybrid again in the same region, follow the instructions for copying the `apigee-ca` secret in the Multi-region deployment on GKE and GKE on-prem page of the v1.17 docs.
- Deprecated: `apigeectl` is deprecated as of April 17, 2024, with a shutdown date of April 17, 2025 (https://docs.cloud.google.com/apigee/docs/deprecations, retrieved 2026-11-30).
- Distance: cert-manager and Helm are third-party tools; GKE cluster deletion belongs to `gcp-gke`.

## Related

- [decommission-org.md](./decommission-org.md)
- [decommission-region.md](./decommission-region.md)
