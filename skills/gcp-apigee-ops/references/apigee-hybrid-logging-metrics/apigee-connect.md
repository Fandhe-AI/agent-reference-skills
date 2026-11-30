---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/apigee-connect
---

# Apigee Connect for Apigee hybrid (v1.17)

Applies to Apigee hybrid v1.17. Apigee Connect lets the hybrid management plane connect securely to the MART service in the runtime plane without exposing the MART endpoint on the internet. If you use Apigee Connect, you do not need to configure the MART ingress gateway with a host alias and an authorized DNS certificate. Configure it in your overrides with the `connectAgent` configuration property.

## Signature / Usage

`apigee` in the commands on this page is the default Apigee namespace; replace it if you installed Apigee hybrid in another namespace.

### Apply the Apigee Connect configuration

Apply changes with the `apigee-org` chart. The `helm` command uses `apigee`, the default Apigee namespace (see install-create-namespace.md); if you installed Apigee hybrid in another namespace, use it in place of `apigee`. Run the `helm` commands from your `APIGEE_HELM_CHARTS_HOME` directory (the directory where you downloaded the Apigee Helm charts), because the chart paths are relative.

```bash
helm upgrade ORG_NAME apigee-org/ \
  --namespace apigee \
  --atomic \
  -f OVERRIDES_FILE.yaml
```

### Check the Apigee Connect Agent log

```bash
kubectl logs -n namespace apigee-connect-agent-pod-name
```

## Options / Props

### Requirements

| Item | Value |
|------|-------|
| Service account | `apigee-mart`, with the Apigee Connect Agent role `roles/apigeeconnect.Agent` |
| Service account key properties | `connectAgent.serviceAccountPath` or `connectAgent.serviceAccountRef` (alternatively store the key in Hashicorp Vault) |
| API | **Apigee Connect API** in the Google Cloud API Library |
| Image | `gcr.io/apigee-release/hybrid/apigee-connect-agent:1.17.5` |
| Log level property | `connectAgent.logLevel` |

### Audit log categories reported by the Agent

| Audit logs category | Operations |
|---------------------|------------|
| DATA_READ | `ConnectionService.ListConnections` |
| DATA_WRITE | `Tether.Egress` |

## Notes

- If you see an error saying `Error: UPGRADE FAILED: "*ORG_NAME*" has no deployed releases`, replace `upgrade` with `install` and try the command again.
- To use a private image repository see https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/container-images. Audit logging: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/audit-logging-info. Service accounts and roles: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about#recommended-sas
- The service account key is a credential; the source lets you reference it with `serviceAccountPath` / `serviceAccountRef` or store it in Vault.
- This skill has no REST pages for Apigee Connect, because no Discovery document for it was available; the machine-generated IAM pages for `apigeeconnect` are in this skill.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/apigee-connect (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [mart-logs.md](./mart-logs.md)
- [logging.md](./logging.md)
