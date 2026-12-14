# AWS Cloud Map API (servicediscovery)

| Name | Description | Path |
|---|---|---|
| `CreateHttpNamespace` | Creates an HTTP namespace. | [operations-1.md](operations-1.md#createhttpnamespace) |
| `CreatePrivateDnsNamespace` | Creates a private namespace based on DNS, which is visible only inside a specified Amazon VPC. | [operations-1.md](operations-1.md#createprivatednsnamespace) |
| `CreatePublicDnsNamespace` | Creates a public namespace based on DNS, which is visible on the internet. | [operations-1.md](operations-1.md#createpublicdnsnamespace) |
| `CreateService` | Creates a service. | [operations-1.md](operations-1.md#createservice) |
| `DeleteNamespace` | Deletes a namespace from the current account. | [operations-1.md](operations-1.md#deletenamespace) |
| `DeleteService` | Deletes a specified service and all associated service attributes. | [operations-1.md](operations-1.md#deleteservice) |
| `DeleteServiceAttributes` | Deletes specific attributes associated with a service. | [operations-1.md](operations-1.md#deleteserviceattributes) |
| `DeregisterInstance` | Deletes the Amazon Route 53 DNS records and health check, if any, that Cloud Map created for the specified instance. | [operations-1.md](operations-1.md#deregisterinstance) |
| `DiscoverInstances` | Discovers registered instances for a specified namespace and service. | [operations-1.md](operations-1.md#discoverinstances) |
| `DiscoverInstancesRevision` | Discovers the increasing revision associated with an instance. | [operations-1.md](operations-1.md#discoverinstancesrevision) |
| `GetInstance` | Gets information about a specified instance. | [operations-1.md](operations-1.md#getinstance) |
| `GetInstancesHealthStatus` | Gets the current health status (`Healthy`, `Unhealthy`, or `Unknown`) of one or more instances that are associated with ... | [operations-1.md](operations-1.md#getinstanceshealthstatus) |
| `GetNamespace` | Gets information about a namespace. | [operations-1.md](operations-1.md#getnamespace) |
| `GetOperation` | Gets information about any operation that returns an operation ID in the response, such as a `CreateHttpNamespace` ... | [operations-1.md](operations-1.md#getoperation) |
| `GetService` | Gets the settings for a specified service. | [operations-1.md](operations-1.md#getservice) |
| `GetServiceAttributes` | Returns the attributes associated with a specified service. | [operations-1.md](operations-1.md#getserviceattributes) |
| `ListInstances` | Lists summary information about the instances that you registered by using a specified service. | [operations-1.md](operations-1.md#listinstances) |
| `ListNamespaces` | Lists summary information about the namespaces that were created by the current Amazon Web Services account and shared ... | [operations-1.md](operations-1.md#listnamespaces) |
| `ListOperations` | Lists operations that match the criteria that you specify. | [operations-1.md](operations-1.md#listoperations) |
| `ListServices` | Lists summary information for all the services that are associated with one or more namespaces. | [operations-1.md](operations-1.md#listservices) |
| `ListTagsForResource` | Lists tags for the specified resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `RegisterInstance` | Creates or updates one or more records and, optionally, creates a health check based on the settings in a specified ... | [operations-1.md](operations-1.md#registerinstance) |
| `TagResource` | Adds one or more tags to the specified resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes one or more tags from the specified resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateHttpNamespace` | Updates an HTTP namespace. | [operations-2.md](operations-2.md#updatehttpnamespace) |
| `UpdateInstanceCustomHealthStatus` | Submits a request to change the health status of a custom health check to healthy or unhealthy. | [operations-2.md](operations-2.md#updateinstancecustomhealthstatus) |
| `UpdatePrivateDnsNamespace` | Updates a private DNS namespace. | [operations-2.md](operations-2.md#updateprivatednsnamespace) |
| `UpdatePublicDnsNamespace` | Updates a public DNS namespace. | [operations-2.md](operations-2.md#updatepublicdnsnamespace) |
| `UpdateService` | When you update settings for a service, Cloud Map also updates the corresponding settings in all the records and health ... | [operations-2.md](operations-2.md#updateservice) |
| `UpdateServiceAttributes` | Submits a request to update a specified service to add service-level attributes. | [operations-2.md](operations-2.md#updateserviceattributes) |
| Data types | Structures, unions, enums and errors referenced by the operations of `servicediscovery`. | [shapes-1.md](shapes-1.md) |
