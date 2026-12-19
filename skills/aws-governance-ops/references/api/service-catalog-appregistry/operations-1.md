---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog-appregistry/service/2020-06-24/service-catalog-appregistry-2020-06-24.json
---

# AWS Service Catalog App Registry operations (service-catalog-appregistry)

## Signature / Usage

Operations of `service-catalog-appregistry` (sdkId `Service Catalog AppRegistry`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateAttributeGroup`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /applications/{application}/attribute-groups/{attributeGroup} HTTP/1.1
```

## Options / Props

### `AssociateAttributeGroup`

- Associates an attribute group with an application to augment the application's metadata with the group's attributes. This feature enables applications to be described with user-defined details that are machine-readable, such as third-party integrations.
- HTTP: `PUT /applications/{application}/attribute-groups/{attributeGroup}` (success 200)
- CLI: `aws servicecatalog-appregistry associate-attribute-group`
- boto3: `associate_attribute_group` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:AssociateAttributeGroup`

Request (`AssociateAttributeGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `application` | string | uri | yes | length 1..256; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[-.\w]+)$` | The name, ID, or ARN of the application. |
| `attributeGroup` | string | uri | yes | length 1..512; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/attribute-groups/[-.\w]+)$` | The name, ID, or ARN of the attribute group that holds the attributes to describe the application. |

