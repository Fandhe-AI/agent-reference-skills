---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/servicediscovery/service/2017-03-14/servicediscovery-2017-03-14.json
---

# AWS Cloud Map operations (servicediscovery) (part 1/2)

## Signature / Usage

Operations of `servicediscovery` (sdkId `ServiceDiscovery`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateHttpNamespace`

- Creates an HTTP namespace. Service instances registered using an HTTP namespace can be discovered using a `DiscoverInstances` request but can't be discovered using DNS.<br>For the current quota on the number of namespaces that you can create using the same Amazon Web Services account, see [Cloud Map quotas](https://docs.aws.amazon.com/cloud-map/latest/dg/cloud-map-limits.html) in the Cloud Map Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.CreateHttpNamespace`
- CLI: `aws servicediscovery create-http-namespace`
- boto3: `create_http_namespace` (client `servicediscovery`)
- IAM actions: `servicediscovery:CreateHttpNamespace`, `servicediscovery:TagResource`

Request (`CreateHttpNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..1024; pattern `^(?!arn:)[!-~]{1,1024}$` | The name that you want to assign to this namespace. |
| `CreatorRequestId` | string | no | length 0..64 | A unique string that identifies the request and that allows failed `CreateHttpNamespace` requests to be retried without the risk of running the operation twice. `CreatorRequestId` can be any unique string (for example, a date/time stamp). |
| `Description` | string | no | length 0..1024 | A description for the namespace. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags to add to the namespace. Each tag consists of a key and an optional value that you define. Tags keys can be up to 128 characters in length, and tag values can be up to 256 characters in length. |

Response (`CreateHttpNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | A value that you can use to determine whether the request completed successfully. To get the status of the operation, see [GetOperation](https://docs.aws.amazon.com/cloud-map/latest/api/API_GetOperation.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`NamespaceAlreadyExists`](shapes-1.md#namespacealreadyexists), [`ResourceLimitExceeded`](shapes-1.md#resourcelimitexceeded), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

Example from the model (`smithy.api#examples` of `CreateHttpNamespace`, lines 119-130 of the model file, verbatim): CreateHttpNamespace example

```json
          {
            "title": "CreateHttpNamespace example",
            "documentation": "This example creates an HTTP namespace.",
            "input": {
              "CreatorRequestId": "example-creator-request-id-0001",
              "Name": "example-http.com",
              "Description": "Example.com AWS Cloud Map HTTP Namespace"
            },
            "output": {
              "OperationId": "httpvoqozuhfet5kzxoxg-a-response-example"
            }
          }
```

### `CreatePrivateDnsNamespace`

- Creates a private namespace based on DNS, which is visible only inside a specified Amazon VPC. The namespace defines your service naming scheme. For example, if you name your namespace `example.com` and name your service `backend`, the resulting DNS name for the service is `backend.example.com`. Service instances that are registered using a private DNS namespace can be discovered using either a `DiscoverInstances` request or using DNS. For the current quota on the number of namespaces that you can create using the same Amazon Web Services account, see [Cloud Map quotas](https://docs.aws.amazon.com/cloud-map/latest/dg/cloud-map-limits.html) in the Cloud Map Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.CreatePrivateDnsNamespace`
- CLI: `aws servicediscovery create-private-dns-namespace`
- boto3: `create_private_dns_namespace` (client `servicediscovery`)
- IAM actions: `servicediscovery:CreatePrivateDnsNamespace`, `servicediscovery:TagResource`

Request (`CreatePrivateDnsNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..253; pattern `^(?!arn:)[!-~]{1,253}$` | The name that you want to assign to this namespace. When you create a private DNS namespace, Cloud Map automatically creates an Amazon Route 53 private hosted zone that has the same name as the namespace. |
| `CreatorRequestId` | string | no | length 0..64 | A unique string that identifies the request and that allows failed `CreatePrivateDnsNamespace` requests to be retried without the risk of running the operation twice. `CreatorRequestId` can be any unique string (for example, a date/timestamp). |
| `Description` | string | no | length 0..1024 | A description for the namespace. |
| `Vpc` | string | yes | length 0..64 | The ID of the Amazon VPC that you want to associate the namespace with. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags to add to the namespace. Each tag consists of a key and an optional value that you define. Tags keys can be up to 128 characters in length, and tag values can be up to 256 characters in length. |
| `Properties` | [PrivateDnsNamespaceProperties](shapes-1.md#privatednsnamespaceproperties) | no |  | Properties for the private DNS namespace. |

Response (`CreatePrivateDnsNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | A value that you can use to determine whether the request completed successfully. To get the status of the operation, see [GetOperation](https://docs.aws.amazon.com/cloud-map/latest/api/API_GetOperation.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`NamespaceAlreadyExists`](shapes-1.md#namespacealreadyexists), [`ResourceLimitExceeded`](shapes-1.md#resourcelimitexceeded), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

Example from the model (`smithy.api#examples` of `CreatePrivateDnsNamespace`, lines 210-221 of the model file, verbatim): Example: Create private DNS namespace

```json
          {
            "title": "Example: Create private DNS namespace",
            "documentation": "Example: Create private DNS namespace",
            "input": {
              "Name": "example.com",
              "Vpc": "vpc-1c56417b",
              "CreatorRequestId": "eedd6892-50f3-41b2-8af9-611d6e1d1a8c"
            },
            "output": {
              "OperationId": "gv4g5meo7ndmeh4fqskygvk23d2fijwa-k9302yzd"
            }
          }
```

### `CreatePublicDnsNamespace`

- Creates a public namespace based on DNS, which is visible on the internet. The namespace defines your service naming scheme. For example, if you name your namespace `example.com` and name your service `backend`, the resulting DNS name for the service is `backend.example.com`. You can discover instances that were registered with a public DNS namespace by using either a `DiscoverInstances` request or using DNS. For the current quota on the number of namespaces that you can create using the same Amazon Web Services account, see [Cloud Map quotas](https://docs.aws.amazon.com/cloud-map/latest/dg/cloud-map-limits.html) in the Cloud Map Developer Guide.<br>Important:<br>The `CreatePublicDnsNamespace` API operation is not supported in the Amazon Web Services GovCloud (US) Regions.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.CreatePublicDnsNamespace`
- CLI: `aws servicediscovery create-public-dns-namespace`
- boto3: `create_public_dns_namespace` (client `servicediscovery`)
- IAM actions: `servicediscovery:CreatePublicDnsNamespace`, `servicediscovery:TagResource`

Request (`CreatePublicDnsNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..253; pattern `^([a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?$` | The name that you want to assign to this namespace.<br>Note:<br>Do not include sensitive information in the name. The name is publicly available using DNS queries. |
| `CreatorRequestId` | string | no | length 0..64 | A unique string that identifies the request and that allows failed `CreatePublicDnsNamespace` requests to be retried without the risk of running the operation twice. `CreatorRequestId` can be any unique string (for example, a date/timestamp). |
| `Description` | string | no | length 0..1024 | A description for the namespace. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags to add to the namespace. Each tag consists of a key and an optional value that you define. Tags keys can be up to 128 characters in length, and tag values can be up to 256 characters in length. |
| `Properties` | [PublicDnsNamespaceProperties](shapes-1.md#publicdnsnamespaceproperties) | no |  | Properties for the public DNS namespace. |

Response (`CreatePublicDnsNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | A value that you can use to determine whether the request completed successfully. To get the status of the operation, see [GetOperation](https://docs.aws.amazon.com/cloud-map/latest/api/API_GetOperation.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`NamespaceAlreadyExists`](shapes-1.md#namespacealreadyexists), [`ResourceLimitExceeded`](shapes-1.md#resourcelimitexceeded), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

Example from the model (`smithy.api#examples` of `CreatePublicDnsNamespace`, lines 314-325 of the model file, verbatim): CreatePublicDnsNamespace example

```json
          {
            "title": "CreatePublicDnsNamespace example",
            "documentation": "This example creates a public namespace based on DNS.",
            "input": {
              "CreatorRequestId": "example-creator-request-id-0003",
              "Name": "example-public-dns.com",
              "Description": "Example.com AWS Cloud Map Public DNS Namespace"
            },
            "output": {
              "OperationId": "dns2voqozuhfet5kzxoxg-a-response-example"
            }
          }
```

### `CreateService`

- Creates a service. This action defines the configuration for the following entities:<br>- For public and private DNS namespaces, one of the following combinations of DNS records in Amazon Route 53:<br>- `A`<br>- `AAAA`<br>- `A` and `AAAA`<br>- `SRV`<br>- `CNAME`<br>- Optionally, a health check<br>After you create the service, you can submit a [RegisterInstance](https://docs.aws.amazon.com/cloud-map/latest/api/API_RegisterInstance.html) request, and Cloud Map uses the values in the configuration to create the specified entities.<br>For the current quota on the number of instances that you can register using the same namespace and using the same service, see [Cloud Map quotas](https://docs.aws.amazon.com/cloud-map/latest/dg/cloud-map-limits.html) in the Cloud Map Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.CreateService`
- CLI: `aws servicediscovery create-service`
- boto3: `create_service` (client `servicediscovery`)
- IAM actions: `servicediscovery:CreateService`, `servicediscovery:TagResource`

Request (`CreateServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^((?=^.{1,127}$)^([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9])(\.([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9]))*$)\|(^\.$)$` | The name that you want to assign to the service.<br>Note:<br>Do not include sensitive information in the name if the namespace is discoverable by public DNS queries.<br>If you want Cloud Map to create an `SRV` record when you register an instance and you're using a system that requires a specific `SRV` format, such as [HAProxy](http://www.haproxy.org/), specify the following for `Name`:<br>- Start the name with an underscore (\_), such as `_exampleservice`.<br>- End the name with .\_protocol, such as `._tcp`.<br>When you register an instance, Cloud Map creates an `SRV` record and assigns a name to the record by concatenating the service name and the namespace name (for example,<br>`_exampleservice._tcp.example.com`).<br>Note:<br>For services that are accessible by DNS queries, you can't create multiple services with names that differ only by case (such as EXAMPLE and example). Otherwise, these services have the same DNS name and can't be distinguished. However, if you use a namespace that's only accessible by API calls, then you can create services that with names that differ only by case. |
| `NamespaceId` | string | no | length 0..255 | The ID or Amazon Resource Name (ARN) of the namespace that you want to use to create the service. For namespaces shared with your Amazon Web Services account, specify the namespace ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `CreatorRequestId` | string | no | length 0..64 | A unique string that identifies the request and that allows failed `CreateService` requests to be retried without the risk of running the operation twice. `CreatorRequestId` can be any unique string (for example, a date/timestamp). |
| `Description` | string | no | length 0..1024 | A description for the service. |
| `DnsConfig` | [DnsConfig](shapes-1.md#dnsconfig) | no |  | A complex type that contains information about the Amazon Route 53 records that you want Cloud Map to create when you register an instance. |
| `HealthCheckConfig` | [HealthCheckConfig](shapes-1.md#healthcheckconfig) | no |  | Public DNS and HTTP namespaces only. A complex type that contains settings for an optional Route 53 health check. If you specify settings for a health check, Cloud Map associates the health check with all the Route 53 DNS records that you specify in `DnsConfig`.<br>Important:<br>If you specify a health check configuration, you can specify either `HealthCheckCustomConfig` or `HealthCheckConfig` but not both.<br>For information about the charges for health checks, see [Cloud Map Pricing](http://aws.amazon.com/cloud-map/pricing/). |
| `HealthCheckCustomConfig` | [HealthCheckCustomConfig](shapes-1.md#healthcheckcustomconfig) | no |  | A complex type that contains information about an optional custom health check.<br>Important:<br>If you specify a health check configuration, you can specify either `HealthCheckCustomConfig` or `HealthCheckConfig` but not both.<br>You can't add, update, or delete a `HealthCheckCustomConfig` configuration from an existing service. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags to add to the service. Each tag consists of a key and an optional value that you define. Tags keys can be up to 128 characters in length, and tag values can be up to 256 characters in length. |
| `Type` | [ServiceTypeOption](shapes-1.md#servicetypeoption) | no |  | If present, specifies that the service instances are only discoverable using the `DiscoverInstances` API operation. No DNS records is registered for the service instances. The only valid value is `HTTP`. |

Response (`CreateServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Service` | [Service](shapes-1.md#service) |  | A complex type that contains information about the new service. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NamespaceNotFound`](shapes-1.md#namespacenotfound), [`ResourceLimitExceeded`](shapes-1.md#resourcelimitexceeded), [`ServiceAlreadyExists`](shapes-1.md#servicealreadyexists), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

Example from the model (`smithy.api#examples` of `CreateService`, lines 411-453 of the model file, verbatim): Example: Create service

```json
          {
            "title": "Example: Create service",
            "documentation": "Example: Create service",
            "input": {
              "Name": "myservice",
              "NamespaceId": "ns-ylexjili4cdxy3xm",
              "DnsConfig": {
                "NamespaceId": "ns-ylexjili4cdxy3xm",
                "RoutingPolicy": "MULTIVALUE",
                "DnsRecords": [
                  {
                    "Type": "A",
                    "TTL": 60
                  }
                ]
              },
              "CreatorRequestId": "567c1193-6b00-4308-bd57-ad38a8822d25"
            },
            "output": {
              "Service": {
                "Arn": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-p5zdwlg5uvvzjita",
                "CreateDate": 1587081768.334,
                "CreatorRequestId": "567c1193-6b00-4308-bd57-ad38a8822d25",
                "CreatedByAccount": "123456789012",
                "DnsConfig": {
                  "DnsRecords": [
                    {
                      "TTL": 60,
                      "Type": "A"
                    }
                  ],
                  "NamespaceId": "ns-ylexjili4cdxy3xm",
                  "RoutingPolicy": "MULTIVALUE"
                },
                "Id": "srv-p5zdwlg5uvvzjita",
                "InstanceCount": 0,
                "Name": "myservice",
                "NamespaceId": "ns-ylexjili4cdxy3xm",
                "ResourceOwner": "123456789012",
                "Type": "DNS_HTTP"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateService`, lines 454-496 of the model file, verbatim): Create service using namespace ARN

```json
          {
            "title": "Create service using namespace ARN",
            "documentation": "Namespace sharee creates a service using a namespace ARN instead of namespace ID, useful when working with shared namespaces.",
            "input": {
              "Name": "example-service",
              "NamespaceId": "arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-abcd1234xmpl5678",
              "Description": "Example service using namespace ARN",
              "DnsConfig": {
                "DnsRecords": [
                  {
                    "Type": "A",
                    "TTL": 300
                  }
                ],
                "RoutingPolicy": "MULTIVALUE"
              }
            },
            "output": {
              "Service": {
                "Id": "srv-abcd1234xmpl5678",
                "Arn": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678",
                "ResourceOwner": "123456789012",
                "Name": "example-service",
                "NamespaceId": "ns-abcd1234xmpl5678",
                "Description": "Example service using namespace ARN",
                "InstanceCount": 0,
                "DnsConfig": {
                  "NamespaceId": "ns-abcd1234xmpl5678",
                  "RoutingPolicy": "MULTIVALUE",
                  "DnsRecords": [
                    {
                      "Type": "A",
                      "TTL": 300
                    }
                  ]
                },
                "Type": "DNS_HTTP",
                "CreateDate": 1705161600.0,
                "CreatorRequestId": "abcd1234-xmpl-5678-9012-abcd1234xmpl",
                "CreatedByAccount": "111122223333"
              }
            }
          }
```

### `DeleteNamespace`

- Deletes a namespace from the current account. If the namespace still contains one or more services, the request fails.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.DeleteNamespace`
- CLI: `aws servicediscovery delete-namespace`
- boto3: `delete_namespace` (client `servicediscovery`)
- IAM actions: `servicediscovery:DeleteNamespace`

Request (`DeleteNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the namespace that you want to delete. |

Response (`DeleteNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | A value that you can use to determine whether the request completed successfully. To get the status of the operation, see [GetOperation](https://docs.aws.amazon.com/cloud-map/latest/api/API_GetOperation.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`NamespaceNotFound`](shapes-1.md#namespacenotfound), [`ResourceInUse`](shapes-1.md#resourceinuse)

Example from the model (`smithy.api#examples` of `DeleteNamespace`, lines 633-642 of the model file, verbatim): Example: Delete namespace

```json
          {
            "title": "Example: Delete namespace",
            "documentation": "Example: Delete namespace",
            "input": {
              "Id": "ns-ylexjili4cdxy3xm"
            },
            "output": {
              "OperationId": "abcd1234-xmpl-5678-9012-abcd1234xmplabcd"
            }
          },
```

Example from the model (`smithy.api#examples` of `DeleteNamespace`, lines 643-652 of the model file, verbatim): Delete namespace using namespace ARN

```json
          {
            "title": "Delete namespace using namespace ARN",
            "documentation": "Deletes a namespace using a namespace ARN instead of namespace ID, useful when working with shared namespaces.",
            "input": {
              "Id": "arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-abcd1234xmpl5678"
            },
            "output": {
              "OperationId": "abcd1234-xmpl-5678-9012-abcd1234xmplabcd"
            }
          }
```

### `DeleteService`

- Deletes a specified service and all associated service attributes. If the service still contains one or more registered instances, the request fails.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.DeleteService`
- CLI: `aws servicediscovery delete-service`
- boto3: `delete_service` (client `servicediscovery`)
- IAM actions: `servicediscovery:DeleteService`

Request (`DeleteServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service that you want to delete. If the namespace associated with the service is shared with your Amazon Web Services account, specify the service ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html). |

Response (`DeleteServiceResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`ResourceInUse`](shapes-1.md#resourceinuse), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `DeleteService`, lines 707-714 of the model file, verbatim): Example: Delete service

```json
          {
            "title": "Example: Delete service",
            "documentation": "Example: Delete service",
            "input": {
              "Id": "srv-p5zdwlg5uvvzjita"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `DeleteService`, lines 715-722 of the model file, verbatim): Delete service using service ARN

```json
          {
            "title": "Delete service using service ARN",
            "documentation": "Deletes a service using a service ARN instead of service ID, useful when working with shared namespaces.",
            "input": {
              "Id": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678"
            },
            "output": {}
          }
```

### `DeleteServiceAttributes`

- Deletes specific attributes associated with a service.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.DeleteServiceAttributes`
- CLI: `aws servicediscovery delete-service-attributes`
- boto3: `delete_service_attributes` (client `servicediscovery`)
- IAM actions: `servicediscovery:DeleteServiceAttributes`

Request (`DeleteServiceAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceId` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service from which the attributes will be deleted. For services created in a namespace shared with your Amazon Web Services account, specify the service ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `Attributes` | list<string> | yes | length 1..30 | A list of keys corresponding to each attribute that you want to delete. |

Response (`DeleteServiceAttributesResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `DeleteServiceAttributes`, lines 745-755 of the model file, verbatim): DeleteServiceAttributes example

```json
          {
            "title": "DeleteServiceAttributes example",
            "documentation": "Example: Delete service attribute by providing attribute key and service ID",
            "input": {
              "Attributes": [
                "port"
              ],
              "ServiceId": "srv-e4anhexample0004"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `DeleteServiceAttributes`, lines 756-766 of the model file, verbatim): Delete service attributes using service ARN

```json
          {
            "title": "Delete service attributes using service ARN",
            "documentation": "Deletes service attributes using a service ARN instead of service ID, useful for cross-account scenarios or when working with shared namespaces.",
            "input": {
              "ServiceId": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678",
              "Attributes": [
                "Port"
              ]
            },
            "output": {}
          }
```

### `DeregisterInstance`

- Deletes the Amazon Route 53 DNS records and health check, if any, that Cloud Map created for the specified instance.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.DeregisterInstance`
- CLI: `aws servicediscovery deregister-instance`
- boto3: `deregister_instance` (client `servicediscovery`)
- IAM actions: `servicediscovery:DeregisterInstance`

Request (`DeregisterInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceId` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service that the instance is associated with. If the namespace associated with the service is shared with your account, specify the service ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `InstanceId` | string | yes | length 0..64 | The value that you specified for `Id` in the [RegisterInstance](https://docs.aws.amazon.com/cloud-map/latest/api/API_RegisterInstance.html) request. |

Response (`DeregisterInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | A value that you can use to determine whether the request completed successfully. To get the status of the operation, see [GetOperation](https://docs.aws.amazon.com/cloud-map/latest/api/API_GetOperation.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InstanceNotFound`](shapes-1.md#instancenotfound), [`InvalidInput`](shapes-1.md#invalidinput), [`ResourceInUse`](shapes-1.md#resourceinuse), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `DeregisterInstance`, lines 849-859 of the model file, verbatim): Example: Deregister a service instance

```json
          {
            "title": "Example: Deregister a service instance",
            "documentation": "Example: Deregister a service instance",
            "input": {
              "ServiceId": "srv-p5zdwlg5uvvzjita",
              "InstanceId": "myservice-53"
            },
            "output": {
              "OperationId": "4yejorelbukcjzpnr6tlmrghsjwpngf4-k98rnaiq"
            }
          },
```

Example from the model (`smithy.api#examples` of `DeregisterInstance`, lines 860-870 of the model file, verbatim): Deregister instance using service ARN

```json
          {
            "title": "Deregister instance using service ARN",
            "documentation": "Deregisters an instance using a service ARN instead of service ID, useful when working with shared namespaces.",
            "input": {
              "InstanceId": "i-abcd1234xmpl5678",
              "ServiceId": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678"
            },
            "output": {
              "OperationId": "abcd1234-xmpl-5678-9012-abcd1234xmpl"
            }
          }
```

### `DiscoverInstances`

- Discovers registered instances for a specified namespace and service. You can use `DiscoverInstances` to discover instances for any type of namespace. `DiscoverInstances` returns a randomized list of instances allowing customers to distribute traffic evenly across instances. For public and private DNS namespaces, you can also use DNS queries to discover instances.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.DiscoverInstances`
- CLI: `aws servicediscovery discover-instances`
- boto3: `discover_instances` (client `servicediscovery`)
- IAM actions: `servicediscovery:DiscoverInstances`

Request (`DiscoverInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamespaceName` | string | yes | length 0..1024; pattern `^[!-~]{1,1024}$` | The `HttpName` name of the namespace. The `HttpName` is found in the `HttpProperties` member of the `Properties` member of the namespace. In most cases, `Name` and `HttpName` match. However, if you reuse `Name` for namespace creation, a generated hash is added to `HttpName` to distinguish the two. |
| `ServiceName` | string | yes | pattern `^((?=^.{1,127}$)^([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9])(\.([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9]))*$)\|(^\.$)$` | The name of the service that you specified when you registered the instance. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of instances that you want Cloud Map to return in the response to a `DiscoverInstances` request. If you don't specify a value for `MaxResults`, Cloud Map returns up to 100 instances. |
| `QueryParameters` | map<string, string> | no |  | Filters to scope the results based on custom attributes for the instance (for example, `{version=v1, az=1a}`). Only instances that match all the specified key-value pairs are returned. |
| `OptionalParameters` | map<string, string> | no |  | Opportunistic filters to scope the results based on custom attributes. If there are instances that match both the filters specified in both the `QueryParameters` parameter and this parameter, all of these instances are returned. Otherwise, the filters are ignored, and only instances that match the filters that are specified in the `QueryParameters` parameter are returned. |
| `HealthStatus` | [HealthStatusFilter](shapes-1.md#healthstatusfilter) | no |  | The health status of the instances that you want to discover. This parameter is ignored for services that don't have a health check configured, and all instances are returned.<br>HEALTHY<br>Returns healthy instances.<br>UNHEALTHY<br>Returns unhealthy instances.<br>ALL<br>Returns all instances.<br>HEALTHY_OR_ELSE_ALL<br>Returns healthy instances, unless none are reporting a healthy state. In that case, return all instances. This is also called failing open. |
| `OwnerAccount` | string | no | length 12..12 | The ID of the Amazon Web Services account that owns the namespace associated with the instance, as specified in the namespace `ResourceOwner` field. For instances associated with namespaces that are shared with your account, you must specify an `OwnerAccount`. |

Response (`DiscoverInstancesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[HttpInstanceSummary](shapes-1.md#httpinstancesummary)> |  | A complex type that contains one `HttpInstanceSummary` for each registered instance. |
| `InstancesRevision` | long |  | The increasing revision associated to the response Instances list. If a new instance is registered or deregistered, the `InstancesRevision` updates. The health status updates don't update `InstancesRevision`. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NamespaceNotFound`](shapes-1.md#namespacenotfound), [`RequestLimitExceeded`](shapes-1.md#requestlimitexceeded), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `DiscoverInstances`, lines 938-970 of the model file, verbatim): Discover instances using owner account

```json
          {
            "title": "Discover instances using owner account",
            "documentation": "Discovers instances in a shared namespace by specifying the OwnerAccount parameter, useful when working with shared namespaces.",
            "input": {
              "NamespaceName": "example-shared-namespace",
              "ServiceName": "shared-namespace-service",
              "OwnerAccount": "123456789012"
            },
            "output": {
              "Instances": [
                {
                  "InstanceId": "i-abcd1234xmpl5678",
                  "NamespaceName": "example-shared-namespace",
                  "ServiceName": "shared-service",
                  "HealthStatus": "HEALTHY",
                  "Attributes": {
                    "AWS_INSTANCE_IPV4": "192.0.2.44",
                    "AWS_INSTANCE_PORT": "80"
                  }
                },
                {
                  "InstanceId": "i-efgh5678xmpl9012",
                  "NamespaceName": "example-shared-namespace",
                  "ServiceName": "shared-service",
                  "HealthStatus": "HEALTHY",
                  "Attributes": {
                    "AWS_INSTANCE_IPV4": "192.0.2.45",
                    "AWS_INSTANCE_PORT": "80"
                  }
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DiscoverInstances`, lines 971-994 of the model file, verbatim): Example: Discover registered instances

```json
          {
            "title": "Example: Discover registered instances",
            "documentation": "Example: Discover registered instances",
            "input": {
              "NamespaceName": "example.com",
              "ServiceName": "myservice",
              "MaxResults": 10,
              "HealthStatus": "ALL"
            },
            "output": {
              "Instances": [
                {
                  "Attributes": {
                    "AWS_INSTANCE_IPV4": "172.2.1.3",
                    "AWS_INSTANCE_PORT": "808"
                  },
                  "HealthStatus": "UNKNOWN",
                  "InstanceId": "myservice-53",
                  "NamespaceName": "example.com",
                  "ServiceName": "myservice"
                }
              ]
            }
          }
```

### `DiscoverInstancesRevision`

- Discovers the increasing revision associated with an instance.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.DiscoverInstancesRevision`
- CLI: `aws servicediscovery discover-instances-revision`
- boto3: `discover_instances_revision` (client `servicediscovery`)
- IAM actions: `servicediscovery:DiscoverInstancesRevision`

Request (`DiscoverInstancesRevisionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamespaceName` | string | yes | length 0..1024; pattern `^[!-~]{1,1024}$` | The `HttpName` name of the namespace. The `HttpName` is found in the `HttpProperties` member of the `Properties` member of the namespace. |
| `ServiceName` | string | yes | pattern `^((?=^.{1,127}$)^([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9])(\.([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9]))*$)\|(^\.$)$` | The name of the service that you specified when you registered the instance. |
| `OwnerAccount` | string | no | length 12..12 | The ID of the Amazon Web Services account that owns the namespace associated with the instance, as specified in the namespace `ResourceOwner` field. For instances associated with namespaces that are shared with your account, you must specify an `OwnerAccount`. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |

Response (`DiscoverInstancesRevisionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstancesRevision` | long |  | The increasing revision associated to the response Instances list. If a new instance is registered or deregistered, the `InstancesRevision` updates. The health status updates don't update `InstancesRevision`. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NamespaceNotFound`](shapes-1.md#namespacenotfound), [`RequestLimitExceeded`](shapes-1.md#requestlimitexceeded), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `DiscoverInstancesRevision`, lines 1098-1109 of the model file, verbatim): Discover instances revision using owner account

```json
          {
            "title": "Discover instances revision using owner account",
            "documentation": "Discovers the instances revision in a shared namespace by specifying the OwnerAccount parameter, useful when working with shared namespaces.",
            "input": {
              "NamespaceName": "example-shared-namespace",
              "ServiceName": "shared-service",
              "OwnerAccount": "123456789012"
            },
            "output": {
              "InstancesRevision": 1001
            }
          },
```

Example from the model (`smithy.api#examples` of `DiscoverInstancesRevision`, lines 1110-1120 of the model file, verbatim): To discover the revision for a registered instance

```json
          {
            "title": "To discover the revision for a registered instance",
            "documentation": "The following example discovers the revision ID for a registered instance.",
            "input": {
              "NamespaceName": "example-namespace",
              "ServiceName": "example-service"
            },
            "output": {
              "InstancesRevision": 123456
            }
          }
```

### `GetInstance`

- Gets information about a specified instance.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.GetInstance`
- CLI: `aws servicediscovery get-instance`
- boto3: `get_instance` (client `servicediscovery`)
- IAM actions: `servicediscovery:GetInstance`

Request (`GetInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceId` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service that the instance is associated with. For services created in a shared namespace, specify the service ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `InstanceId` | string | yes | length 0..64 | The ID of the instance that you want to get information about. |

Response (`GetInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceOwner` | string | length 12..12 | The ID of the Amazon Web Services account that created the namespace that contains the service that the instance is associated with. If this isn't your account ID, it's the ID of the account that shared the namespace with your account. |
| `Instance` | [Instance](shapes-1.md#instance) |  | A complex type that contains information about a specified instance. |

Errors: [`InstanceNotFound`](shapes-1.md#instancenotfound), [`InvalidInput`](shapes-1.md#invalidinput), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `GetInstance`, lines 1368-1389 of the model file, verbatim): GetInstance example

```json
          {
            "title": "GetInstance example",
            "documentation": "This example gets information about a specified instance.",
            "input": {
              "InstanceId": "i-abcd1234",
              "ServiceId": "srv-e4anhexample0004"
            },
            "output": {
              "ResourceOwner": "123456789012",
              "Instance": {
                "Id": "i-abcd1234",
                "Attributes": {
                  "AWS_INSTANCE_IPV4": "192.0.2.44",
                  "AWS_INSTANCE_PORT": "80",
                  "color": "green",
                  "region": "us-west-2",
                  "stage": "beta"
                },
                "CreatedByAccount": "123456789012"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetInstance`, lines 1390-1411 of the model file, verbatim): Get instance details using service ARN for shared namespace

```json
          {
            "title": "Get instance details using service ARN for shared namespace",
            "documentation": "This example gets information about an instance using a service ARN instead of service ID. This is useful for listing instances associated with shared namespaces.",
            "input": {
              "InstanceId": "i-abcd1234",
              "ServiceId": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-e4anhexample0004"
            },
            "output": {
              "ResourceOwner": "123456789012",
              "Instance": {
                "Id": "i-abcd1234",
                "Attributes": {
                  "AWS_INSTANCE_IPV4": "192.0.2.44",
                  "AWS_INSTANCE_PORT": "80",
                  "color": "green",
                  "region": "us-west-2",
                  "stage": "beta"
                },
                "CreatedByAccount": "111122223333"
              }
            }
          }
```

### `GetInstancesHealthStatus`

- Gets the current health status (`Healthy`, `Unhealthy`, or `Unknown`) of one or more instances that are associated with a specified service.<br>Note:<br>There's a brief delay between when you register an instance and when the health status for the instance is available.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.GetInstancesHealthStatus`
- CLI: `aws servicediscovery get-instances-health-status`
- boto3: `get_instances_health_status` (client `servicediscovery`)
- IAM actions: `servicediscovery:GetInstancesHealthStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetInstancesHealthStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceId` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service that the instance is associated with. For services created in a shared namespace, specify the service ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `Instances` | list<string> | no | length 1.. | An array that contains the IDs of all the instances that you want to get the health status for.<br>If you omit `Instances`, Cloud Map returns the health status for all the instances that are associated with the specified service.<br>Note:<br>To get the IDs for the instances that you've registered by using a specified service, submit a [ListInstances](https://docs.aws.amazon.com/cloud-map/latest/api/API_ListInstances.html) request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of instances that you want Cloud Map to return in the response to a `GetInstancesHealthStatus` request. If you don't specify a value for `MaxResults`, Cloud Map returns up to 100 instances. |
| `NextToken` | string | no | length 0..4096 | For the first `GetInstancesHealthStatus` request, omit this value.<br>If more than `MaxResults` instances match the specified criteria, you can submit another `GetInstancesHealthStatus` request to get the next group of results. Specify the value of `NextToken` from the previous response in the next request. |

Response (`GetInstancesHealthStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | map<string, [HealthStatus](shapes-1.md#healthstatus)> |  | A complex type that contains the IDs and the health status of the instances that you specified in the `GetInstancesHealthStatus` request. |
| `NextToken` | string | length 0..4096 | If more than `MaxResults` instances match the specified criteria, you can submit another `GetInstancesHealthStatus` request to get the next group of results. Specify the value of `NextToken` from the previous response in the next request. |

Errors: [`InstanceNotFound`](shapes-1.md#instancenotfound), [`InvalidInput`](shapes-1.md#invalidinput), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `GetInstancesHealthStatus`, lines 1479-1491 of the model file, verbatim): GetInstancesHealthStatus example

```json
          {
            "title": "GetInstancesHealthStatus example",
            "documentation": "This example gets the current health status of one or more instances that are associate with a specified service.",
            "input": {
              "ServiceId": "srv-e4anhexample0004"
            },
            "output": {
              "Status": {
                "i-abcd1234": "HEALTHY",
                "i-abcd1235": "UNHEALTHY"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetInstancesHealthStatus`, lines 1492-1504 of the model file, verbatim): Get instances health status using service ARN for shared namespace

```json
          {
            "title": "Get instances health status using service ARN for shared namespace",
            "documentation": "This example gets the current health status of instances using a service ARN instead of service ID. This is useful for checking health status of instances associated with shared namespaces.",
            "input": {
              "ServiceId": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-e4anhexample0004"
            },
            "output": {
              "Status": {
                "i-abcd1234": "HEALTHY",
                "i-abcd1235": "UNHEALTHY"
              }
            }
          }
```

### `GetNamespace`

- Gets information about a namespace.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.GetNamespace`
- CLI: `aws servicediscovery get-namespace`
- boto3: `get_namespace` (client `servicediscovery`)
- IAM actions: `servicediscovery:GetNamespace`

Request (`GetNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the namespace that you want to get information about. For namespaces shared with your Amazon Web Services account, specify the namespace ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide |

Response (`GetNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Namespace` | [Namespace](shapes-1.md#namespace) |  | A complex type that contains information about the specified namespace. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NamespaceNotFound`](shapes-1.md#namespacenotfound)

### `GetOperation`

- Gets information about any operation that returns an operation ID in the response, such as a `CreateHttpNamespace` request.<br>Note:<br>To get a list of operations that match specified criteria, see [ListOperations](https://docs.aws.amazon.com/cloud-map/latest/api/API_ListOperations.html).
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.GetOperation`
- CLI: `aws servicediscovery get-operation`
- boto3: `get_operation` (client `servicediscovery`)
- IAM actions: `servicediscovery:GetOperation`

Request (`GetOperationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationId` | string | yes | length 0..255 | The ID of the operation that you want to get more information about. |
| `OwnerAccount` | string | no | length 12..12 | The ID of the Amazon Web Services account that owns the namespace associated with the operation, as specified in the namespace `ResourceOwner` field. For operations associated with namespaces that are shared with your account, you must specify an `OwnerAccount`. |

Response (`GetOperationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Operation` | [Operation](shapes-1.md#operation) |  | A complex type that contains information about the operation. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`OperationNotFound`](shapes-1.md#operationnotfound)

Example from the model (`smithy.api#examples` of `GetOperation`, lines 1634-1652 of the model file, verbatim): Example: Get operation result

```json
          {
            "title": "Example: Get operation result",
            "documentation": "Example: Get operation result",
            "input": {
              "OperationId": "gv4g5meo7ndmeh4fqskygvk23d2fijwa-k9302yzd"
            },
            "output": {
              "Operation": {
                "CreateDate": 1587055860.121,
                "Id": "gv4g5meo7ndmeh4fqskygvk23d2fijwa-k9302yzd",
                "Status": "SUCCESS",
                "Targets": {
                  "NAMESPACE": "ns-ylexjili4cdxy3xm"
                },
                "Type": "CREATE_NAMESPACE",
                "UpdateDate": 1587055900.469
              }
            }
          }
```

### `GetService`

- Gets the settings for a specified service.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.GetService`
- CLI: `aws servicediscovery get-service`
- boto3: `get_service` (client `servicediscovery`)
- IAM actions: `servicediscovery:GetService`

Request (`GetServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service that you want to get settings for. For services created by consumers in a shared namespace, specify the service ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |

Response (`GetServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Service` | [Service](shapes-1.md#service) |  | A complex type that contains information about the service. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `GetService`, lines 1710-1741 of the model file, verbatim): Get service using service ARN

```json
          {
            "title": "Get service using service ARN",
            "documentation": "Gets service settings using a service ARN instead of service ID, useful when working with shared namespaces. Shows a service created by a sharee (111122223333) in a namespace owned by another account (123456789012).",
            "input": {
              "Id": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678"
            },
            "output": {
              "Service": {
                "Id": "srv-abcd1234xmpl5678",
                "Arn": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678",
                "ResourceOwner": "123456789012",
                "Name": "example-service",
                "NamespaceId": "ns-abcd1234xmpl5678",
                "Description": "Example service",
                "InstanceCount": 2,
                "DnsConfig": {
                  "NamespaceId": "ns-abcd1234xmpl5678",
                  "RoutingPolicy": "MULTIVALUE",
                  "DnsRecords": [
                    {
                      "Type": "A",
                      "TTL": 300
                    }
                  ]
                },
                "Type": "DNS_HTTP",
                "CreateDate": 1705161600.0,
                "CreatorRequestId": "abcd1234-xmpl-5678-9012-abcd1234xmpl",
                "CreatedByAccount": "111122223333"
              }
            }
          }
```

### `GetServiceAttributes`

- Returns the attributes associated with a specified service.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.GetServiceAttributes`
- CLI: `aws servicediscovery get-service-attributes`
- boto3: `get_service_attributes` (client `servicediscovery`)
- IAM actions: `servicediscovery:GetServiceAttributes`

Request (`GetServiceAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceId` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service that you want to get attributes for. For services created in a namespace shared with your Amazon Web Services account, specify the service ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |

Response (`GetServiceAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceAttributes` | [ServiceAttributes](shapes-1.md#serviceattributes) |  | A complex type that contains the service ARN and a list of attribute key-value pairs associated with the service. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `GetServiceAttributes`, lines 1764-1779 of the model file, verbatim): Get service attributes using service ARN

```json
          {
            "title": "Get service attributes using service ARN",
            "documentation": "Gets service attributes using a service ARN instead of service ID, useful when working with shared namespaces. Shows attributes for a service created by a sharee in a namespace owned by another account.",
            "input": {
              "ServiceId": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678"
            },
            "output": {
              "ServiceAttributes": {
                "ServiceArn": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678",
                "Attributes": {
                  "Port": "80"
                },
                "ResourceOwner": "123456789012"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetServiceAttributes`, lines 1780-1795 of the model file, verbatim): GetServiceAttributes Example

```json
          {
            "title": "GetServiceAttributes Example",
            "documentation": "This example gets the attributes for a specified service.",
            "input": {
              "ServiceId": "srv-e4anhexample0004"
            },
            "output": {
              "ServiceAttributes": {
                "ServiceArn": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-e4anhexample0004",
                "Attributes": {
                  "port": "80"
                },
                "ResourceOwner": "123456789012"
              }
            }
          }
```

### `ListInstances`

- Lists summary information about the instances that you registered by using a specified service.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.ListInstances`
- CLI: `aws servicediscovery list-instances`
- boto3: `list_instances` (client `servicediscovery`)
- IAM actions: `servicediscovery:ListInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceId` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service that you want to list instances for. For services created in a shared namespace, specify the service ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `NextToken` | string | no | length 0..4096 | For the first `ListInstances` request, omit this value.<br>If more than `MaxResults` instances match the specified criteria, you can submit another `ListInstances` request to get the next group of results. Specify the value of `NextToken` from the previous response in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of instances that you want Cloud Map to return in the response to a `ListInstances` request. If you don't specify a value for `MaxResults`, Cloud Map returns up to 100 instances. |

Response (`ListInstancesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceOwner` | string | length 12..12 | The ID of the Amazon Web Services account that created the namespace that contains the specified service. If this isn't your account ID, it's the ID of the account that shared the namespace with your account. |
| `Instances` | list<[InstanceSummary](shapes-1.md#instancesummary)> |  | Summary information about the instances that are associated with the specified service. |
| `NextToken` | string | length 0..4096 | If more than `MaxResults` instances match the specified criteria, you can submit another `ListInstances` request to get the next group of results. Specify the value of `NextToken` from the previous response in the next request. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `ListInstances`, lines 2195-2212 of the model file, verbatim): Example: List service instances

```json
          {
            "title": "Example: List service instances",
            "documentation": "Example: List service instances",
            "input": {
              "ServiceId": "srv-qzpwvt2tfqcegapy"
            },
            "output": {
              "Instances": [
                {
                  "Attributes": {
                    "AWS_INSTANCE_IPV4": "172.2.1.3",
                    "AWS_INSTANCE_PORT": "808"
                  },
                  "Id": "i-06bdabbae60f65a4e"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListInstances`, lines 2213-2231 of the model file, verbatim): List instances using service ARN for shared namespace

```json
          {
            "title": "List instances using service ARN for shared namespace",
            "documentation": "This example lists instances using a service ARN instead of service ID. This is useful for listing instances associated with shared namespaces.",
            "input": {
              "ServiceId": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-e4anhexample0004"
            },
            "output": {
              "Instances": [
                {
                  "Id": "i-abcd1234",
                  "Attributes": {
                    "AWS_INSTANCE_IPV4": "192.0.2.44",
                    "AWS_INSTANCE_PORT": "80"
                  }
                }
              ],
              "ResourceOwner": "123456789012"
            }
          }
```

### `ListNamespaces`

- Lists summary information about the namespaces that were created by the current Amazon Web Services account and shared with the current Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.ListNamespaces`
- CLI: `aws servicediscovery list-namespaces`
- boto3: `list_namespaces` (client `servicediscovery`)
- IAM actions: `servicediscovery:ListNamespaces`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListNamespacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..4096 | For the first `ListNamespaces` request, omit this value.<br>If the response contains `NextToken`, submit another `ListNamespaces` request to get the next group of results. Specify the value of `NextToken` from the previous response in the next request.<br>Note:<br>Cloud Map gets `MaxResults` namespaces and then filters them based on the specified criteria. It's possible that no namespaces in the first `MaxResults` namespaces matched the specified criteria but that subsequent groups of `MaxResults` namespaces do contain namespaces that match the criteria. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of namespaces that you want Cloud Map to return in the response to a `ListNamespaces` request. If you don't specify a value for `MaxResults`, Cloud Map returns up to 100 namespaces. |
| `Filters` | list<[NamespaceFilter](shapes-1.md#namespacefilter)> | no |  | A complex type that contains specifications for the namespaces that you want to list.<br>If you specify more than one filter, a namespace must match all filters to be returned by `ListNamespaces`. |

Response (`ListNamespacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Namespaces` | list<[NamespaceSummary](shapes-1.md#namespacesummary)> |  | An array that contains one `NamespaceSummary` object for each namespace that matches the specified filter criteria. |
| `NextToken` | string | length 0..4096 | If the response contains `NextToken`, submit another `ListNamespaces` request to get the next group of results. Specify the value of `NextToken` from the previous response in the next request.<br>Note:<br>Cloud Map gets `MaxResults` namespaces and then filters them based on the specified criteria. It's possible that no namespaces in the first `MaxResults` namespaces matched the specified criteria but that subsequent groups of `MaxResults` namespaces do contain namespaces that match the criteria. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

Example from the model (`smithy.api#examples` of `ListNamespaces`, lines 2309-2376 of the model file, verbatim): Example: List namespaces

```json
          {
            "title": "Example: List namespaces",
            "documentation": "Example: List namespaces",
            "output": {
              "Namespaces": [
                {
                  "Id": "ns-a3ccy2e7e3a7rile",
                  "Arn": "arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-a3ccy2e7e3a7rile",
                  "ResourceOwner": "123456789012",
                  "Name": "local",
                  "Type": "DNS_PRIVATE",
                  "Properties": {
                    "DnsProperties": {
                      "HostedZoneId": "Z06752353VBUDTC32S84S",
                      "SOA": {
                        "TTL": 60
                      }
                    },
                    "HttpProperties": {
                      "HttpName": "local"
                    }
                  },
                  "CreateDate": 1705161600.0,
                  "ServiceCount": 2
                },
                {
                  "Id": "ns-pocfyjtrsmwtvcxx",
                  "Arn": "arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-pocfyjtrsmwtvcxx",
                  "ResourceOwner": "123456789012",
                  "Name": "My-second-namespace",
                  "Type": "HTTP",
                  "Description": "My second namespace",
                  "Properties": {
                    "DnsProperties": {
                      "SOA": {
                        "TTL": 60
                      }
                    },
                    "HttpProperties": {
                      "HttpName": "My-second-namespace"
                    }
                  },
                  "CreateDate": 1705161600.0,
                  "ServiceCount": 1
                },
                {
                  "Id": "ns-ylexjili4cdxy3xm",
                  "Arn": "arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-ylexjili4cdxy3xm",
                  "ResourceOwner": "123456789012",
                  "Name": "example.com",
                  "Type": "DNS_PRIVATE",
                  "Properties": {
                    "DnsProperties": {
                      "HostedZoneId": "Z09983722P0QME1B3KC8I",
                      "SOA": {
                        "TTL": 60
                      }
                    },
                    "HttpProperties": {
                      "HttpName": "example.com"
                    }
                  },
                  "CreateDate": 1705161600.0,
                  "ServiceCount": 3
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListNamespaces`, lines 2377-2415 of the model file, verbatim): List namespaces filtered by resource owner

```json
          {
            "title": "List namespaces filtered by resource owner",
            "documentation": "This example shows how to list namespaces that are shared with you from other AWS accounts using the RESOURCE_OWNER filter.",
            "input": {
              "Filters": [
                {
                  "Name": "RESOURCE_OWNER",
                  "Values": [
                    "OTHER_ACCOUNTS"
                  ]
                }
              ]
            },
            "output": {
              "Namespaces": [
                {
                  "Id": "ns-abcd1234xmpl5678",
                  "Arn": "arn:aws:servicediscovery:us-west-2:111122223333:namespace/ns-abcd1234xmpl5678",
                  "ResourceOwner": "111122223333",
                  "Name": "example-namespace",
                  "Type": "DNS_PRIVATE",
                  "Description": "Example private DNS namespace",
                  "Properties": {
                    "DnsProperties": {
                      "HostedZoneId": "Z1D633PJN98FT9",
                      "SOA": {
                        "TTL": 60
                      }
                    },
                    "HttpProperties": {
                      "HttpName": "example-namespace"
                    }
                  },
                  "CreateDate": 1705161600.0,
                  "ServiceCount": 2
                }
              ]
            }
          }
```

### `ListOperations`

- Lists operations that match the criteria that you specify.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.ListOperations`
- CLI: `aws servicediscovery list-operations`
- boto3: `list_operations` (client `servicediscovery`)
- IAM actions: `servicediscovery:ListOperations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListOperationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..4096 | For the first `ListOperations` request, omit this value.<br>If the response contains `NextToken`, submit another `ListOperations` request to get the next group of results. Specify the value of `NextToken` from the previous response in the next request.<br>Note:<br>Cloud Map gets `MaxResults` operations and then filters them based on the specified criteria. It's possible that no operations in the first `MaxResults` operations matched the specified criteria but that subsequent groups of `MaxResults` operations do contain operations that match the criteria. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of items that you want Cloud Map to return in the response to a `ListOperations` request. If you don't specify a value for `MaxResults`, Cloud Map returns up to 100 operations. |
| `Filters` | list<[OperationFilter](shapes-1.md#operationfilter)> | no |  | A complex type that contains specifications for the operations that you want to list, for example, operations that you started between a specified start date and end date.<br>If you specify more than one filter, an operation must match all filters to be returned by `ListOperations`. |

Response (`ListOperationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Operations` | list<[OperationSummary](shapes-1.md#operationsummary)> |  | Summary information about the operations that match the specified criteria. |
| `NextToken` | string | length 0..4096 | If the response contains `NextToken`, submit another `ListOperations` request to get the next group of results. Specify the value of `NextToken` from the previous response in the next request.<br>Note:<br>Cloud Map gets `MaxResults` operations and then filters them based on the specified criteria. It's possible that no operations in the first `MaxResults` operations matched the specified criteria but that subsequent groups of `MaxResults` operations do contain operations that match the criteria. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

Example from the model (`smithy.api#examples` of `ListOperations`, lines 2486-2517 of the model file, verbatim): ListOperations Example

```json
          {
            "title": "ListOperations Example",
            "documentation": "This example gets the operations that have a STATUS of either PENDING or SUCCESS.",
            "input": {
              "Filters": [
                {
                  "Name": "STATUS",
                  "Condition": "IN",
                  "Values": [
                    "PENDING",
                    "SUCCESS"
                  ]
                }
              ]
            },
            "output": {
              "Operations": [
                {
                  "Id": "76yy8ovhpdz0plmjzbsnqgnrqvpv2qdt-kexample",
                  "Status": "SUCCESS"
                },
                {
                  "Id": "prysnyzpji3u2ciy45nke83x2zanl7yk-dexample",
                  "Status": "SUCCESS"
                },
                {
                  "Id": "ko4ekftir7kzlbechsh7xvcdgcpk66gh-7example",
                  "Status": "PENDING"
                }
              ]
            }
          }
```

### `ListServices`

- Lists summary information for all the services that are associated with one or more namespaces.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.ListServices`
- CLI: `aws servicediscovery list-services`
- boto3: `list_services` (client `servicediscovery`)
- IAM actions: `servicediscovery:ListServices`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListServicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..4096 | For the first `ListServices` request, omit this value.<br>If the response contains `NextToken`, submit another `ListServices` request to get the next group of results. Specify the value of `NextToken` from the previous response in the next request.<br>Note:<br>Cloud Map gets `MaxResults` services and then filters them based on the specified criteria. It's possible that no services in the first `MaxResults` services matched the specified criteria but that subsequent groups of `MaxResults` services do contain services that match the criteria. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of services that you want Cloud Map to return in the response to a `ListServices` request. If you don't specify a value for `MaxResults`, Cloud Map returns up to 100 services. |
| `Filters` | list<[ServiceFilter](shapes-1.md#servicefilter)> | no |  | A complex type that contains specifications for the namespaces that you want to list services for.<br>If you specify more than one filter, an operation must match all filters to be returned by `ListServices`. |

Response (`ListServicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Services` | list<[ServiceSummary](shapes-1.md#servicesummary)> |  | An array that contains one `ServiceSummary` object for each service that matches the specified filter criteria. |
| `NextToken` | string | length 0..4096 | If the response contains `NextToken`, submit another `ListServices` request to get the next group of results. Specify the value of `NextToken` from the previous response in the next request.<br>Note:<br>Cloud Map gets `MaxResults` services and then filters them based on the specified criteria. It's possible that no services in the first `MaxResults` services matched the specified criteria but that subsequent groups of `MaxResults` services do contain services that match the criteria. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

Example from the model (`smithy.api#examples` of `ListServices`, lines 2588-2613 of the model file, verbatim): Example: List services

```json
          {
            "title": "Example: List services",
            "documentation": "Example: List services",
            "output": {
              "Services": [
                {
                  "Id": "srv-p5zdwlg5uvvzjita",
                  "Arn": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-p5zdwlg5uvvzjita",
                  "ResourceOwner": "123456789012",
                  "Name": "myservice",
                  "Type": "DNS",
                  "DnsConfig": {
                    "DnsRecords": [
                      {
                        "TTL": 60,
                        "Type": "A"
                      }
                    ],
                    "RoutingPolicy": "MULTIVALUE"
                  },
                  "CreateDate": 1587081768.334,
                  "CreatedByAccount": "123456789012"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Lists tags for the specified resource.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.ListTagsForResource`
- CLI: `aws servicediscovery list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `servicediscovery`)
- IAM actions: `servicediscovery:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource that you want to retrieve tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The tags that are assigned to the resource. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 2687-2705 of the model file, verbatim): ListTagsForResource example

```json
          {
            "title": "ListTagsForResource example",
            "documentation": "This example lists the tags of a resource.",
            "input": {
              "ResourceARN": "arn:aws:servicediscovery:us-east-1:123456789012:namespace/ns-ylexjili4cdxy3xm"
            },
            "output": {
              "Tags": [
                {
                  "Key": "Project",
                  "Value": "Zeta"
                },
                {
                  "Key": "Department",
                  "Value": "Engineering"
                }
              ]
            }
          }
```

### `RegisterInstance`

- Creates or updates one or more records and, optionally, creates a health check based on the settings in a specified service. When you submit a `RegisterInstance` request, the following occurs:<br>- For each DNS record that you define in the service that's specified by `ServiceId`, a record is created or updated in the hosted zone that's associated with the corresponding namespace.<br>- If the service includes `HealthCheckConfig`, a health check is created based on the settings in the health check configuration.<br>- The health check, if any, is associated with each of the new or updated records.<br>Important:<br>One `RegisterInstance` request must complete before you can submit another request and specify the same service ID and instance ID.<br>For more information, see [CreateService](https://docs.aws.amazon.com/cloud-map/latest/api/API_CreateService.html).<br>When Cloud Map receives a DNS query for the specified DNS name, it returns the applicable value:<br>- If the health check is healthy: returns all the records<br>- If the health check is unhealthy: returns the applicable value for the last healthy instance<br>- If you didn't specify a health check configuration: returns all the records<br>For the current quota on the number of instances that you can register using the same namespace and using the same service, see [Cloud Map quotas](https://docs.aws.amazon.com/cloud-map/latest/dg/cloud-map-limits.html) in the Cloud Map Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.RegisterInstance`
- CLI: `aws servicediscovery register-instance`
- boto3: `register_instance` (client `servicediscovery`)
- IAM actions: `servicediscovery:RegisterInstance`

Request (`RegisterInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceId` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service that you want to use for settings for the instance. For services created in a shared namespace, specify the service ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `InstanceId` | string | yes | length 0..64; pattern `^[0-9a-zA-Z_/:.@-]+$` | An identifier that you want to associate with the instance. Note the following:<br>- If the service that's specified by `ServiceId` includes settings for an `SRV` record, the value of `InstanceId` is automatically included as part of the value for the `SRV` record. For more information, see [DnsRecord > Type](https://docs.aws.amazon.com/cloud-map/latest/api/API_DnsRecord.html#cloudmap-Type-DnsRecord-Type).<br>- You can use this value to update an existing instance.<br>- To register a new instance, you must specify a value that's unique among instances that you register by using the same service.<br>- If you specify an existing `InstanceId` and `ServiceId`, Cloud Map updates the existing DNS records, if any. If there's also an existing health check, Cloud Map deletes the old health check and creates a new one.<br>Note:<br>The health check isn't deleted immediately, so it will still appear for a while if you submit a `ListHealthChecks` request, for example.<br>Note:<br>Do not include sensitive information in `InstanceId` if the namespace is discoverable by public DNS queries and any `Type` member of `DnsRecord` for the service contains `SRV` because the `InstanceId` is discoverable by public DNS queries. |
| `CreatorRequestId` | string | no | length 0..64 | A unique string that identifies the request and that allows failed `RegisterInstance` requests to be retried without the risk of executing the operation twice. You must use a unique `CreatorRequestId` string every time you submit a `RegisterInstance` request if you're registering additional instances for the same namespace and service. `CreatorRequestId` can be any unique string (for example, a date/time stamp). |
| `Attributes` | map<string, string> | yes |  | A string map that contains the following information for the service that you specify in `ServiceId`:<br>- The attributes that apply to the records that are defined in the service.<br>- For each attribute, the applicable value.<br>Important:<br>Do not include sensitive information in the attributes if the namespace is discoverable by public DNS queries.<br>The following are the supported attribute keys.<br>AWS_ALIAS_DNS_NAME<br>If you want Cloud Map to create an Amazon Route 53 alias record that routes traffic to an Elastic Load Balancing load balancer, specify the DNS name that's associated with the load balancer. For information about how to get the DNS name, see "DNSName" in the topic [AliasTarget](https://docs.aws.amazon.com/Route53/latest/APIReference/API_AliasTarget.html) in the Route 53 API Reference.<br>Note the following:<br>- The configuration for the service that's specified by `ServiceId` must include settings for an `A` record, an `AAAA` record, or both.<br>- In the service that's specified by `ServiceId`, the value of `RoutingPolicy` must be `WEIGHTED`.<br>- If the service that's specified by `ServiceId` includes `HealthCheckConfig` settings, Cloud Map will create the Route 53 health check, but it doesn't associate the health check with the alias record.<br>- Cloud Map currently doesn't support creating alias records that route traffic to Amazon Web Services resources other than Elastic Load Balancing load balancers.<br>- If you specify a value for `AWS_ALIAS_DNS_NAME`, don't specify values for any of the `AWS_INSTANCE` attributes.<br>- The `AWS_ALIAS_DNS_NAME` is not supported in the GovCloud (US) Regions.<br>AWS_EC2_INSTANCE_ID<br>HTTP namespaces only. The Amazon EC2 instance ID for the instance. If the `AWS_EC2_INSTANCE_ID` attribute is specified, then the only other attribute that can be specified is `AWS_INIT_HEALTH_STATUS`. When the `AWS_EC2_INSTANCE_ID` attribute is specified, then the `AWS_INSTANCE_IPV4` attribute will be filled out with the primary private IPv4 address.<br>AWS_INIT_HEALTH_STATUS<br>If the service configuration includes `HealthCheckCustomConfig`, you can optionally use `AWS_INIT_HEALTH_STATUS` to specify the initial status of the custom health check, `HEALTHY` or `UNHEALTHY`. If you don't specify a value for `AWS_INIT_HEALTH_STATUS`, the initial status is `HEALTHY`.<br>AWS_INSTANCE_CNAME<br>If the service configuration includes a `CNAME` record, the domain name that you want Route 53 to return in response to DNS queries (for example, `example.com`).<br>This value is required if the service specified by `ServiceId` includes settings for an `CNAME` record.<br>AWS_INSTANCE_IPV4<br>If the service configuration includes an `A` record, the IPv4 address that you want Route 53 to return in response to DNS queries (for example, `192.0.2.44`).<br>This value is required if the service specified by `ServiceId` includes settings for an `A` record. If the service includes settings for an `SRV` record, you must specify a value for `AWS_INSTANCE_IPV4`, `AWS_INSTANCE_IPV6`, or both.<br>AWS_INSTANCE_IPV6<br>If the service configuration includes an `AAAA` record, the IPv6 address that you want Route 53 to return in response to DNS queries (for example, `2001:0db8:85a3:0000:0000:abcd:0001:2345`).<br>This value is required if the service specified by `ServiceId` includes settings for an `AAAA` record. If the service includes settings for an `SRV` record, you must specify a value for `AWS_INSTANCE_IPV4`, `AWS_INSTANCE_IPV6`, or both.<br>AWS_INSTANCE_PORT<br>If the service includes an `SRV` record, the value that you want Route 53 to return for the port.<br>If the service includes `HealthCheckConfig`, the port on the endpoint that you want Route 53 to send requests to.<br>This value is required if you specified settings for an `SRV` record or a Route 53 health check when you created the service.<br>Custom attributes<br>You can add up to 30 custom attributes. For each key-value pair, the maximum length of the attribute name is 255 characters, and the maximum length of the attribute value is 1,024 characters. The total size of all provided attributes (sum of all keys and values) must not exceed 5,000 characters. |

Response (`RegisterInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | A value that you can use to determine whether the request completed successfully. To get the status of the operation, see [GetOperation](https://docs.aws.amazon.com/cloud-map/latest/api/API_GetOperation.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`ResourceInUse`](shapes-1.md#resourceinuse), [`ResourceLimitExceeded`](shapes-1.md#resourcelimitexceeded), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `RegisterInstance`, lines 3595-3610 of the model file, verbatim): Example: Register Instance

```json
          {
            "title": "Example: Register Instance",
            "documentation": "Example: Register Instance",
            "input": {
              "ServiceId": "srv-p5zdwlg5uvvzjita",
              "InstanceId": "myservice-53",
              "Attributes": {
                "AWS_INSTANCE_IPV4": "172.2.1.3",
                "AWS_INSTANCE_PORT": "808"
              },
              "CreatorRequestId": "7a48a98a-72e6-4849-bfa7-1a458e030d7b"
            },
            "output": {
              "OperationId": "4yejorelbukcjzpnr6tlmrghsjwpngf4-k95yg2u7"
            }
          },
```

Example from the model (`smithy.api#examples` of `RegisterInstance`, lines 3611-3625 of the model file, verbatim): Register instance using service ARN

```json
          {
            "title": "Register instance using service ARN",
            "documentation": "Registers an instance using a service ARN instead of service ID, useful when working with shared namespaces. Shows registering an instance to a service created by a sharee in a namespace owned by another account.",
            "input": {
              "InstanceId": "i-abcd1234xmpl5678",
              "ServiceId": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678",
              "Attributes": {
                "AWS_INSTANCE_IPV4": "192.0.2.44",
                "AWS_INSTANCE_PORT": "80"
              }
            },
            "output": {
              "OperationId": "abcd1234-xmpl-5678-9012-abcd1234xmpl"
            }
          }
```

### `TagResource`

- Adds one or more tags to the specified resource.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.TagResource`
- CLI: `aws servicediscovery tag-resource`
- boto3: `tag_resource` (client `servicediscovery`)
- IAM actions: `servicediscovery:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource that you want to retrieve tags for. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags to add to the specified resource. Specifying the tag key is required. You can set the value of a tag to an empty string, but you can't set the value of a tag to null. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 5288-5305 of the model file, verbatim): TagResource example

```json
          {
            "title": "TagResource example",
            "documentation": "This example adds \"Department\" and \"Project\" tags to a resource.",
            "input": {
              "ResourceARN": "arn:aws:servicediscovery:us-east-1:123456789012:namespace/ns-ylexjili4cdxy3xm",
              "Tags": [
                {
                  "Key": "Department",
                  "Value": "Engineering"
                },
                {
                  "Key": "Project",
                  "Value": "Zeta"
                }
              ]
            },
            "output": {}
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/servicediscovery/service/2017-03-14/servicediscovery-2017-03-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_servicediscovery.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/servicediscovery/2017-03-14/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/servicediscovery/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
