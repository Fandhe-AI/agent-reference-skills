---
source: https://firebase.google.com/docs/sql-connect/manage-services-and-databases
---

# Services and Cloud SQL databases

Locations, supported PostgreSQL versions, existing databases, private IP and direct access.

## Signature / Usage

Allow direct SQL access for a user or a service account:

```bash
firebase dataconnect:sql:grant --role writer --email EMAIL_ADDRESS
```

### Use an existing database

1. Select the instance and the database when you create the service.
2. Run the setup, and decline when it asks whether SQL Connect should handle SQL migrations:

   ```bash
   firebase dataconnect:sql:setup
   ```

3. Write a GraphQL schema that matches the tables. Compare until nothing is left to change:

   ```bash
   firebase dataconnect:sql:diff
   ```

4. For later changes, apply the printed SQL with your own migration tool, then deploy.

## Options / Props

| Command | IAM permissions |
| --- | --- |
| `init dataconnect` | None; `roles/cloudsql.admin` to create an instance |
| `deploy --only dataconnect` | `firebasedataconnect.connectors.*`, `.services.*`, `.schemas.*` and `roles/cloudsql.admin` |
| `dataconnect:sql:diff` | `firebasedataconnect.services.*`, `.schemas.*` |
| `dataconnect:sql:migrate`, `dataconnect:sql:grant` | `roles/cloudsql.admin` on the instance |

| Area | Locations |
| --- | --- |
| Asia Pacific | `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`\*, `asia-northeast3`, `asia-south1`, `asia-southeast1`, `asia-southeast2`\*, `australia-southeast1`, `australia-southeast2`\* |
| Europe, Middle East | `europe-central2`, `europe-north1`, `europe-southwest1`, `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-west1` |
| Americas | `northamerica-northeast1`, `northamerica-northeast2`\*, `southamerica-east1`, `southamerica-west1`\*, `us-central1`, `us-east1`, `us-east4`, `us-south1`, `us-west1`, `us-west2`\*, `us-west3`\*, `us-west4` |

\* No Vertex AI integration.

| Topic | Value |
| --- | --- |
| PostgreSQL | 12 to 18; new instances use 18 |
| `pgvector` | 0.8.5 on PostgreSQL 13 and later, 0.7.4 on 12 |
| Location | Service and instance must be in the same region |

| Private IP instance | Commands |
| --- | --- |
| Need access to the VPC network | `sql:setup`, `sql:migrate`, `sql:grant`, `deploy` with a schema |
| Work from anywhere | `init dataconnect`, `sql:diff`, `deploy` of a connector only |

| Temporary database, until the instance is ready | Limit |
| --- | --- |
| Size | 1 MB, 1,000 rows per table |
| Rate | Less than 1 query per second |
| Missing | Full-text search, embeddings, `@view`, `@col(dataType:)`, native SQL |

## Notes

- Declining migrations prevents accidents, but it is not an access boundary. See [IAM roles](./iam-configuration.md).
- A direct connection needs `roles/cloudsql.client` and a SQL role.
- Do not change the schema with SQL tools behind SQL Connect. Connectors that no longer fit may stop working.
- Private IP works with private services access. Instances that only have Private Service Connect are not supported. From outside the VPC network, commands that connect to PostgreSQL fail with a timeout: `sql:setup`, `sql:migrate`, `sql:grant`, and `deploy` with a schema. `firebase init dataconnect`, `sql:diff` and deployments of a connector alone work.
- Trial instances have no automatic backups, replicas, high availability or private IP. Do not use them for data that you cannot lose.
- `asia-south1` is not available for trials on the Spark plan.
- Source: https://firebase.google.com/docs/sql-connect/manage-services-and-databases (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [IAM roles](./iam-configuration.md)
- [Pricing](./pricing.md)
- [Firebase CLI](./cli-reference.md)
