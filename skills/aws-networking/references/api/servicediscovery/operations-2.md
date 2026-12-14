---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/servicediscovery/service/2017-03-14/servicediscovery-2017-03-14.json
---

# AWS Cloud Map operations (servicediscovery) (part 2/2)

## Signature / Usage

Operations of `servicediscovery` (sdkId `ServiceDiscovery`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `UntagResource`

- Removes one or more tags from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.UntagResource`
- CLI: `aws servicediscovery untag-resource`
- boto3: `untag_resource` (client `servicediscovery`)
- IAM actions: `servicediscovery:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource that you want to retrieve tags for. |
| `TagKeys` | list<string> | yes | length 0..200 | The tag keys to remove from the specified resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 5388-5399 of the model file, verbatim): UntagResource example

```json
          {
            "title": "UntagResource example",
            "documentation": "This example removes the \"Department\" and \"Project\" tags from a resource.",
            "input": {
              "ResourceARN": "arn:aws:servicediscovery:us-east-1:123456789012:namespace/ns-ylexjili4cdxy3xm",
              "TagKeys": [
                "Project",
                "Department"
              ]
            },
            "output": {}
          }
```

### `UpdateHttpNamespace`

- Updates an HTTP namespace.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.UpdateHttpNamespace`
- CLI: `aws servicediscovery update-http-namespace`
- boto3: `update_http_namespace` (client `servicediscovery`)
- IAM actions: `servicediscovery:UpdateHttpNamespace`

Request (`UpdateHttpNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the namespace that you want to update. |
| `UpdaterRequestId` | string | no | length 0..64 | A unique string that identifies the request and that allows failed `UpdateHttpNamespace` requests to be retried without the risk of running the operation twice. `UpdaterRequestId` can be any unique string (for example, a date/timestamp). |
| `Namespace` | [HttpNamespaceChange](shapes-1.md#httpnamespacechange) | yes |  | Updated properties for the the HTTP namespace. |

Response (`UpdateHttpNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | A value that you can use to determine whether the request completed successfully. To get the status of the operation, see [GetOperation](https://docs.aws.amazon.com/cloud-map/latest/api/API_GetOperation.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`NamespaceNotFound`](shapes-1.md#namespacenotfound), [`ResourceInUse`](shapes-1.md#resourceinuse)

Example from the model (`smithy.api#examples` of `UpdateHttpNamespace`, lines 5457-5469 of the model file, verbatim): To update a HTTP namespace

```json
          {
            "title": "To update a HTTP namespace",
            "documentation": "The following example updates the description of a HTTP namespace.",
            "input": {
              "Id": "ns-vh4nbmEXAMPLE",
              "Namespace": {
                "Description": "The updated namespace description."
              }
            },
            "output": {
              "OperationId": "ft52xe2koxhoeormaceymagglsdjyvEXAMPLE"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateHttpNamespace`, lines 5470-5482 of the model file, verbatim): Update HTTP namespace using namespace ARN for shared namespace

```json
          {
            "title": "Update HTTP namespace using namespace ARN for shared namespace",
            "documentation": "This example updates an HTTP namespace using a namespace ARN instead of namespace ID.",
            "input": {
              "Id": "arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-vh4nbmexample",
              "Namespace": {
                "Description": "Updated description for shared HTTP namespace."
              }
            },
            "output": {
              "OperationId": "ft52xe2koxhoeormaceymagglsdjyvexample"
            }
          }
```

### `UpdateInstanceCustomHealthStatus`

- Submits a request to change the health status of a custom health check to healthy or unhealthy.<br>You can use `UpdateInstanceCustomHealthStatus` to change the status only for custom health checks, which you define using `HealthCheckCustomConfig` when you create a service. You can't use it to change the status for Route 53 health checks, which you define using `HealthCheckConfig`.<br>For more information, see [HealthCheckCustomConfig](https://docs.aws.amazon.com/cloud-map/latest/api/API_HealthCheckCustomConfig.html).
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.UpdateInstanceCustomHealthStatus`
- CLI: `aws servicediscovery update-instance-custom-health-status`
- boto3: `update_instance_custom_health_status` (client `servicediscovery`)
- IAM actions: `servicediscovery:UpdateInstanceCustomHealthStatus`

Request (`UpdateInstanceCustomHealthStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceId` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service that includes the configuration for the custom health check that you want to change the status for. For services created in a shared namespace, specify the service ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `InstanceId` | string | yes | length 0..64 | The ID of the instance that you want to change the health status for. |
| `Status` | [CustomHealthStatus](shapes-1.md#customhealthstatus) | yes |  | The new status of the instance, `HEALTHY` or `UNHEALTHY`. |

Response: none

Errors: [`CustomHealthNotFound`](shapes-1.md#customhealthnotfound), [`InstanceNotFound`](shapes-1.md#instancenotfound), [`InvalidInput`](shapes-1.md#invalidinput), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `UpdateInstanceCustomHealthStatus`, lines 5554-5563 of the model file, verbatim): Update instance custom health status using service ARN

```json
          {
            "title": "Update instance custom health status using service ARN",
            "documentation": "Updates instance custom health status using a service ARN instead of service ID, useful when working with shared namespaces.",
            "input": {
              "InstanceId": "i-abcd1234xmpl5678",
              "ServiceId": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678",
              "Status": "HEALTHY"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateInstanceCustomHealthStatus`, lines 5564-5572 of the model file, verbatim): UpdateInstanceCustomHealthStatus Example

```json
          {
            "title": "UpdateInstanceCustomHealthStatus Example",
            "documentation": "This example submits a request to change the health status of an instance associated with a service with a custom health check to HEALTHY.",
            "input": {
              "InstanceId": "i-abcd1234",
              "ServiceId": "srv-e4anhexample0004",
              "Status": "HEALTHY"
            }
          }
```

### `UpdatePrivateDnsNamespace`

- Updates a private DNS namespace.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.UpdatePrivateDnsNamespace`
- CLI: `aws servicediscovery update-private-dns-namespace`
- boto3: `update_private_dns_namespace` (client `servicediscovery`)
- IAM actions: `servicediscovery:UpdatePrivateDnsNamespace`

Request (`UpdatePrivateDnsNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the namespace that you want to update. |
| `UpdaterRequestId` | string | no | length 0..64 | A unique string that identifies the request and that allows failed `UpdatePrivateDnsNamespace` requests to be retried without the risk of running the operation twice. `UpdaterRequestId` can be any unique string (for example, a date/timestamp). |
| `Namespace` | [PrivateDnsNamespaceChange](shapes-1.md#privatednsnamespacechange) | yes |  | Updated properties for the private DNS namespace. |

Response (`UpdatePrivateDnsNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | A value that you can use to determine whether the request completed successfully. To get the status of the operation, see [GetOperation](https://docs.aws.amazon.com/cloud-map/latest/api/API_GetOperation.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`NamespaceNotFound`](shapes-1.md#namespacenotfound), [`ResourceInUse`](shapes-1.md#resourceinuse)

Example from the model (`smithy.api#examples` of `UpdatePrivateDnsNamespace`, lines 5630-5643 of the model file, verbatim): To update a private DNS namespace

```json
          {
            "title": "To update a private DNS namespace",
            "documentation": "The following example updates the description of a private DNS namespace.",
            "input": {
              "Id": "ns-bk3aEXAMPLE",
              "UpdaterRequestId": "",
              "Namespace": {
                "Description": "The updated namespace description."
              }
            },
            "output": {
              "OperationId": "ft52xe2koxhoeormaceymagglsdjyvEXAMPLE"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdatePrivateDnsNamespace`, lines 5644-5656 of the model file, verbatim): Update private DNS namespace using namespace ARN for shared namespace

```json
          {
            "title": "Update private DNS namespace using namespace ARN for shared namespace",
            "documentation": "This example updates a private DNS namespace using a namespace ARN instead of namespace ID.",
            "input": {
              "Id": "arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-bk3aexample",
              "Namespace": {
                "Description": "Updated description for shared private DNS namespace."
              }
            },
            "output": {
              "OperationId": "ft52xe2koxhoeormaceymagglsdjyvexample"
            }
          }
```

### `UpdatePublicDnsNamespace`

- Updates a public DNS namespace.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.UpdatePublicDnsNamespace`
- CLI: `aws servicediscovery update-public-dns-namespace`
- boto3: `update_public_dns_namespace` (client `servicediscovery`)
- IAM actions: `servicediscovery:UpdatePublicDnsNamespace`

Request (`UpdatePublicDnsNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the namespace being updated. |
| `UpdaterRequestId` | string | no | length 0..64 | A unique string that identifies the request and that allows failed `UpdatePublicDnsNamespace` requests to be retried without the risk of running the operation twice. `UpdaterRequestId` can be any unique string (for example, a date/timestamp). |
| `Namespace` | [PublicDnsNamespaceChange](shapes-1.md#publicdnsnamespacechange) | yes |  | Updated properties for the public DNS namespace. |

Response (`UpdatePublicDnsNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | A value that you can use to determine whether the request completed successfully. To get the status of the operation, see [GetOperation](https://docs.aws.amazon.com/cloud-map/latest/api/API_GetOperation.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`NamespaceNotFound`](shapes-1.md#namespacenotfound), [`ResourceInUse`](shapes-1.md#resourceinuse)

Example from the model (`smithy.api#examples` of `UpdatePublicDnsNamespace`, lines 5728-5741 of the model file, verbatim): To update a public DNS namespace

```json
          {
            "title": "To update a public DNS namespace",
            "documentation": "The following example updates the description of a public DNS namespace.",
            "input": {
              "Id": "ns-bk3aEXAMPLE",
              "UpdaterRequestId": "",
              "Namespace": {
                "Description": "The updated namespace description."
              }
            },
            "output": {
              "OperationId": "ft52xe2koxhoeormaceymagglsdjEXAMPLE"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdatePublicDnsNamespace`, lines 5742-5754 of the model file, verbatim): Update public DNS namespace using namespace ARN for shared namespace

```json
          {
            "title": "Update public DNS namespace using namespace ARN for shared namespace",
            "documentation": "This example updates a public DNS namespace using a namespace ARN instead of namespace ID.",
            "input": {
              "Id": "arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-bk3aexample",
              "Namespace": {
                "Description": "Updated description for shared public DNS namespace."
              }
            },
            "output": {
              "OperationId": "ft52xe2koxhoeormaceymagglsdjexample"
            }
          }
```

### `UpdateService`

- Submits a request to perform the following operations:<br>- Update the TTL setting for existing `DnsRecords` configurations<br>- Add, update, or delete `HealthCheckConfig` for a specified service<br>Note:<br>You can't add, update, or delete a `HealthCheckCustomConfig` configuration.<br>For public and private DNS namespaces, note the following:<br>- If you omit any existing `DnsRecords` or `HealthCheckConfig` configurations from an `UpdateService` request, the configurations are deleted from the service.<br>- If you omit an existing `HealthCheckCustomConfig` configuration from an `UpdateService` request, the configuration isn't deleted from the service.<br>Note:<br>You can't call `UpdateService` and update settings in the following scenarios:<br>- When the service is associated with an HTTP namespace<br>- When the service is associated with a shared namespace and contains instances that were registered by Amazon Web Services accounts other than the account making the `UpdateService` call<br>When you update settings for a service, Cloud Map also updates the corresponding settings in all the records and health checks that were created by using the specified service.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.UpdateService`
- CLI: `aws servicediscovery update-service`
- boto3: `update_service` (client `servicediscovery`)
- IAM actions: `servicediscovery:UpdateService`

Request (`UpdateServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service that you want to update. If the namespace associated with the service is shared with your Amazon Web Services account, specify the service ARN. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide |
| `Service` | [ServiceChange](shapes-1.md#servicechange) | yes |  | A complex type that contains the new settings for the service. You can specify a maximum of 30 attributes (key-value pairs). |

Response (`UpdateServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | A value that you can use to determine whether the request completed successfully. To get the status of the operation, see [GetOperation](https://docs.aws.amazon.com/cloud-map/latest/api/API_GetOperation.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `UpdateService`, lines 5823-5847 of the model file, verbatim): UpdateService Example

```json
          {
            "title": "UpdateService Example",
            "documentation": "This example submits a request to replace the DnsConfig and HealthCheckConfig settings of a specified service.",
            "input": {
              "Id": "srv-e4anhexample0004",
              "Service": {
                "HealthCheckConfig": {
                  "Type": "HTTP",
                  "ResourcePath": "/",
                  "FailureThreshold": 2
                },
                "DnsConfig": {
                  "DnsRecords": [
                    {
                      "Type": "A",
                      "TTL": 60
                    }
                  ]
                }
              }
            },
            "output": {
              "OperationId": "m35hsdrkxwjffm3xef4bxyy6vc3ewakx-jdn3y5g5"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateService`, lines 5848-5860 of the model file, verbatim): Update service using service ARN for shared namespace

```json
          {
            "title": "Update service using service ARN for shared namespace",
            "documentation": "This example updates a service using a service ARN instead of service ID. This is useful for updating services associated with shared namespaces.",
            "input": {
              "Id": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-e4anhexample0004",
              "Service": {
                "Description": "Updated service description for shared namespace"
              }
            },
            "output": {
              "OperationId": "m35hsdrkxwjffm3xef4bxyy6vc3ewakx-jdn3y5g5"
            }
          }
```

### `UpdateServiceAttributes`

- Submits a request to update a specified service to add service-level attributes.
- HTTP: `POST /` with `X-Amz-Target: Route53AutoNaming_v20170314.UpdateServiceAttributes`
- CLI: `aws servicediscovery update-service-attributes`
- boto3: `update_service_attributes` (client `servicediscovery`)
- IAM actions: `servicediscovery:UpdateServiceAttributes`

Request (`UpdateServiceAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceId` | string | yes | length 0..255 | The ID or Amazon Resource Name (ARN) of the service that you want to update. For services created in a namespace shared with your Amazon Web Services account, specify the service ARN. |
| `Attributes` | map<string, string> | yes | length 1..30 | A string map that contains attribute key-value pairs. |

Response (`UpdateServiceAttributesResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`ServiceAttributesLimitExceededException`](shapes-1.md#serviceattributeslimitexceededexception), [`ServiceNotFound`](shapes-1.md#servicenotfound)

Example from the model (`smithy.api#examples` of `UpdateServiceAttributes`, lines 5886-5897 of the model file, verbatim): Update service attributes using service ARN

```json
          {
            "title": "Update service attributes using service ARN",
            "documentation": "Updates service attributes using a service ARN instead of service ID, useful when working with shared namespaces.",
            "input": {
              "ServiceId": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678",
              "Attributes": {
                "Port": "8080",
                "Protocol": "HTTP"
              }
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateServiceAttributes`, lines 5898-5908 of the model file, verbatim): UpdateServiceAttributes Example

```json
          {
            "title": "UpdateServiceAttributes Example",
            "documentation": "This example submits a request to update the specified service to add a port attribute with the value 80.",
            "input": {
              "ServiceId": "srv-e4anhexample0004",
              "Attributes": {
                "port": "80"
              }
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
