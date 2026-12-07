---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-metrics-glossary.html
---

# Amazon S3 Storage Lens for Tables metrics glossary

## Signature / Usage

The Amazon S3 Storage Lens for Tables metrics glossary provides a complete list of the metrics for Amazon S3 Storage Lens for Tables.

Amazon S3 Storage Lens for Tables offers a free tier and an advanced tier. The advanced tier adds storage, activity, and maintenance metrics.
- **Free tier metrics** are core storage metrics that are collected for every configuration, such as meterable bytes and file counts by file type. Free tier metrics are collected daily, and data is available for queries on the dashboards for up to 14 days.
- **Advanced tier metrics** are opt-in and add live-file and partition detail, request and error activity, and managed-maintenance outcomes. Advanced tier metrics data is available for queries on the dashboards for 15 months.

  For more information about pricing, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). For more information about the tiers, see [Understanding Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-understanding.html).

  > [!NOTE]
  > S3 Storage Lens groups (the metric filtering and aggregation feature of Amazon S3 Storage Lens for general purpose buckets) are not supported for Amazon S3 Storage Lens for Tables.

**Metric names**  
The **Metric name** column in the following table provides the name of each metric in the Amazon S3 console. The **CloudWatch metric name** column provides the name of each metric in Amazon CloudWatch. This value is empty for derived metrics, which are computed rather than published. The metrics export uses the snake\_case column names that are listed in the export column schemas. For more information, see [Amazon S3 Storage Lens for Tables export column schemas](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-schemas.html).

**Granularity levels**  
Amazon S3 Storage Lens for Tables reports each metric category across organization, account, AWS Region, storage class, table bucket, namespace, and table. The advanced tier adds finer levels, such as partition, snapshot, and compaction history. For how granularity affects which identity fields appear in a record, see [Understanding Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-understanding.html).

> [!NOTE]
> The unit of measurement for storage bytes is binary gigabytes (GB), where 1 GB is 2<sup>30</sup> bytes, 1 TB is 2<sup>40</sup> bytes, and 1 PB is 2<sup>50</sup> bytes. This unit of measurement is also known as a gibibyte (GiB), as defined by the International Electrotechnical Commission (IEC).

The following table shows the Amazon S3 Storage Lens for Tables metrics glossary.

