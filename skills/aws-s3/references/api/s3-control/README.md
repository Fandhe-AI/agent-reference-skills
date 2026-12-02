# AWS S3 Control API (s3-control)

| Name | Description | Path |
|---|---|---|
| `AssociateAccessGrantsIdentityCenter` | Associate your S3 Access Grants instance with an Amazon Web Services IAM Identity Center instance. | [operations-1.md](operations-1.md#associateaccessgrantsidentitycenter) |
| `CreateAccessGrant` | Creates an access grant that gives a grantee access to your S3 data. | [operations-1.md](operations-1.md#createaccessgrant) |
| `CreateAccessGrantsInstance` | Creates an S3 Access Grants instance, which serves as a logical grouping for access grants. | [operations-1.md](operations-1.md#createaccessgrantsinstance) |
| `CreateAccessGrantsLocation` | The S3 data location that you would like to register in your S3 Access Grants instance. | [operations-1.md](operations-1.md#createaccessgrantslocation) |
| `CreateAccessPoint` | Creates an access point and associates it to a specified bucket. | [operations-1.md](operations-1.md#createaccesspoint) |
| `CreateAccessPointForObjectLambda` | Creates an Object Lambda Access Point. | [operations-1.md](operations-1.md#createaccesspointforobjectlambda) |
| `CreateBucket` | Creates a new Outposts bucket. | [operations-1.md](operations-1.md#createbucket) |
| `CreateJob` | This operation creates an S3 Batch Operations job. | [operations-1.md](operations-1.md#createjob) |
| `CreateMultiRegionAccessPoint` | Creates a Multi-Region Access Point and associates it with the specified buckets. | [operations-1.md](operations-1.md#createmultiregionaccesspoint) |
| `CreateStorageLensGroup` | Creates a new S3 Storage Lens group and associates it with the specified Amazon Web Services account ID. | [operations-1.md](operations-1.md#createstoragelensgroup) |
| `DeleteAccessGrant` | Deletes the access grant from the S3 Access Grants instance. | [operations-1.md](operations-1.md#deleteaccessgrant) |
| `DeleteAccessGrantsInstance` | Deletes your S3 Access Grants instance. | [operations-1.md](operations-1.md#deleteaccessgrantsinstance) |
| `DeleteAccessGrantsInstanceResourcePolicy` | Deletes the resource policy of the S3 Access Grants instance. | [operations-1.md](operations-1.md#deleteaccessgrantsinstanceresourcepolicy) |
| `DeleteAccessGrantsLocation` | Deregisters a location from your S3 Access Grants instance. | [operations-1.md](operations-1.md#deleteaccessgrantslocation) |
| `DeleteAccessPoint` | Deletes the specified access point. | [operations-1.md](operations-1.md#deleteaccesspoint) |
| `DeleteAccessPointForObjectLambda` | Deletes the specified Object Lambda Access Point. | [operations-1.md](operations-1.md#deleteaccesspointforobjectlambda) |
| `DeleteAccessPointPolicy` | Deletes the access point policy for the specified access point. | [operations-1.md](operations-1.md#deleteaccesspointpolicy) |
| `DeleteAccessPointPolicyForObjectLambda` | Removes the resource policy for an Object Lambda Access Point. | [operations-1.md](operations-1.md#deleteaccesspointpolicyforobjectlambda) |
| `DeleteAccessPointScope` | Deletes an existing access point scope for a directory bucket. | [operations-1.md](operations-1.md#deleteaccesspointscope) |
| `DeleteBucket` | Deletes the Amazon S3 on Outposts bucket. | [operations-1.md](operations-1.md#deletebucket) |
| `DeleteBucketLifecycleConfiguration` | Deletes the lifecycle configuration from the specified Outposts bucket. | [operations-1.md](operations-1.md#deletebucketlifecycleconfiguration) |
| `DeleteBucketPolicy` | This implementation of the DELETE action uses the policy subresource to delete the policy of a specified Amazon S3 on ... | [operations-1.md](operations-1.md#deletebucketpolicy) |
| `DeleteBucketReplication` | Deletes the replication configuration from the specified S3 on Outposts bucket. | [operations-1.md](operations-1.md#deletebucketreplication) |
| `DeleteBucketTagging` | Deletes the tags from the Outposts bucket. | [operations-1.md](operations-1.md#deletebuckettagging) |
| `DeleteJobTagging` | Removes the entire tag set from the specified S3 Batch Operations job. | [operations-1.md](operations-1.md#deletejobtagging) |
| `DeleteMultiRegionAccessPoint` | Deletes a Multi-Region Access Point. | [operations-1.md](operations-1.md#deletemultiregionaccesspoint) |
| `DeletePublicAccessBlock` | Removes the `PublicAccessBlock` configuration for an Amazon Web Services account. | [operations-1.md](operations-1.md#deletepublicaccessblock) |
| `DeleteStorageLensConfiguration` | Deletes the Amazon S3 Storage Lens configuration. | [operations-1.md](operations-1.md#deletestoragelensconfiguration) |
| `DeleteStorageLensConfigurationTagging` | Deletes the Amazon S3 Storage Lens configuration tags. | [operations-1.md](operations-1.md#deletestoragelensconfigurationtagging) |
| `DeleteStorageLensGroup` | Deletes an existing S3 Storage Lens group. | [operations-1.md](operations-1.md#deletestoragelensgroup) |
| `DescribeJob` | Retrieves the configuration parameters and status for a Batch Operations job. | [operations-1.md](operations-1.md#describejob) |
| `DescribeMultiRegionAccessPointOperation` | Retrieves the status of an asynchronous request to manage a Multi-Region Access Point. | [operations-1.md](operations-1.md#describemultiregionaccesspointoperation) |
| `DissociateAccessGrantsIdentityCenter` | Dissociates the Amazon Web Services IAM Identity Center instance from the S3 Access Grants instance. | [operations-1.md](operations-1.md#dissociateaccessgrantsidentitycenter) |
| `GetAccessGrant` | Get the details of an access grant from your S3 Access Grants instance. | [operations-1.md](operations-1.md#getaccessgrant) |
| `GetAccessGrantsInstance` | Retrieves the S3 Access Grants instance for a Region in your account. | [operations-1.md](operations-1.md#getaccessgrantsinstance) |
| `GetAccessGrantsInstanceForPrefix` | Retrieve the S3 Access Grants instance that contains a particular prefix. | [operations-1.md](operations-1.md#getaccessgrantsinstanceforprefix) |
| `GetAccessGrantsInstanceResourcePolicy` | Returns the resource policy of the S3 Access Grants instance. | [operations-1.md](operations-1.md#getaccessgrantsinstanceresourcepolicy) |
| `GetAccessGrantsLocation` | Retrieves the details of a particular location registered in your S3 Access Grants instance. | [operations-1.md](operations-1.md#getaccessgrantslocation) |
| `GetAccessPoint` | Returns configuration information about the specified access point. | [operations-1.md](operations-1.md#getaccesspoint) |
| `GetAccessPointConfigurationForObjectLambda` | Returns configuration for an Object Lambda Access Point. | [operations-1.md](operations-1.md#getaccesspointconfigurationforobjectlambda) |
| `GetAccessPointForObjectLambda` | Returns configuration information about the specified Object Lambda Access Point | [operations-1.md](operations-1.md#getaccesspointforobjectlambda) |
| `GetAccessPointPolicy` | Returns the access point policy associated with the specified access point. | [operations-1.md](operations-1.md#getaccesspointpolicy) |
| `GetAccessPointPolicyForObjectLambda` | Returns the resource policy for an Object Lambda Access Point. | [operations-1.md](operations-1.md#getaccesspointpolicyforobjectlambda) |
| `GetAccessPointPolicyStatus` | Indicates whether the specified access point currently has a policy that allows public access. | [operations-1.md](operations-1.md#getaccesspointpolicystatus) |
| `GetAccessPointPolicyStatusForObjectLambda` | Returns the status of the resource policy associated with an Object Lambda Access Point. | [operations-1.md](operations-1.md#getaccesspointpolicystatusforobjectlambda) |
| `GetAccessPointScope` | Returns the access point scope for a directory bucket. | [operations-1.md](operations-1.md#getaccesspointscope) |
| `GetBucket` | Gets an Amazon S3 on Outposts bucket. | [operations-1.md](operations-1.md#getbucket) |
| `GetBucketLifecycleConfiguration` | Returns the lifecycle configuration information set on the Outposts bucket. | [operations-1.md](operations-1.md#getbucketlifecycleconfiguration) |
| `GetBucketPolicy` | Returns the policy of a specified Outposts bucket. | [operations-1.md](operations-1.md#getbucketpolicy) |
| `GetBucketReplication` | Returns the replication configuration of an S3 on Outposts bucket. | [operations-1.md](operations-1.md#getbucketreplication) |
| `GetBucketTagging` | Returns the tag set associated with the Outposts bucket. | [operations-1.md](operations-1.md#getbuckettagging) |
| `GetBucketVersioning` | Returns the versioning state for an S3 on Outposts bucket. | [operations-1.md](operations-1.md#getbucketversioning) |
| `GetDataAccess` | Returns a temporary access credential from S3 Access Grants to the grantee or client application. | [operations-1.md](operations-1.md#getdataaccess) |
| `GetJobTagging` | Returns the tags on an S3 Batch Operations job. | [operations-1.md](operations-1.md#getjobtagging) |
| `GetMultiRegionAccessPoint` | Returns configuration information about the specified Multi-Region Access Point. | [operations-1.md](operations-1.md#getmultiregionaccesspoint) |
| `GetMultiRegionAccessPointPolicy` | Returns the access control policy of the specified Multi-Region Access Point. | [operations-1.md](operations-1.md#getmultiregionaccesspointpolicy) |
| `GetMultiRegionAccessPointPolicyStatus` | Indicates whether the specified Multi-Region Access Point has an access control policy that allows public access. | [operations-1.md](operations-1.md#getmultiregionaccesspointpolicystatus) |
| `GetMultiRegionAccessPointRoutes` | Returns the routing configuration for a Multi-Region Access Point, indicating which Regions are active or passive. | [operations-1.md](operations-1.md#getmultiregionaccesspointroutes) |
| `GetPublicAccessBlock` | Retrieves the `PublicAccessBlock` configuration for an Amazon Web Services account. | [operations-1.md](operations-1.md#getpublicaccessblock) |
| `GetStorageLensConfiguration` | Gets the Amazon S3 Storage Lens configuration. | [operations-1.md](operations-1.md#getstoragelensconfiguration) |
| `GetStorageLensConfigurationTagging` | Gets the tags of Amazon S3 Storage Lens configuration. | [operations-1.md](operations-1.md#getstoragelensconfigurationtagging) |
| `GetStorageLensGroup` | Retrieves the Storage Lens group configuration details. | [operations-1.md](operations-1.md#getstoragelensgroup) |
| `ListAccessGrants` | Returns the list of access grants in your S3 Access Grants instance. | [operations-1.md](operations-1.md#listaccessgrants) |
| `ListAccessGrantsInstances` | Returns a list of S3 Access Grants instances. | [operations-1.md](operations-1.md#listaccessgrantsinstances) |
| `ListAccessGrantsLocations` | Returns a list of the locations registered in your S3 Access Grants instance. | [operations-1.md](operations-1.md#listaccessgrantslocations) |
| `ListAccessPoints` | Returns a list of the access points. | [operations-1.md](operations-1.md#listaccesspoints) |
| `ListAccessPointsForDirectoryBuckets` | Returns a list of the access points that are owned by the Amazon Web Services account and that are associated with the ... | [operations-1.md](operations-1.md#listaccesspointsfordirectorybuckets) |
| `ListAccessPointsForObjectLambda` | Returns some or all (up to 1,000) access points associated with the Object Lambda Access Point per call. | [operations-2.md](operations-2.md#listaccesspointsforobjectlambda) |
| `ListCallerAccessGrants` | Use this API to list the access grants that grant the caller access to Amazon S3 data through S3 Access Grants. | [operations-2.md](operations-2.md#listcalleraccessgrants) |
| `ListJobs` | Lists current S3 Batch Operations jobs as well as the jobs that have ended within the last 90 days for the Amazon Web ... | [operations-2.md](operations-2.md#listjobs) |
| `ListMultiRegionAccessPoints` | Returns a list of the Multi-Region Access Points currently associated with the specified Amazon Web Services account. | [operations-2.md](operations-2.md#listmultiregionaccesspoints) |
| `ListRegionalBuckets` | Returns a list of all Outposts buckets in an Outpost that are owned by the authenticated sender of the request. | [operations-2.md](operations-2.md#listregionalbuckets) |
| `ListStorageLensConfigurations` | Gets a list of Amazon S3 Storage Lens configurations. | [operations-2.md](operations-2.md#liststoragelensconfigurations) |
| `ListStorageLensGroups` | Lists all the Storage Lens groups in the specified home Region. | [operations-2.md](operations-2.md#liststoragelensgroups) |
| `ListTagsForResource` | This operation allows you to list all of the tags for a specified resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `PutAccessGrantsInstanceResourcePolicy` | Updates the resource policy of the S3 Access Grants instance. | [operations-2.md](operations-2.md#putaccessgrantsinstanceresourcepolicy) |
| `PutAccessPointConfigurationForObjectLambda` | Replaces configuration for an Object Lambda Access Point. | [operations-2.md](operations-2.md#putaccesspointconfigurationforobjectlambda) |
| `PutAccessPointPolicy` | Associates an access policy with the specified access point. | [operations-2.md](operations-2.md#putaccesspointpolicy) |
| `PutAccessPointPolicyForObjectLambda` | Creates or replaces resource policy for an Object Lambda Access Point. | [operations-2.md](operations-2.md#putaccesspointpolicyforobjectlambda) |
| `PutAccessPointScope` | Creates or replaces the access point scope for a directory bucket. | [operations-2.md](operations-2.md#putaccesspointscope) |
| `PutBucketLifecycleConfiguration` | Creates a new lifecycle configuration for the S3 on Outposts bucket or replaces an existing lifecycle configuration. | [operations-2.md](operations-2.md#putbucketlifecycleconfiguration) |
| `PutBucketPolicy` | Applies an Amazon S3 bucket policy to an Outposts bucket. | [operations-2.md](operations-2.md#putbucketpolicy) |
| `PutBucketReplication` | Creates a replication configuration or replaces an existing one. | [operations-2.md](operations-2.md#putbucketreplication) |
| `PutBucketTagging` | Sets the tags for an S3 on Outposts bucket. | [operations-2.md](operations-2.md#putbuckettagging) |
| `PutBucketVersioning` | Sets the versioning state for an S3 on Outposts bucket. | [operations-2.md](operations-2.md#putbucketversioning) |
| `PutJobTagging` | Sets the supplied tag-set on an S3 Batch Operations job. | [operations-2.md](operations-2.md#putjobtagging) |
| `PutMultiRegionAccessPointPolicy` | Associates an access control policy with the specified Multi-Region Access Point. | [operations-2.md](operations-2.md#putmultiregionaccesspointpolicy) |
| `PutPublicAccessBlock` | Creates or modifies the `PublicAccessBlock` configuration for an Amazon Web Services account. | [operations-2.md](operations-2.md#putpublicaccessblock) |
| `PutStorageLensConfiguration` | Puts an Amazon S3 Storage Lens configuration. | [operations-2.md](operations-2.md#putstoragelensconfiguration) |
| `PutStorageLensConfigurationTagging` | Put or replace tags on an existing Amazon S3 Storage Lens configuration. | [operations-2.md](operations-2.md#putstoragelensconfigurationtagging) |
| `SubmitMultiRegionAccessPointRoutes` | Submits an updated route configuration for a Multi-Region Access Point. | [operations-2.md](operations-2.md#submitmultiregionaccesspointroutes) |
| `TagResource` | Creates a new user-defined tag or updates an existing tag. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | This operation removes the specified user-defined tags from an S3 resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAccessGrantsLocation` | Updates the IAM role of a registered location in your S3 Access Grants instance. | [operations-2.md](operations-2.md#updateaccessgrantslocation) |
| `UpdateJobPriority` | Updates an existing S3 Batch Operations job's priority. | [operations-2.md](operations-2.md#updatejobpriority) |
| `UpdateJobStatus` | Updates the status for the specified job. | [operations-2.md](operations-2.md#updatejobstatus) |
| `UpdateStorageLensGroup` | Updates the existing Storage Lens group. | [operations-2.md](operations-2.md#updatestoragelensgroup) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `s3-control`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `s3-control`. | [shapes-2.md](shapes-2.md) |
