---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-cross-accounts.html
---

# S3 Access Grants cross-account access

## Signature / Usage

With S3 Access Grants, you can grant Amazon S3 data access to the following:
- AWS Identity and Access Management (IAM) identities within your account
- IAM identities in other AWS accounts
- Users and groups from your corporate directory who sign in through IAM federation or AWS IAM Identity Center
- Federated users who share an identity provider attribute, such as `department=Finance`

First, configure cross-account access for the other account. This includes granting access to your S3 Access Grants instance, either by sharing it through AWS Resource Access Manager (AWS RAM) or by using a resource policy. Then, grant access to your S3 data (buckets, prefixes, or objects) by using grants.

After you configure cross-account access, the other account can request temporary access credentials to your Amazon S3 data from S3 Access Grants. The following image shows the user flow for cross-account S3 access through S3 Access Grants:

![S3 Access Grants cross-account user flow.](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/access-grants-cross-account.png)

1. Users or applications in a second account (B) request credentials from the S3 Access Grants instance in your account (A), where the Amazon S3 data is stored. For more information, see [Request access to Amazon S3 data through S3 Access Grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.html).

1. The S3 Access Grants instance in your account (A) returns temporary credentials if there is a grant that gives the second account access to your Amazon S3 data. For more information on access grants, see [Working with grants in S3 Access Grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant.html).

1. Users or applications in the second account (B) use the S3 Access Grants-vended credentials to access the S3 data in your account (A).

**Configuring S3 Access Grants cross-account access**
To grant cross-account S3 access through S3 Access Grants, follow these steps:
- **Step 1:** Configure an S3 Access Grants instance in your account, for example, account ID `111122223333`, where the S3 data is stored.
- **Step 2:** Configure the resource policy for the S3 Access Grants instance in your account `111122223333` to give access to the second account, for example, account ID `444455556666`.
- **Step 3:** Configure the IAM permissions for the IAM Principal in the second account `444455556666` to request credentials from the S3 Access Grants instance in your account `111122223333`.
- **Step 4:** Create a grant in your account `111122223333` that gives the IAM Principal in the second account `444455556666` access to some of the S3 data in your account `111122223333`.

### Step 1: Configure an S3 Access Grants instance in your account

First, you must have an S3 Access Grants instance in your account `111122223333` to manage access to your Amazon S3 data. You must create an S3 Access Grants instance in each AWS Region where the S3 data that you want to share is stored. If you are sharing data in more than one AWS Region, then repeat each of these configuration steps for each AWS Region. If you already have an S3 Access Grants instance in the AWS Region where your S3 data is stored, proceed to the next step. If you haven’t configured an S3 Access Grants instance, see [Working with S3 Access Grants instances](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance.html) to complete this step.

### Step 2: Configure the resource policy for your S3 Access Grants instance to grant cross-account access

After you create an S3 Access Grants instance in your account `111122223333` for cross-account access, configure the resource-based policy for the S3 Access Grants instance in your account `111122223333` to grant cross-account access. The S3 Access Grants instance itself supports resource-based policies. With the correct resource-based policy in place, you can grant access for AWS Identity and Access Management (IAM) users or roles from other AWS accounts to your S3 Access Grants instance. Cross-account access only grants these permissions (actions):
- `s3:GetAccessGrantsInstanceForPrefix` — the user, role, or app can retrieve the S3 Access Grants instance that contains a particular prefix.
- `s3:ListAccessGrants`
- `s3:ListAccessGrantsLocations`
- `s3:ListCallerAccessGrants`
- `s3:GetDataAccess` — the user, role, or app can request temporary credentials based on the access you were granted through S3 Access Grants. Use these credentials to access the S3 data to which you have been granted access.

You can choose which of these permissions to include in the resource policy. This resource policy on the S3 Access Grants instance is a normal resource-based policy and supports everything that the [IAM policy language](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html) supports. In the same policy, you can grant access to specific IAM identities in your account `111122223333`, for example, by using the `aws:PrincipalArn` condition, but you don't have to do that with S3 Access Grants. Instead, within your S3 Access Grants instance, you can create grants for individual IAM identities from your account, as well as for the other account. By managing each access grant through S3 Access Grants, you can scale your permissions.

