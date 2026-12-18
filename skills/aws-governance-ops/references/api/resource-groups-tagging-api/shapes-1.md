---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-groups-tagging-api/service/2017-01-26/resource-groups-tagging-api-2017-01-26.json
---

# AWS Resource Groups Tagging API data types (resource-groups-tagging-api)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `resource-groups-tagging-api`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-groups-tagging-api/service/2017-01-26/resource-groups-tagging-api-2017-01-26.json#L86-L97 (shape `ConcurrentModificationException`, lines 86-97 of the model file, verbatim):

```json
    "com.amazonaws.resourcegroupstaggingapi#ConcurrentModificationException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.resourcegroupstaggingapi#ExceptionMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The request failed because the target of the operation is currently being modified by\n            a different request. Try again later.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### ComplianceDetails

- Kind: structure
- Information that shows whether a resource is compliant with the effective tag policy, including details on any noncompliant tag keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NoncompliantKeys` | list<string> | no |  | These tag keys on the resource are noncompliant with the effective tag policy. |
| `KeysWithNoncompliantValues` | list<string> | no |  | These are keys defined in the effective policy that are on the resource with either incorrect case treatment or noncompliant values. |
| `MissingTagKeys` | list<string> | no |  | These tag keys are defined as required in the `report_required_tag_for` block of the effective tag policy, but are missing from the resource. |
| `ComplianceStatus` | boolean | no |  | Whether a resource is compliant with the effective tag policy. |

### ConcurrentModificationException

- Kind: structure (error, client)
- The request failed because the target of the operation is currently being modified by a different request. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### ConstraintViolationException

