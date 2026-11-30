---
source: https://docs.cloud.google.com/endpoints/docs/openapi/cloud-goog-dns-configure
---

# Configuring DNS for Endpoints with cloud.goog

How to configure Cloud Endpoints APIs (OpenAPI) running on Compute Engine, Google Kubernetes Engine or Kubernetes to use `.endpoints.PROJECT_ID.cloud.goog` as the domain name. Alternatively, register your own domain name (Cloud DNS, name servers, registry addresses, DNS records).

## Signature / Usage

Add the `x-google-endpoints` field to `openapi.yaml`:

```yaml
swagger: "2.0"
host: "[API_NAME].endpoints.[PROJECT_ID].cloud.goog"
x-google-endpoints:
- name: "[API_NAME].endpoints.[PROJECT_ID].cloud.goog"
  target: "[IP_ADDRESS]"
```

Deploy the specification to Service Management:

```bash
gcloud endpoints services deploy openapi.yaml
```

Example filled in:

```yaml
swagger: "2.0"
host: "my-cool-api.endpoints.my-project-id.cloud.goog"
x-google-endpoints:
- name: "my-cool-api.endpoints.my-project-id.cloud.goog"
  target: "192.0.2.1"
```

## Options / Props

| Placeholder | Replace with |
|---|---|
| `[API_NAME]` | Name of your API (for example `bookstore` or `my-cool-api`). |
| `[PROJECT_ID]` | Your Google Cloud project ID. |
| `[IP_ADDRESS]` | An IPv4 address: the VM's external IP, or the load balancer's IP for a group of VMs or GKE pods. |

## Notes

- The `.endpoints.PROJECT_ID.cloud.goog` domain name isn't supported for APIs running on App Engine; for App Engine the source recommends `PROJECT_ID.appspot.com` as the Endpoints service name (a DNS entry is created automatically on deployment).
- The `.cloud.goog` domain is managed by Google and shared by Google Cloud customers; the globally unique project ID makes the name unique. Configuring it is optional.
- Typically `host` and `x-google-endpoints.name` are the same; the `host` text is used as the Endpoints service name.
- On deploy, Service Management creates a DNS A-record (here `my-cool-api.endpoints.my-project-id.cloud.goog` resolving to `192.0.2.1`). Wait a few minutes for propagation.
- Distance line: Cloud DNS is covered by the `gcp-networking` skill.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/cloud-goog-dns-configure (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [serving-apis-from-domains.md](./serving-apis-from-domains.md)
