---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.html
---

# Request access to Amazon S3 data through S3 Access Grants

## Signature / Usage

After you [create an access grant](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant.html) using S3 Access Grants, grantees can request credentials to access the S3 data that they were granted access to. Grantees can be AWS Identity and Access Management (IAM) principals, your corporate directory identities, or authorized applications.

An application or AWS service can use the S3 Access Grants `GetDataAccess` API operation to ask S3 Access Grants for access to your S3 data on behalf of a grantee. `GetDataAccess` first verifies that you have granted this identity access to the data. Then, S3 Access Grants uses the [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) API operation to obtain a temporary credential token and vends it to the requester. This temporary credential token is an AWS Security Token Service (AWS STS) token.

The `GetDataAccess` request must include the `target` parameter, which specifies the scope of the S3 data that the temporary credentials apply to. This `target` scope can be the same as the scope of the grant or a subset of that scope, but the `target` scope must be within the scope of the grant that was given to the grantee. The request must also specify the `permission` parameter to indicate the permission level for the temporary credentials, whether `READ`, `WRITE`, or `READWRITE`.

**Privilege**
The requester can specify the privilege level of the temporary token in their credential request. Using the `privilege` parameter, the requester can reduce or increase the temporary credentials' scope of access, within the boundaries of the grant scope. The default value of the `privilege` parameter is `Default`, which means that the target scope of the credential returned is the original grant scope. The other possible value for `privilege` is `Minimal`. If the `target` scope is reduced from the original grant scope, then the temporary credential is de-scoped to match the `target` scope, as long as the `target` scope is within the grant scope.

The following table details the effect of the `privilege` parameter on two grants. One grant has the scope `S3://{{amzn-s3-demo-bucket1}}/bob/*`, which includes the entire `bob/` prefix in the `{{amzn-s3-demo-bucket1}}` bucket. The other grant has the scope `S3://{{amzn-s3-demo-bucket1}}/bob/reports/*`, which includes only the `bob/reports/` prefix in the `{{amzn-s3-demo-bucket1}}` bucket.

|  Grant scope  |  Requested scope  |  Privilege  |  Returned scope  |  Effect  |
| --- | --- | --- | --- | --- |
| S3://{{amzn-s3-demo-bucket1}}/bob/\* | {{amzn-s3-demo-bucket1}}/bob/\* | Default  | {{amzn-s3-demo-bucket1}}/bob/\*  | The requester has access to all objects that have key names that start with the prefix `bob/` in the `{{amzn-s3-demo-bucket1}}` bucket. |
| S3://{{amzn-s3-demo-bucket1}}/bob/\* | {{amzn-s3-demo-bucket1}}/bob/  | Minimal  | {{amzn-s3-demo-bucket1}}/bob/  | Without a wild card \* character after the prefix name `bob/`, the requester has access to only the object named `bob/` in the `{{amzn-s3-demo-bucket1}}` bucket. It's not common to have such an object. The requester doesn't have access to any other objects, including those that have key names that start with the `bob/` prefix. |
| S3://{{amzn-s3-demo-bucket1}}/bob/\* | {{amzn-s3-demo-bucket1}}/bob/images/\*  | Minimal  | {{amzn-s3-demo-bucket1}}/bob/images/\*  | The requester has access to all objects that have key names that start with the prefix `bob/images/*`in the `{{amzn-s3-demo-bucket1}}` bucket. |
| S3://{{amzn-s3-demo-bucket1}}/bob/reports/\* | {{amzn-s3-demo-bucket1}}/bob/reports/file.txt  | Default  | {{amzn-s3-demo-bucket1}}/bob/reports/\*  | The requester has access to all objects that have key names that start with the `bob/reports` prefix in the `{{amzn-s3-demo-bucket1}}` bucket, which is the scope of the matching grant. |
| S3://{{amzn-s3-demo-bucket1}}/bob/reports/\* | {{amzn-s3-demo-bucket1}}/bob/reports/file.txt  | Minimal  | {{amzn-s3-demo-bucket1}}/bob/reports/file.txt  | The requester has access only to the object with the key name `bob/reports/file.txt` in the `{{amzn-s3-demo-bucket1}}` bucket. The requester has no access to any other object.  |

