---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html
---

# Forward access sessions

## Signature / Usage

Forward access sessions (FAS) is an IAM technology used by AWS services to pass your identity, permissions, and session attributes when an AWS service makes a request on your behalf. FAS uses the permissions of the identity calling an AWS service, combined with an AWS service’s identity to make requests to downstream services. FAS requests are only made to AWS services on behalf of an IAM principal after a service has received a request that requires interactions with other AWS services or resources to complete. When a FAS request is made:
- The service that receives the initial request from an IAM principal checks the permissions of the IAM principal.
- The service that receives a subsequent FAS request also checks the permissions of the same IAM principal.

For example, FAS is used by Amazon S3 to make calls to AWS Key Management Service to decrypt an object when [SSE-KMS](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html) was used to encrypt it. When downloading an SSE-KMS encrypted object, a role named **data-reader** calls GetObject on the object against Amazon S3, and does not call AWS KMS directly. After receiving the GetObject request and authorizing data-reader, Amazon S3 then makes a FAS request to AWS KMS in order to decrypt the Amazon S3 object. When KMS receives the FAS request it checks the permissions of the role and only authorizes the decryption request if data-reader has the correct permissions on the KMS key. The requests to both Amazon S3 and AWS KMS are authorized using the role’s permissions and is only successful if data-reader has permissions to both the Amazon S3 object and the AWS KMS key.

> [!NOTE]
> Additional FAS requests can be made by services who have received a FAS request. In such cases, the requesting principal must have permissions for all services called by FAS.

### FAS Requests and IAM policy conditions

When FAS requests are made, [aws:CalledVia](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-calledvia), [aws:CalledViaFirst](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-calledviafirst), and [aws:CalledViaLast](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-calledvialast) condition keys are populated with the service principal of the service that initiated the FAS call. The [aws:ViaAWSService](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-viaawsservice) condition key value is set to `true` whenever a FAS request is made. In the following diagram, the request to CloudFormation directly does not have any `aws:CalledVia` condition keys set, and its `aws:ViaAWSService` value is `false`. When CloudFormation and DynamoDB make downstream FAS requests on the behalf of the role, the values for these condition keys are populated.

To allow a FAS request to be made when it would otherwise be denied by a Deny policy statement with a condition key testing Source IP addresses or Source VPCs, you must use condition keys to provide an exception for FAS requests in your Deny policy. This can be done for all FAS requests by using the `aws:ViaAWSService` condition key. To allow only specific AWS services to make FAS requests, use `aws:CalledVia`.

> [!IMPORTANT]
> When a FAS request is made after an initial request is made through a VPC endpoint, the condition key values for `aws:SourceVpce`, `aws:SourceVpc`, and `aws:VpcSourceIp` from the initial request are not used in FAS requests. When writing policies using `aws:VpcSourceIp` or `aws:SourceVpce` to conditionally grant access, you must also use `aws:ViaAWSService` or `aws:CalledVia` to allow FAS requests. To allow FAS requests from any AWS MCP server, use [aws:ViaAWSMCPService](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-viaawsmcpservice). To allow FAS requests from a specific AWS MCP server, use [aws:CalledViaAWSMCP](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-calledviaawsmcp). A FAS request can occur after an initial request reaches a public AWS service endpoint. In this case, subsequent FAS requests use the same `aws:SourceIP` condition key value.

### Example: Allow Amazon S3 access from a VPC or with FAS

In the following IAM policy example, Amazon S3 GetObject and Athena requests are only allowed if they originate from VPC endpoints attached to {{example\_vpc}}, or if the request is a FAS request made by Athena.

#### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "OnlyAllowMyIPs",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject*",
        "athena:StartQueryExecution",
        "athena:GetQueryResults",
        "athena:GetWorkGroup",
        "athena:StopQueryExecution",
        "athena:GetQueryExecution"
      ],
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "aws:SourceVPC": [
          "{{vpc-111bbb22}}"
          ]
        }
      }
    },
    {
      "Sid": "OnlyAllowFAS",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject*"
      ],
      "Resource": "*",
      "Condition": {
        "ForAnyValue:StringEquals": {
          "aws:CalledVia": "athena.amazonaws.com"
        }
      }
    }
  ]
}
```

For additional examples of using condition keys to allow FAS access, see the [data perimeter example policy repo](https://github.com/aws-samples/data-perimeter-policy-examples).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-01)
- Caution: the example policy uses `"Resource": "*"` in its `Allow` statements; it is an intentionally broad official example, so narrow `Resource` before using it outside a sandbox account.
- Corrected from the official docs: the source says "does not have any `aws:CalledVia` or `aws:ViaAWSService` condition keys set"; the IAM global condition context keys reference (https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-viaawsservice, retrieved 2026-12-04) states that `aws:ViaAWSService` "is always included in the request context" and returns `false` when the principal makes the call directly, while `aws:CalledVia` "is also not present when the principal makes the call directly".

## Related

- [access-management](./README.md)
- [Cross account resource access in IAM](./access-policies-cross-account-resource-access.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
