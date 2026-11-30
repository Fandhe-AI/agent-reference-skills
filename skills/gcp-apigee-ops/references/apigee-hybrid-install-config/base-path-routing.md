---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/base-path-routing
---

# Configure Virtual Hosts in Apigee Hybrid

Applies to **Apigee hybrid** v1.17. The `virtualhosts` configuration property lets Apigee hybrid handle API requests to the host aliases associated with an environment group. An API proxy call is routed to the host alias(es) of the environment group where the proxy is deployed.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see [install-download-charts.md](./install-download-charts.md)), because the chart paths such as `apigee-env/` are relative to it.

### Define a virtual host

```text
...
virtualhosts:
  - name: my-env-group
    sslCertPath: ./certs/fullchain.pem
    sslKeyPath: ./certs/privkey.key
...
```

### Add multiple virtual hosts

`virtualhosts[]` is an array:

```text
...
virtualhosts:
  - name: my-env-group-1
    sslCertPath: ./certs/fullchain1.pem
    sslKeyPath: ./certs/privkey1.key

  - name: my-env-group-2
    sslCertPath: ./certs/fullchain2.pem
    sslKeyPath: ./certs/privkey2.key
...
```

### Apply `virtualhosts` changes

The commands below pass the shell variables `ENV_GROUP` (the environment group name) and `ENV_NAME` (the environment name); set them first, as in the environment and environment-group steps of the Helm chart installation (`export ENV_GROUP=...`, `export ENV_NAME=...`), because an empty value passes `--set envgroup=""` or `--set env=""`.

If you only add or change `virtualhosts`, apply the change with the `apigee-virtualhost` chart and the environment group name:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, the Helm release names are written `ENV_GROUP_RELEASE_NAME` (`apigee-virtualhost`) and `ENV_RELEASE_NAME` (`apigee-env`), separate from the names passed to `--set envgroup` and `--set env`, as on the Helm chart installation page. `--namespace apigee` is written `--namespace APIGEE_NAMESPACE`, as on the Helm chart installation page.

```bash
helm upgrade ENV_GROUP_RELEASE_NAME apigee-virtualhost/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set envgroup="${ENV_GROUP}" \
  -f OVERRIDES_FILE.yaml
```

If you change `virtualhosts` and `env`, apply the change with `helm upgrade` on the environment, for each environment you want to update:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, the Helm release names are written `ENV_GROUP_RELEASE_NAME` (`apigee-virtualhost`) and `ENV_RELEASE_NAME` (`apigee-env`), separate from the names passed to `--set envgroup` and `--set env`, as on the Helm chart installation page. `--namespace apigee` is written `--namespace APIGEE_NAMESPACE`, as on the Helm chart installation page.

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set env="${ENV_NAME}" \
  -f OVERRIDES_FILE.yaml
```

## Options / Props

| Property | Description |
|---|---|
| `virtualhosts[].name` | Name of an environment group with the corresponding host aliases. |
| `virtualhosts[].sslCertPath` | TLS certificate file for the virtual host. |
| `virtualhosts[].sslKeyPath` | TLS key file for the virtual host. |

## Notes

- Adapted from the official docs: the `apigee-virtualhost` release is written `ENV_GROUP_RELEASE_NAME` instead of `$ENV_GROUP`; it is the Helm release name you installed the environment group chart with (the Helm chart installation page uses `helm upgrade ENV_GROUP_RELEASE_NAME apigee-virtualhost/ ... --set envgroup=$ENV_GROUP`, https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30). `--set envgroup=` still takes the environment group name.
- Adapted from the official docs: the `apigee-env` release is written `ENV_RELEASE_NAME` instead of `ENV_NAME`. `ENV_RELEASE_NAME` is the Helm release name you installed the environment chart with; the Helm chart installation page says it is usually the same as `ENV_NAME`, but it must differ from the environment group's release name when an environment and an environment group share a name (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30). `--set env=` still takes the environment name.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Adapted from the official docs: both commands had `--namespace apigee`; they use `APIGEE_NAMESPACE` (`apigee` by default) like the Helm chart installation steps, so a non-default namespace works.
- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- If you see `Error: UPGRADE FAILED: "ENV_GROUP" has no deployed releases` (or `"ENV_NAME" has no deployed releases` for the environment command), replace `upgrade` with `install` and run the command again.
- Best practice from the source: use a separate TLS cert/key pair for each virtual host. If you use a Subject Alternative Name (SAN) certificate, use that pair on one virtual host that is shared across the domain.
- The key and certificate secure communication with the ingress gateway and must be compatible with the host aliases of the environment group. The Let's Encrypt sample and self-signed credentials described in the source are for trying out or testing a new hybrid installation only; self-signed pairs are for testing purposes only.
- The `...` elisions are from the source, so the overrides fragments are shown as `text`.
- For TLS and mTLS options see "Configuring TLS and mTLS on the Istio ingress".
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/base-path-routing (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [ingress-tls.md](./ingress-tls.md)
- [install-create-tls-certificates.md](./install-create-tls-certificates.md)
- [environments-about.md](./environments-about.md)
