---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli
---

# Provision Apigee with the CLI: deploy and call a sample proxy

Step 9 of the command-line provisioning: test the provisioning by uploading, deploying and calling a sample API proxy (`httpbin`, whose target is the public httpbin.org service). Follow these steps if you completed external routing (MIG), external routing (Private Service Connect) or internal routing (Private Service Connect). If you configured internal routing (VPC), skip them and go to "Calling an API proxy with internal-only access". This page applies to **Apigee**, but not to **Apigee hybrid**; Apigee Edge is documented separately. Data residency: replace `https://apigee.googleapis.com` with `https://REGIONAL_ENDPOINT`, the regional endpoint required to support data residency.

## Signature / Usage

`AUTH`, `PROJECT_ID` and `ENVIRONMENT_NAME` are set in install-cli-prerequisites.md and install-cli-instance-environment.md.

With data residency, send each Apigee API request on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, the same regional endpoint you used to create the organization (`REGIONAL_ENDPOINT` is the regional endpoint required to support data residency; see the organization step).

Download the sample proxy from https://github.com/apigee/api-platform-samples/tree/master/sample-proxies/apigee-quickstart, then upload the API proxy bundle (`PATH_TO_ZIP_FILE` is the directory containing the downloaded ZIP file):

```bash
curl -i -X POST -H "Authorization: Bearer $AUTH" \
    -H "Content-Type:multipart/form-data" \
    "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/apis?name=httpbin&action=import" \
    -F 'file=@PATH_TO_ZIP_FILE/httpbin_rev1_2020_02_02.zip'
```

Deploy the proxy to the environment you created, then confirm the deployment:

```bash
curl -i -H "Authorization: Bearer $AUTH" -X POST \
    "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/environments/$ENVIRONMENT_NAME/apis/httpbin/revisions/1/deployments"
```

```bash
curl -i -H "Authorization: Bearer $AUTH" \
    "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/environments/$ENVIRONMENT_NAME/apis/httpbin/revisions/1/deployments"
```

Call the API proxy from any network-enabled machine (external routing). With internal routing (Private Service Connect without an external load balancer), call it from a client inside your VPC network; see accessing-internal-proxies.md in the `apigee-provisioning` category:

```bash
curl -i -H "Host: ENV_GROUP_HOSTNAME" \
    "https://ENV_GROUP_HOSTNAME/httpbin/headers"
```

If needed, get the `ENV_GROUP_HOSTNAME` value:

```bash
curl -i -H "Authorization: Bearer $AUTH" \
    "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/envgroups"
```

If you get an error like `CONNECT_CR_SRVR_HELLO:sslv3 alert handshake failure`, check that the SSL certificate you created has been provisioned (when provisioned its status is `ACTIVE`). This check applies to the Google-managed certificate of the global load balancers (MIG routing and external PSC with a global load balancer); the regional load balancers use self-managed certificates, which have no managed provisioning status:

Adapted (not in the official docs): `--project="${PROJECT_ID}"` is added so the command targets the project used on the rest of the page.

```bash
gcloud compute ssl-certificates describe CERTIFICATE \
    --project="${PROJECT_ID}" \
    --global \
    --format="get(name,managed.status, managed.Status)"
```

Upon success the sample API proxy returns a response similar to this:

```json
{
    "headers": {
      "Accept": "*/*",
      "Grpc-Trace-Bin": "AAD/8WC/I4AUSrMEch0E9yj+AYck1x9afwckAgA",
      "Host": "httpbin.org",
      "Traceparent": "00-fff160bf2380144ab304721d04f728fe-8724d71f5a7f0724-00",
      "User-Agent": "curl/7.77.0",
      "X-Amzn-Trace-Id": "Root=1-61d785ef-7613aa8a7fde7a910441fab9",
      "X-B3-Sampled": "0",
      "X-B3-Spanid": "8724d71f5a7f0724",
      "X-B3-Traceid": "fff160bf2380144ab304721d04f728fe",
      "X-Cloud-Trace-Context": "fff160bf2380144ab304721d04f728fe/9738144823944087332;o=0",
      "X-Envoy-Attempt-Count": "1"
    }
}
```

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Creating and deploying proxies requires a minimum set of permissions; the Apigee Org Admin role is enough (see "Apigee roles" in the source for others).
- The sample proxy forwards requests to the public httpbin.org service; use it only for testing and undeploy or delete it in a disposable project when done.
- Adapted from the official docs: the certificate `describe` command gets `--project="${PROJECT_ID}"`, and the check is scoped to Google-managed certificates: the internal regional load balancer does not support Google-managed certificates (see install-cli-routing-psc-internal.md), and the Compute Engine API (`compute.v1` Discovery document, `SslCertificate.managed`) describes the `managed` field as "Configuration and status of a managed SSL certificate"; Google-managed certificates are covered in https://docs.cloud.google.com/load-balancing/docs/ssl-certificates/google-managed-certs (`gcp-load-balancing`).
- Adapted from the official docs: the source says to call the proxy "from any network-enabled machine"; with internal-only routing the endpoint is reachable only from inside your VPC network, as the internal routing section of the same page describes (https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli).
- For more on deploying proxies and troubleshooting, the source points to "Deploying an API proxy".
- Source note: the source's link on "provisioning status" points to a troubleshooting page URL with a tracking query string; it is not reproduced here.
- Omitted from the source: the data residency variants (differ only by host: `https://REGIONAL_ENDPOINT`) and Console steps. Flags checked against the gcloud 593.0.0 help for `gcloud compute ssl-certificates describe`.
- Distance lines: proxy development, deployment and environments are covered by `gcp-apigee`.

## Related

- [install-cli-routing-mig.md](./install-cli-routing-mig.md)
- [install-cli-routing-psc-internal.md](./install-cli-routing-psc-internal.md)
- [install-cli-routing-psc-external.md](./install-cli-routing-psc-external.md)