| Metric name | CloudWatch metric name | Description | Tier<sup>1</sup> | Enabled by | Category | CloudWatch published<sup>2</sup> | Report type<sup>3</sup> | Derived<sup>4</sup> | Derived metric formula | 
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | 
| Table bucket count | TableBucketCount | The total count of S3 table buckets. | Both | Free tier | Summary | Y | Metric | N | – | 
| Table namespace count | TableNamespaceCount | The total count of namespaces. | Both | Free tier | Summary | Y | Metric | N | – | 
| Table count | TableCount | The total count of tables. | Both | Free tier | Summary | Y | Metric | N | – | 
| Total storage | StorageBytes | The total storage in bytes, inclusive of non-current and unreferenced files. | Both | Free tier | Storage Metrics | Y | Metric | N | – | 
| Total file count | TableFileCount | The total file count, inclusive of non-current and unreferenced files. | Both | Free tier | Storage Metrics | Y | Metric | N | – | 
| Average data file size | – | The average data file size, computed as total data file storage bytes divided by data file count. This metric is derived (computed) and is not published to CloudWatch or the metrics export. | Both | Free tier | Storage Metrics | N | Metric | Y | DataFileStorageBytes / DataFileCount | 
| Average delete file size | – | The average delete file size, computed as total delete file storage bytes divided by delete file count. This metric is derived (computed) and is not published to CloudWatch or the metrics export. | Both | Free tier | Storage Metrics | N | Metric | Y | DeleteFileStorageBytes / DeleteFileCount | 
| Data file count | DataFileCount | The count of data files referenced by the table. | Both | Free tier | Storage Metrics | Y | Metric | N | – | 
| Data file storage bytes | DataFileStorageBytes | The total storage bytes of current data files. | Both | Free tier | Storage Metrics | Y | Metric | N | – | 
| Delete file count | DeleteFileCount | The count of current delete files referenced by the table. | Both | Free tier | Storage Metrics | N | Metric | N | – | 
| Delete file storage bytes | DeleteFileStorageBytes | The total storage bytes of current delete files. | Both | Free tier | Storage Metrics | N | Metric | N | – | 
| Metadata file count | MetadataFileCount | The count of current metadata files. | Both | Free tier | Storage Metrics | Y | Metric | N | – | 
| Metadata file storage bytes | MetadataFileStorageBytes | The total storage bytes of current metadata files. | Both | Free tier | Storage Metrics | Y | Metric | N | – | 
| Manifest file count | ManifestFileCount | The count of current manifest files. | Both | Free tier | Storage Metrics | Y | Metric | N | – | 
| Manifest file storage bytes | ManifestFileStorageBytes | The total storage bytes of current manifest files. | Both | Free tier | Storage Metrics | Y | Metric | N | – | 
| Non-current file count | NonCurrentFileCount | The count of files not referenced by the current snapshot, retained per removal policies. | Both | Free tier | Storage Metrics | Y | Metric | N | – | 
| Non-current file storage bytes | NonCurrentFileStorageBytes | The total storage bytes of files not referenced by the current snapshot. | Both | Free tier | Storage Metrics | Y | Metric | N | – | 
| Live data and delete storage | LiveDataAndDeleteStorageBytes | The total storage bytes for data and delete files referenced by the current snapshot. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data and delete file count | LiveDataAndDeleteFileCount | The total count of data and delete files referenced by the current snapshot. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Average live data file size | – | The average size of data files referenced by the current snapshot. This metric is derived (computed) and is not published to CloudWatch or the metrics export. | Advanced | Storage metrics | Live Table Metrics | N | Metric | Y | – | 
| Average live delete file size | – | The average size of delete files referenced by the current snapshot. This metric is derived (computed) and is not published to CloudWatch or the metrics export. | Advanced | Storage metrics | Live Table Metrics | N | Metric | Y | – | 
| Live data file count | LiveDataFileCount | The count of data files referenced by the current snapshot. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file storage bytes | LiveDataFileStorageBytes | The total storage bytes of data files referenced by the current snapshot. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live delete file count | LiveDeleteFileCount | The count of delete files referenced by the current snapshot. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live delete file storage bytes | LiveDeleteFileStorageBytes | The total storage bytes of delete files referenced by the current snapshot. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live metadata file count | LiveMetadataFileCount | The count of metadata files referenced by the current snapshot. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live metadata file storage bytes | LiveMetadataFileStorageBytes | The total storage bytes of metadata files referenced by the current snapshot. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live manifest file count | LiveManifestFileCount | The count of manifest files referenced by the current snapshot. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live manifest file storage bytes | LiveManifestFileStorageBytes | The total storage bytes of manifest files referenced by the current snapshot. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 0KB to 128KB count | LiveDataFile0KBTo128KBCount | The number of current-snapshot data files with a size greater than or equal to 0KB and less than or equal to 128KB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 128KB to 256KB count | LiveDataFile128KBTo256KBCount | The number of current-snapshot data files with a size greater than 128KB and less than or equal to 256KB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 256KB to 512KB count | LiveDataFile256KBTo512KBCount | The number of current-snapshot data files with a size greater than 256KB and less than or equal to 512KB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 512KB to 1MB count | LiveDataFile512KBTo1MBCount | The number of current-snapshot data files with a size greater than 512KB and less than or equal to 1MB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 1MB to 2MB count | LiveDataFile1MBTo2MBCount | The number of current-snapshot data files with a size greater than 1MB and less than or equal to 2MB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 2MB to 4MB count | LiveDataFile2MBTo4MBCount | The number of current-snapshot data files with a size greater than 2MB and less than or equal to 4MB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 4MB to 8MB count | LiveDataFile4MBTo8MBCount | The number of current-snapshot data files with a size greater than 4MB and less than or equal to 8MB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 8MB to 16MB count | LiveDataFile8MBTo16MBCount | The number of current-snapshot data files with a size greater than 8MB and less than or equal to 16MB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 16MB to 32MB count | LiveDataFile16MBTo32MBCount | The number of current-snapshot data files with a size greater than 16MB and less than or equal to 32MB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 32MB to 64MB count | LiveDataFile32MBTo64MBCount | The number of current-snapshot data files with a size greater than 32MB and less than or equal to 64MB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 64MB to 128MB count | LiveDataFile64MBTo128MBCount | The number of current-snapshot data files with a size greater than 64MB and less than or equal to 128MB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 128MB to 256MB count | LiveDataFile128MBTo256MBCount | The number of current-snapshot data files with a size greater than 128MB and less than or equal to 256MB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 256MB to 512MB count | LiveDataFile256MBTo512MBCount | The number of current-snapshot data files with a size greater than 256MB and less than or equal to 512MB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 512MB to 1GB count | LiveDataFile512MBTo1GBCount | The number of current-snapshot data files with a size greater than 512MB and less than or equal to 1GB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 1GB to 2GB count | LiveDataFile1GBTo2GBCount | The number of current-snapshot data files with a size greater than 1GB and less than or equal to 2GB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 2GB to 4GB count | LiveDataFile2GBTo4GBCount | The number of current-snapshot data files with a size greater than 2GB and less than or equal to 4GB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live data file 4GB\+ count | LiveDataFileLargerThan4GBCount | The number of current-snapshot data files with a size greater than 4GB. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Live small data file % | – | The percentage of current-snapshot data files that have not achieved the compaction target file size. This metric is derived (computed) and is not published to CloudWatch or the metrics export. | Advanced | Storage metrics | Live Table Metrics | N | Metric | Y | – | 
| Partition count | PartitionCount | The total partition count per table. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 0KB to 128KB count | Partition0KBTo128KBCount | The number of partitions with a size greater than or equal to 0KB and less than or equal to 128KB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 128KB to 256KB count | Partition128KBTo256KBCount | The number of partitions with a size greater than 128KB and less than or equal to 256KB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 256KB to 512KB count | Partition256KBTo512KBCount | The number of partitions with a size greater than 256KB and less than or equal to 512KB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 512KB to 1MB count | Partition512KBTo1MBCount | The number of partitions with a size greater than 512KB and less than or equal to 1MB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 1MB to 2MB count | Partition1MBTo2MBCount | The number of partitions with a size greater than 1MB and less than or equal to 2MB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 2MB to 4MB count | Partition2MBTo4MBCount | The number of partitions with a size greater than 2MB and less than or equal to 4MB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 4MB to 8MB count | Partition4MBTo8MBCount | The number of partitions with a size greater than 4MB and less than or equal to 8MB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 8MB to 16MB count | Partition8MBTo16MBCount | The number of partitions with a size greater than 8MB and less than or equal to 16MB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 16MB to 32MB count | Partition16MBTo32MBCount | The number of partitions with a size greater than 16MB and less than or equal to 32MB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 32MB to 64MB count | Partition32MBTo64MBCount | The number of partitions with a size greater than 32MB and less than or equal to 64MB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 64MB to 128MB count | Partition64MBTo128MBCount | The number of partitions with a size greater than 64MB and less than or equal to 128MB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 128MB to 256MB count | Partition128MBTo256MBCount | The number of partitions with a size greater than 128MB and less than or equal to 256MB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 256MB to 512MB count | Partition256MBTo512MBCount | The number of partitions with a size greater than 256MB and less than or equal to 512MB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 512MB to 1GB count | Partition512MBTo1GBCount | The number of partitions with a size greater than 512MB and less than or equal to 1GB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 1GB to 2GB count | Partition1GBTo2GBCount | The number of partitions with a size greater than 1GB and less than or equal to 2GB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 2GB to 4GB count | Partition2GBTo4GBCount | The number of partitions with a size greater than 2GB and less than or equal to 4GB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition 4GB\+ count | PartitionLargerThan4GBCount | The number of partitions with a size greater than 4GB. | Advanced | Storage metrics | Partition Metrics | Y | Metric | N | – | 
| Partition skew | PartitionSkew | The partition skew ratio, computed as the largest partition size divided by the average partition size. | Advanced | Storage metrics | Partition Metrics | N | Metric | N | – | 
| Average partition size | – | The average partition size across all partitions in the table. This metric is derived (computed) and is not published to CloudWatch or the metrics export. | Advanced | Storage metrics | Partition Metrics | N | Metric | Y | – | 
| Partition storage bytes | PartitionStorageBytes | The storage bytes for each of the top 100 partitions ranked by size. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file count | PartitionDataFileCount | The data file count for each of the top 100 partitions. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition delete file count | PartitionDeleteFileCount | The delete file count for each of the top 100 partitions. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Average partition data file size | AveragePartitionDataFileSize | The average data file size for each of the top 100 partitions. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition delete file storage bytes | PartitionDeleteFileStorageBytes | The total delete file storage bytes for each of the top 100 partitions. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file storage bytes | PartitionDataFileStorageBytes | The total data file storage bytes for each of the top 100 partitions. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Average partition delete file size | AveragePartitionDeleteFileSize | The average delete file size for each of the top 100 partitions. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 0KB to 128KB count | PartitionDataFile0KBTo128KBCount | The number of data files within the partition with a size greater than or equal to 0KB and less than or equal to 128KB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 128KB to 256KB count | PartitionDataFile128KBTo256KBCount | The number of data files within the partition with a size greater than 128KB and less than or equal to 256KB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 256KB to 512KB count | PartitionDataFile256KBTo512KBCount | The number of data files within the partition with a size greater than 256KB and less than or equal to 512KB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 512KB to 1MB count | PartitionDataFile512KBTo1MBCount | The number of data files within the partition with a size greater than 512KB and less than or equal to 1MB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 1MB to 2MB count | PartitionDataFile1MBTo2MBCount | The number of data files within the partition with a size greater than 1MB and less than or equal to 2MB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 2MB to 4MB count | PartitionDataFile2MBTo4MBCount | The number of data files within the partition with a size greater than 2MB and less than or equal to 4MB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 4MB to 8MB count | PartitionDataFile4MBTo8MBCount | The number of data files within the partition with a size greater than 4MB and less than or equal to 8MB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 8MB to 16MB count | PartitionDataFile8MBTo16MBCount | The number of data files within the partition with a size greater than 8MB and less than or equal to 16MB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 16MB to 32MB count | PartitionDataFile16MBTo32MBCount | The number of data files within the partition with a size greater than 16MB and less than or equal to 32MB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 32MB to 64MB count | PartitionDataFile32MBTo64MBCount | The number of data files within the partition with a size greater than 32MB and less than or equal to 64MB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 64MB to 128MB count | PartitionDataFile64MBTo128MBCount | The number of data files within the partition with a size greater than 64MB and less than or equal to 128MB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 128MB to 256MB count | PartitionDataFile128MBTo256MBCount | The number of data files within the partition with a size greater than 128MB and less than or equal to 256MB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 256MB to 512MB count | PartitionDataFile256MBTo512MBCount | The number of data files within the partition with a size greater than 256MB and less than or equal to 512MB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 512MB to 1GB count | PartitionDataFile512MBTo1GBCount | The number of data files within the partition with a size greater than 512MB and less than or equal to 1GB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 1GB to 2GB count | PartitionDataFile1GBTo2GBCount | The number of data files within the partition with a size greater than 1GB and less than or equal to 2GB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 2GB to 4GB count | PartitionDataFile2GBTo4GBCount | The number of data files within the partition with a size greater than 2GB and less than or equal to 4GB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition data file 4GB\+ count | PartitionDataFileLargerThan4GBCount | The number of data files within the partition with a size greater than 4GB. | Advanced | Storage metrics | Top 100 Partition | N | Metric | N | – | 
| Partition small file % | – | The percentage of files smaller than the compaction target size for each of the top 100 partitions. This metric is derived (computed) and is not published to CloudWatch or the metrics export. | Advanced | Storage metrics | Top 100 Partition | N | Metric | Y | – | 
| Table owner | TableOwner | The table owner. | Both | Free tier | Table Property | N | Metric | N | – | 
| Table creation date | TableCreationDate | The table creation date. | Both | Free tier | Table Property | N | Metric | N | – | 
| Snapshot expiration policy - min snapshots | SnapshotExpirationMinSnapshots | The snapshot management minimum snapshots to retain per table. | Both | Free tier | Table Property | N | Metric | N | – | 
| Snapshot expiration policy - hours | SnapshotExpirationHours | The snapshot management maximum snapshot age in hours per table. | Both | Free tier | Table Property | N | Metric | N | – | 
| Non-current files removal policy - days | NonCurrentFilesRemovalDays | The unreferenced file removal noncurrent days setting per table. | Both | Free tier | Table Property | N | Metric | N | – | 
| Table compression algorithm | TableCompressionAlgorithm | The table compression algorithm. | Advanced | Storage metrics | Table Property | N | Metric | N | – | 
| Latest snapshot storage bytes | LatestSnapshotStorageBytes | The storage bytes of the latest snapshot per table. | Advanced | Storage metrics | Table Property | N | Metric | N | – | 
| Table last update | TableLastUpdate | The table last commit timestamp and snapshot ID. | Advanced | Storage metrics | Table Property | N | Metric | N | – | 
| Total snapshot count | SnapshotCount | The total number of snapshots retained. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Current snapshot storage bytes | CurrentSnapshotStorageBytes | The sum of all data, delete, and metadata files associated with the latest snapshot. | Advanced | Storage metrics | Live Table Metrics | Y | Metric | N | – | 
| Compaction enabled | CompactionEnabled | Whether compaction is enabled or disabled per table. | Both | Free tier | Table Property | N | Metric | N | – | 
| Unreferenced file removal enabled | UnreferencedFileRemovalEnabled | Whether unreferenced file removal is enabled or disabled per table. | Both | Free tier | Table Property | N | Metric | N | – | 
| Snapshot management enabled | SnapshotManagementEnabled | Whether snapshot management is enabled or disabled per table. | Both | Free tier | Table Property | N | Metric | N | – | 
| Trim enabled | TrimEnabled | Whether trim is enabled or disabled per table. | Both | Free tier | Table Property | N | Metric | N | – | 
| Trim expiry days | TrimExpiryDays | The trim expiry policy in days per table. | Both | Free tier | Table Property | N | Metric | N | – | 
| Snapshot ID | SnapshotId | The snapshot identifier. | Advanced | Maintenance metrics | Snapshot History (per snapshot event) | N | Event | N | – | 
| Total records added per snapshot | RecordsAddedPerSnapshot | The total records added in the snapshot. | Advanced | Maintenance metrics | Snapshot History (per snapshot event) | N | Event | N | – | 
| Total records deleted per snapshot | RecordsDeletedPerSnapshot | The total records deleted in the snapshot. | Advanced | Maintenance metrics | Snapshot History (per snapshot event) | N | Event | N | – | 
| Data files per snapshot | DataFileCountPerSnapshot | The data file count in the snapshot. | Advanced | Maintenance metrics | Snapshot History (per snapshot event) | N | Event | N | – | 
| Delete files per snapshot | DeleteFileCountPerSnapshot | The delete file count in the snapshot. | Advanced | Maintenance metrics | Snapshot History (per snapshot event) | N | Event | N | – | 
| Added data files per snapshot | AddedDataFileEntriesPerSnapshot | The count of data file entries added in the snapshot. | Advanced | Maintenance metrics | Snapshot History (per snapshot event) | N | Event | N | – | 
| Removed data files per snapshot | RemovedDataFileEntriesPerSnapshot | The count of data file entries removed in the snapshot. | Advanced | Maintenance metrics | Snapshot History (per snapshot event) | N | Event | N | – | 
| Added delete files per snapshot | AddedDeleteFileEntriesPerSnapshot | The count of delete file entries added in the snapshot. | Advanced | Maintenance metrics | Snapshot History (per snapshot event) | N | Event | N | – | 
| Removed delete files per snapshot | RemovedDeleteFileEntriesPerSnapshot | The count of delete file entries removed in the snapshot. | Advanced | Maintenance metrics | Snapshot History (per snapshot event) | N | Event | N | – | 
| Snapshot operation | SnapshotOperation | The snapshot operation type (append, overwrite, delete). | Advanced | Maintenance metrics | Snapshot History (per snapshot event) | N | Event | N | – | 
| Snapshot timestamp | SnapshotTimestamp | The snapshot timestamp. | Advanced | Maintenance metrics | Snapshot History (per snapshot event) | N | Event | N | – | 
| Compaction count in last 24 hours | CompactionCount | The count of compaction operations in the last 24 hours per table. | Advanced | Maintenance metrics | Compaction | Y | Metric | N | – | 
| Compaction timestamp | CompactionTimestamp | The timestamp of the compaction operation. | Advanced | Maintenance metrics | Compaction | N | Event | N | – | 
| Compaction duration | CompactionDuration | The duration of the compaction operation, in milliseconds. | Advanced | Maintenance metrics | Compaction | N | Event | N | – | 
| Compaction target file size | CompactionTargetFileSize | The target file size for the compaction operation. | Advanced | Maintenance metrics | Compaction | N | Event | N | – | 
| Compaction data files added | CompactionDataFilesAdded | The count of data files added by the compaction operation. | Advanced | Maintenance metrics | Compaction | N | Event | N | – | 
| Compaction data files removed | CompactionDataFilesRemoved | The count of data files removed by the compaction operation. | Advanced | Maintenance metrics | Compaction | N | Event | N | – | 
| Compaction delete files removed | CompactionDeleteFilesRemoved | The count of delete files removed by the compaction operation. | Advanced | Maintenance metrics | Compaction | N | Event | N | – | 
| Compaction objects count | CompactionObjectsCount | The total files processed by the compaction operation. | Advanced | Maintenance metrics | Compaction | Y | Event | N | – | 
| Compaction bytes processed | CompactionBytesProcessed | The total bytes processed by the compaction operation. | Advanced | Maintenance metrics | Compaction | Y | Event | N | – | 
| Average compacted file size | – | Average size of files produced by a compaction operation, computed as bytes processed divided by data files added. This metric is derived (computed) and is not published to CloudWatch or the metrics export. | Advanced | Maintenance metrics | Compaction | N | Event | Y | – | 
| Compaction type | CompactionType | The compaction strategy: auto, binpack, sort, or z-order. | Advanced | Maintenance metrics | Compaction | N | Event | N | – | 
| Compaction job error message | CompactionJobErrorMessage | The error message if the compaction operation failed. | Advanced | Maintenance metrics | Compaction | N | Event | N | – | 
| Unreferenced files deleted count | UnreferencedFilesDeletedCount | The count of unreferenced files deleted in the last 24 hours per table. | Advanced | Maintenance metrics | Unreferenced File Removal | Y | Metric | N | – | 
| Latest unreferenced file removal job error message | LatestUnreferencedFileRemovalJobErrorMessage | The error message if the latest unreferenced file removal job failed. | Advanced | Maintenance metrics | Unreferenced File Removal | N | Metric | N | – | 
| Snapshot management job deleted data files count | SnapshotManagementJobDeletedDataFilesCount | The deleted data files count from snapshot management in the last 24 hours. | Advanced | Maintenance metrics | Snapshot Management | Y | Metric | N | – | 
| Snapshot management job deleted position delete files count | SnapshotManagementJobDeletedPositionDeleteFilesCount | The deleted position delete files from snapshot management in the last 24 hours. | Advanced | Maintenance metrics | Snapshot Management | Y | Metric | N | – | 
| Snapshot management job deleted equality delete files count | SnapshotManagementJobDeletedEqualityDeleteFilesCount | The deleted equality delete files from snapshot management in the last 24 hours. | Advanced | Maintenance metrics | Snapshot Management | Y | Metric | N | – | 
| Snapshot management job deleted manifest file count | SnapshotManagementJobDeletedManifestFileCount | The deleted manifest files from snapshot management in the last 24 hours. | Advanced | Maintenance metrics | Snapshot Management | Y | Metric | N | – | 
| Snapshot management job deleted manifest lists count | SnapshotManagementJobDeletedManifestListsCount | The deleted manifest lists from snapshot management in the last 24 hours. | Advanced | Maintenance metrics | Snapshot Management | Y | Metric | N | – | 
| Snapshot management job deleted statistics files count | SnapshotManagementJobDeletedStatisticsFilesCount | The deleted statistics files from snapshot management in the last 24 hours. | Advanced | Maintenance metrics | Snapshot Management | Y | Metric | N | – | 
| Latest snapshot management job error message | LatestSnapshotManagementJobErrorMessage | The error message if the latest snapshot management job failed. | Advanced | Maintenance metrics | Snapshot Management | N | Metric | N | – | 
| All requests | AllRequests | The total number of requests made to the table. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| PUT requests | PutRequests | The number of PUT requests. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| GET requests | GetRequests | The number of GET requests. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| HEAD requests | HeadRequests | The number of HEAD requests. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| POST requests | PostRequests | The number of POST requests. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| 4xx errors | 4xxErrors | The total 4XX error count. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| 5xx errors | 5xxErrors | The total 5XX error count. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| 400 Bad Request error count | 400BadRequestErrorCount | The 400 Bad Request error count. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| 403 Forbidden error count | 403ForbiddenErrorCount | The 403 Forbidden error count. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| 500 Internal Server Error count | 500InternalServerErrorCount | The 500 Internal Server Error count. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| 503 Service Unavailable error count | 503ServiceUnavailableErrorCount | The 503 Service Unavailable error count. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| Bytes uploaded | BytesUploaded | The total bytes uploaded. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| Bytes downloaded | BytesDownloaded | The total bytes downloaded. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| Average first byte latency | AverageFirstByteLatency | The average time from complete request received to response start. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| Average total request latency | AverageTotalRequestLatency | The average elapsed time from first byte received to last byte sent. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| UpdateTableMetadataLocation requests | UpdateTableMetadataLocationRequestCount | The UpdateTableMetadataLocation request count. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| GetTableMetadataLocation requests | GetTableMetadataLocationRequestCount | The GetTableMetadataLocation request count. | Advanced | Activity metrics | Activity | Y | Metric | N | – | 
| Metadata file error count | MetadataFileErrorCount | The count of tables where the metadata file cannot be read, resulting in missing metrics. | Advanced | Maintenance metrics | Error Metrics | Y | Metric | N | – | 
| Manifest file error count | ManifestFileErrorCount | The count of tables where manifest files cannot be read. | Advanced | Maintenance metrics | Error Metrics | Y | Metric | N | – | 
| Compaction error count | CompactionErrorCount | The count of compaction errors in the last 24 hours. | Advanced | Maintenance metrics | Error Metrics | Y | Metric | N | – | 
| Latest compaction job error status | LatestCompactionJobErrorStatus | The status of the latest compaction job per table. | Advanced | Maintenance metrics | Error Metrics | N | Metric | N | – | 
| Unreferenced file removal error count | UnreferencedFileRemovalErrorCount | The count of unreferenced file removal failures in the last 24 hours. | Advanced | Maintenance metrics | Error Metrics | Y | Metric | N | – | 
| Latest unreferenced file removal job error status | LatestUnreferencedFileRemovalJobErrorStatus | The status of the latest unreferenced file removal job per table. | Advanced | Maintenance metrics | Error Metrics | N | Metric | N | – | 
| Snapshot management error count | SnapshotManagementErrorCount | The count of snapshot management job failures in the last 24 hours. | Advanced | Maintenance metrics | Error Metrics | Y | Metric | N | – | 
| Latest snapshot management job error status | LatestSnapshotManagementJobErrorStatus | The status of the latest snapshot management job per table. | Advanced | Maintenance metrics | Error Metrics | N | Metric | N | – | 

