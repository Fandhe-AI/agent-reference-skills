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
