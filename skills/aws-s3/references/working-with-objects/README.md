# working-with-objects

| Name | Description | Path |
| --- | --- | --- |
| Amazon S3 objects overview | Describes the fundamental elements of an Amazon S3 object and how to use the object. | [usingobjects.md](./usingobjects.md) |
| Naming Amazon S3 objects | Learn how to use object keys to name Amazon S3 objects. | [object-keys.md](./object-keys.md) |
| Working with object metadata | Amazon S3 provides several ways to attach metadata to your objects. | [usingmetadata.md](./usingmetadata.md) |
| Annotating your objects | Use annotations to attach named data payloads to your Amazon S3 objects. | [annotations-overview.md](./annotations-overview.md) |
| Managing annotations | Add, retrieve, and delete annotations on Amazon S3 objects using the AWS Management Console, AWS CLI, and AWS SDKs. | [annotations-managing.md](./annotations-managing.md) |
| Tagging your objects | Use object tagging to categorize storage. | [object-tagging.md](./object-tagging.md) |
| Tagging and access control policies | Explains how to use permissions policies to manage object tagging related permissions. | [tagging-and-policies.md](./tagging-and-policies.md) |
| Managing object tags | How to label Amazon S3 objects with tags in the console and SDK. | [tagging-managing.md](./tagging-managing.md) |
| Editing object metadata in the Amazon S3 console | How to edit metadata for an Amazon S3 object or object. | [add-object-metadata.md](./add-object-metadata.md) |
| Discovering your data with S3 Metadata tables | Amazon S3 Metadata accelerates data discovery by automatically capturing metadata for objects in your general purpose buckets and storing it in read-only, fully managed Apache Iceberg tables that you can query. | [metadata-tables-overview.md](./metadata-tables-overview.md) |
| Metadata table limitations and restrictions | Learn about the restrictions and limitations for creating Amazon S3 metadata tables. | [metadata-tables-restrictions.md](./metadata-tables-restrictions.md) |
| S3 Metadata journal tables schema | Learn about the schema for Amazon S3 Metadata fully managed Apache Iceberg journal tables. | [metadata-tables-schema.md](./metadata-tables-schema.md) |
| S3 Metadata live inventory tables schema | Learn about the schema for Amazon S3 Metadata fully managed Apache Iceberg inventory tables. | [metadata-tables-inventory-schema.md](./metadata-tables-inventory-schema.md) |
| S3 Metadata annotation table schema | Learn about the schema for Amazon S3 Metadata fully managed Apache Iceberg annotation tables. | [metadata-tables-annotation-schema.md](./metadata-tables-annotation-schema.md) |
| Configuring metadata tables | Amazon S3 Metadata accelerates data discovery by automatically capturing metadata for the objects in your general purpose buckets and storing it in read-only, fully managed Apache Iceberg tables that you can query. | [metadata-tables-configuring.md](./metadata-tables-configuring.md) |
| Setting up permissions for configuring metadata tables | Learn about the permissions required to create and work with Amazon S3 metadata tables. | [metadata-tables-permissions.md](./metadata-tables-permissions.md) |
| Creating metadata table configurations | Learn how to create a metadata table configuration for an Amazon S3 general purpose bucket. | [metadata-tables-create-configuration.md](./metadata-tables-create-configuration.md) |
| Expiring journal table records | Learn how to expire journal table records in an Amazon S3 Metadata journal table. | [metadata-tables-expire-journal-table-records.md](./metadata-tables-expire-journal-table-records.md) |
| Enabling or disabling live inventory tables | Learn how to enable or disable live inventory tables in an Amazon S3 Metadata metadata table configuration. | [metadata-tables-enable-disable-inventory-tables.md](./metadata-tables-enable-disable-inventory-tables.md) |
| Enabling or disabling annotation tables | Learn how to enable or disable annotation tables in an Amazon S3 Metadata metadata table configuration. | [metadata-tables-enable-disable-annotation-tables.md](./metadata-tables-enable-disable-annotation-tables.md) |
| Viewing metadata table configurations | Learn how to view your Amazon S3 Metadata table configuration for a general purpose bucket. | [metadata-tables-view-configuration.md](./metadata-tables-view-configuration.md) |
| Deleting metadata table configurations | Learn how to remove an Amazon S3 metadata table configuration from a general purpose bucket | [metadata-tables-delete-configuration.md](./metadata-tables-delete-configuration.md) |
| Deleting metadata tables | Learn how to delete an Amazon S3 metadata table from a table bucket. | [metadata-tables-delete-table.md](./metadata-tables-delete-table.md) |
| Querying metadata tables | Your Amazon S3 Metadata tables are stored in an AWS managed S3 table bucket, which provides storage that's optimized for tabular data. | [metadata-tables-querying.md](./metadata-tables-querying.md) |
| Permissions for querying metadata tables | Learn about the required permissions to query S3 Metadata tables. | [metadata-tables-bucket-query-permissions.md](./metadata-tables-bucket-query-permissions.md) |
| Querying metadata tables with AWS analytics services | Learn how you can query your S3 Metadata tables by using AWS analytics services such as Amazon Athena, Amazon Redshift, and Amazon EMR. | [metadata-tables-bucket-integration.md](./metadata-tables-bucket-integration.md) |
| Optimizing metadata table query performance | Learn how to optimize your S3 Metadata table queries for performance and cost. | [metadata-tables-optimizing-query-performance.md](./metadata-tables-optimizing-query-performance.md) |
| Example metadata table queries | The following examples show how you can get different types information from your S3 Metadata tables by using standard SQL queries. | [metadata-tables-example-queries.md](./metadata-tables-example-queries.md) |
| Joining custom metadata with S3 metadata tables | Learn how to join S3 Metadata tables with your self-managed metadata tables. | [metadata-tables-join-custom-metadata.md](./metadata-tables-join-custom-metadata.md) |
| Troubleshooting S3 Metadata | Learn how to troubleshoot common issues with Amazon S3 Metadata. | [metadata-tables-troubleshooting.md](./metadata-tables-troubleshooting.md) |
| Uploading objects | When you upload a file to Amazon S3, it is stored as an S3 *object*. | [upload-objects.md](./upload-objects.md) |
| Uploading and copying objects using multipart upload in Amazon S3 | Multipart upload allows you to upload a single object to Amazon S3 as a set of parts. | [mpuoverview.md](./mpuoverview.md) |
| Configuring a bucket lifecycle configuration to delete incomplete multipart uploads | Configure a lifecycle rule to abort incomplete multipart uploads by using the AWS Command Line Interface or AWS Management Console. | [mpu-abort-incomplete-mpu-lifecycle-config.md](./mpu-abort-incomplete-mpu-lifecycle-config.md) |
| Uploading an object using multipart upload | Use multipart upload to upload a single object to Amazon S3. | [mpu-upload-object.md](./mpu-upload-object.md) |
| Uploading a directory using the high-level .NET TransferUtility class | Upload a directory to Amazon S3 using the high-level .NET TransferUtility class. | [hluploaddirdotnet.md](./hluploaddirdotnet.md) |
| Listing multipart uploads | List in progress multipart uploads. | [list-mpu.md](./list-mpu.md) |
| Tracking a multipart upload with the AWS SDKs | Monitor in progress multipart uploads. | [track-mpu.md](./track-mpu.md) |
| Aborting a multipart upload | Stop in progress multipart uploads. | [abort-mpu.md](./abort-mpu.md) |
| Copying an object using multipart upload | Copy objects greater than 5 GB by breaking it into parts to upload using the Amazon S3 multipart upload API. | [copyingobjectsmpuapi.md](./copyingobjectsmpuapi.md) |
| Tutorial: Upload an object through multipart upload and verify its data integrity | Walk through an example of how to do multipart upload in Amazon S3 and verify the data integrity of the uploaded files. | [tutorial-s3-mpu-additional-checksums.md](./tutorial-s3-mpu-additional-checksums.md) |
| How to retrieve or copy objects based on metadata with conditional reads | conditional requests are included in header fields and test a precondition before doing some S3 operation. | [conditional-reads.md](./conditional-reads.md) |
| How to prevent object overwrites with conditional writes | By using conditional writes, you can add an additional header to your `WRITE` requests to specify preconditions for your Amazon S3 operation. | [conditional-writes.md](./conditional-writes.md) |
| Enforce conditional writes on Amazon S3 buckets | conditional requests are included in header fields and test a precondition before doing some S3 operations. | [conditional-writes-enforce.md](./conditional-writes-enforce.md) |
| How to perform conditional deletes | You can use conditional deletes to evaluate if your object exists or is unchanged before deleting it. | [conditional-deletes.md](./conditional-deletes.md) |
| Enforce conditional deletes on Amazon S3 buckets | conditional deletes are included in header fields and test a precondition before doing some S3 operations. | [conditional-delete-enforce.md](./conditional-delete-enforce.md) |
| Copying, moving, and renaming objects | Learn how to copy, move, or rename an object that's already stored in Amazon S3. | [copy-object.md](./copy-object.md) |
| Downloading objects | Learn how to download objects from an Amazon S3 bucket. | [download-objects.md](./download-objects.md) |
| Checking object integrity in Amazon S3 | Amazon S3 provides a range of data protection capabilities throughout an object's storage lifecycle. | [checking-object-integrity.md](./checking-object-integrity.md) |
| Checking object integrity for data uploads in Amazon S3 | Verify the integrity of objects uploaded and downloaded to Amazon S3. | [checking-object-integrity-upload.md](./checking-object-integrity-upload.md) |
| Checking object integrity for data at rest in Amazon S3 | Verify the integrity of objects uploaded and downloaded to Amazon S3, at rest. | [checking-object-integrity-at-rest.md](./checking-object-integrity-at-rest.md) |
| Deleting Amazon S3 objects | You can delete one or more objects directly from Amazon S3 using the Amazon S3 console, AWS SDKs, AWS Command Line Interface (AWS CLI), or REST API. | [deletingobjects.md](./deletingobjects.md) |
| Deleting a single object | Delete a single object directly from Amazon S3. | [delete-objects.md](./delete-objects.md) |
| Deleting multiple objects | Delete a multiple objects directly from Amazon S3. | [delete-multiple-objects.md](./delete-multiple-objects.md) |
| Organizing objects using prefixes | Use prefixes in Amazon S3 to organize object keys hierarchically. | [using-prefixes.md](./using-prefixes.md) |
| Listing object keys programmatically | Use the Amazon S3 list operation to select and browse object keys hierarchically. | [listingkeysusingapis.md](./listingkeysusingapis.md) |
| Organizing objects in the Amazon S3 console by using folders | Use the Amazon S3 console to create folders that you can use to group your objects. | [using-folders.md](./using-folders.md) |
| Viewing object properties in the Amazon S3 console | View and configure Amazon S3 object properties using the console, including storage class, encryption settings, tags, and metadata. | [view-object-properties.md](./view-object-properties.md) |
| Download and upload objects with presigned URLs |  | [using-presigned-url.md](./using-presigned-url.md) |
| Sharing objects with presigned URLs | Describes how to set up your objects so that you can share them with others by creating a presigned URL to download the objects. | [shareobjectpresignedurl.md](./shareobjectpresignedurl.md) |
| Uploading objects with presigned URLs | Upload objects by using presigned URLs when someone with permission has provided you with the URL resources. | [presignedurluploadobject.md](./presignedurluploadobject.md) |
| Transforming objects with S3 Object Lambda |  | [transforming-objects.md](./transforming-objects.md) |
| Creating Object Lambda Access Points |  | [olap-create.md](./olap-create.md) |
| Automate S3 Object Lambda setup with a CloudFormation template | Use CloudFormation templates to quickly set up Object Lambda Access Points. | [olap-using-cfn-template.md](./olap-using-cfn-template.md) |
| Using Amazon S3 Object Lambda Access Points | Use Amazon S3 Object Lambda Access Points to extend the functionality of standard Amazon S3 access points and perform data transformations on objects that are accessed through access points. | [olap-use.md](./olap-use.md) |
| Security considerations for S3 Object Lambda Access Points |  | [olap-security.md](./olap-security.md) |
| Configuring IAM policies for Object Lambda Access Points | Configure AWS Identity and Access Management (IAM) resource policies so that you can control the use of Object Lambda Access Points in Amazon S3. | [olap-policies.md](./olap-policies.md) |
| Writing Lambda functions for S3 Object Lambda Access Points |  | [olap-writing-lambda.md](./olap-writing-lambda.md) |
| Event context format and usage | Example request data fields sent by Object Lambda Access Points. | [olap-event-context.md](./olap-event-context.md) |
| Working with Range and partNumber headers | Use only a byte Range or partNumber with Object Lambda Access Points. | [range-get-olap.md](./range-get-olap.md) |
| Using AWS built Lambda functions | Use AWS built functions to create an AWS Lambda function to use with Amazon S3 Object Lambda Access Points. | [olap-examples.md](./olap-examples.md) |
| Best practices and guidelines for S3 Object Lambda | When using S3 Object Lambda, follow these best practices and guidelines to optimize operations and performance. | [olap-best-practices.md](./olap-best-practices.md) |
| Tutorial: Transforming data for your application with S3 Object Lambda | Walk through an example of how to transform data in Amazon S3 using S3 Object Lambda to suit the needs of the requesting client or application. | [tutorial-s3-object-lambda-uppercase.md](./tutorial-s3-object-lambda-uppercase.md) |
| Tutorial: Detecting and redacting PII data with S3 Object Lambda and Amazon Comprehend | Walk through an example of how to use S3 Object Lambda with an AWS Lambda function supported by Amazon Comprehend in the AWS Serverless Application Repository to detect, redact, and protect sensitive personally identifiable information (PII) data. | [tutorial-s3-object-lambda-redact-pii.md](./tutorial-s3-object-lambda-redact-pii.md) |
| Performing object operations in bulk with Batch Operations |  | [batch-ops.md](./batch-ops.md) |
| Granting permissions for Batch Operations | Grant the permissions that are required for creating and performing S3 Batch Operations jobs. | [batch-ops-iam-role-policies.md](./batch-ops-iam-role-policies.md) |
| Creating an S3 Batch Operations job | Create a job to perform large-scale batch operations on Amazon S3 objects by using S3 Batch Operations. | [batch-ops-create-job.md](./batch-ops-create-job.md) |
| Copy objects | You can use Amazon S3 Batch Operations to perform large-scale batch operations on Amazon S3 objects. | [batch-ops-copy-object.md](./batch-ops-copy-object.md) |
| Using an inventory report to copy objects across AWS accounts | Use Amazon S3 Inventory to create an inventory report and use the report to create a list of objects to copy with S3 Batch Operations. | [specify-batchjob-manifest-xaccount-inventory.md](./specify-batchjob-manifest-xaccount-inventory.md) |
| Using a CSV manifest to copy objects across AWS accounts | Learn how to use a CSV manifest that's stored in the source account to copy objects across AWS accounts with S3 Batch Operations. | [specify-batchjob-manifest-xaccount-csv.md](./specify-batchjob-manifest-xaccount-csv.md) |
| Using Batch Operations to enable S3 Bucket Keys for SSE-KMS | Use the S3 Batch Operations Copy operation to apply S3 Bucket Keys to objects in a bucket in Amazon S3. | [batch-ops-copy-example-bucket-key.md](./batch-ops-copy-example-bucket-key.md) |
| Compute checksums | Using S3 Batch Operations Compute checksum to calculate checksum values. | [batch-ops-compute-checksums.md](./batch-ops-compute-checksums.md) |
| Invoke AWS Lambda function | Using S3 Batch Operations to invoke a Lambda function. | [batch-ops-invoke-lambda.md](./batch-ops-invoke-lambda.md) |
| Replace access control list (ACL) | Using S3 Batch Operations to set object access control lists (ACLs) in Amazon S3. | [batch-ops-put-object-acl.md](./batch-ops-put-object-acl.md) |
| Replace all object tags (Batch Operations) | Replace the object tags on every object in a Batch Operations manifest; covered in the ACL page. | [batch-ops-put-object-acl.md](./batch-ops-put-object-acl.md) |
| Delete all object tags (Batch Operations) | Remove all object tag sets from every object in a Batch Operations manifest; covered in the ACL page. | [batch-ops-put-object-acl.md](./batch-ops-put-object-acl.md) |
| Restore objects with Batch Operations | Use Amazon S3 Batch Operations to restore archived objects in Amazon S3. | [batch-ops-initiate-restore-object.md](./batch-ops-initiate-restore-object.md) |
| Update object encryption | You can use Amazon S3 Batch Operations to perform large-scale batch operations on Amazon S3 objects. | [batch-ops-update-encryption.md](./batch-ops-update-encryption.md) |
| Creating a Batch Operations job to update object encryption | Create an Amazon S3 Batch Operations job to update object encryption. | [batch-ops-update.md](./batch-ops-update.md) |
| S3 Object Lock retention | Using S3 Batch Operations for retention dates. | [batch-ops-retention-date.md](./batch-ops-retention-date.md) |
| S3 Object Lock legal hold | Use S3 Batch Operations to place or remove a legal hold on many Amazon S3 objects at the same time. | [batch-ops-legal-hold.md](./batch-ops-legal-hold.md) |
| Managing S3 Batch Operations jobs | Amazon S3 provides a robust set of tools to help you manage your S3 Batch Operations jobs after you create them. | [batch-ops-managing-jobs.md](./batch-ops-managing-jobs.md) |
| Listing jobs | Retrieve a list of S3 Batch Operations jobs. | [batch-ops-list-jobs.md](./batch-ops-list-jobs.md) |
| Viewing job details | View details of your S3 Batch Operations jobs. | [batch-ops-job-details.md](./batch-ops-job-details.md) |
| Assigning job priority | Assign a numeric priority to your S3 Batch Operations jobs. | [batch-ops-job-priority.md](./batch-ops-job-priority.md) |
| Tracking job status and completion reports | With S3 Batch Operations, you can view and update job status, add notifications and logging, track job failures, and generate completion reports. | [batch-ops-job-status.md](./batch-ops-job-status.md) |
| Examples: Tracking an S3 Batch Operations job in Amazon EventBridge through AWS CloudTrail | Manage and view S3 Batch Operations events using Amazon EventBridge. | [batch-ops-examples-event-bridge-cloud-trail.md](./batch-ops-examples-event-bridge-cloud-trail.md) |
| Examples: S3 Batch Operations completion reports | Contains examples of S3 Batch Operations completion reports for jobs that have completed, failed, or been canceled. | [batch-ops-examples-reports.md](./batch-ops-examples-reports.md) |
| Controlling access and labeling jobs using tags | You can label and control access to your S3 Batch Operations jobs by adding tags. | [batch-ops-job-tags.md](./batch-ops-job-tags.md) |
| Creating a Batch Operations job with job tags used for labeling | Create an Amazon S3 Batch Operations job with job tags used for labeling. | [batch-ops-tags-create.md](./batch-ops-tags-create.md) |
| Deleting the tags from an S3 Batch Operations job | Delete the tags from an Amazon S3 Batch Operations job. | [delete-job-tags.md](./delete-job-tags.md) |
| Adding job tags to an existing Batch Operations job | Add job tags to an existing Amazon S3 Batch Operations job. | [put-job-tags.md](./put-job-tags.md) |
| Getting the tags of a S3 Batch Operations job | Retrieve the tags of an Amazon S3 Batch Operations job. | [get-job-tags.md](./get-job-tags.md) |
| Controlling permissions for Batch Operations using job tags | Examples of using job tags in policies to control access to your S3 Batch Operations jobs. | [batch-ops-job-tags-examples.md](./batch-ops-job-tags-examples.md) |
| Enabling S3 Object Lock using S3 Batch Operations | Enable Amazon S3 Object Lock by using S3 Batch Operations. | [batch-ops-object-lock.md](./batch-ops-object-lock.md) |
| Setting Object Lock retention using Batch Operations | Set Amazon Object Lock retention by using Batch Operations. | [batch-ops-object-lock-retention.md](./batch-ops-object-lock-retention.md) |
| Using S3 Batch Operations with S3 Object Lock retention compliance mode | Use Amazon S3 Batch Operations to set S3 Object Lock retention compliance mode. | [batch-ops-compliance-mode.md](./batch-ops-compliance-mode.md) |
| Use S3 Batch Operations with S3 Object Lock retention governance mode | Use Amazon S3 Batch Operations to apply S3 Object Lock retention governance mode. | [batch-ops-governance-mode.md](./batch-ops-governance-mode.md) |
| Using S3 Batch Operations to turn off S3 Object Lock legal holds | Use Amazon S3 Batch Operations to turn off S3 Object Lock legal holds. | [batch-ops-legal-hold-off.md](./batch-ops-legal-hold-off.md) |
| Troubleshooting S3 Batch Operations | This section provides troubleshooting guidance for common issues with Amazon S3 Batch Operations. | [troubleshooting-batch-operations.md](./troubleshooting-batch-operations.md) |
| Querying data in place with Amazon S3 Select | With Amazon S3 Select, you can use structured query language (SQL) statements to filter the contents of an Amazon S3 object and retrieve only the subset of data that you need. | [selecting-content-from-objects.md](./selecting-content-from-objects.md) |
| Examples of using Amazon S3 Select on an object | You can use S3 Select to select content from one object by using the Amazon S3 console, the REST API, and the AWS SDKs. | [using-select.md](./using-select.md) |
| SELECT command | Overview of the SELECT SQL command supported by Amazon S3 Select. | [s3-select-sql-reference-select.md](./s3-select-sql-reference-select.md) |
| Data types | Overview of the data types supported by Amazon S3 Select. | [s3-select-sql-reference-data-types.md](./s3-select-sql-reference-data-types.md) |
| Operators | Overview of the operators supported by Amazon S3 Select. | [s3-select-sql-reference-operators.md](./s3-select-sql-reference-operators.md) |
| Reserved keywords | The following is the list of reserved keywords for Amazon S3 Select. | [s3-select-sql-reference-keyword-list.md](./s3-select-sql-reference-keyword-list.md) |
| Aggregate functions | Amazon S3 Select supports the following aggregate functions. | [s3-select-sql-reference-aggregate.md](./s3-select-sql-reference-aggregate.md) |
| Conditional functions | Amazon S3 Select supports the following conditional functions. | [s3-select-sql-reference-conditional.md](./s3-select-sql-reference-conditional.md) |
| Conversion functions | Amazon S3 Select supports the following conversion function. | [s3-select-sql-reference-conversion.md](./s3-select-sql-reference-conversion.md) |
| Date functions | Amazon S3 Select supports the following date functions. | [s3-select-sql-reference-date.md](./s3-select-sql-reference-date.md) |
| String functions | Amazon S3 Select supports the following string functions. | [s3-select-sql-reference-string.md](./s3-select-sql-reference-string.md) |
