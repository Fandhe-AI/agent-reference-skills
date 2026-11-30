---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-deploy-proxy
---

# Deploy and Call a Test Proxy on Apigee Hybrid

Applies to **Apigee hybrid** v1.17. After the hybrid runtime and ingress gateway are installed, create a reverse proxy named `myproxy` in the Apigee UI and call it through the ingress gateway with cURL.

## Signature / Usage

### 1. Create a proxy in the Apigee UI

In the Apigee UI, select your organization, then **Proxy development > API proxies > Create**, choose **Reverse proxy** and use the settings below. Under **Deploy (optional)** you can select one or more deployment environments or leave the field empty and deploy later. The source also shows the Console steps and screenshots.

### 2. Call the API proxy

Check that `DOMAIN` is set to the domain used as the hostname of your environment group (it is set in Step 6, Create TLS certificates, together with `ENV_GROUP`; the call below uses both and `APIGEE_HELM_CHARTS_HOME`):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
echo "${DOMAIN}"
```

Find the external IP address and port of the Apigee ingress gateway:

```bash
kubectl get svc -n APIGEE_NAMESPACE -l app=apigee-ingressgateway
```

Example output:

```text
NAME                                        TYPE           CLUSTER-IP    EXTERNAL-IP     PORT(S)                                      AGE
apigee-ingressgateway-prod-hybrid-37a39bd   LoadBalancer   192.0.2.123   233.252.0.123   15021:32049/TCP,80:31624/TCP,443:30723/TCP   16h
```

Export the external IP and port to variables:

```bash
export INGRESS_IP_ADDRESS=EXTERNAL_IP_ADDRESS
export INGRESS_PORT=PORT_NUMBER
```

Call the API proxy:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Replaced `-k` (which turns off TLS certificate verification) with `--cacert` and the self-signed certificate file from Step 6, so curl checks the certificate the gateway presents for `DOMAIN`; with a certificate signed by a CA that your system already trusts, omit `--cacert`.

```bash
curl  -H "Host:${DOMAIN}" --resolve \
  "${DOMAIN}:${INGRESS_PORT}:${INGRESS_IP_ADDRESS}"  \
  "https://${DOMAIN}:${INGRESS_PORT}/myproxy" \
  --cacert "${APIGEE_HELM_CHARTS_HOME}/apigee-virtualhost/certs/keystore_${ENV_GROUP}.pem" -v
```

For example:

Adapted (not in the official docs): Replaced `-k` (which turns off TLS certificate verification) with `--cacert` and the self-signed certificate file from Step 6, so curl checks the certificate the gateway presents for `DOMAIN`; with a certificate signed by a CA that your system already trusts, omit `--cacert`.

```bash
curl -v -H Host:example.com --resolve example.com:443:233.252.0.123 https://example.com:443/myproxy \
  --cacert "${APIGEE_HELM_CHARTS_HOME}/apigee-virtualhost/certs/keystore_${ENV_GROUP}.pem" -v
```

A successful call returns an HTTP 200 response code and this output:

```text
Hello, Guest!
```

## Options / Props

| Wizard field | Value |
|---|---|
| Proxy type | Reverse proxy (most common) |
| Proxy name | `myproxy` (the remaining steps assume this is the proxy's ID) |
| Base path | Automatically set to `/` followed by the proxy name, here `/myproxy`. Apigee uses it to match and route incoming requests. |
| Description (optional) | For example, "Testing Apigee hybrid with a simple proxy". |
| Target (Existing API) | `https://mocktarget.apigee.net`. The mocktarget service is hosted at Apigee and returns simple data; it requires no API key or access token. |

After deployment the **Proxy summary** view shows the **Revision** number (1 when you first deploy) and a green status indicator for each environment where the proxy is deployed.

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- Adapted from the official docs: both calls ended with `-k -v`; `-k` turns off TLS certificate verification, so the page passes the Step 6 certificate with `--cacert` instead. The source does not show a `--cacert` variant, and this page has not been run against a live gateway; the certificate's common name is `DOMAIN` (`-subj "/CN=${DOMAIN}"` in Step 6). The `Host` header must match a host alias of the environment group.
- The source ends the quickstart here; for proxy building see "Build your first proxy overview" and "Introduction to API proxy building" in the Apigee documentation (handled by `gcp-apigee`).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-deploy-proxy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-expose-apigee-ingress.md](./install-expose-apigee-ingress.md)
- [ingress-tls.md](./ingress-tls.md)
