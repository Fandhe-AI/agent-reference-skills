---
source: https://docs.cloud.google.com/architecture/migration-from-azure-get-started
---

# Migrate from Azure to Google Cloud: Get started

Introduces a series on designing, implementing and validating a plan to migrate workloads, data and processes from Azure to Google Cloud. Intended for cloud administrators who plan and implement a migration and for decision-makers evaluating a migration.

## Signature / Usage

### Planning guidance

- Google Cloud offers capabilities and support for running Microsoft stack-based workloads, "with potential cost savings, depending on your specific needs." Examples: Cloud Run provides a serverless environment that scales automatically based on demand for .NET workloads; Cloud SQL for SQL Server offers a fully managed, SQL Server-compatible database experience.
- A migration "can be a challenging task and can take days, weeks, or months to complete, depending on the scope and size of the migration."
- Azure and Google Cloud products for similar use cases might seem similar to provision and use, but "these resources might differ significantly in the way they work and in their requirements." Assess how similar resources work before planning.

### Migration journeys covered

- From Azure compute services: Azure Virtual Machines to Compute Engine; Azure Kubernetes Service to Google Kubernetes Engine.
- From Azure data storage services: Azure Blob Storage to Cloud Storage.
- From Azure database services: Azure SQL Managed Instance to Cloud SQL for SQL Server; Azure SQL Database to Cloud SQL for SQL Server; Azure Database for MySQL to Cloud SQL for MySQL; Azure Database for PostgreSQL to Cloud SQL for PostgreSQL and AlloyDB for PostgreSQL; SQL Server to Cloud SQL for PostgreSQL and AlloyDB for PostgreSQL.

## Options / Props

Guides are hosted at https://googlecloudplatform.github.io/cloud-solutions/migrate-from-azure-to-google-cloud/.

| Journey | Guide page |
|---|---|
| Azure Virtual Machines to Compute Engine | migrate-from-azure-vms-to-compute-engine |
| Azure Kubernetes Service to GKE | migrate-from-aks-to-gke |
| Azure Blob Storage to Cloud Storage | migrate-from-azure-blob-storage-to-cloud-storage |
| Azure SQL Managed Instance to Cloud SQL for SQL Server | migrate-azure-sql-managed-instance-to-cloud-sql-sql-server |
| Azure SQL Database to Cloud SQL for SQL Server | migrate-azure-sql-database-to-cloud-sql-sql-server |
| Azure Database for MySQL to Cloud SQL for MySQL | migrate-azure-database-mysql-to-cloud-sql-mysql |
| Azure Database for PostgreSQL to Cloud SQL for PostgreSQL and AlloyDB for PostgreSQL | migrate-azure-database-postgresql-to-cloud-sql-and-alloydb-postgresql |
| SQL Server to Cloud SQL for PostgreSQL and AlloyDB for PostgreSQL | migrate-sql-server-to-cloud-sql-and-alloydb-postgresql |

## Notes

- The table in Options / Props summarizes the source's list of journeys; the source has no such table.
- The Azure to Google Cloud product-pair migration guides listed in Options / Props are hosted outside Architecture Center (https://googlecloudplatform.github.io/cloud-solutions/migrate-from-azure-to-google-cloud/), not on docs.cloud.google.com, and are not collected in this skill or in `gcp-hybrid-migration` (planned), which covers the migration tooling (Migration Center, Migrate to VMs). Related: Microsoft workloads on Google Cloud (https://cloud.google.com/windows) and the service comparison https://docs.cloud.google.com/free/docs/aws-azure-gcp-service-comparison.
- Source: https://docs.cloud.google.com/architecture/migration-from-azure-get-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migration-from-aws-get-started.md](./migration-from-aws-get-started.md)
- [transferring-your-large-datasets.md](./transferring-your-large-datasets.md)