**Directory identities**
`GetDataAccess` considers all of the identities involved in a request when matching suitable grants. For corporate directory identities, `GetDataAccess` matches grants for the IAM role used for the identity-aware session, the directory user, and the user's groups. For users who sign in through IAM federation, it also matches grants for the user's attributes. For a directory user, `GetDataAccess` matches grants that use the user's name and grants that use the user's AWS IAM Identity Center ID. For a directory group, `GetDataAccess` matches grants that use the group's display name and grants that use the group's AWS IAM Identity Center ID. If a user signs in through IAM federation, grants that use an AWS IAM Identity Center ID and all group grants match only when your IAM identity provider is linked to an AWS IAM Identity Center directory. Grants that you created with an AWS IAM Identity Center ID keep working, and you can add grants that use the user's name. If your IAM identity provider is linked, or your AWS IAM Identity Center instance is opted in to the simplified experience for trusted identity propagation, and S3 Access Grants can't find the user, it denies the request. For more information, see [Which grants match each sign-in type](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-directory-ids.html#access-grants-directory-ids-matching). If more than one grant matches, S3 Access Grants returns credentials for the grant whose location most closely matches the requested target. If two grants match the target equally closely, a user grant takes priority over a group grant. A group grant takes priority over an attribute grant, and an attribute grant over an IAM grant. In the table, a grant for a directory identity can be a grant for the user, one of the user's groups, or an attribute.

|  Grant scope for IAM identity |  Grant scope for directory identity |  Requested scope  |  Returned scope  |  Privilege  |  Effect  |
| --- | --- | --- | --- | --- | --- |
| S3://{{amzn-s3-demo-bucket1}}/bob/\* | {{amzn-s3-demo-bucket1}}/bob/images/\* | S3://{{amzn-s3-demo-bucket1}}/bob/images/image1.jpeg  | S3://{{amzn-s3-demo-bucket1}}/bob/images/\*  | Default | The requestor has access to all of the objects that have key names that start with the prefix *bob/* as a part of the grant for the IAM role but is restricted to the prefixes *bob/images/* as a part of the grant for the directory identity. Both the IAM role and directory identity provide access to the requested scope, which is `bob/images/image1.jpeg`, but the directory identity has a more restrictive grant. So, the returned scope is restricted to the more restrictive grant for the directory identity. |
| S3://{{amzn-s3-demo-bucket1}}/bob/\* | {{amzn-s3-demo-bucket1}}/bob/images/\* | S3://{{amzn-s3-demo-bucket1}}/bob/images/image1.jpeg  | S3://{{amzn-s3-demo-bucket1}}/bob/images/image1.jpeg  | Minimal | Because the Privilege is set to `Minimal`, even though the identity has access to a bigger scope, only the requested scope is returned `bob/images/image1.jpeg`. |
| S3://{{amzn-s3-demo-bucket1}}/bob/images/\* | {{amzn-s3-demo-bucket1}}/bob/\* | S3://{{amzn-s3-demo-bucket1}}/bob/images/image1.jpeg  | S3://{{amzn-s3-demo-bucket1}}/bob/images/\*  | Default | The requestor has access to all of the objects that have key names that start with the prefix *bob/* as a part of the grant for the directory identity but is restricted to the prefixes *bob/images/* as a part of the grant for the IAM role. Both the IAM role and directory identity provide access to the requested scope, which is `bob/images/image1.jpeg`, but the IAM role has a more restrictive grant. So, the returned scope is restricted to the more restrictive grant for the IAM role. |
| S3://{{amzn-s3-demo-bucket1}}/bob/images/\* | {{amzn-s3-demo-bucket1}}/bob/\* | S3://{{amzn-s3-demo-bucket1}}/bob/images/image1.jpeg  | S3://{{amzn-s3-demo-bucket1}}/bob/images/image1.jpeg  | Minimal | Because the Privilege is set to `Minimal`, even though the identity has access to a bigger scope, only the requested scope is returned `bob/images/image1.jpeg`. |

**Duration**
The `durationSeconds` parameter sets the temporary credential's duration, in seconds. The default value is `3600` seconds (1 hour), but the requester (the grantee) can specify a range from `900` seconds (15 minutes) up to `43200` seconds (12 hours). If the grantee requests a value higher than this maximum, the request fails.

**Instance scope**
The `instanceScope` parameter sets the scope of S3 Access Grants instances that S3 Access Grants searches for a grant that matches the `target` parameter. The default value is `SELF`, but the requester can set `instanceScope` to `ALL`. With `SELF`, the AWS account ID you pass in the request must be the account that owns the data, and S3 Access Grants returns credentials for the matching grant in that account's instance. If instances from other accounts are shared with you through AWS Resource Access Manager (AWS RAM), you can set `instanceScope` to `ALL`. S3 Access Grants then finds the account that owns the bucket in `target` and returns credentials for the matching grant in that account's instance. With `ALL`, the account ID in the request can be your own account ID. In both cases, the response includes the `MatchedInstanceArn` field, which identifies the instance that contains the matching grant. With `SELF`, this is the instance of the account ID in the request. With `ALL`, it's the instance where the grant matched, which can belong to another account.

> [!NOTE]
> In your request for a temporary token, if the location is an object, set the value of the `targetType` parameter in your request to `Object`. This parameter is required only if the location is an object and the privilege level is `Minimal`. If the location is a bucket or a prefix, you don't need to specify this parameter.

**Examples**
You can request temporary credentials by using the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and the AWS SDKs. See these examples.

For additional information, see [GetDataAccess](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetDataAccess.html) in the *Amazon Simple Storage Service API Reference*.

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

To use the following example command, replace the `{{user input placeholders}}` with your own information.

**Example Request temporary credentials**
Request:

Adapted (not in the official docs): the `--target` line ends with a plain line continuation, as on the rendered page.

```
aws s3control get-data-access \
--account-id {{111122223333}} \
--target {{s3://{{amzn-s3-demo-bucket}}/prefixA*}} \
--permission {{READ}} \
--privilege Default \
--region {{us-east-2}}
```
Response:

```
{
"Credentials": {
"AccessKeyId": "{{Example-key-id}}",
"SecretAccessKey": "{{Example-access-key}}",
"SessionToken": "{{Example-session-token}}",
"Expiration": "{{2023-06-14T18:56:45+00:00}}"},
"MatchedGrantTarget": "{{s3://{{amzn-s3-demo-bucket}}/prefixA*}}*",
"Grantee": {
    "GranteeType": "IAM",
    "GranteeIdentifier": "arn:aws:iam::{{111122223333}}:role/{{role-name}}"
 }
}
```

### Using the REST API

For information about the Amazon S3 REST API support for requesting temporary credentials from S3 Access Grants, see [GetDataAccess](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetDataAccess.html) in the *Amazon Simple Storage Service API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "`GetDataAccess` generates credentials restricting scope to the most restrictive grant, as shown in the following table."; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) states for `GetDataAccess` "If more than one grant matches, S3 Access Grants returns credentials for the grant whose location most closely matches the requested target. If two grants match the target equally closely, a user grant takes priority over a group grant. A group grant takes priority over an attribute grant, and an attribute grant over an IAM grant."
- Corrected from the official docs: the Markdown twin of this page ends the `--target` line of the `get-data-access` example with `\{{}}` (an empty placeholder after the backslash), which breaks the line continuation; the rendered page https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.html (retrieved 2026-12-08) shows the line ending with `\`.
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [Create grants](./access-grants-grant-create.md)
- [View a grant](./access-grants-grant-view.md)
- [Delete a grant](./access-grants-grant-delete.md)
- [Accessing S3 data using credentials vended by S3 Access Grants](./access-grants-get-data.md)
- [List the caller's access grants](./access-grants-list-grants.md)
- [S3 Access Grants cross-account access](./access-grants-cross-accounts.md)
