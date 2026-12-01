---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning
---

# Planning: networking, RFC destinations and regional Pub/Sub endpoints

Network planning for replication from SAP LT Replication Server to Google Cloud with the BigQuery Connector for SAP: connection options, the sample RFC destinations and their path prefixes, HTTP compression, bandwidth, latency, network access controls, and regional Pub/Sub endpoints to avoid inter-region data transfer costs.

## Signature / Usage

### Connecting to Google Cloud

Consider bandwidth, latency and its impact on resource consumption on the SAP LT Replication Server host, data volume and its impact on existing network load, and (if the SAP workload is not on Google Cloud) the connection type: Cloud Interconnect or Cloud VPN. Cloud Interconnect typically provides higher bandwidth, lower latency and lower network contention; for high-volume, performance-sensitive replication jobs Google Cloud recommends Cloud Interconnect. With Cloud VPN the data travels over the public internet, so contention is less predictable and latencies are typically higher. Slow connections increase resource consumption on the SAP source server and the SAP LT Replication Server host because jobs stay open longer. If there is no connection yet, establish one and configure private access to the Google Cloud APIs (https://docs.cloud.google.com/network-connectivity/docs/how-to/choose-product#google-cloud, https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/overview, https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/overview).

To send HTTP requests through a proxy server, use RFC destinations defined in transaction `SM59`.

### RFC destinations

The transport files contain sample RFC destinations in transaction `SM59`: HTTP connections to External Servers (Type `G`) that connect to the public API endpoint of each service (table below). Use them as templates: importing a new transport overwrites the samples, so copy them to create your own destinations. Benefits: a proxy server of your SAP landscape can be configured in the destination; Private Service Connect endpoints can be specified in the destination (not supported when the connector runs on a host outside Google Cloud, see the Notes); HTTP compression can be used. Create entries in the `/GOOG/SERVIC_MAP` table that map each RFC destination to the Google service and client key. The configuration steps are in the authentication guides: JWT (https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt#configure_rfc_destinations) and access tokens (https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token#configure_rfc_destinations).

### HTTP compression

With RFC destinations you can use the *Compression* option to compress the HTTP request body. It is available only when the RFC destination uses `HTTP 1.1`. Google Cloud recommends it only for cross-region replication, where the BigQuery dataset and the SAP source system are in different Compute Engine regions. Before enabling it in production, analyze the profile parameters that affect HTTP compression in a test environment.

### Bandwidth, latency and network access controls

- Make sure the connection between SAP LT Replication Server and Google Cloud has enough bandwidth for your data volume and speed; slower connections increase replication latency and the resources used in the source SAP system. For productive installations Google Cloud recommends Cloud Interconnect; Cloud VPN is possible.
- To reduce latency create the BigQuery dataset as close to the SAP LT Replication Server system and the source system as possible; if the source runs on Google Cloud create the dataset in the same region. Test latency before moving to production.
- Google Cloud side: the connector communicates with BigQuery through an API endpoint, which is not subject to VPC firewall rules; use VPC Service Controls instead (https://docs.cloud.google.com/vpc-service-controls/docs/overview, https://docs.cloud.google.com/bigquery/docs/data-governance#network_security).
- SAP LT Replication Server host: make sure firewalls or proxies allow egress to `https://bigquery.googleapis.com`, `https://pubsub.googleapis.com`, `https://iamcredentials.googleapis.com` and `https://storage.googleapis.com`. To use Private Service Connect endpoints for BigQuery, Pub/Sub and Cloud Storage, configure them in the table `/GOOG/SERVIC_MAP`. This applies only when the connector runs on Google Cloud: the security section of the planning source says Private Service Connect is not supported for a connector running on a host outside Google Cloud, whereas the JWT authentication guides (for hosts outside Google Cloud) still give Private Service Connect steps for BigQuery and IAM (see the Notes).

### Use a regional Pub/Sub endpoint (CDC replication through Pub/Sub)

By default the connector uses the global Pub/Sub endpoint, so data might route through a different Google Cloud region before reaching the BigQuery dataset and cause significant cost even when the SAP system and the dataset are in the same region. A regional endpoint keeps the data in the same region and can improve performance (list: https://docs.cloud.google.com/pubsub/docs/reference/service_apis_overview#list_regional_endpoints; pricing: https://cloud.google.com/pubsub/pricing#egress_costs).

1. In transaction `SM59`, create a new RFC destination for the regional Pub/Sub endpoint of your choice.
2. In the service mapping table `/GOOG/SERVIC_MAP`, create an entry that maps the `pubsub:v1` service to the new RFC destination.

Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token (a request to an endpoint that an RFC destination targets):

```bash
curl "https://bigquery.googleapis.com/bigquery/v2/projects/PROJECT_ID/datasets/DATASET_NAME" \
-H "Accept: application/json" -H "Authorization: Bearer ACCESS_TOKEN_STRING_2"
```

## Options / Props

### Sample RFC destinations

| Sample RFC destination name | Target host (API endpoint) | Path prefix | Notes |
|---|---|---|---|
| `GOOG_BIGQUERY` | `https://bigquery.googleapis.com` | `/bigquery/v2/` | Targets the BigQuery API |
| `GOOG_PUBSUB` | `https://pubsub.googleapis.com` | `/` | Targets the Pub/Sub API. To avoid inter-region data transfer costs, create an RFC destination for the regional Pub/Sub endpoint where the SAP system and the BigQuery dataset are located |
| `GOOG_STORAGE` | `https://storage.googleapis.com` | `/v1/` | Targets the Cloud Storage JSON API |
| `GOOG_IAMCREDENTIALS` | `https://iamcredentials.googleapis.com` | `/v1/` | Targets the IAM API |
| `GOOG_OAUTH2_TOKEN` | `https://oauth2.googleapis.com` | `/token` | Targets the Google Cloud endpoint for OAuth 2.0 based authentication; for SAP workloads running outside Google Cloud, and only to authenticate with JSON Web Token (JWT) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token (the planning source contains no fenced code); it is the dataset request of the access token test and is not part of the planning guide.
- For compression options see [SAP Note 1037677 - HTTP compression compresses certain documents only](https://launchpad.support.sap.com/#/notes/1037677).
- Private Service Connect is not supported for a connector running on a host outside Google Cloud (see the security planning page).
- Source inconsistency: the planning source says Private Service Connect is not supported for a connector on a host outside Google Cloud, but the JWT authentication sources (https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt#specify_psc_endpoints, https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt-project-specific-sa#specify_psc_endpoints), which cover SAP systems on premises or on another cloud provider, describe Private Service Connect endpoints for BigQuery and IAM. The endpoint sets also differ: this page lists BigQuery, Pub/Sub and Cloud Storage; the authentication pages list BigQuery and IAM. No source settles which applies; confirm with Cloud Customer Care before relying on Private Service Connect from outside Google Cloud.
- Corrected from the official docs: the source lists `https://googleapis.com/oauth2` as the target host and `/oauth2/v4/token` as the path prefix of `GOOG_OAUTH2_TOKEN`. `googleapis.com/oauth2` is the Google Cloud key name used in the `/GOOG/SERVIC_MAP` service mapping for the OAuth 2.0 RFC destination (see the JWT authentication guide, https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt), not a host name. The ABAP SDK for Google Cloud troubleshooting guide (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/troubleshooting, retrieved 2026-11-30), for the same sample destination `GOOG_OAUTH2_TOKEN`, gives **Host** `oauth2.googleapis.com` and **Path Prefix** `/token` and describes the `NIEHOST_UNKNOWN` error caused by an invalid target host; the table uses those values. After importing the sample destinations, check the host and path prefix in transaction `SM59`.
- Creating or changing RFC destinations and service mappings affects a running replication; do it first in a non-production SAP system.
- Boundary: Cloud Interconnect, Cloud VPN, Private Service Connect and the regional-endpoint network setup are covered by the gcp-networking skill; Pub/Sub regional endpoints by gcp-messaging-workflows; VPC Service Controls by gcp-security.

## Related

- [planning-software-and-security.md](./planning-software-and-security.md)
- [planning-performance.md](./planning-performance.md)
- [overview-and-installation.md](./overview-and-installation.md)
