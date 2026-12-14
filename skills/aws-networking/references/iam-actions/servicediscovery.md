---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_servicediscovery.html
---

# AWS Cloud Map IAM actions, resources and condition keys (`servicediscovery`)

## Signature / Usage

Use `servicediscovery:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `servicediscovery` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cloud-map/latest/dg/security_iam_id-based-policy-examples.html (lines 146-159 of its Markdown twin https://docs.aws.amazon.com/cloud-map/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Effect":"Allow",
         "Action":[
            "servicediscovery:Get*",
            "servicediscovery:List*",
            "servicediscovery:DiscoverInstances"
         ],
         "Resource":"*"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `servicediscovery:CreateHttpNamespace` | Grants permission to create an HTTP namespace | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `servicediscovery:CreatePrivateDnsNamespace` | Grants permission to create a private namespace based on DNS, which will be visible only inside a specified Amazon VPC | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `servicediscovery:CreatePublicDnsNamespace` | Grants permission to create a public namespace based on DNS, which will be visible on the internet | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `servicediscovery:CreateService` | Grants permission to create a service | Write | namespace\*, service\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `servicediscovery:NamespaceArn` |
| `servicediscovery:DeleteNamespace` | Grants permission to delete a specified namespace | Write | namespace\* | `aws:ResourceTag/${TagKey}` |
| `servicediscovery:DeleteService` | Grants permission to delete a specified service | Write | service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:ServiceCreatedByAccount` |
| `servicediscovery:DeleteServiceAttributes` | Grants permission to delete specified attributes from a service | Write | service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:ServiceCreatedByAccount` |
| `servicediscovery:DeregisterInstance` | Grants permission to deregister an instance from a specified service | Write | service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:ServiceArn`, `servicediscovery:ServiceCreatedByAccount` |
| `servicediscovery:DiscoverInstances` | Grants permission to discover registered instances for a specified namespace and service | Read | namespace\*, service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:NamespaceName`, `servicediscovery:ServiceName` |
| `servicediscovery:DiscoverInstancesRevision` | Grants permission to discover the revision of the instances for a specified namespace and service | Read | namespace\*, service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:NamespaceName`, `servicediscovery:ServiceName` |
| `servicediscovery:GetInstance` | Grants permission to get information about a specified instance | Read | service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:ServiceArn` |
| `servicediscovery:GetInstancesHealthStatus` | Grants permission to get the current health status (Healthy, Unhealthy, or Unknown) of one or more instances | Read | service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:ServiceArn` |
| `servicediscovery:GetNamespace` | Grants permission to get information about a namespace | Read | namespace\* | `aws:ResourceTag/${TagKey}` |
| `servicediscovery:GetOperation` | Grants permission to get information about a specific operation | Read | namespace\*, service | `aws:ResourceTag/${TagKey}` |
| `servicediscovery:GetService` | Grants permission to get the settings for a specified service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `servicediscovery:GetServiceAttributes` | Grants permission to get the attributes for a specified service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `servicediscovery:ListInstances` | Grants permission to get summary information about the instances that were registered with a specified service | Read | service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:ServiceArn` |
| `servicediscovery:ListNamespaces` | Grants permission to get information about the namespaces | Read | not listed | not listed |
| `servicediscovery:ListOperations` | Grants permission to list operations that match the criteria that you specify | List | not listed | not listed |
| `servicediscovery:ListServices` | Grants permission to get settings for all the services that match specified filters | Read | not listed | not listed |
| `servicediscovery:ListTagsForResource` | Grants permission to list tags for the specified resource | Read | not listed | not listed |
| `servicediscovery:RegisterInstance` | Grants permission to register an instance based on the settings in a specified service | Write | service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:ServiceArn`, `servicediscovery:ServiceCreatedByAccount` |
| `servicediscovery:TagResource` | Grants permission to add one or more tags to the specified resource | Tagging, Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `servicediscovery:UntagResource` | Grants permission to remove one or more tags from the specified resource | Tagging, Write | not listed | `aws:TagKeys` |
| `servicediscovery:UpdateHttpNamespace` | Grants permission to update the settings for an HTTP namespace | Write | namespace\* | `aws:ResourceTag/${TagKey}` |
| `servicediscovery:UpdateInstanceCustomHealthStatus` | Grants permission to update the current health status for an instance that has a custom health check | Write | service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:ServiceArn`, `servicediscovery:ServiceCreatedByAccount` |
| `servicediscovery:UpdatePrivateDnsNamespace` | Grants permission to update the settings for a private DNS namespace | Write | namespace\* | `aws:ResourceTag/${TagKey}` |
| `servicediscovery:UpdatePublicDnsNamespace` | Grants permission to update the settings for a public DNS namespace | Write | namespace\* | `aws:ResourceTag/${TagKey}` |
| `servicediscovery:UpdateService` | Grants permission to update the settings in a specified service | Write | service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:ServiceCreatedByAccount` |
| `servicediscovery:UpdateServiceAttributes` | Grants permission to update the attributes in a specified service | Write | service\* | `aws:ResourceTag/${TagKey}`, `servicediscovery:ServiceCreatedByAccount` |
| `servicediscovery:DeleteResourcePolicy` | Grants permission to delete the RAM access control policy for a namespace | Write | namespace\* | `aws:ResourceTag/${TagKey}` |
| `servicediscovery:GetResourcePolicy` | Grants permission to read the RAM access control policy for a namespace | Read | namespace\* | `aws:ResourceTag/${TagKey}` |
| `servicediscovery:PutResourcePolicy` | Grants permission to define the RAM access control policy for a namespace | Write | namespace\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `namespace` | `arn:${Partition}:servicediscovery:${Region}:${Account}:namespace/${NamespaceId}` | `aws:ResourceTag/${TagKey}` |
| `service` | `arn:${Partition}:servicediscovery:${Region}:${Account}:service/${ServiceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |
| `servicediscovery:NamespaceArn` | Filters access by specifying the Amazon Resource Name (ARN) for the related namespace | ARN |
| `servicediscovery:NamespaceName` | Filters access by the HTTP name (HttpName) of the namespace specified in the request | String |
| `servicediscovery:ServiceArn` | Filters access by specifying the Amazon Resource Name (ARN) for the related service | ARN |
| `servicediscovery:ServiceCreatedByAccount` | Filters access by specifying the account id of the related service creator | String |
| `servicediscovery:ServiceName` | Filters access by specifying the name of the related service | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateHttpNamespace` | not listed | `servicediscovery:CreateHttpNamespace`, `servicediscovery:TagResource` |
| `CreatePrivateDnsNamespace` | not listed | `servicediscovery:CreatePrivateDnsNamespace`, `servicediscovery:TagResource` |
| `CreatePublicDnsNamespace` | not listed | `servicediscovery:CreatePublicDnsNamespace`, `servicediscovery:TagResource` |
| `CreateService` | not listed | `servicediscovery:CreateService`, `servicediscovery:TagResource` |
| `DeleteNamespace` | not listed | `servicediscovery:DeleteNamespace` |
| `DeleteService` | not listed | `servicediscovery:DeleteService` |
| `DeleteServiceAttributes` | not listed | `servicediscovery:DeleteServiceAttributes` |
| `DeregisterInstance` | not listed | `servicediscovery:DeregisterInstance` |
| `DiscoverInstances` | not listed | `servicediscovery:DiscoverInstances` |
| `DiscoverInstancesRevision` | not listed | `servicediscovery:DiscoverInstancesRevision` |
| `GetInstance` | not listed | `servicediscovery:GetInstance` |
| `GetInstancesHealthStatus` | not listed | `servicediscovery:GetInstancesHealthStatus` |
| `GetNamespace` | not listed | `servicediscovery:GetNamespace` |
| `GetOperation` | not listed | `servicediscovery:GetOperation` |
| `GetService` | not listed | `servicediscovery:GetService` |
| `GetServiceAttributes` | not listed | `servicediscovery:GetServiceAttributes` |
| `ListInstances` | not listed | `servicediscovery:ListInstances` |
| `ListNamespaces` | not listed | `servicediscovery:ListNamespaces` |
| `ListOperations` | not listed | `servicediscovery:ListOperations` |
| `ListServices` | not listed | `servicediscovery:ListServices` |
| `ListTagsForResource` | not listed | `servicediscovery:ListTagsForResource` |
| `RegisterInstance` | not listed | `servicediscovery:RegisterInstance` |
| `TagResource` | not listed | `servicediscovery:TagResource` |
| `UntagResource` | not listed | `servicediscovery:UntagResource` |
| `UpdateHttpNamespace` | not listed | `servicediscovery:UpdateHttpNamespace` |
| `UpdateInstanceCustomHealthStatus` | not listed | `servicediscovery:UpdateInstanceCustomHealthStatus` |
| `UpdatePrivateDnsNamespace` | not listed | `servicediscovery:UpdatePrivateDnsNamespace` |
| `UpdatePublicDnsNamespace` | not listed | `servicediscovery:UpdatePublicDnsNamespace` |
| `UpdateService` | not listed | `servicediscovery:UpdateService` |
| `UpdateServiceAttributes` | not listed | `servicediscovery:UpdateServiceAttributes` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_servicediscovery.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cloud-map/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/cloud-map/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
