---
source: https://docs.cloud.google.com/datastream/docs/create-connection-profiles
---

# Create Datastream connection profiles

Connection profiles store reusable authentication and network connectivity settings for resources in the same region. Source profiles exist for Oracle, MySQL, PostgreSQL, SQL Server, MongoDB, Spanner, Salesforce, Salesforce Marketing Cloud, ServiceNow, Microsoft Dataverse and Workday; destination profiles for BigQuery datasets or a Cloud Storage bucket.

## Signature / Usage

### Create a PostgreSQL source profile with gcloud

Adapted (not in the official docs): the help example passes a literal password (`--postgresql-password` with the sample value `fakepassword`); this uses `--postgresql-secret-manager-stored-password` with the Secret Manager resource ID format from the console instructions.

```bash
gcloud datastream connection-profiles create CONNECTION_PROFILE \
  --location=us-central1 --type=postgresql \
  --postgresql-secret-manager-stored-password=projects/PROJECT_NUMBER/secrets/SECRET_NAME \
  --postgresql-username=fakeuser --display-name=my-profile \
  --postgresql-hostname=35.188.150.50 --postgresql-port=5432 \
  --postgresql-database=db --static-ip-connectivity
```

### Common fields (database sources)

- Connection profile name and ID: the ID is populated automatically from the name; you can keep or change it.
- Region: connection profiles are saved in a region, and a stream can only use connection profiles stored in the same region as the stream.
- Hostname or IP: the private (internal) IP address if you use private connectivity (the proxy IP if you use a reverse proxy); otherwise the public IP.
- Username and password: the Datastream user created for the database. Instead of entering the password manually you can select a Secret Manager secret, by resource ID `projects/PROJECT_NUMBER/secrets/SECRET_NAME` (latest version) or `projects/PROJECT_NUMBER/secrets/SECRET_NAME/versions/VERSION_NUMBER` (specific version).

### Default ports and database fields

- Oracle: port typically `1521`; System identifier (SID), typically `ORCL` (for pluggable databases, the pluggable database name); optional **Enable ASM access for binary reader** (binary log reader CDC method, Preview), where the ASM user account needs the `SYSASM` privilege.
- MySQL: port typically `3306`.
- PostgreSQL: port typically `5432`; database name.
- SQL Server: port typically `1433`; database name. For Azure SQL databases you might need to enter the full username, along with the domain.
- MongoDB: SRV or standard connection string format; port typically `27017` (standard connection string format only; you can add hostnames and ports of all machines in the replica set).
- Spanner: database path `projects/PROJECT_ID/instances/INSTANCE_ID/databases/DATABASE_ID`.

### Encryption types

- **None**: Datastream connects to the source database without encryption.
- **Server-only**: Datastream authenticates the source using the x509 PEM-encoded certificate of the CA that signed the source's certificate; use a single certificate, because certificate chains aren't supported. The source doesn't authenticate Datastream.
- **Server-client**: Datastream authenticates the source and the source authenticates Datastream (CA certificate, client certificate and client private key); the strongest security.

### Connectivity methods

- **IP allowlisting**: configure the source database to allow incoming connections from the Datastream public IP addresses for the region of the connection profile.
- **Forward-SSH tunnel**: tunnel host server hostname or IP address and port, username, and a password or a private key; configure the tunnel host to allow incoming connections from the Datastream public IP addresses.
- **Private connectivity**: a private connectivity configuration over a Private Service Connect interface or a VPC peering connection.

### SaaS and destination profiles

- Salesforce: domain URL (usually `domain-name.my.salesforce.com`); OAuth 2.0 client credentials, or username and password with a security token.
- Dataverse (Preview): environment URL, tenant ID, client ID and client secret.
- Salesforce Marketing Cloud (Preview): subdomain, client ID and client secret.
- ServiceNow (Preview): instance URL (usually `company.service-now.com`) and credentials.
- Workday: includes a refresh token for the Integration System User; the source recommends storing it in Secret Manager.
- BigQuery: connection profile name, ID and region; the instructions also apply to the Apache Iceberg tables destination.
- Cloud Storage: bucket name and an optional connection profile path prefix, which must start with a slash (`/`).

## Notes

- Secret names can contain uppercase and lowercase letters, numerals, hyphens and underscores, up to 255 characters; a secret value can't be larger than 64 KiB.
- With VPC peering, transitive peering isn't supported; a NAT VM is required if the peered network isn't where the source is hosted, the source is a fully managed database (for example Cloud SQL), or Datastream doesn't run in the source's region.
- Dataverse, Salesforce Marketing Cloud and ServiceNow profiles are Preview (subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support). The Oracle binary reader CDC method is Preview.
- A profile can be created even if the connection test fails; fix issues before using it in a stream.
- The source also shows Console steps for each profile type.
- Adapted from the official docs: the gcloud help example passes the flag `--postgresql-password` with the sample value `fakepassword`. The gcloud 593.0.0 help lists `--postgresql-secret-manager-stored-password` ("Path to secret manager, storing the password for the user used to connect to the database") as an alternative to `--postgresql-password`, and the resource ID format `projects/PROJECT_NUMBER/secrets/SECRET_NAME` is the one the source gives for the PostgreSQL profile's Secret Manager password.
- The source has no code; the block is adapted from the PostgreSQL example of the gcloud 593.0.0 help (`35.188.150.50`, `fakeuser`, `my-profile` and `db` are the help's example values).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/datastream/connection-profiles/create (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/datastream/docs/create-connection-profiles (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-a-stream.md](./create-a-stream.md)
- [sources-mysql.md](./sources-mysql.md)
- [sources-postgresql.md](./sources-postgresql.md)
