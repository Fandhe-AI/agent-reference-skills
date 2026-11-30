---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/ports
---

# Secure Ports Usage in Apigee Hybrid

Applies to **Apigee hybrid** v1.17. This page describes the ports used for secure communication within the hybrid runtime plane and the external ports used to reach external services, so you can configure your network firewall. Communication between the runtime plane and the management plane is secured with TLS 1-way and OAuth 2.0.

## Signature / Usage

The ingress gateway Service exposes these ports (the custom Service template from the installation guide):

Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-expose-apigee-ingress

```yaml
apiVersion: v1
kind: Service
metadata:
  name: SERVICE_NAME
  namespace: APIGEE_NAMESPACE
spec:
  ports:
  - name: status-port
    port: 15021
    protocol: TCP
    targetPort: 15021
  - name: https
    port: 443
    protocol: TCP
    targetPort: 8443
  selector:
    app: apigee-ingressgateway #required
    ingress_name: INGRESS_NAME
    org: ORG_NAME
  type: LoadBalancer
  loadBalancerIP: LOAD_BALANCER_IP
```

## Options / Props

### Internal connections

| Source | Destination | Protocol/Ports | Security protocol | Description |
|---|---|---|---|---|
| MART | Cassandra | TCP/9042, TCP/9142 | mTLS | Sends data for persistence. |
| Apigee Connect | MART | TCP/8443 | TLS | Requests from the management plane go through Apigee Connect. Apigee Connect initiates the connection. |
| Default Istio Ingress | Message Processor | TCP/8443 | TLS (Apigee-generated, self-signed cert) | Processes incoming API requests. |
| Message Processor | Cassandra | TCP/9042, TCP/9142 | mTLS | Sends data for persistence. |
| Message Processor | fluentd (analytics / logging) | TCP/20001 | mTLS | Streams data to the data collection pod. |
| Cassandra | Cassandra | TCP/7001, TCP/7199 | mTLS | Intra-node cluster communications. |
| Cassandra | Cassandra | TCP/7001 | mTLS | Inter-region communications. |
| Synchronizer | Cassandra | TCP/9042, TCP/9142 | mTLS | Sends data for persistence. |
| Prometheus (metrics) | Cassandra | TCP/7070 (HTTPS) | TLS | Scrapes metrics data from various services. |
| Prometheus (metrics) | MART | TCP/8843 (HTTPS) | TLS | Scrapes metrics data from various services. |
| Prometheus (metrics) | Message Processor | TCP/8843 (HTTPS) | TLS | Scrapes metrics data from various services. |
| Prometheus (metrics) | Synchronizer | TCP/8843 (HTTPS) | TLS | Scrapes metrics data from various services. |
| Prometheus (metrics) | UDCA | TCP/7070 (HTTPS) | TLS | Scrapes metrics data from various services. |
| Watcher | Ingress pods | TCP/8843 | TLS | Polls to get deployment status. |

### External connections: inbound (exposed externally)

| Source | Destination | Protocol/Port(s) | Security Protocol | Description |
|---|---|---|---|---|
| Client Apps | Default Istio Ingress | TCP/\* | None/OAuth over TLS 1.2 | API requests from external apps. |

### External connections: outbound

| Source | Destination | Protocol/Port(s) | Security Protocol | Description |
|---|---|---|---|---|
| Message Processor | Backend services | TCP/\* UDP/\* | None/OAuth over TLS 1.2 | Sends requests to customer-defined hosts. |
| Synchronizer | Apigee Services | TCP/443 | OAuth over TLS 1.2 | Fetches configuration data; connects to `apigee.googleapis.com`. |
| Synchronizer | Google Cloud | TCP/443 | OAuth over TLS 1.2 | Connects to `iamcredentials.googleapis.com` for authorization. |
| UDCA (Analytics) | Apigee Services (UAP) | TCP/443 | OAuth over TLS 1.2 | Sends data to UAP in the management plane and to Google Cloud; connects to `apigee.googleapis.com` and `storage.googleapis.com`. |
| Apigee Connect | Apigee Services | TCP/443 | TLS | Establishes the connection with the management plane; connects to `apigeeconnect.googleapis.com`. |
| Prometheus (metrics) | Google Cloud (Cloud Operations) | TCP/443 | TLS | Sends data to Cloud Operations in the management plane; connects to `monitoring.googleapis.com`. |
| fluentd (logging) | Google Cloud (Cloud Operations) | TCP/443 | TLS | Sends data to Cloud Operations in the management plane; connects to `logging.googleapis.com`. |
| MART | Google Cloud | TCP/443 | OAuth over TLS 1.2 | Connects to `iamcredentials.googleapis.com` for authorization. |
| Message Processor | Distributed Trace back end | http or https | TLS (configurable) | (Optional) Communicates trace information to the Distributed Trace back end service (usually Cloud Trace or Jaeger). Configure the service and protocol in the TraceConfig API. |

### External connections: two-way

| Source | Destination | Protocol/Port(s) | Security Protocol | Description |
|---|---|---|---|---|
| Apigee Connect | Apigee Services | TCP/443 | TLS | Communicates management data between the management plane and the Management API for runtime data (MART) in the runtime plane. Apigee Connect initiates the connection; connects to `apigeeconnect.googleapis.com`, so you do not need to configure your firewall for inbound connectivity. |

## Notes

- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- `*` indicates that the port is configurable. Apigee recommends using port 443.
- The certificates used for intra-component communication are generated by Apigee's certificate manager; you do not have to provide or manage them.
- Do not allow external connections for specific IP addresses associated with `*.googleapis.com`: the addresses can change because the domain currently resolves to multiple addresses.
- The inbound row lists `TCP/*` for the default Istio ingress from client apps, protected by "None/OAuth over TLS 1.2" as the source states; here `*` means the port is configurable, and Apigee recommends port 443 (see the bullet above).
- The source has no code of its own; the snippet above is borrowed from the `install-expose-apigee-ingress` page of the same category (ports 15021 and 443). The source also shows two architecture images.
- Distance line: VPC firewall rules and Private Service Connect are covered by `gcp-networking`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/ports (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-expose-apigee-ingress.md](./install-expose-apigee-ingress.md)
- [sa-authentication-methods.md](./sa-authentication-methods.md)
