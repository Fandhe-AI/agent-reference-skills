---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elb-proxy/service/2026-11-20/elb-proxy-2026-11-20.json
---

# Elastic Load Balancing for Envoy data types (elb-proxy)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `elb-proxy`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elb-proxy/service/2026-11-20/elb-proxy-2026-11-20.json#L2595-L2608 (shape `ProxyConfigurationUpdateDetails`, lines 2595-2608 of the model file, verbatim):

```json
    "com.amazonaws.elbproxy#ProxyConfigurationUpdateDetails": {
      "type": "structure",
      "members": {
        "newConfigurationMetadata": {
          "target": "com.amazonaws.elbproxy#ConfigurationMetadata",
          "traits": {
            "smithy.api#documentation": "The configuration metadata for the configuration that was submitted with\nthis update."
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "Details about an update to a proxy's configuration."
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The user does not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error |

### Attribute

- Kind: structure
- A key-value attribute for a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..1024 | The key of the attribute. |
| `value` | string | yes | length ..2048 | The value of the attribute. |

### AttributeDetails

- Kind: structure
- A key-value attribute for a proxy, including its default value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..1024 | The key of the attribute. |
| `value` | string | yes | length ..2048 | The value of the attribute. |
| `defaultValue` | string | no | length ..2048 | The default value of the attribute. |

### CertificateAssociation

- Kind: structure
- An association between an ACM certificate and a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateArn` | string | yes | length 1..512; pattern `^arn:[a-z0-9\-]+:acm:[a-z0-9\-]+:[0-9]{12}:certificate/.+$` | The Amazon Resource Name (ARN) of the ACM certificate. |
| `status` | [CertificateAssociationStatus](shapes-1.md#certificateassociationstatus) | yes |  | The status of the association. |
| `createdAt` | timestamp | no |  | The date and time that the association was created. |

### CertificateAssociationStatus

- Kind: structure
- The status of a certificate association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [CertificateAssociationStatusCode](shapes-1.md#certificateassociationstatuscode) | yes |  | The status code of the association. |
| `reasons` | list<[CertificateAssociationStatusReason](shapes-1.md#certificateassociationstatusreason)> | yes |  | The reasons for the current status of the association. |

### CertificateAssociationStatusCode

- Kind: enum
- The status code of a certificate association.

| Value | Description |
|---|---|
| `associate-in-progress` | The certificate is being associated with the proxy. |
| `active` | The certificate is associated and available to the proxy. |
| `associate-failed` | The certificate could not be associated with the proxy. To retry, call AssociateCertificate again. |
| `disassociate-in-progress` | The certificate is being removed from the proxy. |
| `disassociated` | The certificate is not associated with the proxy. |

### CertificateAssociationStatusReason

- Kind: structure
- A reason for the current status of a certificate association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes |  | The status reason code. |
| `message` | string | no |  | The status reason message. |

### ConfigurationArchive

- Kind: structure
- The configuration archive for a proxy. This is a bundle of the files referenced by the configuration file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configurationBytes` | blob | yes | length ..52428800; sensitive | The contents of the configuration archive. |

### ConfigurationFile

- Kind: structure
- The configuration file for a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configurationBytes` | blob | yes | length ..1048576; sensitive | The contents of the configuration file. |

### ConfigurationMetadata

- Kind: structure
- The configuration metadata for a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configFileHash` | string | no |  | The SHA-256 hash of the configuration file. |
| `configArchiveHash` | string | no |  | The SHA-256 hash of the configuration archive. This value is absent when the proxy does not have a configuration archive. |
| `configFileLastUpdatedAt` | timestamp | no |  | The date and time that the configuration file was last updated. |
| `configArchiveLastUpdatedAt` | timestamp | no |  | The date and time that the configuration archive was last updated. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred while processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error |

### OperationNotPermittedException

- Kind: structure (error, client, HTTP 400)
- The requested operation is not permitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error |

### PriorRequestNotCompletedException

- Kind: structure (error, client)
- The request could not be completed because a prior request has not yet completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error |

### ProxyConfiguration

- Kind: structure
- The configuration for a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configurationFile` | [ConfigurationFile](shapes-1.md#configurationfile) | no |  | The configuration file for the proxy. |
| `configurationArchive` | [ConfigurationArchive](shapes-1.md#configurationarchive) | no |  | The configuration archive for the proxy. This is a bundle of the files referenced by the configuration file. |

### ProxyConfigurationUpdateDetails

- Kind: structure
- Details about an update to a proxy's configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `newConfigurationMetadata` | [ConfigurationMetadata](shapes-1.md#configurationmetadata) | no |  | The configuration metadata for the configuration that was submitted with this update. |

### ProxyIpAddressingConfiguration

- Kind: structure
- The IP addressing configuration for a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ipv4Addressability` | [ProxyIpv4Addressability](shapes-1.md#proxyipv4addressability) | yes |  | The IPv4 addressability setting for the proxy. |
| `ipv6Addressability` | [ProxyIpv6Addressability](shapes-1.md#proxyipv6addressability) | yes |  | The IPv6 addressability setting for the proxy. |

### ProxyIpConfiguration

- Kind: structure
- The IP configuration for a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ipAddressingConfiguration` | [ProxyIpAddressingConfiguration](shapes-1.md#proxyipaddressingconfiguration) | yes |  | The IP addressing configuration for the proxy. |

### ProxyIpv4Addressability

- Kind: enum
- The IPv4 addressability setting for a proxy.

| Value | Description |
|---|---|
| `off` | The proxy is not IPv4-addressable. |
| `internet-facing` | The proxy is IPv4-addressable for both internet-facing and internal clients. |
| `internal` | The proxy is IPv4-addressable for internal clients only. |

### ProxyIpv6Addressability

- Kind: enum
- The IPv6 addressability setting for a proxy.

| Value | Description |
|---|---|
| `off` | The proxy is not IPv6-addressable. |
| `internet-facing` | The proxy is IPv6-addressable for both internet-facing and internal clients. |
| `internal` | The proxy is IPv6-addressable for internal clients only. |

### ProxyNetworkConfiguration

- Kind: structure
- The network configuration for a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ipConfiguration` | [ProxyIpConfiguration](shapes-1.md#proxyipconfiguration) | yes |  | The IP configuration for the proxy. |
| `vpcConfiguration` | [ProxyVpcConfiguration](shapes-1.md#proxyvpcconfiguration) | yes |  | The VPC configuration for the proxy. |

### ProxyNetworkUserConfiguration

- Kind: structure
- The network configuration for a proxy, used by mutating operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ipConfiguration` | [ProxyIpConfiguration](shapes-1.md#proxyipconfiguration) | yes |  | The IP configuration for the proxy. |
| `vpcConfiguration` | [ProxyVpcUserConfiguration](shapes-1.md#proxyvpcuserconfiguration) | yes |  | The VPC configuration for the proxy. |

### ProxyStatus

- Kind: structure
- The status of a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [ProxyStatusCode](shapes-1.md#proxystatuscode) | yes |  | The status code of the proxy. |
| `reasons` | list<[ProxyStatusReason](shapes-1.md#proxystatusreason)> | yes |  | The reasons for the current status of the proxy. |

### ProxyStatusCode

- Kind: enum
- The status code of a proxy.

| Value | Description |
|---|---|
| `action-required` | The proxy may be impaired and requires action. |
| `active` | The proxy is active. |
| `create-failed` | The proxy failed to create. |
| `create-in-progress` | The proxy is being created. |
| `deleted` | The proxy has been deleted. |
| `delete-in-progress` | The proxy is being deleted. |
| `update-in-progress` | The proxy is updating its version. |
| `cancel-update-in-progress` | The proxy is cancelling a version update and reverting to its previous version. |

### ProxyStatusReason

- Kind: structure
- A reason for the current status of a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes |  | The status reason code. |
| `target` | string | no |  | The target resource of the status reason. |
| `message` | string | no |  | The status reason message. |

### ProxySummary

- Kind: structure
- Summary information about a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1..2048 | The Amazon Resource Name (ARN) of the proxy. |
| `name` | string | no | length 1..32; pattern `(^[a-zA-Z0-9]+$\|^[a-zA-Z0-9][a-zA-Z0-9-]*[a-zA-Z0-9]$)` | The name of the proxy. |
| `type` | [ProxyType](shapes-1.md#proxytype) | no |  | The type of proxy. |
| `dnsName` | string | no |  | The DNS name of the proxy. |
| `vpcId` | string | no |  | The ID of the VPC. |
| `status` | [ProxyStatus](shapes-1.md#proxystatus) | no |  | The status of the proxy. |
| `createdAt` | timestamp | no |  | The date and time that the proxy was created. |

### ProxyType

- Kind: enum
- The type of proxy.

| Value | Description |
|---|---|
| `envoy` |  |

### ProxyUpdateDetails

- Kind: union
- Details about a proxy update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [ProxyConfigurationUpdateDetails](shapes-1.md#proxyconfigurationupdatedetails) | no |  | Details about an update to the proxy's configuration. |

### ProxyUpdatePropagationStatus

- Kind: enum
- Whether the configuration submitted with a proxy update was applied to all proxy nodes.

| Value | Description |
|---|---|
| `in-progress` | The configuration is being applied to the proxy nodes. |
| `complete` | The configuration was applied to all proxy nodes. |
| `skipped` | A newer update replaced this update before it was applied to all proxy nodes. |
| `failed` | The update failed to apply. |
| `cancelled` | The update was cancelled before it was applied to all proxy nodes. |

### ProxyUpdateState

- Kind: structure
- The state of a proxy update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `validationStatus` | [ProxyUpdateValidationStatus](shapes-1.md#proxyupdatevalidationstatus) | yes |  | Whether the configuration submitted with the update works. An update is valid once it is successfully applied to at least one proxy node. |
| `propagationStatus` | [ProxyUpdatePropagationStatus](shapes-1.md#proxyupdatepropagationstatus) | yes |  | Whether the configuration submitted with the update was applied to all proxy nodes. |
| `reasons` | list<string> | no |  | The reasons for the current state of the update. |

### ProxyUpdateSummary

- Kind: structure
- Summary information about a proxy update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `updateId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The ID of the update. |
| `type` | [ProxyUpdateType](shapes-1.md#proxyupdatetype) | yes |  | The type of the update. |
| `validationStatus` | [ProxyUpdateValidationStatus](shapes-1.md#proxyupdatevalidationstatus) | yes |  | Whether the configuration submitted with the update works. |
| `propagationStatus` | [ProxyUpdatePropagationStatus](shapes-1.md#proxyupdatepropagationstatus) | yes |  | Whether the configuration submitted with the update was applied to all proxy nodes. |
| `submittedAt` | timestamp | yes |  | The date and time that the update was submitted. |
| `validatedAt` | timestamp | no |  | The date and time that the update was first successfully applied to a proxy node. This value is absent until the update is valid. |
| `completedAt` | timestamp | no |  | The date and time that the update's propagation status became `complete`, `failed`, or `cancelled`. This value is absent while the update is `in-progress` or `skipped`. |

### ProxyUpdateType

- Kind: enum
- The type of a proxy update.

| Value | Description |
|---|---|
| `update-proxy-configuration` | An update to the proxy's configuration. |

### ProxyUpdateValidationStatus

- Kind: enum
- Whether the configuration submitted with a proxy update works.

| Value | Description |
|---|---|
| `not-validated` | No proxy node has applied or rejected the configuration. |
| `valid` | The configuration was successfully applied to at least one proxy node. |
| `invalid` | Proxy nodes failed to apply the configuration. |

### ProxyVersionSummary

- Kind: structure
- Information about a proxy version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ProxyType](shapes-1.md#proxytype) | yes |  | The type of proxy. |
| `version` | string | yes | length 1..64; pattern `^\d+\.\d+$` | The version of the proxy software, in `major.minor` format. |

### ProxyVpcConfiguration

- Kind: structure
- The VPC configuration for a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcId` | string | no |  | The ID of the VPC. |
| `availabilityZones` | list<[SubnetAndZone](shapes-1.md#subnetandzone)> | yes |  | The Availability Zones used by the proxy. |
| `securityGroups` | list<[SecurityGroupDetails](shapes-1.md#securitygroupdetails)> | yes | length 1.. | The security groups used by the proxy. |

### ProxyVpcUserConfiguration

- Kind: structure
- The VPC configuration for a proxy, used by mutating operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnets` | list<[SubnetDetails](shapes-1.md#subnetdetails)> | yes | length 1.. | The subnets used by the proxy. |
| `securityGroups` | list<[SecurityGroupDetails](shapes-1.md#securitygroupdetails)> | yes | length 1.. | The security groups used by the proxy. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a resource that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error |

### SecurityGroupDetails

- Kind: structure
- The details of a security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `securityGroupId` | string | yes | length 1..1024; pattern `^sg-.+$` | The ID of the security group. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error |
| `quotaCode` | string | no |  | The ID of the service quota that was exceeded. |
| `resourceId` | string | no |  | The ID of the resource that caused the service quota to be exceeded. |
| `resourceType` | string | no |  | The type of the resource that caused the service quota to be exceeded. |
| `serviceCode` | string | no |  | The code of the service associated with the exceeded quota. |

### SubnetAndZone

- Kind: structure
- A subnet and its associated Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetId` | string | yes | length 1..1024; pattern `^subnet-.+$` | The ID of the subnet. |
| `zoneId` | string | yes |  | The ID of the Availability Zone. |
| `zoneName` | string | no |  | The name of the Availability Zone (for example, `us-east-1a`). |

### SubnetDetails

- Kind: structure
- The details of a subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetId` | string | yes | length 1..1024; pattern `^subnet-.+$` | The ID of the subnet. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The limit on the number of requests per second was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error |

### UpdateProxyVpcConfiguration

- Kind: structure
- The updated VPC configuration for a proxy. You must provide at least one of `subnets` or `securityGroups`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnets` | list<[SubnetDetails](shapes-1.md#subnetdetails)> | no | length 1.. | The updated subnets for the proxy. |
| `securityGroups` | list<[SecurityGroupDetails](shapes-1.md#securitygroupdetails)> | no | length 1.. | The updated security groups for the proxy. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input does not satisfy the constraints specified by an AWS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elb-proxy/service/2026-11-20/elb-proxy-2026-11-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
