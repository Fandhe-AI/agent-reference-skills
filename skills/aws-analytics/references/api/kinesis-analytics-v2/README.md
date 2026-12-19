# Amazon Kinesis Analytics API (kinesis-analytics-v2)

| Name | Description | Path |
|---|---|---|
| `AddApplicationCloudWatchLoggingOption` | Adds an Amazon CloudWatch log stream to monitor application configuration errors. | [operations-1.md](operations-1.md#addapplicationcloudwatchloggingoption) |
| `AddApplicationInput` | Adds a streaming source to your SQL-based Kinesis Data Analytics application. | [operations-1.md](operations-1.md#addapplicationinput) |
| `AddApplicationInputProcessingConfiguration` | Adds an InputProcessingConfiguration to a SQL-based Kinesis Data Analytics application. | [operations-1.md](operations-1.md#addapplicationinputprocessingconfiguration) |
| `AddApplicationOutput` | Adds an external destination to your SQL-based Kinesis Data Analytics application. | [operations-1.md](operations-1.md#addapplicationoutput) |
| `AddApplicationReferenceDataSource` | Adds a reference data source to an existing SQL-based Kinesis Data Analytics application. | [operations-1.md](operations-1.md#addapplicationreferencedatasource) |
| `AddApplicationVpcConfiguration` | Adds a Virtual Private Cloud (VPC) configuration to the application. | [operations-1.md](operations-1.md#addapplicationvpcconfiguration) |
| `CreateApplication` | Creates a Managed Service for Apache Flink application. | [operations-1.md](operations-1.md#createapplication) |
| `CreateApplicationPresignedUrl` | Creates and returns a URL that you can use to connect to an application's extension. | [operations-1.md](operations-1.md#createapplicationpresignedurl) |
| `CreateApplicationSnapshot` | Creates a snapshot of the application's state data. | [operations-1.md](operations-1.md#createapplicationsnapshot) |
| `CreateSnapshot` | Creates an enhanced snapshot of the state data of a running Managed Service for Apache Flink application. | [operations-1.md](operations-1.md#createsnapshot) |
| `DeleteApplication` | Deletes the specified application. | [operations-1.md](operations-1.md#deleteapplication) |
| `DeleteApplicationCloudWatchLoggingOption` | Deletes an Amazon CloudWatch log stream from an SQL-based Kinesis Data Analytics application. | [operations-1.md](operations-1.md#deleteapplicationcloudwatchloggingoption) |
| `DeleteApplicationInputProcessingConfiguration` | Deletes an InputProcessingConfiguration from an input. | [operations-1.md](operations-1.md#deleteapplicationinputprocessingconfiguration) |
| `DeleteApplicationOutput` | Deletes the output destination configuration from your SQL-based Kinesis Data Analytics application's configuration. | [operations-1.md](operations-1.md#deleteapplicationoutput) |
| `DeleteApplicationReferenceDataSource` | Deletes a reference data source configuration from the specified SQL-based Kinesis Data Analytics application's ... | [operations-1.md](operations-1.md#deleteapplicationreferencedatasource) |
| `DeleteApplicationSnapshot` | Deletes a snapshot of application state. | [operations-1.md](operations-1.md#deleteapplicationsnapshot) |
| `DeleteApplicationVpcConfiguration` | Removes a VPC configuration from a Managed Service for Apache Flink application. | [operations-1.md](operations-1.md#deleteapplicationvpcconfiguration) |
| `DeleteSnapshot` | Deletes an enhanced snapshot. | [operations-1.md](operations-1.md#deletesnapshot) |
| `DescribeApplication` | Returns information about a specific Managed Service for Apache Flink application. | [operations-1.md](operations-1.md#describeapplication) |
| `DescribeApplicationOperation` | Provides a detailed description of a specified application operation. | [operations-1.md](operations-1.md#describeapplicationoperation) |
| `DescribeApplicationSnapshot` | Returns information about a snapshot of application state data. | [operations-1.md](operations-1.md#describeapplicationsnapshot) |
| `DescribeApplicationVersion` | Provides a detailed description of a specified version of the application. | [operations-1.md](operations-1.md#describeapplicationversion) |
| `DescribeSnapshot` | Returns information about an enhanced snapshot. | [operations-1.md](operations-1.md#describesnapshot) |
| `DescribeSnapshotOperation` | Provides a detailed description of a specified operation that was performed on an enhanced snapshot. | [operations-1.md](operations-1.md#describesnapshotoperation) |
| `DiscoverInputSchema` | Infers a schema for a SQL-based Kinesis Data Analytics application by evaluating sample records on the specified ... | [operations-1.md](operations-1.md#discoverinputschema) |
| `ExportSnapshot` | Exports the data of an enhanced snapshot to an Amazon S3 location. | [operations-1.md](operations-1.md#exportsnapshot) |
| `ImportSnapshot` | Imports an Apache Flink savepoint from an Amazon S3 location as an enhanced snapshot. | [operations-1.md](operations-1.md#importsnapshot) |
| `ListApplicationOperations` | Lists all the operations performed for the specified application such as UpdateApplication, StartApplication etc. | [operations-1.md](operations-1.md#listapplicationoperations) |
| `ListApplicationSnapshots` | Lists information about the current application snapshots. | [operations-1.md](operations-1.md#listapplicationsnapshots) |
| `ListApplicationVersions` | Lists all the versions for the specified application, including versions that were rolled back. | [operations-1.md](operations-1.md#listapplicationversions) |
| `ListApplications` | Returns a list of Managed Service for Apache Flink applications in your account. | [operations-1.md](operations-1.md#listapplications) |
| `ListSnapshotOperations` | Lists the operations that were performed on the specified enhanced snapshot, such as `CreateSnapshot`, ... | [operations-1.md](operations-1.md#listsnapshotoperations) |
| `ListSnapshots` | Lists the enhanced snapshots in your account. | [operations-1.md](operations-1.md#listsnapshots) |
| `ListTagsForResource` | Retrieves the list of key-value tags assigned to the application. | [operations-1.md](operations-1.md#listtagsforresource) |
| `RollbackApplication` | Reverts the application to the previous running version. | [operations-1.md](operations-1.md#rollbackapplication) |
| `StartApplication` | Starts the specified Managed Service for Apache Flink application. | [operations-1.md](operations-1.md#startapplication) |
| `StopApplication` | Stops the application from processing data. | [operations-1.md](operations-1.md#stopapplication) |
| `TagResource` | Adds one or more key-value tags to a Managed Service for Apache Flink application. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes one or more tags from a Managed Service for Apache Flink application. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateApplication` | Updates an existing Managed Service for Apache Flink application. | [operations-1.md](operations-1.md#updateapplication) |
| `UpdateApplicationMaintenanceConfiguration` | Updates the maintenance configuration of the Managed Service for Apache Flink application. | [operations-1.md](operations-1.md#updateapplicationmaintenanceconfiguration) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `kinesis-analytics-v2`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `kinesis-analytics-v2`. | [shapes-2.md](shapes-2.md) |
