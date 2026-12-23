---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3-object-lambda.html
---

# Amazon S3 Object Lambda IAM actions, resources and condition keys (`s3-object-lambda`)

## Signature / Usage

Use `s3-object-lambda:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `s3-object-lambda` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/olap-policies.html (lines 67-111 of its Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/olap-policies.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 10 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "AllowLambdaInvocation",
      "Action": [
        "lambda:InvokeFunction"
      ],
      "Effect": "Allow",
      "Resource": "arn:aws:lambda:us-east-1:111122223333:function:MyObjectLambdaFunction:1",
      "Condition": {
        "ForAnyValue:StringEquals": {
          "aws:CalledVia": [
            "s3-object-lambda.amazonaws.com"
          ]
        }
      }
    },
    {
      "Sid": "AllowStandardAccessPointAccess",
      "Action": [
        "s3:Get*",
        "s3:List*"
      ],
      "Effect": "Allow",
      "Resource": "arn:aws:s3:us-east-1:111122223333:accesspoint/my-access-point/*",
      "Condition": {
        "ForAnyValue:StringEquals": {
          "aws:CalledVia": [
            "s3-object-lambda.amazonaws.com"
          ]
        }
      }
    },
    {
      "Sid": "AllowObjectLambdaAccess",
      "Action": [
        "s3-object-lambda:Get*",
        "s3-object-lambda:List*"
      ],
      "Effect": "Allow",
      "Resource": "arn:aws:s3-object-lambda:us-east-1:111122223333:accesspoint/my-object-lambda-ap"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `s3-object-lambda:AbortMultipartUpload` | Grants permission to abort a multipart upload | Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:DeleteObject` | Grants permission to remove the null version of an object and insert a delete marker, which becomes the current version of the object | Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:DeleteObjectTagging` | Grants permission to use the tagging subresource to remove the entire tag set from the specified object | Tagging, Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:DeleteObjectVersion` | Grants permission to remove a specific version of an object | Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion`, `s3-object-lambda:versionid` |
| `s3-object-lambda:DeleteObjectVersionTagging` | Grants permission to remove the entire tag set for a specific version of the object | Tagging, Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion`, `s3-object-lambda:versionid` |
| `s3-object-lambda:GetObject` | Grants permission to retrieve objects from Amazon S3 | Read | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:GetObjectAcl` | Grants permission to return the access control list (ACL) of an object | Read | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:GetObjectLegalHold` | Grants permission to get an object's current Legal Hold status | Read | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:GetObjectRetention` | Grants permission to retrieve the retention settings for an object | Read | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:GetObjectTagging` | Grants permission to return the tag set of an object | Read | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:GetObjectVersion` | Grants permission to retrieve a specific version of an object | Read | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion`, `s3-object-lambda:versionid` |
| `s3-object-lambda:GetObjectVersionAcl` | Grants permission to return the access control list (ACL) of a specific object version | Read | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion`, `s3-object-lambda:versionid` |
| `s3-object-lambda:GetObjectVersionTagging` | Grants permission to return the tag set for a specific version of the object | Read | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion`, `s3-object-lambda:versionid` |
| `s3-object-lambda:ListBucket` | Grants permission to list some or all of the objects in an Amazon S3 bucket (up to 1000) | List | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:ListBucketMultipartUploads` | Grants permission to list in-progress multipart uploads | List | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:ListBucketVersions` | Grants permission to list metadata about all the versions of objects in an Amazon S3 bucket | List | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:ListMultipartUploadParts` | Grants permission to list the parts that have been uploaded for a specific multipart upload | List | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:PutObject` | Grants permission to add an object to a bucket | Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:PutObjectAcl` | Grants permission to set the access control list (ACL) permissions for new or existing objects in an S3 bucket | Permissions management, Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:PutObjectLegalHold` | Grants permission to apply a Legal Hold configuration to the specified object | Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:PutObjectRetention` | Grants permission to place an Object Retention configuration on an object | Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:PutObjectTagging` | Grants permission to set the supplied tag-set to an object that already exists in a bucket | Tagging, Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:PutObjectVersionAcl` | Grants permission to use the acl subresource to set the access control list (ACL) permissions for an object that already exists in a bucket | Permissions management, Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion`, `s3-object-lambda:versionid` |
| `s3-object-lambda:PutObjectVersionTagging` | Grants permission to set the supplied tag-set for a specific version of an object | Tagging, Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion`, `s3-object-lambda:versionid` |
| `s3-object-lambda:RestoreObject` | Grants permission to restore an archived copy of an object back into Amazon S3 | Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |
| `s3-object-lambda:WriteGetObjectResponse` | Grants permission to provide data for GetObject requests send to S3 Object Lambda | Write | objectlambdaaccesspoint\* | `s3-object-lambda:authType`, `s3-object-lambda:signatureAge`, `s3-object-lambda:TlsVersion` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `objectlambdaaccesspoint` | `arn:${Partition}:s3-object-lambda:${Region}:${Account}:accesspoint/${AccessPointName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `s3-object-lambda:TlsVersion` | Filters access by the TLS version used by the client | Numeric |
| `s3-object-lambda:authType` | Filters access by authentication method | String |
| `s3-object-lambda:signatureAge` | Filters access by the age in milliseconds of the request signature | Numeric |
| `s3-object-lambda:versionid` | Filters access by a specific object version | String |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3-object-lambda.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/olap-policies.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/olap-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 67-111 the Markdown twin wraps 10 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 0 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
