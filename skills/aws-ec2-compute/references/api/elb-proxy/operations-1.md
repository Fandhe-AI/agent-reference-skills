---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elb-proxy/service/2026-11-20/elb-proxy-2026-11-20.json
---

# Elastic Load Balancing for Envoy operations (elb-proxy)

## Signature / Usage

Operations of `elb-proxy` (sdkId `ELB Proxy`, protocol `rpcv2Cbor`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateCertificate`

- Associates an ACM certificate with the specified Proxy.
- HTTP: `POST /service/ELBProxy/operation/AssociateCertificate` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy associate-certificate`
- boto3: `associate_certificate` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:AssociateCertificate`
- Idempotent

Request (`AssociateCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |
| `certificateIdentifier` | string | yes | length 1..512; pattern `^arn:[a-z0-9\-]+:acm:[a-z0-9\-]+:[0-9]{12}:certificate/.+$` | The Amazon Resource Name (ARN) of the ACM certificate. |

Response (`AssociateCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `certificateAssociation` | [CertificateAssociation](shapes-1.md#certificateassociation) |  | The certificate association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `AssociateCertificate`, lines 62-79 of the model file, verbatim): To associate a certificate with a proxy

```json
          {
            "title": "To associate a certificate with a proxy",
            "documentation": "The following example associates the specified ACM certificate with the specified proxy.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "certificateIdentifier": "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012"
            },
            "output": {
              "certificateAssociation": {
                "certificateArn": "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012",
                "status": {
                  "code": "associate-in-progress",
                  "reasons": []
                },
                "createdAt": 1795195800
              }
            }
          }
```

### `CreateProxy`

- Creates a proxy. A proxy is a fully managed, Envoy-based proxy that runs your Envoy configuration on Amazon EC2 instances inside your own virtual private cloud (VPC). AWS provisions and scales the proxy, upgrades the Envoy version, patches the operating system, and monitors its health.
- HTTP: `POST /service/ELBProxy/operation/CreateProxy` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy create-proxy`
- boto3: `create_proxy` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:CreateProxy`, `elasticloadbalancing:TagResource`, `iam:PassRole`

Request (`CreateProxyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..32; pattern `(^[a-zA-Z0-9]+$\|^[a-zA-Z0-9][a-zA-Z0-9-]*[a-zA-Z0-9]$)` | The name of the proxy. The name must be unique within your account for the Region. The valid characters are a-z, 0-9, and hyphens (-). You can't use a hyphen as the first or last character. |
| `type` | [ProxyType](shapes-1.md#proxytype) | yes |  | The type of proxy. |
| `proxyVersion` | string | yes | length 1..64; pattern `^\d+\.\d+$` | The version of the proxy software, in `major.minor` format. |
| `roleArn` | string | yes | length 20..2048; pattern `^arn:[a-z-]+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that provides permissions to the code that your Envoy configuration runs on the proxy, such as filters and extensions. These are the permissions that this code needs when it calls AWS services. |
| `configuration` | [ProxyConfiguration](shapes-1.md#proxyconfiguration) | yes |  | The configuration for the proxy. |
| `networkConfiguration` | [ProxyNetworkUserConfiguration](shapes-1.md#proxynetworkuserconfiguration) | yes |  | The network configuration for the proxy. |
| `attributes` | list<[Attribute](shapes-1.md#attribute)> | no |  | The attributes for the proxy. Attributes can be changed after creation. Attributes that you don't specify are set to their default values. |
| `customerKmsKeyArn` | string | no | length 1..2048; pattern `^arn:[a-z-]+:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+$` | The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. If you don't specify a key, the default service-owned key is used. |
| `tags` | map<string, string> | no | length ..200 | The tags for the proxy. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateProxyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 1..2048 | The Amazon Resource Name (ARN) of the proxy. |
| `name` | string | length 1..32; pattern `(^[a-zA-Z0-9]+$\|^[a-zA-Z0-9][a-zA-Z0-9-]*[a-zA-Z0-9]$)` | The name of the proxy. |
| `type` | [ProxyType](shapes-1.md#proxytype) |  | The type of proxy. |
| `proxyVersion` | string | length 1..64; pattern `^\d+\.\d+$` | The version of the proxy software. |
| `dnsName` | string |  | The DNS name of the proxy. |
| `roleArn` | string | length 20..2048; pattern `^arn:[a-z-]+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that provides permissions to the code that your Envoy configuration runs on the proxy, such as filters and extensions. These are the permissions that this code needs when it calls AWS services. |
| `networkConfiguration` | [ProxyNetworkConfiguration](shapes-1.md#proxynetworkconfiguration) |  | The network configuration for the proxy. |
| `status` | [ProxyStatus](shapes-1.md#proxystatus) |  | The status of the proxy. |
| `configurationMetadata` | [ConfigurationMetadata](shapes-1.md#configurationmetadata) |  | The configuration metadata for the proxy. |
| `createdAt` | timestamp |  | The date and time that the proxy was created. |
| `customerKmsKeyArn` | string | length 1..2048; pattern `^arn:[a-z-]+:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+$` | The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. This value is absent when the proxy uses the default service-owned key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateProxy`, lines 466-557 of the model file, verbatim): To create a proxy

```json
          {
            "title": "To create a proxy",
            "documentation": "The following example creates a proxy with the specified name, Envoy version, IAM role, and configuration file. The proxy is internet-facing over IPv4, runs in the specified subnets with the specified security group, and has deletion protection enabled.",
            "input": {
              "name": "my-proxy",
              "type": "envoy",
              "proxyVersion": "1.40",
              "roleArn": "arn:aws:iam::123456789012:role/my-proxy-role",
              "configuration": {
                "configurationFile": {
                  "configurationBytes": "c3RhdGljX3Jlc291cmNlczoge30K"
                }
              },
              "networkConfiguration": {
                "ipConfiguration": {
                  "ipAddressingConfiguration": {
                    "ipv4Addressability": "internet-facing",
                    "ipv6Addressability": "off"
                  }
                },
                "vpcConfiguration": {
                  "subnets": [
                    {
                      "subnetId": "subnet-8360a9e7"
                    },
                    {
                      "subnetId": "subnet-b7d581c0"
                    }
                  ],
                  "securityGroups": [
                    {
                      "securityGroupId": "sg-903004f8"
                    }
                  ]
                }
              },
              "attributes": [
                {
                  "key": "deletion_protection.enabled",
                  "value": "true"
                }
              ],
              "tags": {
                "Environment": "production"
              }
            },
            "output": {
              "arn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "name": "my-proxy",
              "type": "envoy",
              "proxyVersion": "1.40",
              "dnsName": "my-proxy-1234567890.elb-proxy.us-east-1.on.aws",
              "roleArn": "arn:aws:iam::123456789012:role/my-proxy-role",
              "networkConfiguration": {
                "ipConfiguration": {
                  "ipAddressingConfiguration": {
                    "ipv4Addressability": "internet-facing",
                    "ipv6Addressability": "off"
                  }
                },
                "vpcConfiguration": {
                  "vpcId": "vpc-1a2b3c4d",
                  "availabilityZones": [
                    {
                      "subnetId": "subnet-8360a9e7",
                      "zoneId": "use1-az1",
                      "zoneName": "us-east-1a"
                    },
                    {
                      "subnetId": "subnet-b7d581c0",
                      "zoneId": "use1-az2",
                      "zoneName": "us-east-1b"
                    }
                  ],
                  "securityGroups": [
                    {
                      "securityGroupId": "sg-903004f8"
                    }
                  ]
                }
              },
              "status": {
                "code": "create-in-progress",
                "reasons": []
              },
              "configurationMetadata": {
                "configFileHash": "6b9dfd96fbb077f7e4cabcb5c1be57761b474afc18499d77b6bd49cfb03b3466",
                "configFileLastUpdatedAt": 1795194000
              },
              "createdAt": 1795194000
            }
          }
```

### `DeleteProxy`

- Deletes a proxy.
- HTTP: `POST /service/ELBProxy/operation/DeleteProxy` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy delete-proxy`
- boto3: `delete_proxy` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:DeleteProxy`
- Idempotent

Request (`DeleteProxyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |

Response (`DeleteProxyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 1..2048 | The Amazon Resource Name (ARN) of the proxy. |
| `name` | string | length 1..32; pattern `(^[a-zA-Z0-9]+$\|^[a-zA-Z0-9][a-zA-Z0-9-]*[a-zA-Z0-9]$)` | The name of the proxy. |
| `status` | [ProxyStatus](shapes-1.md#proxystatus) |  | The status of the proxy. |

Errors: [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteProxy`, lines 741-755 of the model file, verbatim): To delete a proxy

```json
          {
            "title": "To delete a proxy",
            "documentation": "The following example deletes the specified proxy. You must turn off deletion protection before you can delete a proxy.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef"
            },
            "output": {
              "arn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "name": "my-proxy",
              "status": {
                "code": "delete-in-progress",
                "reasons": []
              }
            }
          }
```

### `DisassociateCertificate`

- Disassociates an ACM certificate from the specified proxy.
- HTTP: `POST /service/ELBProxy/operation/DisassociateCertificate` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy disassociate-certificate`
- boto3: `disassociate_certificate` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:DisassociateCertificate`
- Idempotent

Request (`DisassociateCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |
| `certificateIdentifier` | string | yes | length 1..512; pattern `^arn:[a-z0-9\-]+:acm:[a-z0-9\-]+:[0-9]{12}:certificate/.+$` | The Amazon Resource Name (ARN) of the ACM certificate. |

Response (`DisassociateCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `certificateAssociation` | [CertificateAssociation](shapes-1.md#certificateassociation) |  | The certificate association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DisassociateCertificate`, lines 831-848 of the model file, verbatim): To disassociate a certificate from a proxy

```json
          {
            "title": "To disassociate a certificate from a proxy",
            "documentation": "The following example disassociates the specified ACM certificate from the specified proxy.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "certificateIdentifier": "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012"
            },
            "output": {
              "certificateAssociation": {
                "certificateArn": "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012",
                "status": {
                  "code": "disassociate-in-progress",
                  "reasons": []
                },
                "createdAt": 1795195800
              }
            }
          }
```

### `GetProxy`

- Retrieves information about the specified proxy.
- HTTP: `POST /service/ELBProxy/operation/GetProxy` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy get-proxy`
- boto3: `get_proxy` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:GetProxy`
- Read-only

Request (`GetProxyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |

Response (`GetProxyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 1..2048 | The Amazon Resource Name (ARN) of the proxy. |
| `name` | string | length 1..32; pattern `(^[a-zA-Z0-9]+$\|^[a-zA-Z0-9][a-zA-Z0-9-]*[a-zA-Z0-9]$)` | The name of the proxy. |
| `type` | [ProxyType](shapes-1.md#proxytype) |  | The type of proxy. |
| `proxyVersion` | string | length 1..64; pattern `^\d+\.\d+$` | The version of the proxy software. |
| `dnsName` | string |  | The DNS name of the proxy. |
| `roleArn` | string | length 20..2048; pattern `^arn:[a-z-]+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that provides permissions to the code that your Envoy configuration runs on the proxy, such as filters and extensions. These are the permissions that this code needs when it calls AWS services. |
| `networkConfiguration` | [ProxyNetworkConfiguration](shapes-1.md#proxynetworkconfiguration) |  | The network configuration for the proxy. |
| `status` | [ProxyStatus](shapes-1.md#proxystatus) |  | The status of the proxy. |
| `configurationMetadata` | [ConfigurationMetadata](shapes-1.md#configurationmetadata) |  | The configuration metadata for the proxy. |
| `createdAt` | timestamp |  | The date and time that the proxy was created. |
| `customerKmsKeyArn` | string | length 1..2048; pattern `^arn:[a-z-]+:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+$` | The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. This value is absent when the proxy uses the default service-owned key. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetProxy`, lines 1303-1354 of the model file, verbatim): To get information about a proxy

```json
          {
            "title": "To get information about a proxy",
            "documentation": "The following example gets information about the specified proxy.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef"
            },
            "output": {
              "arn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "name": "my-proxy",
              "type": "envoy",
              "proxyVersion": "1.40",
              "dnsName": "my-proxy-1234567890.elb-proxy.us-east-1.on.aws",
              "roleArn": "arn:aws:iam::123456789012:role/my-proxy-role",
              "networkConfiguration": {
                "ipConfiguration": {
                  "ipAddressingConfiguration": {
                    "ipv4Addressability": "internet-facing",
                    "ipv6Addressability": "off"
                  }
                },
                "vpcConfiguration": {
                  "vpcId": "vpc-1a2b3c4d",
                  "availabilityZones": [
                    {
                      "subnetId": "subnet-8360a9e7",
                      "zoneId": "use1-az1",
                      "zoneName": "us-east-1a"
                    },
                    {
                      "subnetId": "subnet-b7d581c0",
                      "zoneId": "use1-az2",
                      "zoneName": "us-east-1b"
                    }
                  ],
                  "securityGroups": [
                    {
                      "securityGroupId": "sg-903004f8"
                    }
                  ]
                }
              },
              "status": {
                "code": "active",
                "reasons": []
              },
              "configurationMetadata": {
                "configFileHash": "6b9dfd96fbb077f7e4cabcb5c1be57761b474afc18499d77b6bd49cfb03b3466",
                "configFileLastUpdatedAt": 1795194000
              },
              "createdAt": 1795194000
            }
          }
```

### `GetProxyAttributes`

- Retrieves the attributes for the specified proxy.
- HTTP: `POST /service/ELBProxy/operation/GetProxyAttributes` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy get-proxy-attributes`
- boto3: `get_proxy_attributes` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:GetProxyAttributes`
- Read-only

Request (`GetProxyAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |

Response (`GetProxyAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `attributes` | list<[AttributeDetails](shapes-1.md#attributedetails)> |  | The attributes for the proxy. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetProxyAttributes`, lines 1445-1484 of the model file, verbatim): To get the attributes for a proxy

```json
          {
            "title": "To get the attributes for a proxy",
            "documentation": "The following example gets the attributes for the specified proxy. The output includes the default value of each attribute that you can update.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef"
            },
            "output": {
              "attributes": [
                {
                  "key": "ddos_protection.syn_cookie.mode",
                  "value": "reactive",
                  "defaultValue": "reactive"
                },
                {
                  "key": "deletion_protection.enabled",
                  "value": "true",
                  "defaultValue": "false"
                },
                {
                  "key": "envoy.component_log_level",
                  "value": "",
                  "defaultValue": ""
                },
                {
                  "key": "envoy.log_level",
                  "value": "warn",
                  "defaultValue": "warn"
                },
                {
                  "key": "waf.fail_open.enabled",
                  "value": "false",
                  "defaultValue": "false"
                },
                {
                  "key": "waf.web_acl_arn",
                  "value": ""
                }
              ]
            }
          }
```

### `GetProxyConfigurationContents`

- Retrieves the configuration file, the configuration archive, or both for the specified proxy. This operation is separate from GetProxy so that you can grant access to proxy metadata without granting access to the configuration content.
- HTTP: `POST /service/ELBProxy/operation/GetProxyConfigurationContents` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy get-proxy-configuration-contents`
- boto3: `get_proxy_configuration_contents` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:GetProxyConfigurationContents`
- Read-only

Request (`GetProxyConfigurationContentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |
| `includeConfigFile` | boolean | no |  | Indicates whether to include the configuration file contents in the response. The default is `false`. |
| `includeConfigArchive` | boolean | no |  | Indicates whether to include the configuration archive contents in the response. The default is `false`. |

Response (`GetProxyConfigurationContentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `configurationFileContents` | blob | length ..1048576; sensitive | The configuration file contents. Populated only if `includeConfigFile` was `true`. |
| `configurationArchiveContents` | blob | length ..52428800; sensitive | The configuration archive contents. Populated only if `includeConfigArchive` was `true`. |
| `configurationMetadata` | [ConfigurationMetadata](shapes-1.md#configurationmetadata) |  | The configuration metadata for the proxy. |
| `customerKmsKeyArn` | string | length 1..2048; pattern `^arn:[a-z-]+:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+$` | CMK ARN used to encrypt the proxy's configuration content |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetProxyConfigurationContents`, lines 1540-1555 of the model file, verbatim): To get the configuration for a proxy

```json
          {
            "title": "To get the configuration for a proxy",
            "documentation": "The following example gets the configuration file for the specified proxy. The configuration archive isn't included.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "includeConfigFile": true,
              "includeConfigArchive": false
            },
            "output": {
              "configurationFileContents": "c3RhdGljX3Jlc291cmNlczoKICBsaXN0ZW5lcnM6IFtdCg==",
              "configurationMetadata": {
                "configFileHash": "29a5eb3bdf714ff29cc52e1a3723894b9f746416e1e541fddfad0a3963aed98c",
                "configFileLastUpdatedAt": 1795197600
              }
            }
          }
```

### `GetProxyUpdate`

- Retrieves information about the specified proxy update.
- HTTP: `POST /service/ELBProxy/operation/GetProxyUpdate` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy get-proxy-update`
- boto3: `get_proxy_update` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:GetProxyUpdate`
- Read-only

Request (`GetProxyUpdateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |
| `updateIdentifier` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The ID of the update. |

Response (`GetProxyUpdateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `proxyArn` | string | length 1..2048 | The Amazon Resource Name (ARN) of the proxy. |
| `updateId` | string | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The ID of the update. |
| `state` | [ProxyUpdateState](shapes-1.md#proxyupdatestate) |  | The state of the update. |
| `details` | [ProxyUpdateDetails](shapes-1.md#proxyupdatedetails) |  | Details about the update. |
| `submittedAt` | timestamp |  | The date and time that the update was submitted. |
| `validatedAt` | timestamp |  | The date and time that the update was first successfully applied to a proxy node. This value is absent until the update is valid. |
| `completedAt` | timestamp |  | The date and time that the update's propagation status became `complete`, `failed`, or `cancelled`. This value is absent while the update is `in-progress` or `skipped`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetProxyUpdate`, lines 1734-1760 of the model file, verbatim): To get information about a proxy update

```json
          {
            "title": "To get information about a proxy update",
            "documentation": "The following example gets information about the specified update for the specified proxy. The configuration is valid and was applied to all proxy nodes.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "updateIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "proxyArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "updateId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "state": {
                "validationStatus": "valid",
                "propagationStatus": "complete"
              },
              "details": {
                "configuration": {
                  "newConfigurationMetadata": {
                    "configFileHash": "29a5eb3bdf714ff29cc52e1a3723894b9f746416e1e541fddfad0a3963aed98c",
                    "configFileLastUpdatedAt": 1795197600
                  }
                }
              },
              "submittedAt": 1795197600,
              "validatedAt": 1795197660,
              "completedAt": 1795197720
            }
          }
```

### `ListCertificateAssociations`

- Lists the ACM certificate associations for the specified proxy.
- HTTP: `POST /service/ELBProxy/operation/ListCertificateAssociations` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy list-certificate-associations`
- boto3: `list_certificate_associations` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:ListCertificateAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListCertificateAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | no | length 1..1024 | A pagination token for the next page of results. |

Response (`ListCertificateAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[CertificateAssociation](shapes-1.md#certificateassociation)> |  | Information about the certificate associations. |
| `nextToken` | string | length 1..1024 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListCertificateAssociations`, lines 1953-1971 of the model file, verbatim): To list the certificate associations for a proxy

```json
          {
            "title": "To list the certificate associations for a proxy",
            "documentation": "The following example lists the ACM certificates associated with the specified proxy.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef"
            },
            "output": {
              "items": [
                {
                  "certificateArn": "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012",
                  "status": {
                    "code": "active",
                    "reasons": []
                  },
                  "createdAt": 1795195800
                }
              ]
            }
          }
```

### `ListProxies`

- Lists the proxies owned by the caller account.
- HTTP: `POST /service/ELBProxy/operation/ListProxies` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy list-proxies`
- boto3: `list_proxies` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:ListProxies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListProxiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | no | length 1..1024 | A pagination token for the next page of results. |

Response (`ListProxiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[ProxySummary](shapes-1.md#proxysummary)> |  | Information about the proxies. |
| `nextToken` | string | length 1..1024 | If there are additional results, a pagination token for the next page of results. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListProxies`, lines 2050-2070 of the model file, verbatim): To list your proxies

```json
          {
            "title": "To list your proxies",
            "documentation": "The following example lists the proxies owned by the calling account.",
            "input": {},
            "output": {
              "items": [
                {
                  "arn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
                  "name": "my-proxy",
                  "type": "envoy",
                  "dnsName": "my-proxy-1234567890.elb-proxy.us-east-1.on.aws",
                  "vpcId": "vpc-1a2b3c4d",
                  "status": {
                    "code": "active",
                    "reasons": []
                  },
                  "createdAt": 1795194000
                }
              ]
            }
          }
```

### `ListProxyUpdates`

- Lists the updates for the specified proxy, most recently submitted first.
- HTTP: `POST /service/ELBProxy/operation/ListProxyUpdates` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy list-proxy-updates`
- boto3: `list_proxy_updates` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:ListProxyUpdates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListProxyUpdatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | no | length 1..1024 | A pagination token for the next page of results. |

Response (`ListProxyUpdatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[ProxyUpdateSummary](shapes-1.md#proxyupdatesummary)> |  | Information about the updates for the proxy. |
| `nextToken` | string | length 1..1024 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListProxyUpdates`, lines 2164-2183 of the model file, verbatim): To list the updates for a proxy

```json
          {
            "title": "To list the updates for a proxy",
            "documentation": "The following example lists the updates for the specified proxy.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef"
            },
            "output": {
              "items": [
                {
                  "updateId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "type": "update-proxy-configuration",
                  "validationStatus": "valid",
                  "propagationStatus": "complete",
                  "submittedAt": 1795197600,
                  "validatedAt": 1795197660,
                  "completedAt": 1795197720
                }
              ]
            }
          }
```

### `ListProxyVersions`

- Lists the available proxy versions.
- HTTP: `POST /service/ELBProxy/operation/ListProxyVersions` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy list-proxy-versions`
- boto3: `list_proxy_versions` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:ListProxyVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListProxyVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ProxyType](shapes-1.md#proxytype) | yes |  | The type of proxy. |
| `maxResults` | integer | no | range 50..100 | The maximum number of results to return. |
| `nextToken` | string | no | length 1..1024 | A pagination token for the next page of results. |

Response (`ListProxyVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[ProxyVersionSummary](shapes-1.md#proxyversionsummary)> |  | Information about the proxy versions. |
| `nextToken` | string | length 1..1024 | If there are additional results, a pagination token for the next page of results. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListProxyVersions`, lines 2262-2280 of the model file, verbatim): To list the proxy versions

```json
          {
            "title": "To list the proxy versions",
            "documentation": "The following example lists the Envoy versions that you can specify when you create a proxy or update its version.",
            "input": {
              "type": "envoy"
            },
            "output": {
              "items": [
                {
                  "type": "envoy",
                  "version": "1.40"
                },
                {
                  "type": "envoy",
                  "version": "1.41"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Lists the tags for the specified resource.
- HTTP: `POST /service/ELBProxy/operation/ListTagsForResource` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | map<string, string> | length ..200 | The tags for the resource. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 2380-2392 of the model file, verbatim): To list the tags for a proxy

```json
          {
            "title": "To list the tags for a proxy",
            "documentation": "The following example lists the tags for the specified proxy.",
            "input": {
              "resourceArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef"
            },
            "output": {
              "tags": {
                "Environment": "production",
                "Team": "networking"
              }
            }
          }
```

### `TagResource`

- Adds the specified tags to the specified resource.
- HTTP: `POST /service/ELBProxy/operation/TagResource` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy tag-resource`
- boto3: `tag_resource` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the resource. |
| `tags` | map<string, string> | yes | length ..200 | The tags for the resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 3517-3528 of the model file, verbatim): To add tags to a proxy

```json
          {
            "title": "To add tags to a proxy",
            "documentation": "The following example adds the specified tags to the specified proxy.",
            "input": {
              "resourceArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "tags": {
                "Environment": "production",
                "Team": "networking"
              }
            },
            "output": {}
          }
```

### `UntagResource`

- Removes the specified tags from the specified resource.
- HTTP: `POST /service/ELBProxy/operation/UntagResource` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy untag-resource`
- boto3: `untag_resource` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | yes | length 1..200 | The tag keys of the tags to remove. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 3624-3634 of the model file, verbatim): To remove tags from a proxy

```json
          {
            "title": "To remove tags from a proxy",
            "documentation": "The following example removes the specified tags from the specified proxy.",
            "input": {
              "resourceArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "tagKeys": [
                "Team"
              ]
            },
            "output": {}
          }
```

### `UpdateProxyAttributes`

- Updates the attributes for the specified proxy.
- HTTP: `POST /service/ELBProxy/operation/UpdateProxyAttributes` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy update-proxy-attributes`
- boto3: `update_proxy_attributes` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:UpdateProxyAttributes`

Request (`UpdateProxyAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |
| `attributes` | list<[Attribute](shapes-1.md#attribute)> | yes |  | The attributes to update. Attributes that you don't specify are unchanged. |

Response (`UpdateProxyAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `attributes` | list<[AttributeDetails](shapes-1.md#attributedetails)> |  | The attributes for the proxy after the update. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateProxyAttributes`, lines 3694-3739 of the model file, verbatim): To enable deletion protection

```json
          {
            "title": "To enable deletion protection",
            "documentation": "The following example enables deletion protection for the specified proxy.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "attributes": [
                {
                  "key": "deletion_protection.enabled",
                  "value": "true"
                }
              ]
            },
            "output": {
              "attributes": [
                {
                  "key": "ddos_protection.syn_cookie.mode",
                  "value": "reactive",
                  "defaultValue": "reactive"
                },
                {
                  "key": "deletion_protection.enabled",
                  "value": "true",
                  "defaultValue": "false"
                },
                {
                  "key": "envoy.component_log_level",
                  "value": "",
                  "defaultValue": ""
                },
                {
                  "key": "envoy.log_level",
                  "value": "warn",
                  "defaultValue": "warn"
                },
                {
                  "key": "waf.fail_open.enabled",
                  "value": "false",
                  "defaultValue": "false"
                },
                {
                  "key": "waf.web_acl_arn",
                  "value": ""
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateProxyAttributes`, lines 3740-3785 of the model file, verbatim): To change the Envoy log level

```json
          {
            "title": "To change the Envoy log level",
            "documentation": "The following example changes the Envoy log level for the specified proxy to debug.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "attributes": [
                {
                  "key": "envoy.log_level",
                  "value": "debug"
                }
              ]
            },
            "output": {
              "attributes": [
                {
                  "key": "ddos_protection.syn_cookie.mode",
                  "value": "reactive",
                  "defaultValue": "reactive"
                },
                {
                  "key": "deletion_protection.enabled",
                  "value": "false",
                  "defaultValue": "false"
                },
                {
                  "key": "envoy.component_log_level",
                  "value": "",
                  "defaultValue": ""
                },
                {
                  "key": "envoy.log_level",
                  "value": "debug",
                  "defaultValue": "warn"
                },
                {
                  "key": "waf.fail_open.enabled",
                  "value": "false",
                  "defaultValue": "false"
                },
                {
                  "key": "waf.web_acl_arn",
                  "value": ""
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateProxyAttributes`, lines 3786-3831 of the model file, verbatim): To change the log level for specific Envoy components

```json
          {
            "title": "To change the log level for specific Envoy components",
            "documentation": "The following example changes the log level for the http and router Envoy components on the specified proxy to debug. Components that aren't specified use the log level set by envoy.log_level.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "attributes": [
                {
                  "key": "envoy.component_log_level",
                  "value": "http:debug,router:debug"
                }
              ]
            },
            "output": {
              "attributes": [
                {
                  "key": "ddos_protection.syn_cookie.mode",
                  "value": "reactive",
                  "defaultValue": "reactive"
                },
                {
                  "key": "deletion_protection.enabled",
                  "value": "false",
                  "defaultValue": "false"
                },
                {
                  "key": "envoy.component_log_level",
                  "value": "http:debug,router:debug",
                  "defaultValue": ""
                },
                {
                  "key": "envoy.log_level",
                  "value": "warn",
                  "defaultValue": "warn"
                },
                {
                  "key": "waf.fail_open.enabled",
                  "value": "false",
                  "defaultValue": "false"
                },
                {
                  "key": "waf.web_acl_arn",
                  "value": ""
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateProxyAttributes`, lines 3832-3877 of the model file, verbatim): To enable AWS WAF fail open

```json
          {
            "title": "To enable AWS WAF fail open",
            "documentation": "The following example enables AWS WAF fail open for the specified proxy.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "attributes": [
                {
                  "key": "waf.fail_open.enabled",
                  "value": "true"
                }
              ]
            },
            "output": {
              "attributes": [
                {
                  "key": "ddos_protection.syn_cookie.mode",
                  "value": "reactive",
                  "defaultValue": "reactive"
                },
                {
                  "key": "deletion_protection.enabled",
                  "value": "false",
                  "defaultValue": "false"
                },
                {
                  "key": "envoy.component_log_level",
                  "value": "",
                  "defaultValue": ""
                },
                {
                  "key": "envoy.log_level",
                  "value": "warn",
                  "defaultValue": "warn"
                },
                {
                  "key": "waf.fail_open.enabled",
                  "value": "true",
                  "defaultValue": "false"
                },
                {
                  "key": "waf.web_acl_arn",
                  "value": ""
                }
              ]
            }
          }
```

### `UpdateProxyConfiguration`

- Updates the configuration for the specified proxy. You can update the configuration file, the configuration archive, or both.
- HTTP: `POST /service/ELBProxy/operation/UpdateProxyConfiguration` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy update-proxy-configuration`
- boto3: `update_proxy_configuration` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:UpdateProxyConfiguration`

Request (`UpdateProxyConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |
| `configurationFile` | [ConfigurationFile](shapes-1.md#configurationfile) | no |  | The updated configuration file for the proxy. If you don't specify a value, the existing configuration file is unchanged. |
| `configurationArchive` | [ConfigurationArchive](shapes-1.md#configurationarchive) | no |  | The updated configuration archive for the proxy. If you don't specify a value, the existing configuration archive is unchanged. |
| `resetConfigurationArchive` | boolean | no |  | Indicates whether to remove the configuration archive from the proxy. |
| `customerKmsKeyArn` | string | no | length 1..2048; pattern `^arn:[a-z-]+:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+$` | The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. Specify a new ARN to set or rotate the key. If you don't specify a value, the existing key is unchanged. |
| `resetCustomerKmsKeyArn` | boolean | no |  | Indicates whether to remove the customer managed KMS key from the proxy and use the default service-owned key. |

Response (`UpdateProxyConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `configurationMetadata` | [ConfigurationMetadata](shapes-1.md#configurationmetadata) |  | The configuration metadata for the proxy after the update. |
| `updateId` | string | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The ID of the update that was submitted. |
| `customerKmsKeyArn` | string | length 1..2048; pattern `^arn:[a-z-]+:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+$` | The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content after the update. This value is absent when the proxy uses the default service-owned key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`PriorRequestNotCompletedException`](shapes-1.md#priorrequestnotcompletedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateProxyConfiguration`, lines 3943-3959 of the model file, verbatim): To update the configuration for a proxy

```json
          {
            "title": "To update the configuration for a proxy",
            "documentation": "The following example replaces the configuration file for the specified proxy. You can use the update ID in the output to track the progress of the update.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "configurationFile": {
                "configurationBytes": "c3RhdGljX3Jlc291cmNlczoKICBsaXN0ZW5lcnM6IFtdCg=="
              }
            },
            "output": {
              "configurationMetadata": {
                "configFileHash": "29a5eb3bdf714ff29cc52e1a3723894b9f746416e1e541fddfad0a3963aed98c",
                "configFileLastUpdatedAt": 1795197600
              },
              "updateId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `UpdateProxyNetworkConfiguration`

- Updates the network configuration for the specified proxy.
- HTTP: `POST /service/ELBProxy/operation/UpdateProxyNetworkConfiguration` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws elb-proxy update-proxy-network-configuration`
- boto3: `update_proxy_network_configuration` (client `elb-proxy`)
- IAM actions: `elasticloadbalancing:UpdateProxyNetworkConfiguration`

Request (`UpdateProxyNetworkConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proxyIdentifier` | string | yes | length 1..2048; pattern `^arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the proxy. |
| `vpcConfiguration` | [UpdateProxyVpcConfiguration](shapes-1.md#updateproxyvpcconfiguration) | yes |  | The updated VPC configuration for the proxy. |

Response (`UpdateProxyNetworkConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 1..2048 | The Amazon Resource Name (ARN) of the proxy. |
| `name` | string | length 1..32; pattern `(^[a-zA-Z0-9]+$\|^[a-zA-Z0-9][a-zA-Z0-9-]*[a-zA-Z0-9]$)` | The name of the proxy. |
| `type` | [ProxyType](shapes-1.md#proxytype) |  | The type of proxy. |
| `proxyVersion` | string | length 1..64; pattern `^\d+\.\d+$` | The version of the proxy software. |
| `dnsName` | string |  | The DNS name of the proxy. |
| `roleArn` | string | length 20..2048; pattern `^arn:[a-z-]+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that provides permissions to the code that your Envoy configuration runs on the proxy, such as filters and extensions. These are the permissions that this code needs when it calls AWS services. |
| `networkConfiguration` | [ProxyNetworkConfiguration](shapes-1.md#proxynetworkconfiguration) |  | The network configuration for the proxy. |
| `status` | [ProxyStatus](shapes-1.md#proxystatus) |  | The status of the proxy. |
| `configurationMetadata` | [ConfigurationMetadata](shapes-1.md#configurationmetadata) |  | The configuration metadata for the proxy. |
| `createdAt` | timestamp |  | The date and time that the proxy was created. |
| `customerKmsKeyArn` | string | length 1..2048; pattern `^arn:[a-z-]+:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+$` | The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. This value is absent when the proxy uses the default service-owned key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateProxyNetworkConfiguration`, lines 4057-4111 of the model file, verbatim): To update the network configuration for a proxy

```json
          {
            "title": "To update the network configuration for a proxy",
            "documentation": "The following example replaces the security groups for the specified proxy. The subnets don't change.",
            "input": {
              "proxyIdentifier": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "vpcConfiguration": {
                "securityGroups": [
                  {
                    "securityGroupId": "sg-1a2b3c4d"
                  }
                ]
              }
            },
            "output": {
              "arn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef",
              "name": "my-proxy",
              "type": "envoy",
              "proxyVersion": "1.40",
              "dnsName": "my-proxy-1234567890.elb-proxy.us-east-1.on.aws",
              "roleArn": "arn:aws:iam::123456789012:role/my-proxy-role",
              "networkConfiguration": {
                "ipConfiguration": {
                  "ipAddressingConfiguration": {
                    "ipv4Addressability": "internet-facing",
                    "ipv6Addressability": "off"
                  }
                },
                "vpcConfiguration": {
                  "vpcId": "vpc-1a2b3c4d",
                  "availabilityZones": [
                    {
                      "subnetId": "subnet-8360a9e7",
                      "zoneId": "use1-az1",
                      "zoneName": "us-east-1a"
                    },
                    {
                      "subnetId": "subnet-b7d581c0",
                      "zoneId": "use1-az2",
                      "zoneName": "us-east-1b"
                    }
                  ],
                  "securityGroups": [
                    {
                      "securityGroupId": "sg-1a2b3c4d"
                    }
                  ]
                }
              },
              "status": {
                "code": "active",
                "reasons": []
              },
              "createdAt": 1795194000
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elb-proxy/service/2026-11-20/elb-proxy-2026-11-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/elb-proxy/2026-11-20/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elb-proxy/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
