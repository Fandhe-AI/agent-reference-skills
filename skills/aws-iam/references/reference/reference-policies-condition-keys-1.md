---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html
---

# AWS global condition context keys (part 1 of 3)

## Signature / Usage

When a [principal](https://docs.aws.amazon.com/glossary/latest/reference/glos-chap.html?icmpid=docs_homepage_addtlrcs#principal) makes a [request](https://docs.aws.amazon.com/IAM/latest/UserGuide/intro-structure.html#intro-structure-request) to AWS, AWS gathers the request information into a [request context](https://docs.aws.amazon.com/IAM/latest/UserGuide/intro-structure.html#intro-structure-request). You can use the `Condition` element of a JSON policy to compare keys in the request context with key values that you specify in your policy. Request information is provided by different sources, including the principal making the request, the resource the request is made against, and the metadata about the request itself.

**Global condition keys** can be used across all AWS services. While these condition keys can be used in all policies, the key is not available in every request context. For example, the `aws:SourceAccount` condition key is only available when the call to your resource is made directly by an [AWS service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services). To learn more about the circumstances under which a global key is included in the request context, see the **Availability** information for each key.

Some individual services create their own condition keys that are available in the request context for other services. **Cross-service condition keys** are a type of global condition key that include a prefix matching the name of the service, such as `ec2:` or `lambda:`, but are available across other services.

**Service-specific condition keys** are defined for use with an individual AWS service. For example, Amazon S3 lets you write a policy with the `s3:VersionId` condition key to limit access to a specific version of an Amazon S3 object. This condition key is unique to the service, meaning it only works with requests to the Amazon S3 service. For condition keys that are service-specific, see [Actions, Resources, and Condition Keys for AWS Services](https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html) and choose the service whose keys you want to view. 

> [!NOTE]
> If you use condition keys that are available only in some circumstances, you can use the [IfExists](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_IfExists) versions of the condition operators. If the condition keys are missing from a request context, the policy can fail the evaluation. For example, use the following condition block with `...IfExists` operators to match when a request comes from a specific IP range or from a specific VPC. If either or both keys are not included in the request context, the condition still returns `true`. The values are only checked if the specified key is included in the request context. For more information about how a policy is evaluated when a key is not present for other operators, see [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html).

```json
"Condition": {
    "IpAddressIfExists": {"aws:SourceIp" : ["xxx"] },
    "StringEqualsIfExists" : {"aws:SourceVpc" : ["yyy"]} 
}
```

> [!IMPORTANT]
> To compare your condition against a request context with multiple key values, you must use the `ForAllValues` or `ForAnyValue` set operators. Use set operators only with multivalued condition keys. Do not use set operators with single-valued condition keys. For more information, see [Set operators for multivalued context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-single-vs-multi-valued-context-keys.html#reference_policies_condition-multi-valued-context-keys).

| Properties of the principal | Properties of a role session | Properties of the network | Properties of the resource | Properties of the request | Properties of the user, agent, or workload identity behind a role session | 
| --- | --- | --- | --- | --- | --- | 
| `aws:PrincipalArn`<br />`aws:PrincipalAccount`<br />`aws:PrincipalOrgPaths`<br />`aws:PrincipalOrgID`<br />`aws:PrincipalTag/*tag-key*`<br />`aws:PrincipalIsAWSService`<br />`aws:PrincipalServiceName`<br />`aws:PrincipalServiceNamesList`<br />`aws:PrincipalType`<br />`aws:userid`<br />`aws:username` | `aws:AssumedRoot`<br />`aws:FederatedProvider`<br />`aws:CrossPartitionSourceRegion`<br />`aws:TokenIssueTime`<br />`aws:SignInSessionArn`<br />`aws:MultiFactorAuthAge`<br />`aws:MultiFactorAuthPresent`<br />`aws:ChatbotSourceArn`<br />`aws:Ec2InstanceSourceVpc`<br />`aws:Ec2InstanceSourcePrivateIPv4`<br />`aws:SourceIdentity`<br />`aws:ViaCustomerDomain`<br />`aws:CodaOperatorEntity`<br />`aws:CodaOperatorDepartment`<br />`aws:CodaOperatorTeam`<br />`aws:CodaDelegationArn`<br />`aws:CodaOperator`<br />`ec2:RoleDelivery`<br />`ec2:SourceInstanceArn`<br />`glue:RoleAssumedBy`<br />`glue:CredentialIssuingService`<br />`codebuild:BuildArn`<br />`codebuild:ProjectArn`<br />`lambda:SourceFunctionArn`<br />`ssm:SourceInstanceArn`<br />`identitystore:UserId` | `aws:SourceIp`<br />`aws:SourceVpc`<br />`aws:SourceVpcArn`<br />`aws:SourceVpce`<br />`aws:VpceAccount`<br />`aws:VpceOrgID`<br />`aws:VpceOrgPaths`<br />`aws:VpcSourceIp` | `aws:ResourceAccount`<br />`aws:ResourceOrgID`<br />`aws:ResourceOrgPaths`<br />`aws:ResourceTag/*tag-key*` | `aws:CalledVia`<br />`aws:CalledViaFirst`<br />`aws:CalledViaLast`<br />`aws:CalledViaAWSMCP`<br />`aws:ViaAWSService`<br />`aws:ViaAWSMCPService`<br />`aws:CurrentTime`<br />`aws:EpochTime`<br />`aws:referer`<br />`aws:RequestedRegion`<br />`aws:RequestTag/*tag-key*`<br />`aws:TagKeys`<br />`aws:SecureTransport`<br />`aws:SourceAccount`<br />`aws:SourceArn`<br />`aws:SourceOrgID`<br />`aws:SourceOrgPaths`<br />`aws:UserAgent`<br />`aws:IsMcpServiceAction`<br />`aws:BackgroundJobResource` | `aws:OriginIdentity/Subject`<br />`aws:OriginIdentity/SubjectType`<br />`aws:OriginIdentity/Issuer`<br />`aws:OriginIdentity/FederatedProviderArn`<br />`aws:OriginIdentity/IdentityProviderAccount`<br />`aws:OriginIdentity/IdentityProviderOrgID`<br />`aws:OriginIdentity/InitialAWSSessionIssueTime`<br />`aws:OriginIdentity/InitialAWSSessionAge`<br />`aws:TransactionContext/IdentityProvider/<TargetKey>`<br />`aws:IdentityCenterInstanceArn`<br />`aws:IdentityStoreArn`<br />`aws:OriginIdentity/WorkloadIdentityTemplateArn`<br />`aws:OriginIdentity/IssuedFor`<br />`aws:WorkloadAttestation/<tier>/<provider>/<key>` | 

### Sensitive condition keys

The following condition keys are considered sensitive. The use of wildcards in these condition keys does not have any valid use cases, even with a substring of the key value with a wildcard. This is because the wildcard might match the condition key to any value, which could pose a security risk.
- `aws:PrincipalAccount`
- `aws:PrincipalOrgID`
- `aws:ResourceAccount`
- `aws:ResourceOrgID`
- `aws:SourceAccount`
- `aws:SourceOrgID`
- `aws:SourceVpc`
- `aws:SourceVpce`
- `aws:VpceAccount`
- `aws:VpceOrgID`

### Properties of the principal

Use the following condition keys to compare details about the principal making the request with the principal properties that you specify in the policy. For a list of principals that can make requests, see [How to specify a principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#Principal_specifying).

#### aws:PrincipalArn

Use this key to compare the [Amazon Resource Name](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns) (ARN) of the principal that made the request with the ARN that you specify in the policy. For IAM roles, the request context returns the ARN of the role, not the ARN of the user that assumed the role. 
- **Availability** – This key is included in the request context for all signed requests. Anonymous requests do not include this key. You can specify the following types of principals in this condition key: 
  - IAM role
  - IAM user
  - AWS STS federated user principal
  - AWS account root user
- **Data type** – ARN

  AWS recommends that you use [ARN operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN) instead of [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String) when comparing ARNs.
- **Value type** – Single-valued
- **Example values** The following list shows the request context value returned for different types of principals that you can specify in the `aws:PrincipalArn` condition key:
  - **IAM role** – The request context contains the following value for condition key `aws:PrincipalArn`. Do not specify the assumed role session ARN as a value for this condition key. For more information about the assumed role session principal, see [Role session principals](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-role-session).

    ```
    arn:aws:iam::123456789012:role/role-name
    ```
  - **IAM user** – The request context contains the following value for condition key `aws:PrincipalArn`.

    ```
    arn:aws:iam::123456789012:user/{{user-name}}
    ```
  - **AWS STS federated user principals** – The request context contains the following value for condition key `aws:PrincipalArn`.

    ```
    arn:aws:sts::123456789012:federated-user/{{user-name}}
    ```
  - **AWS account root user** – The request context contains the following value for condition key `aws:PrincipalArn`. When you specify the root user ARN as the value for the `aws:PrincipalArn` condition key, it limits permissions only for the root user of the AWS account. This is different from specifying the root user ARN in the principal element of a resource-based policy, which delegates authority to the AWS account. For more information about specifying the root user ARN in the principal element of a resource-based policy, see [AWS account principals](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-accounts). 

    ```
    arn:aws:iam::123456789012:root
    ```

You can specify the root user ARN as a value for condition key `aws:PrincipalArn` in AWS Organizations service control policies (SCPs). SCPs are a type of organization policy used to manage permissions in your organization and affect only member accounts in the organization. An SCP restricts permissions for IAM users and roles in member accounts, including the member account's root user. For more information about the effect of SCPs on permissions, see [SCP effects on permissions](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html#scp-effects-on-permissions) in the *AWS Organizations User Guide*.

#### aws:PrincipalAccount

Use this key to compare the account to which the requesting principal belongs with the account identifier that you specify in the policy. For anonymous requests, the request context returns `anonymous`.
- **Availability** – This key is included in the request context for all requests, including anonymous requests.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

In the following example, access is denied except to principals with the account number `123456789012`.

##### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "DenyAccessFromPrincipalNotInSpecificAccount",
      "Action": "{{service}}:*",
      "Effect": "Deny",
      "Resource": [
        "arn:aws:{{service:us-east-1:111122223333:resource}}"
      ],
      "Condition": {
        "StringNotEquals": {
          "aws:PrincipalAccount": [
            "123456789012"
          ]
        }
      }
    }
  ]
}
```

#### aws:PrincipalOrgPaths

Use this key to compare the AWS Organizations path for the principal who is making the request to the path in the policy. That principal can be an IAM user, IAM role, AWS STS federated user principal, or AWS account root user. In a policy, this condition key ensures that the requester is an account member within the specified organization root or organizational units (OUs) in AWS Organizations. An AWS Organizations path is a text representation of the structure of an AWS Organizations entity. For more information about using and understanding paths, see [Understand the AWS Organizations entity path](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed-view-data-orgs.html#access_policies_last-accessed-viewing-orgs-entity-path).
- **Availability** – This key is included in the request context only if the principal is a member of an organization. Anonymous requests do not include this key.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String) (list)
- **Value type** – Multivalued

> [!NOTE]
> Organization IDs are globally unique but OU IDs and root IDs are unique only within an organization. This means that no two organizations share the same organization ID. However, another organization might have an OU or root with the same ID as yours. We recommend that you always include the organization ID when you specify an OU or root.

For example, the following condition returns `true` for principals in accounts that are attached directly to the `ou-ab12-22222222` OU, but not in its child OUs.

```json
"Condition" : { "ForAnyValue:StringEquals" : {
     "aws:PrincipalOrgPaths":["o-a1b2c3d4e5/r-ab12/ou-ab12-11111111/ou-ab12-22222222/"]
}}
```

The following condition returns `true` for principals in an account that is attached directly to the OU or any of its child OUs. When you include a wildcard, you must use the `StringLike` condition operator.

```json
"Condition" : { "ForAnyValue:StringLike" : {
     "aws:PrincipalOrgPaths":["o-a1b2c3d4e5/r-ab12/ou-ab12-11111111/ou-ab12-22222222/*"]
}}
```

The following condition returns `true` for principals in an account that is attached directly to any of the child OUs, but not directly to the parent OU. The previous condition is for the OU or any children. The following condition is for only the children (and any children of those children).

```json
"Condition" : { "ForAnyValue:StringLike" : {
     "aws:PrincipalOrgPaths":["o-a1b2c3d4e5/r-ab12/ou-ab12-11111111/ou-ab12-22222222/ou-*"]
}}
```

The following condition allows access for every principal in the `o-a1b2c3d4e5` organization, regardless of their parent OU.

```json
"Condition" : { "ForAnyValue:StringLike" : {
     "aws:PrincipalOrgPaths":["o-a1b2c3d4e5/*"]
}}
```

`aws:PrincipalOrgPaths` is a multivalued condition key. Multivalued keys can have multiple values in the request context. When you use multiple values with the `ForAnyValue` condition operator, the principal's path must match one of the paths listed in the policy. For more information about multivalued condition keys, see [Set operators for multivalued context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-single-vs-multi-valued-context-keys.html#reference_policies_condition-multi-valued-context-keys).

```json
    "Condition": {
        "ForAnyValue:StringLike": {
            "aws:PrincipalOrgPaths": [
                "o-a1b2c3d4e5/r-ab12/ou-ab12-33333333/*",
                "o-a1b2c3d4e5/r-ab12/ou-ab12-22222222/*"
            ]
        }
    }
