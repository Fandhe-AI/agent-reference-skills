# OpenSearch Service Serverless API (opensearchserverless)

| Name | Description | Path |
|---|---|---|
| `BatchGetCollection` | Returns attributes for one or more collections, including the collection endpoint, the OpenSearch Dashboards endpoint, ... | [operations-1.md](operations-1.md#batchgetcollection) |
| `BatchGetCollectionGroup` | Returns attributes for one or more collection groups, including capacity limits and the number of collections in each ... | [operations-1.md](operations-1.md#batchgetcollectiongroup) |
| `BatchGetEffectiveLifecyclePolicy` | Returns a list of successful and failed retrievals for the OpenSearch Serverless indexes. | [operations-1.md](operations-1.md#batchgeteffectivelifecyclepolicy) |
| `BatchGetLifecyclePolicy` | Returns one or more configured OpenSearch Serverless lifecycle policies. | [operations-1.md](operations-1.md#batchgetlifecyclepolicy) |
| `BatchGetVpcEndpoint` | Returns attributes for one or more VPC endpoints associated with the current account. | [operations-1.md](operations-1.md#batchgetvpcendpoint) |
| `CancelIngestionJob` | Cancels an in-progress ingestion job. | [operations-1.md](operations-1.md#cancelingestionjob) |
| `CreateAccessPolicy` | Creates a data access policy for OpenSearch Serverless. | [operations-1.md](operations-1.md#createaccesspolicy) |
| `CreateCollection` | Creates a new OpenSearch Serverless collection. | [operations-1.md](operations-1.md#createcollection) |
| `CreateCollectionGroup` | Creates a collection group within OpenSearch Serverless. | [operations-1.md](operations-1.md#createcollectiongroup) |
| `CreateIndex` | Creates an index within an OpenSearch Serverless collection. | [operations-1.md](operations-1.md#createindex) |
| `CreateIngestionJob` | Creates an ingestion job that performs a one-time bulk ingestion of data from an Amazon S3 bucket into an index in an ... | [operations-1.md](operations-1.md#createingestionjob) |
| `CreateIngestionStream` | Creates an ingestion stream that continuously ingests data from an Amazon S3 bucket into an index in an OpenSearch ... | [operations-1.md](operations-1.md#createingestionstream) |
| `CreateLifecyclePolicy` | Creates a lifecyle policy to be applied to OpenSearch Serverless indexes. | [operations-1.md](operations-1.md#createlifecyclepolicy) |
| `CreateSecurityConfig` | Specifies a security configuration for OpenSearch Serverless. | [operations-1.md](operations-1.md#createsecurityconfig) |
| `CreateSecurityPolicy` | Creates a security policy to be used by one or more OpenSearch Serverless collections. | [operations-1.md](operations-1.md#createsecuritypolicy) |
| `CreateVpcEndpoint` | Creates an OpenSearch Serverless-managed interface VPC endpoint. | [operations-1.md](operations-1.md#createvpcendpoint) |
| `DeleteAccessPolicy` | Deletes an OpenSearch Serverless access policy. | [operations-1.md](operations-1.md#deleteaccesspolicy) |
| `DeleteCollection` | Deletes an OpenSearch Serverless collection. | [operations-1.md](operations-1.md#deletecollection) |
| `DeleteCollectionGroup` | Deletes a collection group. | [operations-1.md](operations-1.md#deletecollectiongroup) |
| `DeleteIndex` | Deletes an index from an OpenSearch Serverless collection. | [operations-1.md](operations-1.md#deleteindex) |
| `DeleteIngestionStream` | Deletes an ingestion stream. | [operations-1.md](operations-1.md#deleteingestionstream) |
| `DeleteLifecyclePolicy` | Deletes an OpenSearch Serverless lifecycle policy. | [operations-1.md](operations-1.md#deletelifecyclepolicy) |
| `DeleteSecurityConfig` | Deletes a security configuration for OpenSearch Serverless. | [operations-1.md](operations-1.md#deletesecurityconfig) |
| `DeleteSecurityPolicy` | Deletes an OpenSearch Serverless security policy. | [operations-1.md](operations-1.md#deletesecuritypolicy) |
| `DeleteVpcEndpoint` | Deletes an OpenSearch Serverless-managed interface endpoint. | [operations-1.md](operations-1.md#deletevpcendpoint) |
| `GetAccessPolicy` | Returns an OpenSearch Serverless access policy. | [operations-1.md](operations-1.md#getaccesspolicy) |
| `GetAccountSettings` | Returns account-level settings related to OpenSearch Serverless. | [operations-1.md](operations-1.md#getaccountsettings) |
| `GetIndex` | Retrieves information about an index in an OpenSearch Serverless collection, including its schema definition. | [operations-1.md](operations-1.md#getindex) |
| `GetIngestionJob` | Returns information about an ingestion job, including its configuration, status, and processing state. | [operations-1.md](operations-1.md#getingestionjob) |
| `GetIngestionStream` | Returns information about an ingestion stream, including its configuration, status, and processing state. | [operations-1.md](operations-1.md#getingestionstream) |
| `GetPoliciesStats` | Returns statistical information about your OpenSearch Serverless access policies, security configurations, and security ... | [operations-1.md](operations-1.md#getpoliciesstats) |
| `GetSecurityConfig` | Returns information about an OpenSearch Serverless security configuration. | [operations-1.md](operations-1.md#getsecurityconfig) |
| `GetSecurityPolicy` | Returns information about a configured OpenSearch Serverless security policy. | [operations-1.md](operations-1.md#getsecuritypolicy) |
| `ListAccessPolicies` | Returns information about a list of OpenSearch Serverless access policies. | [operations-1.md](operations-1.md#listaccesspolicies) |
| `ListCollectionGroups` | Returns a list of collection groups. | [operations-1.md](operations-1.md#listcollectiongroups) |
| `ListCollections` | Lists all OpenSearch Serverless collections. | [operations-1.md](operations-1.md#listcollections) |
| `ListIngestionJobs` | Returns a list of ingestion jobs in a collection. | [operations-1.md](operations-1.md#listingestionjobs) |
| `ListIngestionStreams` | Returns a list of ingestion streams in a collection. | [operations-1.md](operations-1.md#listingestionstreams) |
| `ListLifecyclePolicies` | Returns a list of OpenSearch Serverless lifecycle policies. | [operations-1.md](operations-1.md#listlifecyclepolicies) |
| `ListSecurityConfigs` | Returns information about configured OpenSearch Serverless security configurations. | [operations-1.md](operations-1.md#listsecurityconfigs) |
| `ListSecurityPolicies` | Returns information about configured OpenSearch Serverless security policies. | [operations-1.md](operations-1.md#listsecuritypolicies) |
| `ListTagsForResource` | Returns the tags for an OpenSearch Serverless resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListVpcEndpoints` | Returns the OpenSearch Serverless-managed interface VPC endpoints associated with the current account. | [operations-1.md](operations-1.md#listvpcendpoints) |
| `TagResource` | Associates tags with an OpenSearch Serverless resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes a tag or set of tags from an OpenSearch Serverless resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAccessPolicy` | Updates an OpenSearch Serverless access policy. | [operations-1.md](operations-1.md#updateaccesspolicy) |
| `UpdateAccountSettings` | Update the OpenSearch Serverless settings for the current Amazon Web Services account. | [operations-1.md](operations-1.md#updateaccountsettings) |
| `UpdateCollection` | Updates an OpenSearch Serverless collection. | [operations-1.md](operations-1.md#updatecollection) |
| `UpdateCollectionGroup` | Updates the description and capacity limits of a collection group. | [operations-1.md](operations-1.md#updatecollectiongroup) |
| `UpdateIndex` | Updates an existing index in an OpenSearch Serverless collection. | [operations-1.md](operations-1.md#updateindex) |
| `UpdateLifecyclePolicy` | Updates an OpenSearch Serverless access policy. | [operations-1.md](operations-1.md#updatelifecyclepolicy) |
| `UpdateSecurityConfig` | Updates a security configuration for OpenSearch Serverless. | [operations-1.md](operations-1.md#updatesecurityconfig) |
| `UpdateSecurityPolicy` | Updates an OpenSearch Serverless security policy. | [operations-1.md](operations-1.md#updatesecuritypolicy) |
| `UpdateVpcEndpoint` | Updates an OpenSearch Serverless-managed interface endpoint. | [operations-1.md](operations-1.md#updatevpcendpoint) |
| Data types | Structures, unions, enums and errors referenced by the operations of `opensearchserverless`. | [shapes-1.md](shapes-1.md) |
