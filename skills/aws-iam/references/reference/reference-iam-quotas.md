---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html
---

# IAM and AWS STS quotas

## Signature / Usage

AWS Identity and Access Management (IAM) and AWS Security Token Service (AWS STS) have quotas that limit the size of objects. This affects how you name an object, the number of objects you can create, and the number of characters you can use when you pass an object. 

> [!NOTE]
> To get account-level information about IAM usage and quotas, use the [GetAccountSummary](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountSummary.html) API operation or the [get-account-summary](https://docs.aws.amazon.com/cli/latest/reference/iam/get-account-summary.html) AWS CLI command. 

### IAM name requirements

IAM names have the following requirements and restrictions:
- Policy documents can contain only the following Unicode characters: horizontal tab (U\+0009), linefeed (U\+000A), carriage return (U\+000D), and characters in the range U\+0020 to U\+00FF. 
- Names of users, groups, roles, policies, instance profiles, server certificates, and paths must be alphanumeric, including the following common characters: plus (\+), equals (=), comma (,), period (.), at (@), underscore (\_), and hyphen (-). Path names must begin and end with a forward slash (/).
- Names of users, groups, roles, and instance profiles must be unique within the account. They aren’t distinguished by case, for example, you can't create groups named both **ADMINS** and **admins**.
- The external ID value that a third party uses to assume a role must have a minimum of 2 characters and a maximum of 1,224 characters. The value must be alphanumeric without white space. It can also include the following symbols: plus (\+), equal (=), comma (,), period (.), at (@), colon (:), forward slash (/), and hyphen (-). For more information about the external ID, see [Access to AWS accounts owned by third parties](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html).
- Policy names for [inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) must be unique to the user, group, or role they're embedded in. The names can contain any Basic Latin (ASCII) characters except for the following reserved characters: backward slash (\\), forward slash (/), asterisk (\*), question mark (?), and white space. These characters are reserved according to [RFC 3986, section 2.2](https://datatracker.ietf.org/doc/html/rfc3986#section-2.2). 
- User passwords (login profiles) can contain any Basic Latin (ASCII) characters.
- AWS account ID aliases must be unique across AWS products, and must be alphanumeric following DNS naming conventions. An alias must be lowercase, it must not start or end with a hyphen, it can't contain two consecutive hyphens, and it can't be a 12-digit number. 

For a list of Basic Latin (ASCII) characters, see the [Library of Congress Basic Latin (ASCII) Code Table](https://www.loc.gov/marc/specifications/codetables/BasicLatin.html).

### IAM object quotas

Quotas, also referred to as limits in AWS, are the maximum values for the resources, actions, and items in your AWS account. Use Service Quotas to manage your IAM quotas. 

For the list of IAM service endpoints and service quotas, see [AWS Identity and Access Management endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/iam-service.html) in the *AWS General Reference*.

**To request a quota increase**

1. Follow the sign-in procedure appropriate to your user type as described in the topic [How to sign in to AWS](https://docs.aws.amazon.com/signin/latest/userguide/how-to-sign-in.html) in the *AWS Sign-In User Guide* to sign in to the AWS Management Console. 

1. Open the Service Quotas console.

1. In the navigation pane, choose **AWS services**. 

1. On the navigation bar, choose the **US East (N. Virginia)** Region. Then search for **IAM**. 

1. Choose **AWS Identity and Access Management (IAM)**, choose a quota, and follow the directions to request a quota increase. 

 For more information, see [Requesting a Quota Increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html) in the *Service Quotas User Guide*.

To see an example of how to request an IAM quota increase using the Service Quotas console, watch the following video.

You can request an increase to default quotas for adjustable IAM quotas. Requests up to the [maximum quota](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html#autoapproved) are automatically approved and completed within a few minutes.

The following table lists the resources for which quota increases can be automatically approved.

### IAM Access Analyzer quotas

For the list of IAM Access Analyzer service endpoints and service quotas, see [IAM Access Analyzer endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/access-analyzer.html) in the *AWS General Reference*.

### IAM Roles Anywhere quotas

For the list of IAM Roles Anywhere service endpoints and service quotas, see [AWS Identity and Access Management Roles Anywhere endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/rolesanywhere.html) in the *AWS General Reference*.

### STS request quotas

The AWS Security Token Service (AWS STS) enforces the following request quotas.

For AWS STS requests made using [AWS credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/security-creds.html), the default request quota is **600 requests per second**, per account, per Region. The following AWS STS operations share this quota:
- AssumeRole
- DecodeAuthorizationMessage
- GetAccessKeyInfo
- GetCallerIdentity
- GetFederationToken
- GetSessionToken

> [!NOTE]
> Requests to AWS STS by AWS service principals, such as those used to assume roles for use with an AWS service, do not consume STS request per second quota in your accounts.

For example, if an AWS account makes 100 GetCallerIdentity requests per second and 100 AssumeRole calls per second in the same region, that account is consuming 200 of its available 600 STS requests per second for that region.

For cross-account AssumeRole requests, only the account making the AssumeRole request impacts the STS quota. The target account does not have any of it’s quota consumed.

The following AWS STS operations have their own dedicated request quotas, separate from the shared 600 requests per second quota.

To request an increase to STS request quotas, please open a ticket with AWS support.

> [!NOTE]
> With the upcoming changes to the AWS STS global endpoint (`https://sts.amazonaws.com`), requests to the global endpoint will not share a requests per second (RPS) quota with AWS STS Regional endpoints in Regions that are [enabled by default](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-regions.html). When a request to the AWS STS global endpoint originates from a single Region, it will count against the global endpoint's RPS quota. However, when requests come from multiple Regions, each additional Region will receive its own independent RPS quota. For more information about the AWS STS global endpoint changes, see [AWS STS global endpoint changes](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_region-endpoints.html#reference_sts_global_endpoint_changes).

### IAM and STS character limits

The following are the maximum character counts and size limits for IAM and AWS STS. You can't request an increase for the following limits.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html

```json
arn:aws:iam::{{account}}:root  
arn:aws:iam::{{account}}:user/{{user-name-with-path}}
arn:aws:iam::{{account}}:group/{{group-name-with-path}}
arn:aws:iam::{{account}}:role/{{role-name-with-path}}
arn:aws:iam::{{account}}:policy/{{policy-name-with-path}}
arn:aws:iam::{{account}}:instance-profile/{{instance-profile-name-with-path}}
arn:aws:sts::{{account}}:federated-user/{{user-name}}
arn:aws:sts::{{account}}:assumed-role/{{role-name}}/{{role-session-name}}
arn:aws:sts::{{account}}:self
arn:aws:iam::{{account}}:mfa/{{virtual-device-name-with-path}}
arn:aws:iam::{{account}}:u2f/{{u2f-token-id}}
arn:aws:iam::{{account}}:server-certificate/{{certificate-name-with-path}}
arn:aws:iam::{{account}}:saml-provider/{{provider-name}}
arn:aws:iam::{{account}}:oidc-provider/{{provider-name}}
arn:aws:iam::aws:contextProvider/{{context-provider-name}}
arn:aws:iam::{{account}}:workload-identity-provider/{{provider-name}}
arn:aws:iam::{{organization-id}}:workload-identity-provider/{{provider-name}}
arn:aws:iam::{{account}}:workload-identity-template/{{template-name}}
arn:aws:iam::{{organization-id}}:workload-identity-template/{{template-name}}
arn:aws:iam::aws:workload-identity-template-definition/{{service-principal}}/{{definition-path}}:{{major-version}}
```

## Options / Props

### IAM object quotas

| Resource | Default quota | Maximum quota | 
| --- | --- | --- | 
| Customer managed policies per account | 1500 | 10000 | 
| Groups per account | 300 | 500 | 
| Instance profiles per account | 1000 | 10000 | 
| Managed policies per role | 20 | 25 | 
| Managed policies per user | 10 | 20 | 
| Managed policies per group | 10 | 10 | 
| Role trust policy length | 2048 characters | 8192 characters | 
| Roles per account | 1000 | 10000 | 
| Server certificates per account | 20 | 20 | 
| OpenId connect providers per account | 100 | 700 | 

### STS request quotas

| AWS STS operation | Default request quota (per account, per Region) | 
| --- | --- | 
| GetScopedCredentials | 200 requests per second | 
| GetWebIdentityToken | 200 requests per second | 

### IAM and STS character limits

| Description | Limit | 
| --- | --- | 
| Alias for an AWS account ID | 3–63 characters | 
| For [inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) | You can add as many inline policies as you want to an IAM user, role, or group. But the total aggregate policy size (the sum size of all inline policies) per entity can't exceed the following limits: +  User policy size can't exceed 2,048 characters. <br />+  Role policy size can't exceed 10,240 characters. <br />+  Group policy size can't exceed 5,120 characters.   IAM doesn't count white space when calculating the size of a policy against these limits.  | 
| For customer [managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) |  +   The size of each managed policy can't exceed 6,144 characters.    IAM doesn't count white space when calculating the size of a policy against this limit.   | 
| Group name | 128 characters | 
| Instance profile name | 128 characters | 
| Password for a login profile | 1–128 characters | 
| Path | 512 characters | 
| Policy name | 128 characters | 
| Role name | 64 characters If you intend to use a role with the **Switch Role** feature in the AWS Management Console, then the combined `Path` and `RoleName` can't exceed 64 characters.  | 
| Role session duration | 12 hours<br />When you assume a role from the AWS CLI or API, you can use the `duration-seconds` CLI parameter or the `DurationSeconds` API parameter to request a longer role session. You can specify a value from 900 seconds (15 minutes) up to the maximum session duration setting for the role, which can range 1–12 hours. If you don't specify a value for the `DurationSeconds` parameter, your security credentials are valid for one hour. IAM users who switch roles in the console are granted the maximum session duration, or the remaining time in the user's session, whichever is less. The maximum session duration setting doesn't limit sessions assumed by AWS services. To learn how to view the maximum value for your role, see [Update the maximum session duration for a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_update-role-settings.html#id_roles_update-session-duration).  | 
| Role session name | 64 characters | 
| Role [session policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) |  +  The size of the passed JSON policy document and all passed managed policy ARN characters combined can't exceed 2,048 characters. <br />+  You can pass a maximum of 10 managed policy ARNs when you create a session. <br />+  You can pass only one JSON policy document when you programmatically create a temporary session for a role or AWS STS federated user principal. <br />+  Additionally, session policies and session tags add to the session token size, which has **a separate limit**. The `SessionTokenUtilization` response element shows what percentage of the size limit the token uses. The `PackedPolicySize` response element is deprecated. Use `SessionTokenUtilization` instead. <br />+  We recommend that you pass session policies using the AWS CLI or AWS API. The AWS Management Console might increase the session token size by adding session information.   | 
| Role [session tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html) |  +  Session tags must meet the tag key limit of 128 characters and the tag value limit of 256 characters. <br />+  You can pass up to 50 session tags. <br />+  Session policies and session tags add to the session token size, which has a separate limit. You can pass session tags using the AWS CLI or AWS API. The `SessionTokenUtilization` response element shows what percentage of the size limit the token uses. The `PackedPolicySize` response element is deprecated. Use `SessionTokenUtilization` instead.   | 
| SAML authentication response base64 encoded | 100,000 charactersThis character limit applies to [`assume-role-with-saml`](https://docs.aws.amazon.com/cli/latest/reference/sts/assume-role-with-saml.html) CLI or [`AssumeRoleWithSAML`](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithSAML.html) API operation. | 
| Tag key | 128 charactersThis character limit applies to tags on IAM resources and [session tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html). | 
| Tag value | 256 charactersThis character limit applies to tags on IAM resources and [session tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html).<br />Tag values can be empty which means tag values can have a length of 0 characters. | 
| Unique IDs created by IAM | 128 characters. For example:+  User IDs that begin with `AIDA` <br />+  Group IDs that begin with `AGPA` <br />+  Role IDs that begin with `AROA` <br />+  Managed policy IDs that begin with `ANPA` <br />+  Server certificate IDs that begin with `ASCA`  This isn't intended to be an exhaustive list, nor is it a guarantee that IDs of a certain type begin only with the specified letter combination.  | 
| User name | 64 characters | 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html (retrieved 2026-12-02): the source page has no code; the ARN syntax for IAM and AWS STS resources is the format to which the name and path requirements on this page apply.

## Related

- [reference](./README.md)
- [IAM identifiers](./reference-identifiers.md)
- [Identify AWS resources with Amazon Resource Names (ARNs)](./reference-arns.md)