- Kind: structure (error, client)
- The request failed because performing the operation would violate a constraint.<br>Some of the reasons in the following list might not apply to this specific operation.<br>- You must meet the prerequisites for using tag policies. For information, see [Prerequisites and permissions](https://docs.aws.amazon.com/tag-editor/latest/userguide/tag-policies-orgs.html#tag-policies-prereqs) in the Tagging Amazon Web Services resources and Tag Editor user guide.<br>- You must enable the tag policies service principal (`tagpolicies.tag.amazonaws.com`) to integrate with Organizations For information, see [EnableAWSServiceAccess](https://docs.aws.amazon.com/organizations/latest/APIReference/API_EnableAWSServiceAccess.html).<br>- You must have a tag policy attached to the organization root, an OU, or an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `InternalServiceException` |  |
| `InvalidParameterException` |  |

### FailureInfo

- Kind: structure
- Information about the errors that are returned for each failed resource. This information can include `InternalServiceException` and `InvalidParameterException` errors. It can also include any valid error code returned by the Amazon Web Services service that hosts the resource that the ARN key represents.<br>The following are common error codes that you might receive from other Amazon Web Services services:<br>- InternalServiceException – This can mean that the Resource Groups Tagging API didn't receive a response from another Amazon Web Services service. It can also mean that the resource type in the request is not supported by the Resource Groups Tagging API. In these cases, it's safe to retry the request and then call [GetResources](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_GetResources.html) to verify the changes.<br>- AccessDeniedException – This can mean that you need permission to call the tagging operations in the Amazon Web Services service that contains the resource. For example, to use the Resource Groups Tagging API to tag a Amazon CloudWatch alarm resource, you need permission to call both [`TagResources`](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_TagResources.html) and [`TagResource`](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_TagResource.html) in the CloudWatch API.<br>For more information on errors that are generated from other Amazon Web Services services, see the documentation for that service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusCode` | integer | no | model default `0` | The HTTP status code of the common error. |
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | The code of the common error. Valid values include `InternalServiceException`, `InvalidParameterException`, and any valid error code returned by the Amazon Web Services service that hosts the resource that you want to tag. |
| `ErrorMessage` | string | no |  | The message of the common error. |

### GroupByAttribute

- Kind: enum

| Value | Description |
|---|---|
| `TARGET_ID` |  |
| `REGION` |  |
| `RESOURCE_TYPE` |  |

### InternalServiceException

- Kind: structure (error, server)
- The request processing failed because of an unknown error, exception, or failure. You can retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### InvalidParameterException

- Kind: structure (error, client)
- The request failed because of one of the following reasons:<br>- A required parameter is missing.<br>- A provided string parameter is malformed.<br>- An provided parameter value is out of range.<br>- The target ID is invalid, unsupported, or doesn't exist.<br>- You can't access the Amazon S3 bucket for report storage. For more information, see [Amazon S3 bucket policy for report storage](https://docs.aws.amazon.com/tag-editor/latest/userguide/tag-policies-orgs.html#bucket-policy) in the Tagging Amazon Web Services resources and Tag Editor user guide.<br>- The partition specified in an ARN parameter in the request doesn't match the partition where you invoked the operation. The partition is specified by the second field of the ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### PaginationTokenExpiredException

- Kind: structure (error, client)
- The request failed because the specified `PaginationToken` has expired. A `PaginationToken` is valid for a maximum of 15 minutes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### RequiredTag

- Kind: structure
- Information that describes the required tags for a given resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  | Describes the resource type for the required tag keys. |
| `CloudFormationResourceTypes` | list<string> | no |  | Describes the CloudFormation resource type assigned the required tag keys. |
| `ReportingTagKeys` | list<string> | no |  | These tag keys are marked as `required` in the `report_required_tag_for` block of the effective tag policy. |

### ResourceTagMapping

- Kind: structure
- A list of resource ARNs and the tags (keys and values) that are associated with each.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 1..1011; pattern `^[\s\S]*$` | The ARN of the resource. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags that have been applied to one or more Amazon Web Services resources. |
| `ComplianceDetails` | [ComplianceDetails](shapes-1.md#compliancedetails) | no |  | Information that shows whether a resource is compliant with the effective tag policy, including details on any noncompliant tag keys. |

### Summary

- Kind: structure
- A count of noncompliant resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastUpdated` | string | no |  | The timestamp that shows when this summary was generated in this Region. |
| `TargetId` | string | no | length 6..68; pattern `^[a-zA-Z0-9-]*$` | The account identifier or the root identifier of the organization. If you don't know the root ID, you can call the Organizations [ListRoots](https://docs.aws.amazon.com/organizations/latest/APIReference/API_ListRoots.html) API. |
| `TargetIdType` | [TargetIdType](shapes-1.md#targetidtype) | no |  | Whether the target is an account, an OU, or the organization root. |
| `Region` | string | no | length 1..256; pattern `^[\s\S]*$` | The Amazon Web Services Region that the summary applies to. |
| `ResourceType` | string | no | length 0..256; pattern `^[\s\S]*$` | The Amazon Web Services resource type. |
| `NonCompliantResources` | long | no | model default `0` | The count of noncompliant resources. |

### Tag

- Kind: structure
- The metadata that you apply to Amazon Web Services resources to help you categorize and organize them. Each tag consists of a key and a value, both of which you define. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^[\s\S]*$` | One part of a key-value pair that makes up a tag. A key is a general label that acts like a category for more specific tag values. |
| `Value` | string | yes | length 0..256; pattern `^[\s\S]*$` | One part of a key-value pair that make up a tag. A value acts as a descriptor within a tag category (key). The value can be empty or null. |

### TagFilter

- Kind: structure
- A list of tags (keys and values) that are used to specify the associated resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^[\s\S]*$` | One part of a key-value pair that makes up a tag. A key is a general label that acts like a category for more specific tag values. |
| `Values` | list<string> | no | length 0..20 | One part of a key-value pair that make up a tag. A value acts as a descriptor within a tag category (key). The value can be empty or null. |

### TargetIdType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `OU` |  |
| `ROOT` |  |

### ThrottledException

- Kind: structure (error, client)
- The request failed because it exceeded the allowed frequency of submitted requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-groups-tagging-api/service/2017-01-26/resource-groups-tagging-api-2017-01-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
