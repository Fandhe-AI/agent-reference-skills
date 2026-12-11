# Amazon Cognito Sync API (cognito-sync)

| Name | Description | Path |
|---|---|---|
| `BulkPublish` | Initiates a bulk publish of all existing datasets for an Identity Pool to the configured stream. | [operations-1.md](operations-1.md#bulkpublish) |
| `DeleteDataset` | Deletes the specific dataset. | [operations-1.md](operations-1.md#deletedataset) |
| `DescribeDataset` | Gets meta data about a dataset by identity and dataset name. | [operations-1.md](operations-1.md#describedataset) |
| `DescribeIdentityPoolUsage` | Gets usage details (for example, data storage) about a particular identity pool. | [operations-1.md](operations-1.md#describeidentitypoolusage) |
| `DescribeIdentityUsage` | Gets usage information for an identity, including number of datasets and data usage. | [operations-1.md](operations-1.md#describeidentityusage) |
| `GetBulkPublishDetails` | Get the status of the last BulkPublish operation for an identity pool. | [operations-1.md](operations-1.md#getbulkpublishdetails) |
| `GetCognitoEvents` | Gets the events and the corresponding Lambda functions associated with an identity pool. | [operations-1.md](operations-1.md#getcognitoevents) |
| `GetIdentityPoolConfiguration` | Gets the configuration settings of an identity pool. | [operations-1.md](operations-1.md#getidentitypoolconfiguration) |
| `ListDatasets` | Lists datasets for an identity. | [operations-1.md](operations-1.md#listdatasets) |
| `ListIdentityPoolUsage` | Gets a list of identity pools registered with Cognito. | [operations-1.md](operations-1.md#listidentitypoolusage) |
| `ListRecords` | Gets paginated records, optionally changed after a particular sync count for a dataset and identity. | [operations-1.md](operations-1.md#listrecords) |
| `RegisterDevice` | Registers a device to receive push sync notifications. | [operations-1.md](operations-1.md#registerdevice) |
| `SetCognitoEvents` | Sets the AWS Lambda function for a given event type for an identity pool. | [operations-1.md](operations-1.md#setcognitoevents) |
| `SetIdentityPoolConfiguration` | Sets the necessary configuration for push sync. | [operations-1.md](operations-1.md#setidentitypoolconfiguration) |
| `SubscribeToDataset` | Subscribes to receive notifications when a dataset is modified by another device. | [operations-1.md](operations-1.md#subscribetodataset) |
| `UnsubscribeFromDataset` | Unsubscribes from receiving notifications when a dataset is modified by another device. | [operations-1.md](operations-1.md#unsubscribefromdataset) |
| `UpdateRecords` | Posts updates to records and adds and deletes records for a dataset and user. | [operations-1.md](operations-1.md#updaterecords) |
| Data types | Structures, unions, enums and errors referenced by the operations of `cognito-sync`. | [shapes-1.md](shapes-1.md) |