```

#### aws:PrincipalOrgID

Use this key to compare the identifier of the organization in AWS Organizations to which the requesting principal belongs with the identifier specified in the policy.
- **Availability** – This key is included in the request context only if the principal is a member of an organization. Anonymous requests do not include this key.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

This global key provides an alternative to listing all the account IDs for all AWS accounts in an organization. You can use this condition key to simplify specifying the `Principal` element in a [resource-based policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html). You can specify the [organization ID](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_details.html) in the condition element. When you add and remove accounts, policies that include the `aws:PrincipalOrgID` key automatically include the correct accounts and don't require manual updating.

For example, the following Amazon S3 bucket policy allows members of any account in the `o-xxxxxxxxxxx` organization to add an object into the `amzn-s3-demo-bucket` bucket. 

##### JSON

```json
 {
  "Version":"2012-10-17",
  "Statement": {
    "Sid": "AllowPutObject",
    "Effect": "Allow",
    "Principal": "*",
    "Action": "s3:PutObject",
    "Resource": "arn:aws:s3:::amzn-s3-demo-bucket/*",
    "Condition": {"StringEquals":
      {"aws:PrincipalOrgID":"o-xxxxxxxxxxx"}
    }
  }
}
```

> [!NOTE]
> This global condition also applies to the management account of an AWS organization. This policy grants `s3:PutObject` only to principals in the specified organization; it does not by itself deny principals outside the organization, which requires a separate `Deny` statement (for example with `StringNotEqualsIfExists` on `aws:PrincipalOrgID`). Such a deny boundary would also affect any AWS services that interact with your internal resources, such as AWS CloudTrail sending log data to your Amazon S3 buckets. To learn how you can safely grant access for AWS services, see [aws:PrincipalIsAWSService](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-principalisawsservice).

For more information about AWS Organizations, see [What Is AWS Organizations?](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html) in the *AWS Organizations User Guide*.

#### aws:PrincipalTag/*tag-key*

Use this key to compare the tag attached to the principal making the request with the tag that you specify in the policy. If the principal has more than one tag attached, the request context includes one `aws:PrincipalTag` key for each attached tag key.
- **Availability** – This key is included in the request context if the principal is using an IAM user with attached tags. It is included for a principal using an IAM role with attached tags or [session tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html). Anonymous requests do not include this key.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

You can add custom attributes to a user or role in the form of a key-value pair. For more information about IAM tags, see [Tags for AWS Identity and Access Management resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html). You can use `aws:PrincipalTag` to [control access](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_iam-tags.html#access_iam-tags_control-principals) for AWS principals.

This example shows how you might create an identity-based policy that allows users with the **department=hr** tag to manage IAM users, groups, or roles. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

##### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "iam:Get*",
        "iam:List*",
        "iam:Generate*"
      ],
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "aws:PrincipalTag/{{department}}": "{{hr}}"
        }
      }
    }
  ]
}
```

#### aws:PrincipalIsAWSService

Use this key to check whether the call to your resource is being made directly by an AWS [service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services). For example, AWS CloudTrail uses the service principal `cloudtrail.amazonaws.com` to write logs to your Amazon S3 bucket. The request context key is set to true when a service uses a service principal to perform a direct action on your resources. The context key is set to false if the service uses the credentials of an IAM principal to make a request on the principal's behalf. It is also set to false if the service uses a [service role or service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#id_roles_terms-and-concepts) to make a call on the principal's behalf.
- **Availability** – This key is present in the request context for all signed API requests that use AWS credentials. Anonymous requests do not include this key.
- **Data type** – [Boolean](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_Boolean)
- **Value type** – Single-valued

You can use this condition key to limit access to your trusted identities and expected network locations while safely granting access to AWS services.

In the following Amazon S3 bucket policy example, access to the bucket is restricted unless the request originates from `vpc-111bbb22` or is from a service principal, such as CloudTrail.

##### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "ExpectedNetworkServicePrincipal",
      "Effect": "Deny",
      "Principal": "*",
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket1}}/AWSLogs/{{AccountNumber}}/*",
      "Condition": {
        "StringNotEqualsIfExists": {
          "aws:SourceVpc": "vpc-111bbb22"
        },
        "BoolIfExists": {
          "aws:PrincipalIsAWSService": "false"
        }
      }
    }
  ]
}
```

In the following video, learn more about how you might use the `aws:PrincipalIsAWSService` condition key in a policy.

[![AWS Videos](https://img.youtube.com/vi/gv-_H8a42G4/0.jpg)](https://www.youtube.com/watch?v=gv-_H8a42G4)

#### aws:PrincipalServiceName

Use this key to compare the [service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services) name in the policy with the service principal that is making requests to your resources. You can use this key to check whether this call is made by a specific service principal. When a service principal makes a direct request to your resource, the `aws:PrincipalServiceName` key contains the name of the service principal. For example, the AWS CloudTrail service principal name is `cloudtrail.amazonaws.com`.
- **Availability** – This key is present in the request when the call is made by an AWS service principal. This key is not present in any other situation, including the following:
  - If the service uses a [service role or service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#id_roles_terms-and-concepts) to make a call on the principal's behalf.
  - If the service uses the credentials of an IAM principal to make a request on the principal's behalf.
  - If the call is made directly by an IAM principal.
  - If the call is made by an anonymous requester.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

You can use this condition key to limit access to your trusted identities and expected network locations while safely granting access to an AWS service.

In the following Amazon S3 bucket policy example, access to the bucket is restricted unless the request originates from `vpc-111bbb22` or is from a service principal, such as CloudTrail.

##### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "ExpectedNetworkServicePrincipal",
      "Effect": "Deny",
      "Principal": "*",
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket1}}/AWSLogs/{{AccountNumber}}/*",
      "Condition": {
        "StringNotEqualsIfExists": {
          "aws:SourceVpc": "vpc-111bbb22",
          "aws:PrincipalServiceName": "cloudtrail.amazonaws.com"
        }
      }
    }
  ]
}
```

#### aws:PrincipalServiceNamesList

This key provides a list of all [service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services) names that belong to the service. This is an advanced condition key. You can use it to restrict the service from accessing your resource from a specific Region only. Some services might create Regional service principals to indicate a particular instance of the service within a specific Region. You can limit access to a resource to a particular instance of the service. When a service principal makes a direct request to your resource, the `aws:PrincipalServiceNamesList` contains an unordered list of all service principal names associated with the Regional instance of the service.
- **Availability** – This key is present in the request when the call is made by an AWS service principal. This key is not present in any other situation, including the following:
  - If the service uses a [service role or service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#id_roles_terms-and-concepts) to make a call on the principal's behalf.
  - If the service uses the credentials of an IAM principal to make a request on the principal's behalf.
  - If the call is made directly by an IAM principal.
  - If the call is made by an anonymous requester.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String) (list)
- **Value type** – Multivalued

`aws:PrincipalServiceNamesList` is a multivalued condition key. Multivalued keys can have multiple values in the request context. You must use the `ForAnyValue` or `ForAllValues` set operators with [string condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String) for this key. For more information about multivalued condition keys, see [Set operators for multivalued context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-single-vs-multi-valued-context-keys.html#reference_policies_condition-multi-valued-context-keys).

#### aws:PrincipalType

Use this key to compare the type of principal making the request with the principal type that you specify in the policy. For more information, see [How to specify a principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#Principal_specifying). For specific examples of `principal` key values, see [Principal key values](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_variables.html#principaltable).
- **Availability** – This key is included in the request context for all requests, including anonymous requests.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

#### aws:userid

Use this key to compare the requester's principal identifier with the ID that you specify in the policy. For IAM users, the request context value is the user ID. For IAM roles, this value format can vary. For details about how the information appears for different principals, see [How to specify a principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#Principal_specifying). For specific examples of `principal` key values, see [Principal key values](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_variables.html#principaltable).
- **Availability** – This key is included in the request context for all requests, including anonymous requests.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

#### aws:username

Use this key to compare the requester's user name with the user name that you specify in the policy. For details about how the information appears for different principals, see [How to specify a principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#Principal_specifying). For specific examples of `principal` key values, see [Principal key values](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_variables.html#principaltable).
- **Availability** – This key is always included in the request context for IAM users. Anonymous requests and requests that are made using the AWS account root user or IAM roles do not include this key. Requests made using IAM Identity Center credentials do not include this key in the context.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

### Properties of a role session

Use the following condition keys to compare properties of the role session at the time the session was generated. These condition keys are only available when a request is made by a principal with role session or federated user principal credentials. The values for these condition keys are embedded in the role’s session token.

A [role](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-roles) is a type of principal. You can also use the condition keys from the [Properties of the principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-principal-properties) section to evaluate the properties of a role when a role is making a request.

#### aws:AssumedRoot

Use this key to check whether the request was made using [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html). `AssumeRoot` returns short term credentials for a privileged root user session you can use to take privileged actions on member accounts in your organization. For more information, see [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management).
- **Availability** – This key is included in the request context only when the principal uses credentials from [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) to make the request.
- **Data type** – [Boolean](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_Boolean)
- **Value type** – Single-valued

In the following example, when used as a service control policy, denies the usage of the long term credentials of a root user in an AWS Organizations member account. The policy does not deny `AssumeRoot` sessions from taking the actions allowed by an `AssumeRoot` session.

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement":[
       {
          "Effect":"Deny",
          "Action":"*",
          "Resource": "*",
          "Condition":{
             "ArnLike":{
                "aws:PrincipalArn":[
                   "arn:aws:iam::*:root"
                ]
             },
             "Null":{
                "aws:AssumedRoot":"true"
             }
          }
       }
    ]
 }
```

#### aws:FederatedProvider

Use this key to compare the principal's issuing identity provider (IdP) with the IdP that you specify in the policy. This key applies to an IAM role assumed using the [AssumeRoleWithWebIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html) AWS STS operation. When the resulting role session's temporary credentials are used to make a request, the request context identifies the IdP that authenticated the original federated identity.
- **Availability** – This key is present in the role-session of a role that was assumed using OpenID Connect (OIDC) provider, and in the role-trust policy when an OIDC provider is used to call `AssumeRoleWithWebIdentity`.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)\*
- **Value type** – Single-valued

\* The data type depends on your IdP:
- If you're using a built-in AWS IdP, like [Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html), the key value will be a **string**. The key value might look like: `cognito-identity.amazonaws.com`.
- If you're using an IdP that is not built-in to AWS, like [GitHub](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services) or [Amazon EKS](https://docs.aws.amazon.com/eks/latest/userguide/associate-service-account-role.html), the key value will be **ARN**. The key value might look like: `arn:aws:iam::{{111122223333}}:oidc-provider/oidc.eks.{{region}}.amazonaws.com/id/{{OIDC_Provider_ID}}`.
- If you're using [cross-partition identity federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_cross_partition.html), the key value is the **ARN** of the OIDC identity provider in the destination account that trusts the source account's issuer URL. The key value might look like: `arn:aws-cn:iam::{{111122223333}}:oidc-provider/{{issuer-id}}.tokens.sts.global.api.aws`.

For more information on external IdPs and `AssumeRoleWithWebIdentity`, see [Common scenarios](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_federation_common_scenarios.html). For more information, see [Role session principals](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-role-session).

#### aws:CrossPartitionSourceRegion

Use this key to compare the AWS Region where AWS STS issued a web identity token with the AWS Region that you specify in the policy. When you assume a role across an AWS partition boundary using a token from the [GetWebIdentityToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetWebIdentityToken.html) operation, this key holds the source AWS Region where the token was issued. After a policy change propagates, an explicit deny using this key blocks matching requests from existing sessions without waiting for their temporary credentials to expire.
- **Availability** – This key is present in the request context only for role sessions created through [cross-partition identity federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_cross_partition.html) by calling [AssumeRoleWithWebIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html) with a token issued by `GetWebIdentityToken`. It is not present for sessions created with tokens from other OpenID Connect (OIDC) identity providers.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued
- **Policy types** – Use this key in policies that are evaluated for requests made with the role session, including SCPs, RCPs for supported resources, identity-based policies, and resource-based policies. It is not available when the role trust policy is evaluated for the `AssumeRoleWithWebIdentity` call. To restrict the source AWS Region before credentials are returned, use the `{{issuer-host}}:source_region` condition key in the role trust policy.
- **Role chaining** – This key is not transitive. It is not present in sessions created when the role session assumes another role.

The following example SCP denies every request made with credentials whose token was issued in `us-east-1`.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "DenySourceRegion",
            "Effect": "Deny",
            "Action": "*",
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:CrossPartitionSourceRegion": "us-east-1"
                }
            }
        }
    ]
}
```

#### aws:TokenIssueTime

Use this key to compare the date and time that temporary security credentials were issued with the date and time that you specify in the policy. 
- **Availability** – This key is included in the request context only when the principal uses temporary credentials to make the request. The key is not present in AWS CLI, AWS API, or AWS SDK requests that are made using access keys.
- **Data type** – [Date](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_Date)
- **Value type** – Single-valued

To learn which services support using temporary credentials, see [AWS services that work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html).

#### aws:SignInSessionArn

Use this key to compare your AWS Sign-In OAuth session with the session that you specify in the policy.

When you use an OAuth-based flow such as AWS CLI login (`aws login`) or AWS MCP Server, AWS Sign-In includes a sign-in session ARN in the issued credentials. AWS Sign-In propagates that ARN to subsequent requests made using OAuth access tokens. With this key, you can correlate API activity with the originating sign-in session and apply IAM policies to individual sessions.

For interactive OAuth flows, the refresh token determines the sign-in session ARN lifecycle. A new access token issued during a refresh continues to carry the same sign-in session ARN.

For non-interactive OAuth flows, the access token determines the sign-in session ARN lifecycle. Each new access token contains a new sign-in session ARN.
- **Availability** – This key is included in the request context when the request originates from an AWS Sign-In OAuth session. This key is not available for console sessions.
- **Data type** – [ARN](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN)
- **Value type** – Single-valued

Use ARN operators instead of string operators when you compare ARNs.

The following policy denies all actions associated with a specific AWS Sign-In session, although requests from other active sessions continue:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "DenySpecificSignInSession",
      "Effect": "Deny",
      "Action": "*",
      "Resource": "*",
      "Condition": {
        "ArnEquals": {
          "aws:SignInSessionArn": "arn:aws:signin:us-east-1:111122223333:session/session-id"
        }
      }
    }
  ]
}
```

#### aws:MultiFactorAuthAge

Use this key to compare the number of seconds since the requesting principal was authorized using MFA with the number that you specify in the policy. For more information about MFA, see [AWS Multi-factor authentication in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html).

> [!IMPORTANT]
> This condition key is not present for federated identities or requests made using access keys to sign AWS CLI, AWS API, or AWS SDK requests. To learn more about adding MFA protection to API operations with temporary security credentials, see [Secure API access with MFA](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_configure-api-require.html).  
> To check whether MFA is used to validate IAM federated identities, you can pass the authentication method from your identity provider to AWS as a session tag. For details, see [Pass session tags in AWS STS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html). To enforce MFA for IAM Identity Center identities, you can [enable attributes for access control](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-abac.html) to pass a SAML assertion claim with the authentication method from your identity provider to IAM Identity Center.

- **Availability** – This key is included in the request context only when the principal uses [temporary security credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html) to make the request. Policies with MFA conditions can be attached to:
  - An IAM user or group
  - A resource such as an Amazon S3 bucket, Amazon SQS queue, or Amazon SNS topic
  - The trust policy of an IAM role that can be assumed by a user
- **Data type** – [Numeric](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_Numeric)
- **Value type** – Single-valued

#### aws:MultiFactorAuthPresent

Use this key to check whether multi-factor authentication (MFA) was used to validate the [temporary security credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html) that made the request.

> [!IMPORTANT]
> This condition key is not present for federated identities or requests made using access keys to sign AWS CLI, AWS API, or AWS SDK requests. To learn more about adding MFA protection to API operations with temporary security credentials, see [Secure API access with MFA](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_configure-api-require.html).  
> To check whether MFA is used to validate IAM federated identities, you can pass the authentication method from your identity provider to AWS as a session tag. For details, see [Pass session tags in AWS STS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html). To enforce MFA for IAM Identity Center identities, you can [enable attributes for access control](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-abac.html) to pass a SAML assertion claim with the authentication method from your identity provider to IAM Identity Center.

- **Availability** – This key is included in the request context only when the principal uses temporary credentials to make the request. Policies with MFA conditions can be attached to:
  - An IAM user or group
  - A resource such as an Amazon S3 bucket, Amazon SQS queue, or Amazon SNS topic
  - The trust policy of an IAM role that can be assumed by a user
- **Data type** – [Boolean](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_Boolean)
- **Value type** – Single-valued

Temporary credentials are used to authenticate IAM roles and IAM users with temporary tokens from [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) or [GetSessionToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetSessionToken.html), and users of the AWS Management Console.

IAM user access keys are long-term credentials, but in some cases, AWS creates temporary credentials on behalf of IAM users to perform operations. In these cases, the `aws:MultiFactorAuthPresent` key is present in the request and set to a value of `false`. There are two common cases where this can happen:
- IAM users in the AWS Management Console unknowingly use temporary credentials. Users sign into the console using their user name and password, which are long-term credentials. However, in the background, the console generates temporary credentials on behalf of the user. 
- If an IAM user makes a call to an AWS service, the service re-uses the user's credentials to make another request to a different service. For example, when calling Athena to access an Amazon S3 bucket, or when using CloudFormation to create an Amazon EC2 instance. For the subsequent request, AWS uses temporary credentials.

To learn which services support using temporary credentials, see [AWS services that work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html).

The `aws:MultiFactorAuthPresent` key is not present when an API or CLI command is called with long-term credentials, such as user access key pairs. Therefore we recommend that when you check for this key that you use the `...IfExists` versions of the condition operators.

It is important to understand that the following `Condition` element is ***not*** a reliable way to check whether a request is authenticated using MFA.

```json
#####   WARNING: NOT RECOMMENDED   #####
"Effect" : "Deny",
"Condition" : { "Bool" : { "aws:MultiFactorAuthPresent" : "false" } }
```

This combination of the `Deny` effect, `Bool` element, and `false` value denies requests that can be authenticated using MFA, but were not. This applies only to temporary credentials that support using MFA. This statement does not deny access to requests that are made using long-term credentials, or to requests that are authenticated using MFA. Use this example with caution because its logic is complicated and it does not test whether MFA-authentication was actually used. 

Also do not use the combination of the `Deny` effect, `Null` element, and `true` because its logic is even more complicated. It does not behave the same way: `Deny` with `Bool` and `false` denies requests where `aws:MultiFactorAuthPresent` is present and false (temporary credentials that could use MFA but did not), and does not match requests with long-term access keys because the key is absent; `Deny` with `Null` and `true` denies requests where the key is absent (including long-term access keys), and does not match temporary credentials without MFA because the key is present with the value false.

**Recommended Combination**  
We recommend that you use the [`BoolIfExists`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_IfExists) operator to check whether a request is authenticated using MFA.

```json
"Effect" : "Deny",
"Condition" : { "BoolIfExists" : { "aws:MultiFactorAuthPresent" : "false" } }
```

This combination of `Deny`, `BoolIfExists`, and `false` denies requests that are not authenticated using MFA. Specifically, it denies requests from temporary credentials that do not include MFA. It also denies requests that are made using long-term credentials, such as AWS CLI or AWS API operations made using access keys. The `*IfExists` operator checks for the presence of the `aws:MultiFactorAuthPresent` key and whether or not it could be present, as indicated by its existence. Use this when you want to deny any request that is not authenticated using MFA. This is more secure, but can break any code or scripts that use access keys to access the AWS CLI or AWS API. 

**Alternative Combinations**  
You can also use the [`BoolIfExists`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_IfExists) operator to allow MFA-authenticated requests and AWS CLI or AWS API requests that are made using long-term credentials.

```json
"Effect" : "Allow",
"Condition" : { "BoolIfExists" : { "aws:MultiFactorAuthPresent" : "true" } }
```

This condition matches either if the key exists and is present **or** if the key does not exist. This combination of `Allow`, `BoolIfExists`, and `true` allows requests that are authenticated using MFA, or requests that cannot be authenticated using MFA. This means that AWS CLI, AWS API, and AWS SDK operations are allowed when the requester uses their long-term access keys. This combination does not allow requests from temporary credentials that could, but do not include MFA. 

When you create a policy using the IAM console visual editor and choose **MFA required**, this combination is applied. This setting requires MFA for console access, but allows programmatic access with no MFA. 

Alternatively, you can use the `Bool` operator to allow programmatic and console requests only when authenticated using MFA.

```json
"Effect" : "Allow",
"Condition" : { "Bool" : { "aws:MultiFactorAuthPresent" : "true" } }
```

This combination of the `Allow`, `Bool`, and `true` allows only MFA-authenticated requests. This applies only to temporary credentials that support using MFA. This statement does not allow access to requests that were made using long-term access keys, or to requests made using temporary credentials without MFA. 

***Do not*** use a policy construct similar to the following to check whether the MFA key is present:

```json
#####   WARNING: USE WITH CAUTION   #####

"Effect" : "Allow",
"Condition" : { "Null" : { "aws:MultiFactorAuthPresent" : "false" } }
```

This combination of the `Allow` effect, `Null` element, and `false` value allows only requests that can be authenticated using MFA, regardless of whether the request is actually authenticated. This allows all requests that are made using temporary credentials, and denies access for long-term credentials. Use this example with caution because it does not test whether MFA-authentication was actually used. 

#### aws:ChatbotSourceArn

Use this key to compare the source chat configuration ARN set by the principal to the chat configuration ARN you specify in the policy of the IAM role associated with your channel configuration. You can authorize requests based on the assume role session initiated by Amazon Q Developer in chat applications.
- **Availability** – This key is included in the request context by the Amazon Q Developer in chat applications service whenever a role session is assumed. The key value is the chat configuration ARN, such as when you [run an AWS CLI command from a chat channel](https://docs.aws.amazon.com/chatbot/latest/adminguide/chatbot-cli-commands.html).
- **Data type** – [ARN](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN)
- **Value type** – Single-valued
- **Example value** – `arn:aws:chatbot::123456789021:chat-configuration/slack-channel/private_channel`

The following policy denies Amazon S3 put requests on the specified bucket for all requests originating from a Slack channel.

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ExampleS3Deny",
            "Effect": "Deny",
            "Action": "s3:PutObject",
            "Resource": "arn:aws:s3:::amzn-s3-demo-bucket/*",
            "Condition": {
                "ArnLike": {
                      "aws:ChatbotSourceArn": "arn:aws:chatbot::*:chat-configuration/slack-channel/*"
                }
            }
        }
    ]
}
```

#### aws:Ec2InstanceSourceVpc

This key identifies the VPC to which Amazon EC2 IAM role credentials were delivered to. You can use this key in a policy with the [`aws:SourceVPC`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourcevpc) global key to check if a call is made from a VPC (`aws:SourceVPC`) that matches the VPC where a credential was delivered to (`aws:Ec2InstanceSourceVpc`).
- **Availability** – This key is included in the request context whenever the requester is signing requests with an Amazon EC2 role credential. It can be used in IAM policies, service control policies, VPC endpoint policies, and resource policies.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

This key can be used with VPC identifier values, but is most useful when used as a variable combined with the `aws:SourceVpc` context key. The `aws:SourceVpc` context key is included in the request context only if the requester uses a VPC endpoint to make the request. Using `aws:Ec2InstanceSourceVpc` with `aws:SourceVpc` allows you to use `aws:Ec2InstanceSourceVpc` more broadly since it compares values that typically change together.

##### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "RequireSameVPC",
      "Effect": "Deny",
      "Action": "*",
      "Resource": "*",
      "Condition": {
        "StringNotEquals": {
            "aws:SourceVpc": "${aws:Ec2InstanceSourceVpc}"
        },
        "Null": {
          "ec2:SourceInstanceARN": "false"
        },
        "BoolIfExists": {
          "aws:ViaAWSService": "false"
        }
      }
    }
  ]
}
```

In the example above, access is denied if the `aws:SourceVpc` value isn’t equal to the `aws:Ec2InstanceSourceVpc` value. The policy statement is limited to only roles used as Amazon EC2 instance roles by testing for the existence of the `ec2:SourceInstanceARN` condition key.

The policy uses `aws:ViaAWSService` to allow AWS to authorize requests when requests are made on behalf of your Amazon EC2 instance roles. For example, when you make a request from an Amazon EC2 instance to an encrypted Amazon S3 bucket, Amazon S3 makes a call to AWS KMS on your behalf. Some of the keys are not present when the request is made to AWS KMS.

#### aws:Ec2InstanceSourcePrivateIPv4

This key identifies the private IPv4 address of the primary elastic network interface to which Amazon EC2 IAM role credentials were delivered. You must use this condition key with its companion key `aws:Ec2InstanceSourceVpc` to make sure that you have a globally unique combination of VPC ID and source private IP. Use this key with `aws:Ec2InstanceSourceVpc` to make sure that a request was made from the same private IP address that the credentials were delivered to.
- **Availability** – This key is included in the request context whenever the requester is signing requests with an Amazon EC2 role credential. It can be used in IAM policies, service control policies, VPC endpoint policies, and resource policies.
- **Data type** – [IP address](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_IPAddress)
- **Value type** – Single-valued

> [!IMPORTANT]
> This key should not be used alone in an `Allow` statement. Private IP addresses are by definition not globally unique. You should use the `aws:Ec2InstanceSourceVpc` key every time you use the `aws:Ec2InstanceSourcePrivateIPv4` key to specify the VPC your Amazon EC2 instance credentials can be used from.

The following example is a service control policy (SCP) that denies access to all resources unless the request arrives through a VPC Endpoint in the same VPC as the as the role credentials. In this example, `aws:Ec2InstanceSourcePrivateIPv4` limits the credential source to a particular instance based on the source IP.

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Deny",
            "Action":  "*",
            "Resource": "*",
            "Condition": {
                "StringNotEquals": {
                    "aws:Ec2InstanceSourceVpc": "${aws:SourceVpc}"
                },                
                "Null": {
                    "ec2:SourceInstanceARN": "false"
                },
                "BoolIfExists": {
                    "aws:ViaAWSService": "false"
                }
            }
        },
        {
            "Effect": "Deny",
            "Action":  "*",
            "Resource": "*",
            "Condition": {
                "StringNotEquals": {
                    "aws:Ec2InstanceSourcePrivateIPv4": "${aws:VpcSourceIp}"
                },                               
                "Null": {
                    "ec2:SourceInstanceARN": "false"
                },
                "BoolIfExists": {
                    "aws:ViaAWSService": "false"
                }
            }
        }
    ]
}
```

#### aws:SourceIdentity

Use this key to compare the source identity that was set by the principal with the source identity that you specify in the policy. 
- **Availability** – This key is included in the request context after a source identity has been set when a role is assumed using any AWS STS assume-role CLI command, or AWS STS `AssumeRole` API operation.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

You can use this key in a policy to allow actions in AWS by principals that have set a source identity when assuming a role. Activity for the role's specified source identity appears in [AWS CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-integration.html#cloudtrail-integration_signin-tempcreds). This makes it easier for administrators to determine who or what performed actions with a role in AWS.

Unlike [`sts:RoleSessionName`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_rolesessionname), after the source identity is set, the value cannot be changed. It is present in the request context for all actions taken by the role. The value persists into subsequent role sessions when you use the session credentials to assume another role. Assuming one role from another is called [role chaining](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-role-chaining). 

The [`sts:SourceIdentity`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_sourceidentity) key is present in the request when the principal initially sets a source identity while assuming a role using any AWS STS assume-role CLI command, or AWS STS `AssumeRole` API operation. The `aws:SourceIdentity` key is present in the request for any actions that are taken with a role session that has a source identity set.

The following role trust policy for `CriticalRole` in account `111122223333` contains a condition for `aws:SourceIdentity` that prevents a principal without a source identity that is set to Saanvi or Diego from assuming the role.

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AssumeRoleIfSourceIdentity",
            "Effect": "Allow",
            "Principal": {"AWS": "arn:aws:iam::123456789012:role/CriticalRole"},
            "Action": [
                "sts:AssumeRole",
                "sts:SetSourceIdentity"
            ],
            "Condition": {
                "StringLike": {
                    "aws:SourceIdentity": ["Saanvi","Diego"]
                }
            }
        }
    ]
}
```

To learn more about using source identity information, see [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html).

#### aws:CodaOperatorEntity

Use this key to compare the entity or company name of the AWS IAM Cross Organization Delegation and Access (CODA) service provider operator who obtained the session with the entity that you specify in the policy. The value comes from the service provider and is not an identity that AWS has verified.
- **Availability** – This key is included in the request context for every session obtained by redeeming a CODA context assertion.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

#### aws:CodaOperatorDepartment

Use this key to compare the department of the CODA service provider operator who obtained the session with the department that you specify in the policy. The value comes from the service provider and is not an identity that AWS has verified.
- **Availability** – This key is included in the request context only if the service provider has mapped this attribute. Sessions obtained without it do not include this key.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

#### aws:CodaOperatorTeam

Use this key to compare the team of the CODA service provider operator who obtained the session with the team that you specify in the policy. The value comes from the service provider and is not an identity that AWS has verified.
- **Availability** – This key is included in the request context only if the service provider has mapped this attribute. Sessions obtained without it do not include this key.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

#### aws:CodaDelegationArn

Use this key to compare the ARN of the CODA delegation that authorized the session with the ARN that you specify in the policy.
- **Availability** – This key is included in the request context for every session obtained by redeeming a CODA context assertion.
- **Data type** – [ARN](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN)
- **Value type** – Single-valued

#### aws:CodaOperator

Use this key to compare the identifier of the CODA service provider operator who obtained the session with the identifier that you specify in the policy. The value comes from the service provider and is not an identity that AWS has verified.
- **Availability** – This key is included in the request context for every session obtained by redeeming a CODA context assertion.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

#### ec2:RoleDelivery

Use this key to compare the version of the instance metadata service in the signed request with the IAM role credentials for Amazon EC2. The instance metadata service distinguishes between IMDSv1 and IMDSv2 requests based on whether, for any given request, either the `PUT` or `GET` headers, which are unique to IMDSv2, are present in that request.
- **Availability** – This key is included in the request context whenever the role session is created by an Amazon EC2 instance.
- **Data type** – [Numeric](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_Numeric)
- **Value type** – Single-valued
- **Example values** – 1.0, 2.0

You can configure the Instance Metadata Service (IMDS) on each instance so that local code or users must use IMDSv2. When you specify that IMDSv2 must be used, IMDSv1 no longer works.
- Instance Metadata Service Version 1 (IMDSv1) – A request/response method 
- Instance Metadata Service Version 2 (IMDSv2) – a session-oriented method

For information about how to configure your instance to use IMDSv2, see [Configure the instance metadata options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html).

In the following example, access is denied if the ec2:RoleDelivery value in the request context is 1.0 (IMDSv1). This policy statement can be applied generally because, if the request is not signed by Amazon EC2 role credentials, it has no effect.

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
               {
            "Sid": "RequireAllEc2RolesToUseV2",
            "Effect": "Deny",
            "Action": "*",
            "Resource": "*",
            "Condition": {
                "NumericLessThan": {
                    "ec2:RoleDelivery": "2.0"
                }
            }
        }
    ]
}
```

For more information, see [Example policies for working with instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ExamplePolicies_EC2.html#iam-example-instance-metadata).

#### ec2:SourceInstanceArn

Use this key to compare the ARN of the instance from which the role’s session was generated.
- **Availability** – This key is included in the request context whenever the role session is created by an Amazon EC2 instance.
- **Data type** – [ARN](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN)
- **Value type** – Single-valued
- **Example value** – arn:aws:ec2:us-west-2:111111111111:instance/instance-id

For policy examples, see [Allow a specific instance to view resources in other AWS services](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ExamplePolicies_EC2.html#iam-example-source-instance).

#### glue:RoleAssumedBy

The AWS Glue service sets this condition key for each AWS API request where AWS Glue makes a request using a service role on the customer's behalf (not by a job or developer endpoint, but directly by the AWS Glue service). Use this key to verify whether a call to an AWS resource came from the AWS Glue service.
- **Availability** – This key is included in the request context when AWS Glue makes a request using a service role on the customer's behalf.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued
- **Example value** – This key is always set to `glue.amazonaws.com`.

The following example adds a condition to allow the AWS Glue service to get an object from an Amazon S3 bucket.

```json
{
    "Effect": "Allow",
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::amzn-s3-demo-bucket/*",
    "Condition": {
        "StringEquals": {
            "glue:RoleAssumedBy": "glue.amazonaws.com"
        }
    }
}
```

#### glue:CredentialIssuingService

The AWS Glue service sets this key for each AWS API request using a service role that comes from a job or developer endpoint. Use this key to verify whether a call to an AWS resource came from an AWS Glue job or developer endpoint.
- **Availability** – This key is included in the request context when AWS Glue makes a request that comes from a job or developer endpoint.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued
- **Example value** – This key is always set to `glue.amazonaws.com`.

The following example adds a condition that is attached to an IAM role that is used by an AWS Glue job. This ensures certain actions are allowed/denied based on whether the role session is used for an AWS Glue job runtime environment.

```json
{
    "Effect": "Allow",
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::amzn-s3-demo-bucket/*",
    "Condition": {
        "StringEquals": {
            "glue:CredentialIssuingService": "glue.amazonaws.com"
        }
    }
}
```

#### codebuild:BuildArn

This key identifies the CodeBuild build ARN that IAM role credentials were delivered to. Use this key to verify whether a call to an AWS resource came from a specific CodeBuild build.

> [!NOTE]
> The full value of `codebuild:BuildArn` is not known in advance because it contains the dynamically generated build ID.

- **Availability** – This key is included in the request context whenever a request is made by a role assumed by CodeBuild.
- **Data type** – [ARN](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN)
- **Value type** – Single-valued
- **Example value** – arn:aws:codebuild:us-east-1:123456789012:build/MyBuildProject:12345678-1234-1234-1234-123456789012

The following example allows any build of the `MyBuildProject` CodeBuild project (the ARN pattern ends in `:*`) to have `s3:GetObject` access to the specified bucket. To limit access to one build, use the complete build ARN instead of the `*` wildcard.

```json
{
    "Effect": "Allow",
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::amzn-s3-demo-bucket/*",
    "Condition": {
        "ArnLike": {
            "codebuild:BuildArn": "arn:aws:codebuild:us-east-1:123456789012:build/MyBuildProject:*"
        }
    }
}
```

#### codebuild:ProjectArn

This key identifies the CodeBuild project ARN that IAM role credentials were delivered to an CodeBuild build. Use this key to verify whether a call to an AWS resource came from a specific CodeBuild project.
- **Availability** – This key is included in the request context whenever a request is made by a role assumed by CodeBuild.
- **Data type** – [ARN](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN)
- **Value type** – Single-valued
- **Example value** – arn:aws:codebuild:us-east-1:123456789012:project/MyBuildProject

The following example allows any build from a specific CodeBuild project to have `s3:GetObject` access to the specified bucket.

```json
{
    "Effect": "Allow",
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::amzn-s3-demo-bucket/*",
    "Condition": {
        "ArnEquals": {
            "codebuild:ProjectArn": "arn:aws:codebuild:us-east-1:123456789012:project/MyBuildProject"
        }
    }
}
```

#### lambda:SourceFunctionArn

Use this key to identify the Lambda function ARN that IAM role credentials were delivered to. The Lambda service sets this key for each AWS API request that comes from your function's execution environment. Use this key to verify whether a call to an AWS resource came from a specific Lambda function’s code. Lambda also sets this key for some requests that come from outside the execution environment, such as writing logs to CloudWatch and sending traces to X-Ray.
- **Availability** – This key is included in the request context whenever Lambda function code is invoked.
- **Data type** – [ARN](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN)
- **Value type** – Single-valued
- **Example value** – arn:aws:lambda:us-east-1:123456789012:function:TestFunction

The following example allows one specific Lambda function to have `s3:PutObject` access the specified bucket.

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ExampleSourceFunctionArn",
            "Effect": "Allow",
            "Action": "s3:PutObject",
            "Resource": "arn:aws:s3:::amzn-s3-demo-bucket/*",
            "Condition": {
                "ArnEquals": {
                    "lambda:SourceFunctionArn": "arn:aws:lambda:us-east-1:123456789012:function:source_lambda"
                }
            }
        }
    ]
}
```

For more information, see [Working with Lambda execution environment credentials](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html#permissions-executionrole-source-function-arn) in the *AWS Lambda Developer Guide*.

#### ssm:SourceInstanceArn

Use this key to identify the AWS Systems Manager managed instance ARN that IAM role credentials were delivered to. This condition key is not present when the request comes from a managed instance with an IAM role associated with an Amazon EC2 instance profile.
- **Availability** – This key is included in the request context whenever role credentials are delivered to an AWS Systems Manager managed instance.
- **Data type** – [ARN](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN)
- **Value type** – Single-valued
- **Example value** – arn:aws:ec2:us-west-2:111111111111:instance/instance-id

#### identitystore:UserId

Use this key to compare IAM Identity Center workforce identity in the signed request with the identity specified in the policy. 
- **Availability** – This key is included when the caller of the request is a user in IAM Identity Center.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued
- **Example value** – 94482488-3041-7026-18f3-be45837cd0e4

You can find the UserId of a user in IAM Identity Center by making a request to the [GetUserId](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_GetUserId.html) API using the AWS CLI, AWS API, or AWS SDK.

### Properties of the user, agent, or workload identity behind a role session

Use the following condition keys to compare identity, session, and attestation details with the values that you specify in the policy. The keys apply to trusted identity propagation (TIP) context established through IAM federation, IAM Identity Center, or IAM Roles Anywhere, and to agent and workload identity context. For details, see [Trusted identity propagation with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html) and [Condition keys for agent and workload identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-condition-keys.html).

#### aws:OriginIdentity/Subject

Use this key to compare the identifier of the identity that started the call chain with the identifier that you specify in the policy. Always use it together with `aws:OriginIdentity/Issuer`.
- **Availability** – Present when the role session carries TIP context from IAM federation, IAM Roles Anywhere, or IAM Identity Center with the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html), or carries an agent or workload identity.
- **Data type** – String
- **Value type** – Single-valued
- **Example value** – `spiffe://corp.example.com/retail-payments/eks/prod-cluster-1/ns/payments/sa/checkout`

The value depends on how the identity was established. For IAM federation, it is the SAML NameID or assertion attribute, or the OIDC token claim, that identifies the end user, workload, or agent. For IAM Identity Center, it is the user's username. For IAM Roles Anywhere, it is the certificate field that the profile uses. For agent and workload identity, it is the workload identifier.

#### aws:OriginIdentity/SubjectType

Use this key to check whether the origin identity is a workload or a user.
- **Availability** – The value depends on how the identity was established. For IAM Identity Center sessions that use the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html), the key is always present with the value `user`. For IAM federation and IAM Roles Anywhere, the value is `user` or `workload`, depending on whether the TIP configuration identifies the end entity as a user or a workload. IAM federation takes the value from a fixed setting or from a SAML assertion attribute or OIDC token claim. IAM Roles Anywhere takes it from the profile. When the configuration doesn't set a subject type, the key is absent. For agent and workload identity, the key is always present with the value `workload`.
- **Data type** – String
- **Value type** – Single-valued
- **Values** – `workload` \| `user`

#### aws:OriginIdentity/Issuer

Use this key to compare the source that verified the identity with the value that you specify in the policy. A Subject value is unique only within the source that issued it, and two sources can issue the same Subject value. To allow or deny one specific identity, match this key together with `aws:OriginIdentity/Subject`. The value depends on the source:
- IAM federation with OIDC: the `iss` claim without the `https://` prefix.
- IAM federation with SAML: the lowercase hexadecimal SHA-384 hash of the DER-encoded public key that AWS STS used to verify the assertion's signature. It isn't the assertion's `<Issuer>` entity ID.
- IAM Roles Anywhere: the lowercase hexadecimal SHA-384 hash of the DER-encoded CA certificate in the trust anchor.
- IAM Identity Center: the ARN of the IAM Identity Center instance.
- Agent and workload identity: the ARN of the workload identity provider.

Use string condition operators, such as `StringEquals` or `StringLike`, with this key, including for workload identity provider ARNs. The value isn't always an ARN, and a statement that uses an ARN condition operator might not take effect when it isn't.
- **Availability** – Present when `aws:OriginIdentity/Subject` is present. Also present when AWS STS evaluates the role trust policy for an `AssumeRoleWithSAML` request, or for an `AssumeRoleWithWebIdentity` request from an OIDC identity provider, even when TIP isn't configured. Absent for Login with Amazon and Facebook tokens.
- **Data type** – String
- **Value type** – Single-valued
- **Example value** – `arn:aws:iam::o-a1b2c3d4e5:workload-identity-provider/corp-example-prod`

#### aws:OriginIdentity/FederatedProviderArn

Use this key to compare the ARN of the IAM identity provider or IAM Roles Anywhere trust anchor that the TIP context originated from with the ARN that you specify in the policy.
- **Availability** – Present when the role session carries TIP context from IAM federation or IAM Roles Anywhere. Absent for IAM Identity Center sessions and for agent and workload identity sessions, which carry `aws:OriginIdentity/WorkloadIdentityTemplateArn` instead.
- **Data type** – ARN
- **Value type** – Single-valued
- **Example value** – `arn:aws:iam::111122223333:saml-provider/ExampleProvider`

For more information, see [TIP context keys and runtime claims for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html).

#### aws:OriginIdentity/IdentityProviderAccount

The AWS account where the identity provider that issued the origin identity is configured. Use this key to anchor a policy on the account that configured the provider, instead of the account of the calling role, which role chaining changes.
- **Availability** – Present when the role session carries TIP context from IAM federation, IAM Roles Anywhere, or IAM Identity Center, or carries an agent or workload identity issued under an account-level template. For IAM Identity Center, the value is the account that owns the instance, whether it's an account instance or an organization instance. Absent for organization-level templates.
- **Data type** – String
- **Value type** – Single-valued
- **Example value** – `111122223333`

AWS STS uses this key and `aws:OriginIdentity/IdentityProviderOrgID` to decide whether TIP context propagates when the session assumes another role. For details, see [Understand where TIP context propagates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation).

#### aws:OriginIdentity/IdentityProviderOrgID

The organization of the account in `aws:OriginIdentity/IdentityProviderAccount`, or the organization that owns an organization-level workload identity template. Use this key to trust every account in that organization, which `aws:OriginIdentity/IdentityProviderAccount` alone can't express. When this key is absent, `StringEquals` evaluates as false and `StringNotEquals` as true, so an Allow on `StringEquals` doesn't admit the session and a Deny on `StringNotEquals` refuses it. Add `"Null": { "aws:OriginIdentity/IdentityProviderOrgID": "false" }` to keep such a Deny off sessions that don't carry the key.
- **Availability** – Present when `aws:OriginIdentity/IdentityProviderAccount` is present and that account is in an organization. For an agent or workload identity issued under an organization-level template, this key is present without `aws:OriginIdentity/IdentityProviderAccount` and names the organization that owns the template. Absent, never blank, otherwise.
- **Data type** – String
- **Value type** – Single-valued
- **Example value** – `o-a1b2c3d4e5`

#### aws:OriginIdentity/InitialAWSSessionIssueTime

Use this key to compare when AWS STS created the initial IAM federation session with the date and time that you specify in the policy. Use date condition operators with this key.
- **Availability** – Present on every role session with TIP context from IAM federation, including sessions created by role chaining or by an AWS service on the user's behalf. AWS STS doesn't reset the value when the session assumes another role. Absent for TIP context from IAM Identity Center or IAM Roles Anywhere, and for agent and workload identity sessions.
- **Data type** – Date
- **Value type** – Single-valued
- **Example value** – `1790000000` (whole epoch seconds)

For more information, see [Evaluate the age of the initial IAM federation session](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html#id_roles_providers_tip_federation_context_keys_evaluate_initial_session_age).

#### aws:OriginIdentity/InitialAWSSessionAge

Use this key to compare how many seconds have passed since AWS STS created the initial IAM federation session with the number that you specify in the policy. Use numeric condition operators with this key.
- **Availability** – AWS derives this key for each request made with a session that carries `aws:OriginIdentity/InitialAWSSessionIssueTime`. The key is absent when AWS STS evaluates the role trust policy for the initial `AssumeRoleWithSAML` or `AssumeRoleWithWebIdentity` request, and when an AWS service assumes a role with an extracted context assertion. AWS doesn't store the value in the role session.
- **Data type** – Numeric
- **Value type** – Single-valued
- **Example value** – `3600`

For more information, see [Evaluate the age of the initial IAM federation session](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html#id_roles_providers_tip_federation_context_keys_evaluate_initial_session_age).

#### aws:TransactionContext/IdentityProvider/<TargetKey>

Use this key to compare an identity provider claim that you mapped into TIP context with the value that you specify in the policy. Replace `<TargetKey>` with the target key that you configured. If the mapping omits the target key, AWS uses the source key.
- **Availability** – Present when the role session carries TIP context from IAM federation that includes the mapped claim. There is one key for each mapped claim. When a target key ends with `IssueTime`, AWS also derives a matching key that ends with `Age`, such as `loginAge` for `loginIssueTime`. The suffix is case-sensitive, and the claim must contain an integer number of epoch seconds. Otherwise, the federation request fails. A federation request fails if a mapped target key matches, without regard to case, an `Age` key derived from another target key ending in `IssueTime`. For example, `loginIssueTime` reserves the derived key `loginAge`. The value of the `Age` key is the number of seconds since the issue time. AWS derives the `Age` key for policy evaluation and doesn't store or propagate it.
- **Data type** – String. The `Age` keys that AWS derives are Numeric. Use numeric condition operators with them.
- **Value type** – Single-valued

For more information, see [Map identity provider runtime claims](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html#id_roles_providers_tip_federation_context_keys_map_identity_provider_runtime_claims).

#### aws:IdentityCenterInstanceArn

Use this key to compare the ARN of the IAM Identity Center instance associated with the end user or workload with the ARN that you specify in the policy.
- **Availability** – Present when the role session carries TIP context from IAM Identity Center, or TIP context from IAM federation when group-based access is configured for the IAM identity provider.
- **Data type** – ARN
- **Value type** – Single-valued
- **Example value** – `arn:aws:sso:::instance/ssoins-1111111111111111`

For more information, see [Use the identity context for IAM policies](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-iam-policies.html) in the *IAM Identity Center User Guide* and [Configure group-based access for TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_group_access.html).

#### aws:IdentityStoreArn

Use this key to compare the ARN of the identity store associated with the end user or workload with the ARN that you specify in the policy.
- **Availability** – Present when the role session carries TIP context from IAM Identity Center, or TIP context from IAM federation when group-based access is configured for the IAM identity provider.
- **Data type** – ARN
- **Value type** – Single-valued
- **Example value** – `arn:aws:identitystore::111122223333:identitystore/d-1111111111`

IAM Identity Center sessions also carry `identitystore:IdentityStoreArn` with the same value. Use `aws:IdentityStoreArn` in new policies, because it is the same key on the IAM Identity Center and IAM federation paths.

#### aws:OriginIdentity/WorkloadIdentityTemplateArn

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

The ARN of the template that built the identity of a workload origin. Agent and workload identity sessions carry this key instead of `aws:OriginIdentity/FederatedProviderArn`.
- **Availability** – Present when the role session carries an agent or workload identity. Absent for a propagated user identity.
- **Data type** – ARN
- **Value type** – Single-valued

#### aws:OriginIdentity/IssuedFor

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

The member account that used an organization-level template. Use this key to tell one member account's use of a shared template from another's.
- **Availability** – Present when the role session carries an agent or workload identity that was created from an organization-level template. Absent for an account-level template.
- **Data type** – String
- **Value type** – Single-valued
- **Example value** – `111122223333`

#### aws:WorkloadAttestation/<tier>/<provider>/<key>

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

A fact about the workload reported by the service that attested it. Available in attestation policies and role trust policies. For the keys available, see [Condition keys for agent and workload identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-condition-keys.html).
- **Data type** – String
- **Value type** – Single-valued
- **Example key** – `aws:WorkloadAttestation/aws/eks/Namespace`

### Properties of the network

Use the following condition keys to compare details about the network that the request originated from or passed through with the network properties that you specify in the policy.

#### aws:SourceIp

Use this key to compare the requester's IP address with the IP address that you specify in the policy. The `aws:SourceIp` condition key can only be used for public IP address ranges.
- **Availability** – This key is included in the request context, except when the requester uses a VPC endpoint to make the request.
- **Data type** – [IP address](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_IPAddress)
- **Value type** – Single-valued

The `aws:SourceIp` condition key can be used in a policy to allow principals to make requests only from within a specified IP range.

> [!NOTE]
> `aws:SourceIp` supports both IPv4 and IPv6 address or range of IP addresses. For a list of AWS services that support IPv6, see [AWS services that support IPv6](https://docs.aws.amazon.com/vpc/latest/userguide/aws-ipv6-support.html) in the *Amazon VPC User Guide*.

For example, you can attach the following identity-based policy to an IAM role. This policy allows the user to put objects into the `amzn-s3-demo-bucket3` Amazon S3 bucket if they make the call from the specified IPv4 address range. This policy also allows an AWS service that uses [Forward access sessions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html) to perform this operation on your behalf.

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "PrincipalPutObjectIfIpAddress",
            "Effect": "Allow",
            "Action": "s3:PutObject",
            "Resource": "arn:aws:s3:::amzn-s3-demo-bucket3/*",
            "Condition": {
                "IpAddress": {
                    "aws:SourceIp": "{{203.0.113.0/24}}"
                }
            }
        }
    ]
}
```

If you need to restrict access from networks that support both IPv4 and IPv6 addressing, you can include the IPv4 and IPv6 address or ranges of IP addresses in the IAM policy condition. The following identity-based policy will allow the user to put objects into the `amzn-s3-demo-bucket3` Amazon S3 bucket if the user makes the call from either specified IPv4 or IPv6 address ranges. Before you include IPv6 address ranges in your IAM policy, verify that the AWS service you are working with supports IPv6. For a list of AWS services that support IPv6, see [AWS services that support IPv6](https://docs.aws.amazon.com/vpc/latest/userguide/aws-ipv6-support.html) in the *Amazon VPC User Guide*.

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "PrincipalPutObjectIfIpAddress",
            "Effect": "Allow",
            "Action": "s3:PutObject",
            "Resource": "arn:aws:s3:::amzn-s3-demo-bucket3/*",
            "Condition": {
                "IpAddress": {
                    "aws:SourceIp": [
                        "{{203.0.113.0/24}}",
                        "{{2001:DB8:1234:5678::/64}}"
                    ]
                }
            }
        }
    ]
}
```

If the request comes from a host that uses an Amazon VPC endpoint, then the `aws:SourceIp` key is not available. You should instead use a VPC-specific key such as [aws:VpcSourceIp](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-vpcsourceip). For more information about using VPC endpoints, see [Identity and access management for VPC endpoints and VPC endpoint services](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-iam.html) in the *AWS PrivateLink Guide*.

> [!NOTE]
> When AWS services make calls to other AWS services on your behalf (service-to-service calls), certain network-specific authorization context is redacted. If your policy uses this condition key with `Deny` statements, AWS service principals might be unintentionally blocked. To allow AWS services to work properly while maintaining your security requirements, exclude service principals from your `Deny` statements by adding the `aws:PrincipalIsAWSService` condition key with a value of `false`.

#### aws:SourceVpc

Use this key to check whether the request travels through the VPC that the VPC endpoint is attached to. In a policy, you can use this key to allow access to only a specific VPC. For more information, see [Restricting Access to a Specific VPC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html#example-bucket-policies-restrict-access-vpc) in the *Amazon Simple Storage Service User Guide*. 
- **Availability** – This key is included in the request context only if the requester uses a VPC endpoint to make the request.
- **Data type** – [String](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String)
- **Value type** – Single-valued

In a policy, you can use this key to allow or restrict access to a specific VPC.

For example, you can attach the following identity-based policy to an IAM role to deny `PutObject` to the `amzn-s3-demo-bucket3` Amazon S3 bucket, unless the request is made from the specified VPC ID or by AWS services that use [forward access sessions (FAS)](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html) to make requests on behalf of the role. Unlike with [aws:SourceIp](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourceip), you must use [aws:ViaAWSService](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-viaawsservice) or [aws:CalledVia](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-calledvia) to allow FAS requests, because the source VPC of the initial request is not preserved. To allow FAS requests from any AWS MCP server, use [aws:ViaAWSMCPService](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-viaawsmcpservice). To allow FAS requests from a specific AWS MCP server, use [aws:CalledViaAWSMCP](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-calledviaawsmcp).

> [!NOTE]
> This policy does not allow any actions. Use this policy in combination with other policies that allow specific actions.

##### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "PutObjectIfNotVPCID",
      "Effect": "Deny",
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::amzn-s3-demo-bucket3/*",
      "Condition": {
        "StringNotEqualsIfExists": {
          "aws:SourceVpc": "vpc-1234567890abcdef0"
        },
        "Bool": {
          "aws:ViaAWSService": "false"
        }
      }
    }
  ]
}
```

> [!NOTE]
> AWS recommends to use `aws:SourceVpcArn` instead of `aws:SourceVpc` if `aws:SourceVpcArn` is supported by the service you are targeting. Please refer to [aws:SourceVpcArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourcevpcarn) for the list of supported services.

> [!NOTE]
> When AWS services make calls to other AWS services on your behalf (service-to-service calls), certain network-specific authorization context is redacted. If your policy uses this condition key with `Deny` statements, AWS service principals might be unintentionally blocked. To allow AWS services to work properly while maintaining your security requirements, exclude service principals from your `Deny` statements by adding the `aws:PrincipalIsAWSService` condition key with a value of `false`.

## Notes

- Corrected from the official docs: the source says the `Deny` + `Null` + `true` combination "behaves the same way" as `Deny` + `Bool` + `false`; the two match opposite request populations (key present and false vs. key absent), as described in the text.
- Corrected from the official docs: `arn:aws::chatbot::...` has an empty service field; the example value now reads `arn:aws:chatbot::...`. The `aws:PrincipalOrgID` note and the `codebuild:BuildArn` example description were reworded to match what the `Allow` policies actually grant.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-01)
- Part 1 of 3 of https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html (input lines 1-1302 of the twin; the remaining condition keys are in the later parts).
- Some example policies are intentionally broad (for example a wildcard `Resource`, `Principal` or `Action`) and must be narrowed for real use.
- Mechanical change (MD051): in-page fragment links were made absolute URLs of this page; the wording is unchanged.
- Adapted (not in the official docs): the source says "https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-vpcsourceip"; this link to the same page is already an absolute URL in the source and is kept as it is (MD051 does not apply to it).

## Related

- [AWS global condition context keys (part 2 of 3)](./reference-policies-condition-keys-2.md)
- [AWS global condition context keys (part 3 of 3)](./reference-policies-condition-keys-3.md)
- [IAM JSON policy elements: Condition operators](./reference-policies-elements-condition-operators.md)
- [Conditions with multiple context keys or values](./reference-policies-condition-logic-multiple-context-keys-or-values.md)
- [Single-valued vs. multivalued context keys](./reference-policies-condition-single-vs-multi-valued-context-keys.md)
- [Multivalued context key examples](./reference-policies-condition-examples-multi-valued-context-keys.md)
- [Single-valued context key policy examples](./reference-policies-condition-examples-single-valued-context-keys.md)
- [IAM JSON policy elements: Condition](./reference-policies-elements-condition.md)
- [Reference](./README.md)
