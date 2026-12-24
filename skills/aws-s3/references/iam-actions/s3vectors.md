---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3vectors.html
---

# Amazon S3 Vectors IAM actions, resources and condition keys (`s3vectors`)

## Signature / Usage

Use `s3vectors:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `s3vectors` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.html (lines 241-251 of its Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 4 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "TenantDeletionAccess",
            "Effect": "Allow",
            "Action": "s3vectors:DeleteVectors",
            "Resource": "arn:aws:s3vectors:us-east-1:123456789012:bucket/amzn-s3-demo-vector-bucket/index/anycompany-documents"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `s3vectors:CreateIndex` | Grants permission to create a new vector index within a specified vector bucket | Write | Index\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3vectors:kmsKeyArn`, `s3vectors:sseType`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:CreateVectorBucket` | Grants permission to create a new vector bucket | Write | VectorBucket\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3vectors:kmsKeyArn`, `s3vectors:sseType`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:DeleteIndex` | Grants permission to delete a specified vector index | Write | Index\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:DeleteVectorBucket` | Grants permission to delete a specified vector bucket | Write | VectorBucket\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:DeleteVectorBucketPolicy` | Grants permission to delete the IAM resource policy from a specified vector bucket | Permissions management, Write | VectorBucket\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:DeleteVectors` | Grants permission to delete a batch of vectors from a specified vector index | Write | Index\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:GetIndex` | Grants permission to get the attributes of a specified vector index | Read | Index\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:GetVectorBucket` | Grants permission to get the attributes of a specified vector bucket | Read | VectorBucket\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:GetVectorBucketLogging` | Grants permission to get the server access logging configuration for a vector bucket | Read | VectorBucket\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:GetVectorBucketPolicy` | Grants permission to get the IAM resource policy for a specific vector bucket | Read | VectorBucket\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:GetVectors` | Grants permission to get a batch of vectors by their vector keys | Read | Index\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:ListIndexes` | Grants permission to get a paginated list of all indexes in a specified vector bucket | List | VectorBucket\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:ListTagsForResource` | Grants permission to list tags for specified S3Vector resource | List | Index, VectorBucket | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:ListVectorBuckets` | Grants permission to get a paginated list of all vector buckets in the account | List | not listed | not listed |
| `s3vectors:ListVectors` | Grants permission to get a paginated list of all vectors in a specified vector index | List | Index\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:PutVectorBucketDefaultIndexMode` | Grants permission to update the default index mode for a specified vector bucket | Write | VectorBucket\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:PutVectorBucketLogging` | Grants permission to enable, update, or disable server access logging for a vector bucket | Write | VectorBucket\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:PutVectorBucketPolicy` | Grants permission to add an IAM resource policy to a specified vector bucket | Permissions management, Write | VectorBucket\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:PutVectors` | Grants permission to add a batch of vectors to a specified vector index | Write | Index\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:QueryVectors` | Grants permission to query a specified vector index using vector similarity, full-text, or hybrid search | Read | Index\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:TagResource` | Grants permission to tag a S3Vector resource | Tagging, Write | Index, VectorBucket | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:UntagResource` | Grants permission to untag a S3Vector resource | Tagging, Write | Index, VectorBucket | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:UpdateIndexMode` | Grants permission to update the index mode for a specified vector index | Write | Index\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `s3vectors:UpdateMetadataConfiguration` | Grants permission to update the metadata configuration for a specified vector index | Write | Index\* | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Index` | `arn:${Partition}:s3vectors:${Region}:${Account}:bucket/${BucketName}/index/${IndexName}` | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |
| `VectorBucket` | `arn:${Partition}:s3vectors:${Region}:${Account}:bucket/${BucketName}` | `aws:ResourceTag/${TagKey}`, `s3vectors:VectorBucketTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `s3vectors:VectorBucketTag/${TagKey}` | Filters access by the tags associated with the vector bucket | String |
| `s3vectors:kmsKeyArn` | Filters access by the AWS KMS key ARN for the key used to encrypt a vector bucket | ARN |
| `s3vectors:sseType` | Filters access by server-side encryption type | String |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3vectors.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 241-251 the Markdown twin wraps 4 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 0 entries for this prefix (the rows of "API operations and the actions they authorize"). For 24 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
