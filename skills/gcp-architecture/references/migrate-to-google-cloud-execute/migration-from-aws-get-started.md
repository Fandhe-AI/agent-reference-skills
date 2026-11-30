---
source: https://docs.cloud.google.com/architecture/migration-from-aws-get-started
---

# Migrate from AWS to Google Cloud: Get started

Introduces a multi-part series on designing, implementing and validating a plan to migrate workloads, data and processes from Amazon Web Services (AWS) to Google Cloud. Intended for cloud administrators who plan and implement a migration and for decision-makers evaluating a migration.

## Signature / Usage

### Planning guidance

- A migration "can be a challenging task and can take days, weeks, or months to complete, depending on the scope and size of the migration." Plan and execute carefully.
- AWS and Google Cloud products for similar use cases might seem similar in how you provision, configure and use them, but "these resources might differ significantly in the way they work and in their requirements." Assess how similar resources work before planning.

### Migration journeys covered

- From AWS compute services: Amazon EC2 to Compute Engine; VMware VMs to a Google Cloud VMware Engine private cloud; Amazon EKS to Google Kubernetes Engine; AWS Lambda to Cloud Run.
- From AWS data storage services: Amazon S3 to Cloud Storage.
- From AWS database services: Amazon RDS and Amazon Aurora for MySQL to Cloud SQL for MySQL; Amazon RDS and Amazon Aurora for PostgreSQL to Cloud SQL for PostgreSQL and AlloyDB for PostgreSQL; Amazon RDS for SQL Server to Cloud SQL for SQL Server; Amazon DynamoDB to Spanner; Amazon DynamoDB to Bigtable.
- From AWS data analytics services: Amazon Redshift to BigQuery.

## Options / Props

| Journey | Guide |
|---|---|
| Amazon EC2 to Compute Engine | https://docs.cloud.google.com/architecture/migrate-amazon-ec2-to-compute-engine |
| VMware VMs to Google Cloud VMware Engine | https://docs.cloud.google.com/vmware-engine/docs/workloads/howto-migrate-workloads |
| Amazon EKS to GKE | https://docs.cloud.google.com/architecture/migrate-amazon-eks-to-gke |
| AWS Lambda to Cloud Run | https://docs.cloud.google.com/architecture/migrate-aws-lambda-to-cloudrun |
| Amazon S3 to Cloud Storage | https://docs.cloud.google.com/architecture/migrate-amazon-s3-to-cloud-storage |
| RDS / Aurora for MySQL to Cloud SQL for MySQL | https://docs.cloud.google.com/architecture/migrate-aws-rds-to-sql-mysql |
| RDS / Aurora for PostgreSQL to Cloud SQL for PostgreSQL and AlloyDB for PostgreSQL | https://docs.cloud.google.com/architecture/migrate-aws-rds-aurora-to-postgresql |
| RDS for SQL Server to Cloud SQL for SQL Server | https://docs.cloud.google.com/architecture/migrate-aws-rds-to-cloudsql-for-sqlserver |
| DynamoDB to Spanner | https://docs.cloud.google.com/spanner/docs/migrating-dynamodb-to-cloud-spanner |
| DynamoDB to Bigtable | https://docs.cloud.google.com/bigtable/docs/dynamodb-users |
| Amazon Redshift to BigQuery | https://docs.cloud.google.com/bigquery/docs/migration/redshift-overview |

## Notes

- The table in Options / Props summarizes the source's list of journeys; the source has no such table.
- The AWS to Google Cloud product-pair migration guides are not distilled here; the EC2 and EKS guides are in `gcp-hybrid-migration`, and the other pairs (including S3, Lambda and RDS / Aurora) are not collected. Related comparison: https://docs.cloud.google.com/free/docs/aws-azure-gcp-service-comparison.
- Source: https://docs.cloud.google.com/architecture/migration-from-aws-get-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migration-from-azure-get-started.md](./migration-from-azure-get-started.md)
- [transferring-your-large-datasets.md](./transferring-your-large-datasets.md)