Response (`AssociateAttributeGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationArn` | string | body | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[a-z0-9]+$` | The Amazon resource name (ARN) of the application that was augmented with attributes. |
| `attributeGroupArn` | string | body | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/attribute-groups/[-.\w]+$` | The Amazon resource name (ARN) of the attribute group that contains the application's new attributes. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `AssociateResource`

- Associates a resource with an application. The resource can be specified by its ARN or name. The application can be specified by ARN, ID, or name.<br>Minimum permissions<br>You must have the following permissions to associate a resource using the `OPTIONS` parameter set to `APPLY_APPLICATION_TAG`.<br>- `tag:GetResources`<br>- `tag:TagResources`<br>You must also have these additional permissions if you don't use the `AWSServiceCatalogAppRegistryFullAccess` policy. For more information, see [AWSServiceCatalogAppRegistryFullAccess](https://docs.aws.amazon.com/servicecatalog/latest/arguide/full.html) in the AppRegistry Administrator Guide.<br>- `resource-groups:AssociateResource`<br>- `cloudformation:UpdateStack`<br>- `cloudformation:DescribeStacks`<br>Note:<br>In addition, you must have the tagging permission defined by the Amazon Web Services service that creates the resource. For more information, see [TagResources](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_TagResources.html) in the Resource Groups Tagging API Reference.
- HTTP: `PUT /applications/{application}/resources/{resourceType}/{resource}` (success 200)
- CLI: `aws servicecatalog-appregistry associate-resource`
- boto3: `associate_resource` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:AssociateResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `tag:GetResources`, `tag:TagResources`, `resource-groups:AssociateResource`, `cloudformation:UpdateStack`, `cloudformation:DescribeStacks`

Request (`AssociateResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `application` | string | uri | yes | length 1..256; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[-.\w]+)$` | The name, ID, or ARN of the application. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | uri | yes |  | The type of resource of which the application will be associated. |
| `resource` | string | uri | yes | length 1..256; pattern `^\S+$` | The name or ID of the resource of which the application will be associated. |
| `options` | list<[AssociationOption](shapes-1.md#associationoption)> | body | no |  | Determines whether an application tag is applied or skipped. |

Response (`AssociateResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationArn` | string | body | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[a-z0-9]+$` | The Amazon resource name (ARN) of the application that was augmented with attributes. |
| `resourceArn` | string | body | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:([a-z]{2}(-gov)?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon resource name (ARN) that specifies the resource. |
| `options` | list<[AssociationOption](shapes-1.md#associationoption)> | body |  | Determines whether an application tag is applied or skipped. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateApplication`

- Creates a new application that is the top-level node in a hierarchy of related cloud resource abstractions.
- HTTP: `POST /applications` (success 201)
- CLI: `aws servicecatalog-appregistry create-application`
- boto3: `create_application` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:CreateApplication`, `servicecatalog:TagResource`

Request (`CreateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..256; pattern `^[-.\w]+$` | The name of the application. The name must be unique in the region in which you are creating the application. |
| `description` | string | body | no | length 0..1024 | The description of the application. |
| `tags` | map<string, string> | body | no | length 0..50 | Key-value pairs you can use to associate with the application. |
| `clientToken` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If you retry a request that completed successfully using the same client token and the same parameters, the retry succeeds without performing any further actions. If you retry a successful request using the same client token, but one or more of the parameters are different, the retry fails. |

Response (`CreateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `application` | [Application](shapes-1.md#application) | body |  | Information about the application. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAttributeGroup`

- Creates a new attribute group as a container for user-defined attributes. This feature enables users to have full control over their cloud application's metadata in a rich machine-readable format to facilitate integration with automated workflows and third-party tools.
- HTTP: `POST /attribute-groups` (success 201)
- CLI: `aws servicecatalog-appregistry create-attribute-group`
- boto3: `create_attribute_group` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:CreateAttributeGroup`, `servicecatalog:TagResource`

Request (`CreateAttributeGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..256; pattern `^[-.\w]+$` | The name of the attribute group. |
| `description` | string | body | no | length 0..1024 | The description of the attribute group that the user provides. |
| `attributes` | string | body | yes | length 1..8000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | A JSON string in the form of nested key-value pairs that represent the attributes in the group and describes an application and its components. |
| `tags` | map<string, string> | body | no | length 0..50 | Key-value pairs you can use to associate with the attribute group. |
| `clientToken` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If you retry a request that completed successfully using the same client token and the same parameters, the retry succeeds without performing any further actions. If you retry a successful request using the same client token, but one or more of the parameters are different, the retry fails. |

Response (`CreateAttributeGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attributeGroup` | [AttributeGroup](shapes-1.md#attributegroup) | body |  | Information about the attribute group. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteApplication`

- Deletes an application that is specified either by its application ID, name, or ARN. All associated attribute groups and resources must be disassociated from it before deleting an application.
- HTTP: `DELETE /applications/{application}` (success 200)
- CLI: `aws servicecatalog-appregistry delete-application`
- boto3: `delete_application` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:DeleteApplication`

Request (`DeleteApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `application` | string | uri | yes | length 1..256; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[-.\w]+)$` | The name, ID, or ARN of the application. |

Response (`DeleteApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `application` | [ApplicationSummary](shapes-1.md#applicationsummary) | body |  | Information about the deleted application. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAttributeGroup`

- Deletes an attribute group, specified either by its attribute group ID, name, or ARN.
- HTTP: `DELETE /attribute-groups/{attributeGroup}` (success 200)
- CLI: `aws servicecatalog-appregistry delete-attribute-group`
- boto3: `delete_attribute_group` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:DeleteAttributeGroup`

Request (`DeleteAttributeGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `attributeGroup` | string | uri | yes | length 1..512; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/attribute-groups/[-.\w]+)$` | The name, ID, or ARN of the attribute group that holds the attributes to describe the application. |

Response (`DeleteAttributeGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attributeGroup` | [AttributeGroupSummary](shapes-1.md#attributegroupsummary) | body |  | Information about the deleted attribute group. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateAttributeGroup`

- Disassociates an attribute group from an application to remove the extra attributes contained in the attribute group from the application's metadata. This operation reverts `AssociateAttributeGroup`.
- HTTP: `DELETE /applications/{application}/attribute-groups/{attributeGroup}` (success 200)
- CLI: `aws servicecatalog-appregistry disassociate-attribute-group`
- boto3: `disassociate_attribute_group` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:DisassociateAttributeGroup`

Request (`DisassociateAttributeGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `application` | string | uri | yes | length 1..256; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[-.\w]+)$` | The name, ID, or ARN of the application. |
| `attributeGroup` | string | uri | yes | length 1..512; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/attribute-groups/[-.\w]+)$` | The name, ID, or ARN of the attribute group that holds the attributes to describe the application. |

Response (`DisassociateAttributeGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationArn` | string | body | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[a-z0-9]+$` | The Amazon resource name (ARN) that specifies the application. |
| `attributeGroupArn` | string | body | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/attribute-groups/[-.\w]+$` | The Amazon resource name (ARN) that specifies the attribute group. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateResource`

- Disassociates a resource from application. Both the resource and the application can be specified either by ID or name.<br>Minimum permissions<br>You must have the following permissions to remove a resource that's been associated with an application using the `APPLY_APPLICATION_TAG` option for [AssociateResource](https://docs.aws.amazon.com/servicecatalog/latest/dg/API_app-registry_AssociateResource.html).<br>- `tag:GetResources`<br>- `tag:UntagResources`<br>You must also have the following permissions if you don't use the `AWSServiceCatalogAppRegistryFullAccess` policy. For more information, see [AWSServiceCatalogAppRegistryFullAccess](https://docs.aws.amazon.com/servicecatalog/latest/arguide/full.html) in the AppRegistry Administrator Guide.<br>- `resource-groups:DisassociateResource`<br>- `cloudformation:UpdateStack`<br>- `cloudformation:DescribeStacks`<br>Note:<br>In addition, you must have the tagging permission defined by the Amazon Web Services service that creates the resource. For more information, see [UntagResources](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_UntTagResources.html) in the Resource Groups Tagging API Reference.
- HTTP: `DELETE /applications/{application}/resources/{resourceType}/{resource}` (success 200)
- CLI: `aws servicecatalog-appregistry disassociate-resource`
- boto3: `disassociate_resource` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:DisassociateResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `tag:GetResources`, `tag:UntagResources`, `resource-groups:DisassociateResource`, `cloudformation:UpdateStack`, `cloudformation:DescribeStacks`

Request (`DisassociateResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `application` | string | uri | yes | length 1..256; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[-.\w]+)$` | The name or ID of the application. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | uri | yes |  | The type of the resource that is being disassociated. |
| `resource` | string | uri | yes | length 1..256; pattern `^\S+$` | The name or ID of the resource. |

Response (`DisassociateResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationArn` | string | body | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[a-z0-9]+$` | The Amazon resource name (ARN) that specifies the application. |
| `resourceArn` | string | body | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:([a-z]{2}(-gov)?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon resource name (ARN) that specifies the resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetApplication`

- Retrieves metadata information about one of your applications. The application can be specified by its ARN, ID, or name (which is unique within one account in one region at a given point in time). Specify by ARN or ID in automated workflows if you want to make sure that the exact same application is returned or a `ResourceNotFoundException` is thrown, avoiding the ABA addressing problem.
- HTTP: `GET /applications/{application}` (success 200)
- CLI: `aws servicecatalog-appregistry get-application`
- boto3: `get_application` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:GetApplication`

Request (`GetApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `application` | string | uri | yes | length 1..256; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[-.\w]+)$` | The name, ID, or ARN of the application. |

Response (`GetApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 26..26; pattern `^[a-z0-9]+$` | The identifier of the application. |
| `arn` | string | body | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[a-z0-9]+$` | The Amazon resource name (ARN) that specifies the application across services. |
| `name` | string | body | length 1..256; pattern `^[-.\w]+$` | The name of the application. The name must be unique in the region in which you are creating the application. |
| `description` | string | body | length 0..1024 | The description of the application. |
| `creationTime` | timestamp | body |  | The ISO-8601 formatted timestamp of the moment when the application was created. |
| `lastUpdateTime` | timestamp | body |  | The ISO-8601 formatted timestamp of the moment when the application was last updated. |
| `associatedResourceCount` | integer | body | range 0..; model default `0` | The number of top-level resources that were registered as part of this application. |
| `tags` | map<string, string> | body | length 0..50 | Key-value pairs associated with the application. |
| `integrations` | [Integrations](shapes-1.md#integrations) | body |  | The information about the integration of the application with other services, such as Resource Groups. |
| `applicationTag` | map<string, string> | body |  | A key-value pair that identifies an associated resource. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAssociatedResource`

- Gets the resource associated with the application.
- HTTP: `GET /applications/{application}/resources/{resourceType}/{resource}` (success 200)
- CLI: `aws servicecatalog-appregistry get-associated-resource`
- boto3: `get_associated_resource` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:GetAssociatedResource`
- Idempotent

Request (`GetAssociatedResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `application` | string | uri | yes | length 1..256; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[-.\w]+)$` | The name, ID, or ARN of the application. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | uri | yes |  | The type of resource associated with the application. |
| `resource` | string | uri | yes | length 1..256; pattern `^\S+$` | The name or ID of the resource associated with the application. |
| `nextToken` | string | query `nextToken` | no | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | A unique pagination token for each page of results. Make the call again with the returned token to retrieve the next page of results. |
| `resourceTagStatus` | list<[ResourceItemStatus](shapes-1.md#resourceitemstatus)> | query `resourceTagStatus` | no | length 1..4 | States whether an application tag is applied, not applied, in the process of being applied, or skipped. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. If the parameter is omitted, it defaults to 25. The value is optional. |

Response (`GetAssociatedResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resource` | [Resource](shapes-1.md#resource) | body |  | The resource associated with the application. |
| `options` | list<[AssociationOption](shapes-1.md#associationoption)> | body |  | Determines whether an application tag is applied or skipped. |
| `applicationTagResult` | [ApplicationTagResult](shapes-1.md#applicationtagresult) | body |  | The result of the application that's tag applied to a resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAttributeGroup`

- Retrieves an attribute group by its ARN, ID, or name. The attribute group can be specified by its ARN, ID, or name.
- HTTP: `GET /attribute-groups/{attributeGroup}` (success 200)
- CLI: `aws servicecatalog-appregistry get-attribute-group`
- boto3: `get_attribute_group` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:GetAttributeGroup`

Request (`GetAttributeGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `attributeGroup` | string | uri | yes | length 1..512; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/attribute-groups/[-.\w]+)$` | The name, ID, or ARN of the attribute group that holds the attributes to describe the application. |

Response (`GetAttributeGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..256; pattern `^[-.\w]+$` | The identifier of the attribute group. |
| `arn` | string | body | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/attribute-groups/[-.\w]+$` | The Amazon resource name (ARN) that specifies the attribute group across services. |
| `name` | string | body | length 1..256; pattern `^[-.\w]+$` | The name of the attribute group. |
| `description` | string | body | length 0..1024 | The description of the attribute group that the user provides. |
| `attributes` | string | body | length 1..8000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | A JSON string in the form of nested key-value pairs that represent the attributes in the group and describes an application and its components. |
| `creationTime` | timestamp | body |  | The ISO-8601 formatted timestamp of the moment the attribute group was created. |
| `lastUpdateTime` | timestamp | body |  | The ISO-8601 formatted timestamp of the moment the attribute group was last updated. This time is the same as the creationTime for a newly created attribute group. |
| `tags` | map<string, string> | body | length 0..50 | Key-value pairs associated with the attribute group. |
| `createdBy` | string | body | length 1..128; pattern `^(?!-)([a-z0-9-]+\.)+(aws\.internal\|amazonaws\.com(\.cn)?)$` | The service principal that created the attribute group. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConfiguration`

- Retrieves a `TagKey` configuration from an account.
- HTTP: `GET /configuration` (success 200)
- CLI: `aws servicecatalog-appregistry get-configuration`
- boto3: `get_configuration` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:GetConfiguration`

Request: none

Response (`GetConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [AppRegistryConfiguration](shapes-1.md#appregistryconfiguration) | body |  | Retrieves `TagKey` configuration from an account. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception)

### `ListApplications`

- Retrieves a list of all of your applications. Results are paginated.
- HTTP: `GET /applications` (success 200)
- CLI: `aws servicecatalog-appregistry list-applications`
- boto3: `list_applications` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:ListApplications`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `applications`, pageSize `maxResults`
- Idempotent

Request (`ListApplicationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | The token to use to get the next page of results after a previous API call. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The upper bound of the number of results to return (cannot exceed 25). If this parameter is omitted, it defaults to 25. This value is optional. |

Response (`ListApplicationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applications` | list<[ApplicationSummary](shapes-1.md#applicationsummary)> | body |  | This list of applications. |
| `nextToken` | string | body | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | The token to use to get the next page of results after a previous API call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAssociatedAttributeGroups`

- Lists all attribute groups that are associated with specified application. Results are paginated.
- HTTP: `GET /applications/{application}/attribute-groups` (success 200)
- CLI: `aws servicecatalog-appregistry list-associated-attribute-groups`
- boto3: `list_associated_attribute_groups` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:ListAssociatedAttributeGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `attributeGroups`, pageSize `maxResults`
- Idempotent

Request (`ListAssociatedAttributeGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `application` | string | uri | yes | length 1..256; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[-.\w]+)$` | The name or ID of the application. |
| `nextToken` | string | query `nextToken` | no | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | The token to use to get the next page of results after a previous API call. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The upper bound of the number of results to return (cannot exceed 25). If this parameter is omitted, it defaults to 25. This value is optional. |

Response (`ListAssociatedAttributeGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attributeGroups` | list<string> | body |  | A list of attribute group IDs. |
| `nextToken` | string | body | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | The token to use to get the next page of results after a previous API call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAssociatedResources`

- Lists all of the resources that are associated with the specified application. Results are paginated.<br>Note:<br>If you share an application, and a consumer account associates a tag query to the application, all of the users who can access the application can also view the tag values in all accounts that are associated with it using this API.
- HTTP: `GET /applications/{application}/resources` (success 200)
- CLI: `aws servicecatalog-appregistry list-associated-resources`
- boto3: `list_associated_resources` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:ListAssociatedResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `resources`, pageSize `maxResults`
- Idempotent

Request (`ListAssociatedResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `application` | string | uri | yes | length 1..256; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[-.\w]+)$` | The name, ID, or ARN of the application. |
| `nextToken` | string | query `nextToken` | no | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | The token to use to get the next page of results after a previous API call. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The upper bound of the number of results to return (cannot exceed 25). If this parameter is omitted, it defaults to 25. This value is optional. |

Response (`ListAssociatedResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resources` | list<[ResourceInfo](shapes-1.md#resourceinfo)> | body |  | Information about the resources. |
| `nextToken` | string | body | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | The token to use to get the next page of results after a previous API call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAttributeGroups`

- Lists all attribute groups which you have access to. Results are paginated.
- HTTP: `GET /attribute-groups` (success 200)
- CLI: `aws servicecatalog-appregistry list-attribute-groups`
- boto3: `list_attribute_groups` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:ListAttributeGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `attributeGroups`, pageSize `maxResults`
- Idempotent

Request (`ListAttributeGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | The token to use to get the next page of results after a previous API call. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The upper bound of the number of results to return (cannot exceed 25). If this parameter is omitted, it defaults to 25. This value is optional. |

Response (`ListAttributeGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attributeGroups` | list<[AttributeGroupSummary](shapes-1.md#attributegroupsummary)> | body |  | This list of attribute groups. |
| `nextToken` | string | body | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | The token to use to get the next page of results after a previous API call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAttributeGroupsForApplication`

- Lists the details of all attribute groups associated with a specific application. The results display in pages.
- HTTP: `GET /applications/{application}/attribute-group-details` (success 200)
- CLI: `aws servicecatalog-appregistry list-attribute-groups-for-application`
- boto3: `list_attribute_groups_for_application` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:ListAttributeGroupsForApplication`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `attributeGroupsDetails`, pageSize `maxResults`
- Idempotent

Request (`ListAttributeGroupsForApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `application` | string | uri | yes | length 1..256; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[-.\w]+)$` | The name or ID of the application. |
| `nextToken` | string | query `nextToken` | no | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | This token retrieves the next page of results after a previous API call. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The upper bound of the number of results to return. The value cannot exceed 25. If you omit this parameter, it defaults to 25. This value is optional. |

Response (`ListAttributeGroupsForApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attributeGroupsDetails` | list<[AttributeGroupDetails](shapes-1.md#attributegroupdetails)> | body |  | The details related to a specific attribute group. |
| `nextToken` | string | body | length 1..2024; pattern `^[A-Za-z0-9+/=]+$` | The token to use to get the next page of results after a previous API call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists all of the tags on the resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws servicecatalog-appregistry list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:([a-z]{2}(-gov)?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon resource name (ARN) that specifies the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50 | The tags on the resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutConfiguration`

- Associates a `TagKey` configuration to an account.
- HTTP: `PUT /configuration` (success 200)
- CLI: `aws servicecatalog-appregistry put-configuration`
- boto3: `put_configuration` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:PutConfiguration`

Request (`PutConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuration` | [AppRegistryConfiguration](shapes-1.md#appregistryconfiguration) | body | yes |  | Associates a `TagKey` configuration to an account. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `SyncResource`

- Syncs the resource with current AppRegistry records.<br>Specifically, the resource’s AppRegistry system tags sync with its associated application. We remove the resource's AppRegistry system tags if it does not associate with the application. The caller must have permissions to read and update the resource.
- HTTP: `POST /sync/{resourceType}/{resource}` (success 200)
- CLI: `aws servicecatalog-appregistry sync-resource`
- boto3: `sync_resource` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:SyncResource`

Request (`SyncResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | uri | yes |  | The type of resource of which the application will be associated. |
| `resource` | string | uri | yes | length 1..256; pattern `^\S+$` | An entity you can work with and specify with a name or ID. Examples include an Amazon EC2 instance, an Amazon Web Services CloudFormation stack, or an Amazon S3 bucket. |

Response (`SyncResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationArn` | string | body | pattern `^arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[a-z0-9]+$` | The Amazon resource name (ARN) that specifies the application. |
| `resourceArn` | string | body | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:([a-z]{2}(-gov)?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon resource name (ARN) that specifies the resource. |
| `actionTaken` | [SyncAction](shapes-1.md#syncaction) | body |  | The results of the output if an application is associated with an ARN value, which could be `syncStarted` or None. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified resource.<br>Each tag consists of a key and an optional value. If a tag with the same key is already associated with the resource, this action updates its value.<br>This operation returns an empty response if the call was successful.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws servicecatalog-appregistry tag-resource`
- boto3: `tag_resource` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:([a-z]{2}(-gov)?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon resource name (ARN) that specifies the resource. |
| `tags` | map<string, string> | body | yes | length 0..50 | The new or modified tags for the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from a resource.<br>This operation returns an empty response if the call was successful.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws servicecatalog-appregistry untag-resource`
- boto3: `untag_resource` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-])+:([a-z]{2}(-gov)?-[a-z]+-\d{1})?:(\d{12})?:(.*)$` | The Amazon resource name (ARN) that specifies the resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | A list of the tag keys to remove from the specified resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateApplication`

- Updates an existing application with new attributes.
- HTTP: `PATCH /applications/{application}` (success 200)
- CLI: `aws servicecatalog-appregistry update-application`
- boto3: `update_application` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:UpdateApplication`

Request (`UpdateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `application` | string | uri | yes | length 1..256; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/applications/[-.\w]+)$` | The name, ID, or ARN of the application that will be updated. |
| `name` | string | body | no | length 1..256; pattern `^[-.\w]+$`; deprecated: Name update for application is deprecated. | Deprecated: The new name of the application. The name must be unique in the region in which you are updating the application. Please do not use this field as we have stopped supporting name updates. |
| `description` | string | body | no | length 0..1024 | The new description of the application. |

Response (`UpdateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `application` | [Application](shapes-1.md#application) | body |  | The updated information of the application. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAttributeGroup`

- Updates an existing attribute group with new details.
- HTTP: `PATCH /attribute-groups/{attributeGroup}` (success 200)
- CLI: `aws servicecatalog-appregistry update-attribute-group`
- boto3: `update_attribute_group` (client `servicecatalog-appregistry`)
- IAM actions: `servicecatalog:UpdateAttributeGroup`

Request (`UpdateAttributeGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `attributeGroup` | string | uri | yes | length 1..512; pattern `^([-.\w]+)\|(arn:aws[-a-z]*:servicecatalog:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:/attribute-groups/[-.\w]+)$` | The name, ID, or ARN of the attribute group that holds the attributes to describe the application. |
| `name` | string | body | no | length 1..256; pattern `^[-.\w]+$`; deprecated: Name update for attribute group is deprecated. | Deprecated: The new name of the attribute group. The name must be unique in the region in which you are updating the attribute group. Please do not use this field as we have stopped supporting name updates. |
| `description` | string | body | no | length 0..1024 | The description of the attribute group that the user provides. |
| `attributes` | string | body | no | length 1..8000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | A JSON string in the form of nested key-value pairs that represent the attributes in the group and describes an application and its components. |

Response (`UpdateAttributeGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attributeGroup` | [AttributeGroup](shapes-1.md#attributegroup) | body |  | The updated information of the attribute group. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog-appregistry/service/2020-06-24/service-catalog-appregistry-2020-06-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `UpdateApplication`: `name` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Name update for application is deprecated.").
- Deprecated: input members of the operation `UpdateAttributeGroup`: `name` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Name update for attribute group is deprecated.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-catalog.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/servicecatalog-appregistry/2020-06-24/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/servicecatalog-appregistry/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
