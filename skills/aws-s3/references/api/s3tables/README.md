# Amazon S3 Tables API (s3tables)

| Name | Description | Path |
|---|---|---|
| `CompleteTableMigration` | Completes the migration of a table. | [operations-1.md](operations-1.md#completetablemigration) |
| `CreateNamespace` | Creates a namespace. | [operations-1.md](operations-1.md#createnamespace) |
| `CreateTable` | Creates a new table associated with the given namespace in a table bucket. | [operations-1.md](operations-1.md#createtable) |
| `CreateTableBucket` | Creates a table bucket. | [operations-1.md](operations-1.md#createtablebucket) |
| `DeleteNamespace` | Deletes a namespace. | [operations-1.md](operations-1.md#deletenamespace) |
| `DeleteStorageLensConfiguration` | Deletes an Amazon S3 Storage Lens for Tables configuration. | [operations-1.md](operations-1.md#deletestoragelensconfiguration) |
| `DeleteTable` | Deletes a table. | [operations-1.md](operations-1.md#deletetable) |
| `DeleteTableBucket` | Deletes a table bucket. | [operations-1.md](operations-1.md#deletetablebucket) |
| `DeleteTableBucketEncryption` | Deletes the encryption configuration for a table bucket. | [operations-1.md](operations-1.md#deletetablebucketencryption) |
| `DeleteTableBucketMetricsConfiguration` | Deletes the metrics configuration for a table bucket. | [operations-1.md](operations-1.md#deletetablebucketmetricsconfiguration) |
| `DeleteTableBucketPolicy` | Deletes a table bucket policy. | [operations-1.md](operations-1.md#deletetablebucketpolicy) |
| `DeleteTableBucketReplication` | Deletes the replication configuration for a table bucket. | [operations-1.md](operations-1.md#deletetablebucketreplication) |
| `DeleteTablePolicy` | Deletes a table policy. | [operations-1.md](operations-1.md#deletetablepolicy) |
| `DeleteTableReplication` | Deletes the replication configuration for a specific table. | [operations-1.md](operations-1.md#deletetablereplication) |
| `DisassociateTableReplication` | Disassociates a replica table from replication, making it a standalone writable table. | [operations-1.md](operations-1.md#disassociatetablereplication) |
| `GetChannel` | Gets the current state of a table's channel in Amazon S3 Tables. | [operations-1.md](operations-1.md#getchannel) |
| `GetNamespace` | Gets details about a namespace. | [operations-1.md](operations-1.md#getnamespace) |
| `GetStorageLensConfiguration` | Gets an Amazon S3 Storage Lens for Tables configuration. | [operations-1.md](operations-1.md#getstoragelensconfiguration) |
| `GetTable` | Gets details about a table. | [operations-1.md](operations-1.md#gettable) |
| `GetTableBucket` | Gets details on a table bucket. | [operations-1.md](operations-1.md#gettablebucket) |
| `GetTableBucketEncryption` | Gets the encryption configuration for a table bucket. | [operations-1.md](operations-1.md#gettablebucketencryption) |
| `GetTableBucketLogging` | Gets the server access logging configuration for a table bucket. | [operations-1.md](operations-1.md#gettablebucketlogging) |
| `GetTableBucketMaintenanceConfiguration` | Gets details about a maintenance configuration for a given table bucket. | [operations-1.md](operations-1.md#gettablebucketmaintenanceconfiguration) |
| `GetTableBucketMetricsConfiguration` | Gets the metrics configuration for a table bucket. | [operations-1.md](operations-1.md#gettablebucketmetricsconfiguration) |
| `GetTableBucketPolicy` | Gets details about a table bucket policy. | [operations-1.md](operations-1.md#gettablebucketpolicy) |
| `GetTableBucketReplication` | Retrieves the replication configuration for a table bucket.This operation returns the IAM role, `versionToken`, and ... | [operations-1.md](operations-1.md#gettablebucketreplication) |
| `GetTableBucketStorageClass` | Retrieves the storage class configuration for a specific table. | [operations-1.md](operations-1.md#gettablebucketstorageclass) |
| `GetTableEncryption` | Gets the encryption configuration for a table. | [operations-1.md](operations-1.md#gettableencryption) |
| `GetTableMaintenanceConfiguration` | Gets details about the maintenance configuration of a table. | [operations-1.md](operations-1.md#gettablemaintenanceconfiguration) |
| `GetTableMaintenanceJobStatus` | Gets the status of a maintenance job for a table. | [operations-1.md](operations-1.md#gettablemaintenancejobstatus) |
| `GetTableMetadataLocation` | Gets the location of the table metadata. | [operations-1.md](operations-1.md#gettablemetadatalocation) |
| `GetTableMigration` | Gets the details of a migration, including its state, the reason it failed, its statistics and the location of its ... | [operations-1.md](operations-1.md#gettablemigration) |
| `GetTablePolicy` | Gets details about a table policy. | [operations-1.md](operations-1.md#gettablepolicy) |
| `GetTableRecordExpirationConfiguration` | Retrieves the expiration configuration settings for records in a table, and the status of the configuration. | [operations-1.md](operations-1.md#gettablerecordexpirationconfiguration) |
| `GetTableRecordExpirationJobStatus` | Retrieves the status, metrics, and details of the latest record expiration job for a table. | [operations-1.md](operations-1.md#gettablerecordexpirationjobstatus) |
| `GetTableReplication` | Retrieves the replication configuration for a specific table. | [operations-1.md](operations-1.md#gettablereplication) |
| `GetTableReplicationStatus` | Retrieves the replication status for a table, including the status of replication to each destination. | [operations-1.md](operations-1.md#gettablereplicationstatus) |
| `GetTableStorageClass` | Retrieves the storage class configuration for a specific table. | [operations-1.md](operations-1.md#gettablestorageclass) |
| `ListNamespaces` | Lists the namespaces within a table bucket. | [operations-1.md](operations-1.md#listnamespaces) |
| `ListStorageLensConfigurations` | Lists the Amazon S3 Storage Lens for Tables configurations in your account whose home Region is the Region that you ... | [operations-1.md](operations-1.md#liststoragelensconfigurations) |
| `ListTableBuckets` | Lists table buckets for your account. | [operations-1.md](operations-1.md#listtablebuckets) |
| `ListTableMigrations` | Lists the migrations whose destination is in a table bucket, a namespace or a table. | [operations-1.md](operations-1.md#listtablemigrations) |
| `ListTables` | List tables in the given table bucket. | [operations-1.md](operations-1.md#listtables) |
| `ListTagsForResource` | Lists all of the tags applied to a specified Amazon S3 Tables resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutRows` | The `PutRows` operation writes rows to a channel of a table in Amazon S3 Tables, so that you can stream data into the ... | [operations-1.md](operations-1.md#putrows) |
| `PutStorageLensConfiguration` | Creates a new Amazon S3 Storage Lens for Tables configuration, or replaces an existing configuration that has the same ... | [operations-1.md](operations-1.md#putstoragelensconfiguration) |
| `PutTableBucketEncryption` | Sets the encryption configuration for a table bucket. | [operations-1.md](operations-1.md#puttablebucketencryption) |
| `PutTableBucketLogging` | Sets, updates, or removes the server access logging configuration for a table bucket. | [operations-1.md](operations-1.md#puttablebucketlogging) |
| `PutTableBucketMaintenanceConfiguration` | Creates a new maintenance configuration or replaces an existing maintenance configuration for a table bucket. | [operations-1.md](operations-1.md#puttablebucketmaintenanceconfiguration) |
| `PutTableBucketMetricsConfiguration` | Sets the metrics configuration for a table bucket. | [operations-1.md](operations-1.md#puttablebucketmetricsconfiguration) |
| `PutTableBucketPolicy` | Creates a new table bucket policy or replaces an existing table bucket policy for a table bucket. | [operations-1.md](operations-1.md#puttablebucketpolicy) |
| `PutTableBucketReplication` | Creates or updates the replication configuration for a table bucket. | [operations-1.md](operations-1.md#puttablebucketreplication) |
| `PutTableBucketStorageClass` | Sets or updates the storage class configuration for a table bucket. | [operations-1.md](operations-1.md#puttablebucketstorageclass) |
| `PutTableMaintenanceConfiguration` | Creates a new maintenance configuration or replaces an existing maintenance configuration for a table. | [operations-1.md](operations-1.md#puttablemaintenanceconfiguration) |
| `PutTablePolicy` | Creates a new table policy or replaces an existing table policy for a table. | [operations-1.md](operations-1.md#puttablepolicy) |
| `PutTableRecordExpirationConfiguration` | Creates or updates the expiration configuration settings for records in a table, including the status of the ... | [operations-1.md](operations-1.md#puttablerecordexpirationconfiguration) |
| `PutTableReplication` | Creates or updates the replication configuration for a specific table. | [operations-1.md](operations-1.md#puttablereplication) |
| `RenameTable` | Renames a table or a namespace. | [operations-2.md](operations-2.md#renametable) |
| `StartTableMigration` | Starts migrating an Amazon Web Services Glue Data Catalog table into a new table in a table bucket. | [operations-2.md](operations-2.md#starttablemigration) |
| `SyncTableMigration` | Migrates the changes in the source table since the previous start or sync, such as added and deleted source objects, ... | [operations-2.md](operations-2.md#synctablemigration) |
| `TagResource` | Applies one or more user-defined tags to an Amazon S3 Tables resource or updates existing tags. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes the specified user-defined tags from an Amazon S3 Tables resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateTableMetadataLocation` | Updates the metadata location for a table. | [operations-2.md](operations-2.md#updatetablemetadatalocation) |
| `UpdateTableMigration` | Requests a state change for a migration. | [operations-2.md](operations-2.md#updatetablemigration) |
| Data types | Structures, unions, enums and errors referenced by the operations of `s3tables`. | [shapes-1.md](shapes-1.md) |
