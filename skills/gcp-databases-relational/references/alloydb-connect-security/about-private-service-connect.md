---
source: https://docs.cloud.google.com/alloydb/docs/about-private-service-connect
---

# About Private Service Connect

Private Service Connect (PSC) gives private, secure connectivity between your VPC networks and AlloyDB instances without VPC Network Peering. It is the default private IP connectivity method in the Google Cloud console. Your VPC is the consumer; the AlloyDB service published by Google Cloud is the producer.

## Signature / Usage

The page has no commands. Snippet taken from https://docs.cloud.google.com/alloydb/docs/cluster-create (PSC is enabled when the cluster is created):

```bash
gcloud alloydb clusters create CLUSTER_ID \
    --database-version=POSTGRES_VERSION \
    --password=PASSWORD \
    --region=REGION_ID \
    --project=PROJECT_ID \
    --enable-private-service-connect
```

To connect through PSC, start the Auth Proxy with its `--psc` flag; the instance's DNS name (`pscDnsName`) needs to resolve to the endpoint IP (see DNS usage below for when a manual record is needed).

## Options / Props

| Concept | Description |
|---------|-------------|
| Service connection policy | Authorizes AlloyDB to create PSC connections to consumer VPC networks, so endpoints are provisioned automatically. Created per consumer VPC with a subnet used to allocate endpoint IPs; also defines a connection limit on how many endpoints can be created. Automatic creation is enabled by default for newly created instances that use automated PSC connections. |
| Service attachment | One unique service attachment URL is generated for each primary, read pool or secondary instance in a PSC-enabled cluster. Used to create a PSC endpoint. |
| Network attachment | Regional resource in the consumer VPC and project that enables outbound connectivity (migration, foreign data wrappers). Accept mode: `ACCEPT_AUTOMATIC` or `ACCEPT_MANUAL`. |
| PSC endpoint | A forwarding rule associated with an internal IP address. Let AlloyDB create it automatically or create it manually by specifying the instance's service attachment. |
| `pscDnsName` | Unique pre-generated DNS name per instance. Format `INSTANCE_UID.CLUSTER_UID.REGION_NAME.alloydb-psc.goog.`; a private Cloud DNS record per consumer VPC maps it to the endpoint's internal IP. |
| Automatic DNS | Enabled by default for new instances with automated PSC connections: when the Cloud DNS API is enabled in the consumer project, AlloyDB creates the private zone `alloydb.goog.` and an `A` record `INSTANCE_UID.CLUSTER_UID.REGION_NAME.alloydb.goog.` (standard Cloud DNS query charges apply). |
| Allowed projects | Projects permitted to access the instance. One unique endpoint per allowed project. |

DNS usage:

- Create a private DNS zone and a record for `pscDnsName` manually in each consumer VPC network if you create endpoints manually, disable automatic DNS configuration, or connect with the Auth Proxy or Language Connectors (see the next item for the exception).
- Auth Proxy and Language Connectors connect by using `pscDnsName`. Newer versions (such as the Go connector v1.20.0 and later) fall back to the automatic `alloydb.goog.` name if `pscDnsName` doesn't resolve or refuses the connection, so no manual record is needed there when automatic DNS record creation is enabled. For earlier versions and other Language Connectors, create the record for `pscDnsName` manually. The source recommends a manual record for the most robust configuration.
- Direct connections (such as `psql`): use the automatic `alloydb.goog.` name (only where automatic DNS record creation applies), a manual `pscDnsName` record, or the endpoint IP directly; a DNS name is recommended.

## Notes

- Deleting an instance or cluster removes the associated endpoints and automatic DNS records; the service connection policy is retained.
- Supported scenarios: connect from multiple VPC networks (different groups, teams, projects or organizations); connect to a primary, read pool or secondary instance.
- If a project is not explicitly allowed, you can still create an endpoint for its instances but the endpoint stays in `PENDING` state.
- You cannot enable outbound connectivity on AlloyDB instances created before March 01, 2025 (see "Update an instance for outbound connectivity" in https://docs.cloud.google.com/alloydb/docs/configure-private-service-connect).
- Limitations: endpoints can be created in RFC 1918 and non-RFC 1918 ranges; private DNS resolution for PSC outbound connections (foreign data wrappers, `dblink`) is not supported.
- Setup steps are in https://docs.cloud.google.com/alloydb/docs/configure-private-service-connect (not in this page).
- AlloyDB is managed PostgreSQL on Google Cloud, distinct from Supabase Postgres (`supabase`) and Cloudflare D1 / Hyperdrive (`cloudflare-storage`).
- Source: https://docs.cloud.google.com/alloydb/docs/about-private-service-connect (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- The borrowed `gcloud alloydb clusters create` snippet puts the password on the command line: gcloud 593.0.0 has no prompt option (`--password` is required), so use a throwaway initial password and change it afterwards, or prefer IAM database authentication ([connect-iam.md](./connect-iam.md)). `POSTGRES_VERSION` takes the gcloud enum `POSTGRES_14`–`POSTGRES_18` on the GA track; `POSTGRES_19` needs `gcloud beta alloydb` during Preview (see `alloydb-overview/db-version-policies.md`).
- Source: https://docs.cloud.google.com/alloydb/docs/cluster-create (snippet; retrieved 2026-11-16; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/alloydb/docs/auth-proxy/connect (`--psc` flag; retrieved 2026-11-16; CC BY 4.0, code samples Apache 2.0)

## Related

- [private-ip.md](./private-ip.md)
- [connection-overview.md](./connection-overview.md)
- [auth-proxy-overview.md](./auth-proxy-overview.md)