<sup>1</sup> A value of **Both** means the metric is available in the free tier, and therefore also when you opt in to the advanced tier. A value of **Advanced** means the metric is available only when you opt in to the advanced tier.

<sup>2</sup> A value of **Y** indicates that the metric is published to Amazon CloudWatch. A value of **N** indicates that the metric is not published to CloudWatch. Metrics that are not published to CloudWatch are available in the metrics export, except for derived metrics, which are computed and published to neither CloudWatch nor the metrics export.

<sup>3</sup> **Metric** report-type values are point-in-time measurements. **Event** report-type values are recorded per snapshot or per maintenance operation.

<sup>4</sup> A value of **Y** indicates a derived (computed) metric that has no export name and is not published to CloudWatch. Compute it from the other metrics as described in the **Description** column.

**Metrics export schemas**  
Amazon S3 Storage Lens for Tables writes the exported metrics to a set of system tables in an AWS managed table bucket, with one column per metric. For the system-table names, column names, data types, and column descriptions, see [Amazon S3 Storage Lens for Tables export column schemas](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-schemas.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-helper-files.html

```json
{
  "id": "{{SampleS3StorageLensForTablesConfiguration}}",
  "isEnabled": {{true}},
  "advancedMetricsCategories": [
    "{{StorageMetrics}}",
    "{{ActivityMetrics}}",
    "{{MaintenanceMetrics}}"
  ],
  "include": {
    "tableBuckets": [
      "arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{example-table-bucket}}"
    ],
    "regions": [
      "{{us-east-1}}"
    ]
  },
  "dataExport": {
    "s3BucketDestination": {
      "format": "{{CSV}}",
      "outputSchemaVersion": "{{V_1}}",
      "accountId": "{{111122223333}}",
      "arn": "arn:aws:s3:::{{{{amzn-s3-demo-destination-bucket}}}}",
      "prefix": "{{prefix-for-your-export-destination}}",
      "encryption": {
        "sseAlgorithm": "{{AES256}}"
      }
    },
    "storageLensTableDestination": {
      "isEnabled": {{true}}
    },
    "cloudWatchMetrics": {
      "isEnabled": {{true}}
    }
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-metrics-glossary.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-metrics-glossary.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-helper-files.html (retrieved 2026-12-02): its `advancedMetricsCategories` setting selects the advanced tier metric categories that this glossary lists.

## Related

- [logging-and-monitoring](./README.md)
- [Logging with AWS CloudTrail for S3 Tables](./s3-tables-logging.md)
- [AWS CloudTrail data event log file examples for S3 Tables](./s3-tables-log-files.md)
- [Logging requests for S3 Tables using server access logging](./s3-tables-server-logs.md)
- [Monitoring metrics with Amazon CloudWatch](./s3-tables-cloudwatch-metrics.md)
- [Metrics and dimensions](./s3-tables-metrics-dimensions.md)
- [Accessing CloudWatch metrics](./s3-tables-accessing-cloudwatch-metrics.md)
- [Managing CloudWatch metrics](./s3-tables-managing-cloudwatch-metrics.md)
- [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens.md)
- [Understanding Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-understanding.md)
- [Setting Amazon S3 Storage Lens for Tables permissions](./s3-tables-storage-lens-permissions.md)
- [Create an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-creating.md)
- [Update an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-editing.md)
- [Disable an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-disabling.md)
- [Delete an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-deleting.md)
- [List Amazon S3 Storage Lens for Tables dashboards](./s3-tables-storage-lens-listing.md)
- [View an Amazon S3 Storage Lens for Tables dashboard configuration details](./s3-tables-storage-lens-viewing.md)
- [Managing AWS resource tags with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-manage-tags.md)
- [Add AWS resource tags to a configuration](./s3-tables-storage-lens-add-tags.md)
- [Retrieve AWS resource tags for a configuration](./s3-tables-storage-lens-get-tags.md)
- [Update AWS resource tags for a configuration](./s3-tables-storage-lens-update-tags.md)
- [Delete AWS resource tags from a configuration](./s3-tables-storage-lens-delete-tags.md)
- [Helper files for using Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-helper-files.md)
- [Viewing S3 Storage Lens for Tables metrics on the dashboards](./s3-tables-storage-lens-view-metrics-dashboard.md)
- [Using an AWS KMS key to encrypt your metrics exports](./s3-tables-storage-lens-encrypt-permissions.md)
- [Destination bucket policy for your metrics exports](./s3-tables-storage-lens-export-bucket-policy.md)
- [What is an Amazon S3 Storage Lens for Tables export manifest?](./s3-tables-storage-lens-whatis-metrics-export-manifest.md)
- [Understanding the Amazon S3 Storage Lens for Tables export schemas](./s3-tables-storage-lens-understanding-metrics-export-schema.md)
