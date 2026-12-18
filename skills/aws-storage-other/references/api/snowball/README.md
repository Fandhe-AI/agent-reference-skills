# Amazon Import/Export Snowball API (snowball)

| Name | Description | Path |
|---|---|---|
| `CancelCluster` | Cancels a cluster job. | [operations-1.md](operations-1.md#cancelcluster) |
| `CancelJob` | Cancels the specified job. | [operations-1.md](operations-1.md#canceljob) |
| `CreateAddress` | Creates an address for a Snow device to be shipped to. | [operations-1.md](operations-1.md#createaddress) |
| `CreateCluster` | Creates an empty cluster. | [operations-1.md](operations-1.md#createcluster) |
| `CreateJob` | Creates a job to import or export data between Amazon S3 and your on-premises data center. | [operations-1.md](operations-1.md#createjob) |
| `CreateLongTermPricing` | Creates a job with the long-term usage option for a device. | [operations-1.md](operations-1.md#createlongtermpricing) |
| `CreateReturnShippingLabel` | Creates a shipping label that will be used to return the Snow device to Amazon Web Services. | [operations-1.md](operations-1.md#createreturnshippinglabel) |
| `DescribeAddress` | Takes an `AddressId` and returns specific details about that address in the form of an `Address` object. | [operations-1.md](operations-1.md#describeaddress) |
| `DescribeAddresses` | Returns a specified number of `ADDRESS` objects. | [operations-1.md](operations-1.md#describeaddresses) |
| `DescribeCluster` | Returns information about a specific cluster including shipping information, cluster status, and other important ... | [operations-1.md](operations-1.md#describecluster) |
| `DescribeJob` | Returns information about a specific job including shipping information, job status, and other important metadata. | [operations-1.md](operations-1.md#describejob) |
| `DescribeReturnShippingLabel` | Information on the shipping label of a Snow device that is being returned to Amazon Web Services. | [operations-1.md](operations-1.md#describereturnshippinglabel) |
| `GetJobManifest` | Returns a link to an Amazon S3 presigned URL for the manifest file associated with the specified `JobId` value. | [operations-1.md](operations-1.md#getjobmanifest) |
| `GetJobUnlockCode` | Returns the `UnlockCode` code value for the specified job. | [operations-1.md](operations-1.md#getjobunlockcode) |
| `GetSnowballUsage` | Returns information about the Snow Family service limit for your account, and also the number of Snow devices your ... | [operations-1.md](operations-1.md#getsnowballusage) |
| `GetSoftwareUpdates` | Returns an Amazon S3 presigned URL for an update file associated with a specified `JobId`. | [operations-1.md](operations-1.md#getsoftwareupdates) |
| `ListClusterJobs` | Returns an array of `JobListEntry` objects of the specified length. | [operations-1.md](operations-1.md#listclusterjobs) |
| `ListClusters` | Returns an array of `ClusterListEntry` objects of the specified length. | [operations-1.md](operations-1.md#listclusters) |
| `ListCompatibleImages` | This action returns a list of the different Amazon EC2-compatible Amazon Machine Images (AMIs) that are owned by your ... | [operations-1.md](operations-1.md#listcompatibleimages) |
| `ListJobs` | Returns an array of `JobListEntry` objects of the specified length. | [operations-1.md](operations-1.md#listjobs) |
| `ListLongTermPricing` | Lists all long-term pricing types. | [operations-1.md](operations-1.md#listlongtermpricing) |
| `ListPickupLocations` | A list of locations from which the customer can choose to pickup a device. | [operations-1.md](operations-1.md#listpickuplocations) |
| `ListServiceVersions` | Lists all supported versions for Snow on-device services. | [operations-1.md](operations-1.md#listserviceversions) |
| `UpdateCluster` | While a cluster's `ClusterState` value is in the `AwaitingQuorum` state, you can update some of the information ... | [operations-1.md](operations-1.md#updatecluster) |
| `UpdateJob` | While a job's `JobState` value is `New`, you can update some of the information associated with a job. | [operations-1.md](operations-1.md#updatejob) |
| `UpdateJobShipmentState` | Updates the state when a shipment state changes to a different state. | [operations-1.md](operations-1.md#updatejobshipmentstate) |
| `UpdateLongTermPricing` | Updates the long-term pricing type. | [operations-1.md](operations-1.md#updatelongtermpricing) |
| Data types | Structures, unions, enums and errors referenced by the operations of `snowball`. | [shapes-1.md](shapes-1.md) |