If you already use [AWS Resource Access Manager](https://docs.aws.amazon.com/ram/latest/userguide/what-is.html) (AWS RAM), you can use it to share your [`s3:AccessGrants`](https://docs.aws.amazon.com/ram/latest/userguide/shareable.html#shareable-s3) resources with other accounts or within your organization. See [Working with shared AWS resources](https://docs.aws.amazon.com/ram/latest/userguide/working-with.html) for more information. If you don't use AWS RAM, you can also add the resource policy by using the S3 Access Grants API operations or the AWS Command Line Interface (AWS CLI).

#### Using the S3 console

We recommend that you use the AWS Resource Access Manager (AWS RAM) Console to share your `s3:AccessGrants` resources with other accounts or within your organization. To share S3 Access Grants cross-account, do the following:

**To configure the S3 Access Grants instance resource policy:**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. Select the AWS Region from the AWS Region selector.

1. From the left navigation pane, select **Access Grants**.

1. On the Access Grants instance page, in the **Instance in this account** section, select **Share instance**. This will redirect you to the AWS RAM Console.

1. Select **Create resource share**.

1. Follow the AWS RAM steps to create the resource share. For more information, see [Creating a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-create.html).

#### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

You can add the resource policy by using the `put-access-grants-instance-resource-policy` CLI command.

If you want to grant cross-account access for the S3 Access Grants instance is in your account `111122223333` to the second account `444455556666`, the resource policy for the S3 Access Grants instance in your account `111122223333` should give the second account `444455556666` permission to perform the following actions:
- `s3:ListAccessGrants`
- `s3:ListAccessGrantsLocations`
- `s3:GetDataAccess`
- `s3:GetAccessGrantsInstanceForPrefix`

In the S3 Access Grants instance resource policy, specify the ARN of your S3 Access Grants instance as the `Resource`, and the second account `444455556666` as the `Principal`. To use the following example, replace the {{user input placeholders}} with your own information.

```json
{
"Version": "2012-10-17",
"Statement": [
{
	"Effect": "Allow",
	"Principal": {
	"AWS": "{{444455556666}}"
},
	"Action": [
		"s3:ListAccessGrants",
		"s3:ListAccessGrantsLocations",
		"s3:GetDataAccess",
		"s3:GetAccessGrantsInstanceForPrefix"
	],
	"Resource": "arn:aws:s3:{{us-east-2}}:{{111122223333}}:access-grants/default"
} ]
}
```

You can also use the CLI to get or delete a resource policy for an S3 Access Grants instance.
**Example Delete an S3 Access Grants resource policy**
To delete an S3 Access Grants resource policy, use the following example command. To use this example command, replace the `{{user input placeholders}}` with your own information.

```
aws s3control delete-access-grants-instance-resource-policy \
--account-id {{111122223333}} \
--region {{us-east-2}}

// No response body
```

#### Using the REST API

You can add the resource policy by using the [PutAccessGrantsInstanceResourcePolicy API](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessGrantsInstanceResourcePolicy.html).

If you want to grant cross-account access for the S3 Access Grants instance is in your account `111122223333` to the second account `444455556666`, the resource policy for the S3 Access Grants instance in your account `111122223333` should give the second account `444455556666` permission to perform the following actions:
- `s3:ListAccessGrants`
- `s3:ListAccessGrantsLocations`
- `s3:GetDataAccess`
- `s3:GetAccessGrantsInstanceForPrefix`

In the S3 Access Grants instance resource policy, specify the ARN of your S3 Access Grants instance as the `Resource`, and the second account `444455556666` as the `Principal`. To use the following example, replace the {{user input placeholders}} with your own information.

```json
{
"Version": "2012-10-17",
"Statement": [
{
	"Effect": "Allow",
	"Principal": {
	"AWS": "{{444455556666}}"
},
	"Action": [
		"s3:ListAccessGrants",
		"s3:ListAccessGrantsLocations",
		"s3:GetDataAccess",
		"s3:GetAccessGrantsInstanceForPrefix"
	],
	"Resource": "arn:aws:s3:{{us-east-2}}:{{111122223333}}:access-grants/default"
} ]
}
```

You can then use the [PutAccessGrantsInstanceResourcePolicy API](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessGrantsInstanceResourcePolicy.html) to configure the policy.

For information on the REST API support to update, get, or delete a resource policy for an S3 Access Grants instance, see the following sections in the *Amazon Simple Storage Service API Reference*:
- [PutAccessGrantsInstanceResourcePolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessGrantsInstanceResourcePolicy.html)
- [GetAccessGrantsInstanceResourcePolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessGrantsInstanceResourcePolicy.html)
- [DeleteAccessGrantsInstanceResourcePolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessGrantsInstanceResourcePolicy.html)

### Step 3: Grant IAM identities in a second account permission to call the S3 Access Grants instance in your account

After the owner of the Amazon S3 data has configured the cross-account policy for the S3 Access Grants instance in account `111122223333`, the owner of the second account `444455556666` must create an identity-based policy for its IAM users or roles, and the owner must give them access to the S3 Access Grants instance. In the identity-based policy, include one or more of the following actions, depending on what’s granted in the S3 Access Grants instance resource policy and the permissions you want to grant:
- `s3:ListAccessGrants`
- `s3:ListAccessGrantsLocations`
- `s3:GetDataAccess`
- `s3:GetAccessGrantsInstanceForPrefix`
- `s3:ListCallerAccessGrants`

Following the [AWS cross-account access pattern](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-cross-account-resource-access.html), the IAM users or roles in the second account `444455556666` must explicitly have one or more of these permissions. For example, grant the `s3:GetDataAccess` permission so that the IAM user or role can call the S3 Access Grants instance in account `111122223333` to request credentials.

To use this example command, replace the `{{user input placeholders}}` with your own information.

```json
{
	"Version": "2012-10-17",
	"Statement": [
	{
		"Effect": "Allow",
		"Action": [
			"s3:GetDataAccess"
		],
			"Resource": "arn:aws:s3:{{us-east-2}}:{{111122223333}}:access-grants/default"
		}
	]
}
```

For information on editing IAM identity-based policy, see [Editing IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html) in the *AWS Identity and Access Management guide*.

### Step 4: Create a grant in the S3 Access Grants instance of your account that gives the IAM identity in the second account access to some of your S3 data

For the final configuration step, you can create a grant in the S3 Access Grants instance in your account 111122223333 that gives access to the IAM identity in the second account 444455556666 to some of the S3 data in your account. You can do this by using the Amazon S3 Console, CLI, API, and SDKs. For more information, see [Create grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-create.html).

In the grant, specify the AWS ARN of the IAM identity from the second account, and specify which location in your S3 data (a bucket, prefix, or object) that you are granting access to. This location must already be registered with your S3 Access Grants instance. For more information, see [Register a location](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location-register.html). You can optionally specify a subprefix. For example, if the location you are granting access to is a bucket, and you want to limit the access further to a specific object in that bucket, then pass the object key name in the `S3SubPrefix` field. Or if you want to limit access to the objects in the bucket with key names that start with a specific prefix, such as `2024-03-research-results/`, then pass `S3SubPrefix=2024-03-research-results/*`.

After configuring cross-account access, the user or role in the second account can do the following:
- Calls `ListAccessGrantsInstances` to list the S3 Access Grants instances shared with it through AWS RAM. For more information, see [Get the details of an S3 Access Grants instance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-view.html).
- Calls `ListCallerAccessGrants` with `instanceScope` set to `ALL` to list the grants it has access to across its own instance and all instances shared with it through AWS RAM. For more information, see [List the caller's access grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-list-grants.html).
- Requests temporary credentials from S3 Access Grants. With `instanceScope` set to `ALL` on `GetDataAccess`, it can request credentials for a path in any instance shared with it. The account ID in the request no longer needs to be the account that owns the data. For more information on how to make these requests, see [Request access to Amazon S3 data through S3 Access Grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.html).

### Limit where users of your shared instance can sign in from

Grants for directory users, directory groups, and attributes match values in the session. When you share your S3 Access Grants instance with other accounts, a user in one of those accounts can match a grant if their subject, group name, or attribute value is the same as the identifier in the grant. To allow only users who sign in through sources that you trust, add condition keys to the resource policy of your S3 Access Grants instance. You add the resource policy in Step 2 earlier on this page.

Use two condition keys. `aws:OriginIdentity/Issuer` identifies the identity provider of a user who signs in through IAM federation. For an OIDC provider, the value is the `iss` claim from the token without `https://`, including any path. For example, for the issuer `https://idp.example.com/oauth2/default`, the value is `idp.example.com/oauth2/default`. For a SAML provider, the value is the SHA-384 hash of the provider's signing key, which you can get with the IAM `GetSAMLProvider` operation. `aws:IdentityCenterInstanceArn` identifies the AWS IAM Identity Center instance of a user who signs in through IAM Identity Center. Sessions from an instance that uses the simplified experience carry the instance ARN as the issuer, so you add the instance ARN to the issuer value. Sessions from an instance that uses the legacy experience carry no issuer, so the policy also checks `aws:IdentityCenterInstanceArn`.

The following example resource policy shares the S3 Access Grants instance in account 111122223333 with account 444455556666. Federated users must come from `idp.example.com`, and IAM Identity Center users must come from instance `ssoins-EXAMPLE`. Requests with no signed-in user, such as requests from IAM roles, include neither key, so the conditions don't limit them. This is safe because a session without these keys carries no user, so only grants for the IAM role can match it. To use this example policy, replace `{{444455556666}}` with the account that you share your instance with, `{{111122223333}}` with your account ID, `{{us-west-2}}` with the Region of your instance, `{{idp.example.com}}` with your issuer, and `{{arn:aws:sso:::instance/ssoins-EXAMPLE}}` with the ARN of your IAM Identity Center instance. Replace it in both places that it appears.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "ShareWithTrustedIdentityProvider",
            "Effect": "Allow",
            "Principal": {
                "AWS": "{{444455556666}}"
            },
            "Action": [
                "s3:ListAccessGrants",
                "s3:ListAccessGrantsLocations",
                "s3:GetDataAccess",
                "s3:GetAccessGrantsInstanceForPrefix",
                "s3:ListCallerAccessGrants"
            ],
            "Resource": "arn:aws:s3:{{us-west-2}}:{{111122223333}}:access-grants/default",
            "Condition": {
                "StringEqualsIfExists": {
                    "aws:OriginIdentity/Issuer": [
                        "{{idp.example.com}}",
                        "{{arn:aws:sso:::instance/ssoins-EXAMPLE}}"
                    ],
                    "aws:IdentityCenterInstanceArn": "{{arn:aws:sso:::instance/ssoins-EXAMPLE}}"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-cross-accounts.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-cross-accounts.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)
- Corrected from the official docs: the source says "`s3:ListAccessLocations`"; the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, retrieved 2026-12-01; this skill's `references/iam-actions/s3-1.md` and `s3-2.md`) lists the action `s3:ListAccessGrantsLocations` and no action `s3:ListAccessLocations`, and the resource policy examples on the same page use `s3:ListAccessGrantsLocations`.
- Corrected from the official docs: the source says "then pass `S3SubPrefix=2024-03-research-results/`."; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) states for `AccessGrantsLocationConfiguration` `S3SubPrefix` "If the `S3SubPrefix` includes a prefix, append the wildcard character `*` after the prefix to indicate that you want to include all object key names in the bucket that start with that prefix."
- Omitted: the "Add or update the S3 Access Grants instance resource policy" example and the "Get an S3 Access Grants resource policy" example (with the sentences that introduce each command), because each code block puts the command and its response together and the `Policy` strings in the responses contain line breaks, so they are not valid JSON (also on the rendered page retrieved 2026-12-08).
- Omitted: the `create-access-grant` example for an identity in the second account and the sentence that introduces it, because it passes `S3SubPrefix={{prefixA*}}` for the `default` location without a bucket; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) states for `CreateAccessGrant` that if you pass the `default` location "You must also specify a bucket or a bucket and prefix in the `Subprefix` field", and the example shows no bucket name to use.
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The `delete-access-grants-instance-resource-policy` example removes the resource policy of the S3 Access Grants instance, which ends the cross-account access it allows; keep the `--account-id` target when adapting it.

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [Request access to Amazon S3 data through S3 Access Grants](./access-grants-credentials.md)
- [Accessing S3 data using credentials vended by S3 Access Grants](./access-grants-get-data.md)
- [List the caller's access grants](./access-grants-list-grants.md)
- [Managing tags for S3 Access Grants](./access-grants-tagging.md)
- [S3 Access Grants limitations](./access-grants-limitations.md)
- [S3 Access Grants integrations](./access-grants-integrations.md)
