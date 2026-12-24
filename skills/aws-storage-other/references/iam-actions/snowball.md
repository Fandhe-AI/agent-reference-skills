---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_snowball.html
---

# AWS Snowball IAM actions, resources and condition keys (`snowball`)

## Signature / Usage

Use `snowball:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `snowball` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/snowball/latest/developer-guide/access-control-managing-permissions.html (lines 25-46 of its Markdown twin https://docs.aws.amazon.com/snowball/latest/developer-guide/access-control-managing-permissions.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetBucketLocation",
        "s3:GetObject",
        "s3:ListBucket"
      ],
      "Resource": "arn:aws:s3:::*"
    },
    {
       "Effect": "Allow",
       "Action": [
          "snowball:*",
          "importexport:*"
       ],
       "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `snowball:CancelCluster` | Grants permission to cancel a cluster job | Write | not listed | not listed |
| `snowball:CancelJob` | Grants permission to cancel the specified job | Write | not listed | not listed |
| `snowball:CreateAddress` | Grants permission to create an address for a Snowball to be shipped to | Write | not listed | not listed |
| `snowball:CreateCluster` | Grants permission to create an empty cluster | Write | not listed | not listed |
| `snowball:CreateJob` | Grants permission to creates a job to import or export data between Amazon S3 and your on-premises data center | Write | not listed | not listed |
| `snowball:CreateLongTermPricing` | Grants permission to creates a LongTermPricingListEntry for allowing customers to add an upfront billing contract for a job | Write | not listed | not listed |
| `snowball:CreateReturnShippingLabel` | Grants permission to create a shipping label that will be used to return the Snow device to AWS | Write | not listed | not listed |
| `snowball:DescribeAddress` | Grants permission to get specific details about that address in the form of an Address object | Read | not listed | not listed |
| `snowball:DescribeAddresses` | Grants permission to describe a specified number of ADDRESS objects | List | not listed | not listed |
| `snowball:DescribeCluster` | Grants permission to describe information about a specific cluster including shipping information, cluster status, and other important metadata | Read | not listed | not listed |
| `snowball:DescribeJob` | Grants permission to describe information about a specific job including shipping information, job status, and other important metadata | Read | not listed | not listed |
| `snowball:DescribeReturnShippingLabel` | Grants permission to describe information on the shipping label of a Snow device that is being returned to AWS | Read | not listed | not listed |
| `snowball:GetJobManifest` | Grants permission to get a link to an Amazon S3 presigned URL for the manifest file associated with the specified JobId value | Read | not listed | not listed |
| `snowball:GetJobUnlockCode` | Grants permission to get the UnlockCode code value for the specified job | Read | not listed | not listed |
| `snowball:GetSnowballUsage` | Grants permission to get information about the Snowball service limit for your account, and also the number of Snowballs your account has in use | Read | not listed | not listed |
| `snowball:GetSoftwareUpdates` | Grants permission to return an Amazon S3 presigned URL for an update file associated with a specified JobId | Read | not listed | not listed |
| `snowball:ListClusterJobs` | Grants permission to list JobListEntry objects of the specified length | List | not listed | not listed |
| `snowball:ListClusters` | Grants permission to list ClusterListEntry objects of the specified length | List | not listed | not listed |
| `snowball:ListCompatibleImages` | Grants permission to return a list of the different Amazon EC2 Amazon Machine Images (AMIs) that are owned by your AWS account that would be supported for use on a Snow device | List | not listed | not listed |
| `snowball:ListJobs` | Grants permission to list JobListEntry objects of the specified length | List | not listed | not listed |
| `snowball:ListLongTermPricing` | Grants permission to list LongTermPricingListEntry objects for the account making the request | Read | not listed | not listed |
| `snowball:ListPickupLocations` | Grants permission to list Address objects where pickup is available, of the specified length | List | not listed | not listed |
| `snowball:ListServiceVersions` | Grants permission to list all supported versions for Snow on-device services | List | not listed | not listed |
| `snowball:UpdateCluster` | Grants permission to update while a cluster's ClusterState value is in the AwaitingQuorum state, you can update some of the information associated with a cluster | Write | not listed | not listed |
| `snowball:UpdateJob` | Grants permission to update while a job's JobState value is New, you can update some of the information associated with a job | Write | not listed | not listed |
| `snowball:UpdateJobShipmentState` | Grants permission to update the state when a the shipment states changes to a different state | Write | not listed | not listed |
| `snowball:UpdateLongTermPricing` | Grants permission to update a specific upfront billing contract for a job | Write | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelCluster` | not listed | `snowball:CancelCluster` |
| `CancelJob` | not listed | `snowball:CancelJob` |
| `CreateAddress` | not listed | `snowball:CreateAddress` |
| `CreateCluster` | not listed | `snowball:CreateCluster`, `iam:PassRole` |
| `CreateJob` | not listed | `snowball:CreateJob`, `iam:PassRole` |
| `CreateLongTermPricing` | not listed | `snowball:CreateLongTermPricing` |
| `CreateReturnShippingLabel` | not listed | `snowball:CreateReturnShippingLabel` |
| `DescribeAddress` | not listed | `snowball:DescribeAddress` |
| `DescribeAddresses` | not listed | `snowball:DescribeAddresses` |
| `DescribeCluster` | not listed | `snowball:DescribeCluster` |
| `DescribeJob` | not listed | `snowball:DescribeJob` |
| `DescribeReturnShippingLabel` | not listed | `snowball:DescribeReturnShippingLabel` |
| `GetJobManifest` | not listed | `snowball:GetJobManifest` |
| `GetJobUnlockCode` | not listed | `snowball:GetJobUnlockCode` |
| `GetSnowballUsage` | not listed | `snowball:GetSnowballUsage` |
| `GetSoftwareUpdates` | not listed | `snowball:GetSoftwareUpdates` |
| `ListClusterJobs` | not listed | `snowball:ListClusterJobs` |
| `ListClusters` | not listed | `snowball:ListClusters` |
| `ListCompatibleImages` | not listed | `snowball:ListCompatibleImages` |
| `ListJobs` | not listed | `snowball:ListJobs` |
| `ListLongTermPricing` | not listed | `snowball:ListLongTermPricing` |
| `ListPickupLocations` | not listed | `snowball:ListPickupLocations` |
| `ListServiceVersions` | not listed | `snowball:ListServiceVersions` |
| `UpdateCluster` | not listed | `snowball:UpdateCluster`, `iam:PassRole` |
| `UpdateJob` | not listed | `snowball:UpdateJob`, `iam:PassRole` |
| `UpdateJobShipmentState` | not listed | `snowball:UpdateJobShipmentState` |
| `UpdateLongTermPricing` | not listed | `snowball:UpdateLongTermPricing` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_snowball.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/snowball/latest/developer-guide/access-control-managing-permissions.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/snowball/latest/developer-guide/access-control-managing-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/snowball/latest/developer-guide/access-control-managing-permissions.html): it allows `s3:GetBucketLocation`, `s3:GetObject` and `s3:ListBucket` on `arn:aws:s3:::*` (all buckets and objects), and `snowball:*` and `importexport:*` on `*`. It does not include `iam:PassRole`, which the tables on this page list for `CreateCluster`, `CreateJob`, `UpdateCluster` and `UpdateJob`. Narrow the S3 `Resource` to the buckets you use.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
