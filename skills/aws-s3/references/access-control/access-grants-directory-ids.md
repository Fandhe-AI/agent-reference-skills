---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-directory-ids.html
---

# S3 Access Grants and corporate directory identities

## Signature / Usage

You can use Amazon S3 Access Grants to grant access to AWS Identity and Access Management (IAM) principals (users or roles), both in the same AWS account and in others. However, in many cases, the entity accessing the data is an end user from your corporate directory. Instead of granting access to IAM principals, you can use S3 Access Grants to grant access directly to your corporate users and groups. With S3 Access Grants, you no longer need to map your corporate identities to intermediate IAM principals in order to access your S3 data through your corporate applications.

You can bring your corporate identities to S3 Access Grants in two ways.
- **IAM federation.** Your users sign in to your external identity provider (IdP) and federate into AWS through a shared IAM role. S3 Access Grants matches your grants against the user identity in the IAM session. This path doesn't require an IAM Identity Center instance associated with your S3 Access Grants instance. For more information, see [Use IAM federation](#access-grants-directory-ids-iam-federation).
- **AWS IAM Identity Center.** Your users sign in through IAM Identity Center, and you create grants for the users and groups in it. IAM Identity Center instances, including new ones, use the legacy experience until you turn on the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html). Instances that use the simplified experience don't need an association. With the simplified experience, IAM Identity Center adds the user's identity to each AWS session. If your instance uses the legacy experience, associate it with your S3 Access Grants instance. For more information, see [Use AWS IAM Identity Center](#access-grants-directory-ids-idc).

Both paths use trusted identity propagation. Trusted identity propagation adds the identity of the signed-in user to the AWS session that an application uses, so that AWS services can authorize and log requests for that user. You use the same `DIRECTORY_USER` and `DIRECTORY_GROUP` grantee types for both paths. For how to create these grants, see [Create grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-create.html).

### Use IAM federation

With trusted identity propagation for IAM federation, users from your external IdP, such as Okta or Microsoft Entra ID, federate into AWS with `AssumeRoleWithWebIdentity` or `AssumeRoleWithSAML`. Many users can share one IAM role. IAM adds the user's identity from the IdP token to each session. When your application calls `GetDataAccess` with that session, S3 Access Grants matches grants for the individual user, not only for the shared role.

This path doesn't use the token exchange (`CreateTokenWithIAM`) that the IAM Identity Center path uses. You don't need to associate an IAM Identity Center instance with your S3 Access Grants instance. You set up the IdP and the identity mapping in IAM. For more information, see [OIDC federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.html) and [SAML 2.0 federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html) in the *IAM User Guide*.

#### Grants for federated users

You can create the following grants for federated users. The grantee identifier must match the value in the user's session exactly.
- **Directory user.** Grantee type `DIRECTORY_USER`. The identifier is the subject that IAM sets for the user from the IdP token, for example, the user ID `00u1a2b3c4EXAMPLE` from your IdP. In IAM policies, this value is the `aws:OriginIdentity/Subject` condition key.
- **Directory group.** Grantee type `DIRECTORY_GROUP`. The identifier is the group name, for example, `finance-analysts`. Group grants match only when your IAM identity provider is linked to an IAM Identity Center directory that contains the user and the group.
- **Attribute.** Grantee type `ATTRIBUTE`. The identifier is one claim from the IdP token and its value, in the form `aws:TransactionContext/IdentityProvider/{{key}}={{value}}`, for example, `aws:TransactionContext/IdentityProvider/department=Finance`.

The identifiers and attributes that you configure are included in each user's temporary credentials. AWS uses them to authorize requests and records them in AWS CloudTrail and service logs. Don't include sensitive, confidential, or personal information, such as email addresses. As a best practice, use an opaque value that doesn't change, such as the immutable user ID from your IdP. If you use an email address and a user's email address changes, grants for the old address no longer match that user.

S3 Access Grants compares identifiers exactly, and the comparison is case sensitive. For example, a grant for `00u1a2b3c4EXAMPLE` doesn't match a session with the subject `00U1A2B3C4EXAMPLE`. If you change which IdP claim IAM maps to the subject, existing grants for the old values no longer match. For other reasons a saved grant might not match, see [Why a saved grant might not give access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-create.html#access-grants-grant-create-no-match).

> [!IMPORTANT]
> Grants for directory users, directory groups, and attributes match the value in the session, not the identity provider that sent it. If your account has more than one IAM identity provider, each one can send the same user name. Anyone who can create an IAM identity provider (`iam:CreateSAMLProvider` or `iam:CreateOpenIDConnectProvider`) and update a role's trust policy can create sessions that match your grants. Treat these permissions as data access permissions, and give them only to trusted administrators. To allow only identity providers that you trust, use the `aws:OriginIdentity/Issuer` condition key in a resource control policy (RCP). If you share your S3 Access Grants instance with another account, you can also add the condition key to the `Allow` statement in your instance resource policy. For an example, see [Limit where users of your shared instance can sign in from](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-cross-accounts.html#access-grants-cross-accounts-issuer).

#### How a federated user gets access to S3 data

Suppose that a user signs in to your data application through Okta. The application receives an ID token that contains the following claims.

```json
{
    "iss": "{{https://idp.example.com}}",
    "sub": "{{00u1a2b3c4EXAMPLE}}",
    "aud": "{{0oa1b2c3d4EXAMPLE}}",
    "department": "{{Finance}}"
}
```

The application calls `AssumeRoleWithWebIdentity` with the token. To use the following example command, replace `{{111122223333}}` with your account ID, `{{data-app-role}}` with the name of your role, `{{data-app-session}}` with a session name, and `{{id-token.jwt}}` with the file that contains the ID token.

```
aws sts assume-role-with-web-identity \
   --role-arn "arn:aws:iam::{{111122223333}}:role/{{data-app-role}}" \
   --role-session-name {{data-app-session}} \
   --web-identity-token {{file://id-token.jwt}}
```

IAM adds the user's identity to the session. In this example, the session contains the following values.
- `aws:OriginIdentity/Issuer` is `idp.example.com`.
- `aws:OriginIdentity/Subject` is `00u1a2b3c4EXAMPLE`.
- `aws:TransactionContext/IdentityProvider/department` is `Finance`.

The application then calls `GetDataAccess` with the session credentials. This is the same call that any grantee makes. The IAM role needs permission for `s3:GetDataAccess`.

```
aws s3control get-data-access \
   --account-id {{111122223333}} \
   --target s3://{{amzn-s3-demo-bucket}}/{{finance}}/* \
   --permission READ
```

S3 Access Grants returns temporary credentials if a grant matches the role, the user `00u1a2b3c4EXAMPLE`, or the attribute `department=Finance`. The application uses these credentials to read the S3 data.

### Use AWS IAM Identity Center

IAM Identity Center supports standards-based identity providers and is the hub in AWS for any services or features, including S3 Access Grants, that support end-user identities. IAM Identity Center provides authentication support for corporate identities through its trusted identity propagation feature. For more information, see [Trusted identity propagation across applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation.html).

To get started with workforce identity support in S3 Access Grants through IAM Identity Center, as a prerequisite, you start in IAM Identity Center by configuring identity provisioning between your corporate identity provider and IAM Identity Center. IAM Identity Center supports corporate identity providers such as Okta, Microsoft Entra ID (formerly Azure Active Directory), or any other external identity provider (IdP) that supports the System for Cross-domain Identity Management (SCIM) protocol. When you connect IAM Identity Center to your IdP and enable automatic provisioning, the users and groups from your IdP are synchronized into the identity store in IAM Identity Center. After this step, IAM Identity Center has its own view of your users and groups, so that you can refer to them by using other AWS services and features, such as S3 Access Grants. For more information about configuring IAM Identity Center automatic provisioning, see [Automatic provisioning](https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html) in the *AWS IAM Identity Center User Guide*.

IAM Identity Center is integrated with AWS Organizations so that you can centrally manage permissions across multiple AWS accounts without configuring each of your accounts manually. In a typical organization, your identity administrator configures one IAM Identity Center instance for the entire organization, as a single point of identity synchronization. This IAM Identity Center instance typically runs in a dedicated AWS account in your organization. In this common configuration, you can refer to user and group identities in S3 Access Grants from any AWS account in the organization.

However, if your AWS Organizations administrator hasn't yet configured a central IAM Identity Center instance, you can create a local one in the same account and AWS Region as your S3 Access Grants instance. If you have an IAM Identity Center instance configured in a different AWS Region, you can also [replicate](https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html) this instance to the same AWS Region as your S3 Access Grants instance. Such a configuration is more common for proof-of-concept or local development use cases. In all cases, the IAM Identity Center instance must be in the same AWS Region as the S3 Access Grants instance to which it will be associated.

In the following diagram of an IAM Identity Center configuration with an external IdP, the IdP is configured with SCIM to synchronize the identity store from the IdP to the identity store in IAM Identity Center.

![IAM Identity Center integration with an external identity store through automatic provisioning.](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/s3ag-identity-store.png)

To use your corporate directory identities with S3 Access Grants, do the following:
- Set up [Automatic provisioning](https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html) in IAM Identity Center to synchronize user and group information from your IdP into IAM Identity Center.
- Configure your external identity source within IAM Identity Center as a trusted token issuer. For more information, see [Trusted identity propagation across applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation.html) in the *AWS IAM Identity Center User Guide*.
- If your IAM Identity Center instance is opted in to the simplified experience for trusted identity propagation, you don't need to associate it with your S3 Access Grants instance. IAM Identity Center instances, including new ones, use the legacy experience until you turn on the simplified experience for trusted identity propagation. If your instance uses the legacy experience, associate it with your S3 Access Grants instance. For more information, see [Associate or disassociate your IAM Identity Center instance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-idc.html).

#### How directory identities can access S3 data

Suppose that you have corporate directory users who need to access your S3 data through a corporate application, for example, a document-viewer application, that is integrated with your external IdP (for example, Okta) to authenticate users. Authentication of the user in these applications is typically done through redirects in the user's web browser. Because users in the directory are not IAM principals, your application needs IAM credentials with which it can call the S3 Access Grants `GetDataAccess` API operation to [get access credentials to S3 data](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.html) on the users' behalf. Unlike IAM users and roles who get credentials themselves, your application needs a way to represent a directory user, who isn't mapped to an IAM role, so that the user can get data access through S3 Access Grants.

This transition, from authenticated directory user to an IAM caller that can make requests to S3 Access Grants on behalf of the directory user, is done by the application through the trusted token issuer feature of IAM Identity Center. The application, after authenticating the directory user, has an identity token from the IdP (for example, Okta) that represents the directory user according to Okta. The trusted token issuer configuration in IAM Identity Center enables the application to exchange this Okta token (the Okta tenant is configured as the "trusted issuer") for a different identity token from IAM Identity Center that will securely represent the directory user within AWS services. The data application will then assume an IAM role, providing the directory user's token from IAM Identity Center as additional context. The application can use the resulting IAM session to call S3 Access Grants. The token represents both the identity of the application (the IAM principal itself) as well as the directory user's identity.

The main step of this transition is the token exchange. The application performs this token exchange by calling the `CreateTokenWithIAM` API operation in IAM Identity Center. Of course, that too is an AWS API call and requires an IAM principal to sign it. The IAM principal that makes this request is typically an IAM role that's associated with the application. For example, if the application runs on Amazon EC2, the `CreateTokenWithIAM` request is typically performed by the IAM role that's associated with the EC2 instance on which the application runs. The result of a successful `CreateTokenWithIAM` call is a new identity token, which will be recognized within AWS services.

The next step, before the application can call `GetDataAccess` on the directory user's behalf, is for the application to obtain an IAM session that includes the directory user's identity. The application does this with an AWS Security Token Service (AWS STS) `AssumeRole` request that also includes the IAM Identity Center token for the directory user as additional identity context. This additional context is what enables IAM Identity Center to propagate the directory user's identity to the next step. The IAM role that the application assumes is the role that will need IAM permissions to call the `GetDataAccess` operation.

Having assumed the identity bearer IAM role with the IAM Identity Center token for the directory user as additional context, the application now has everything it needs to make a signed request to `GetDataAccess` on behalf of the authenticated directory user.

### Which grants match each sign-in type

When an application calls `GetDataAccess`, S3 Access Grants checks every grant that could match the caller. This includes grants for the IAM role, the user, the user's groups, and the user's attributes. For a user, S3 Access Grants checks grants that use the user name and grants that use the IAM Identity Center user ID. For a group, S3 Access Grants checks grants that use the group's display name and grants that use the IAM Identity Center group ID. If a user signs in through IAM federation, grants that use an IAM Identity Center ID and all group grants match only when your IAM identity provider is linked to an IAM Identity Center directory. If more than one grant matches, S3 Access Grants returns credentials for the grant whose location most closely matches the requested target. If two grants match the target equally closely, a user grant takes priority over a group grant. A group grant takes priority over an attribute grant, and an attribute grant over an IAM grant. For examples, see [Request access to Amazon S3 data through S3 Access Grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.html). The following table shows which grants match for each sign-in type.

**Grants that match each sign-in type**

| Sign-in type | User grants by name | User grants by IAM Identity Center user ID | Group grants | Attribute grants |
| --- | --- | --- | --- | --- |
| IAM federation, no IAM Identity Center directory | Yes | No | No | Yes |
| IAM federation with a linked IAM Identity Center directory | Yes | Yes | Yes | Yes |
| IAM Identity Center opted in to the simplified experience for trusted identity propagation | Yes | Yes | Yes | No |
| IAM Identity Center not opted in to the simplified experience for trusted identity propagation (requires an associated IAM Identity Center instance) | Yes | Yes | Yes | No |

Grants for the IAM role that the application uses match for every sign-in type, unless S3 Access Grants denies the request because it can't find the user in IAM Identity Center.

If your IAM identity provider is linked to an IAM Identity Center directory, or your IAM Identity Center instance is opted in to the simplified experience for trusted identity propagation, S3 Access Grants looks up the user in IAM Identity Center. If it can't find the user, it denies the request, and no grant applies, not even grants for the IAM role. Make sure that each user has an IAM Identity Center user name that matches their subject.

If your IAM Identity Center instance uses a customer managed AWS Key Management Service (AWS KMS) key, S3 Access Grants looks up users and groups through Identity Store on behalf of the caller. The IAM role that calls S3 Access Grants needs `kms:Decrypt` permission for the key, and the key policy must allow Identity Store to decrypt with the key. These are the same permissions that other services integrated with IAM Identity Center need. If a permission is missing, the request fails. For more information, see [Baseline KMS key policy](https://docs.aws.amazon.com/singlesignon/latest/userguide/baseline-KMS-key-policy.html) in the *AWS IAM Identity Center User Guide*.

### Per-user audit in AWS CloudTrail

AWS CloudTrail records the federated user for requests made with the session. The `userIdentity` element of the event contains an `onBehalfOf` element with the `subject`, `subjectType`, `issuer`, and `federatedProviderArn` of the user. If the IAM identity provider is linked to IAM Identity Center, `onBehalfOf` also contains `identityStoreArn` and `identityCenterInstanceArn`. The `userIdentity` element also contains a `transactionContext` element with the IdP claims that IAM added to the session.

The following excerpt shows the `userIdentity` element of an event for a request that the application made with the session from the earlier example.

```json
"userIdentity": {
    "type": "AssumedRole",
    "principalId": "AROAEXAMPLEID:{{data-app-session}}",
    "arn": "arn:aws:sts::{{111122223333}}:assumed-role/{{data-app-role}}/{{data-app-session}}",
    "accountId": "{{111122223333}}",
    "accessKeyId": "ASIAIOSFODNN7EXAMPLE",
    "sessionContext": {
        "sessionIssuer": {
            "type": "Role",
            "principalId": "AROAEXAMPLEID",
            "arn": "arn:aws:iam::{{111122223333}}:role/{{data-app-role}}",
            "accountId": "{{111122223333}}",
            "userName": "{{data-app-role}}"
        },
        "webIdFederationData": {
            "federatedProvider": "arn:aws:iam::{{111122223333}}:oidc-provider/{{idp.example.com}}",
            "attributes": {}
        },
        "attributes": {
            "creationDate": "2026-11-29T02:11:27Z",
            "mfaAuthenticated": "false"
        }
    },
    "onBehalfOf": {
        "federatedProviderArn": "arn:aws:iam::{{111122223333}}:oidc-provider/{{idp.example.com}}",
        "subject": "{{00u1a2b3c4EXAMPLE}}",
        "subjectType": "user",
        "issuer": "{{idp.example.com}}"
    },
    "transactionContext": {
        "IdentityProvider": {
            "department": "{{Finance}}"
        }
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-directory-ids.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-directory-ids.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the token propagation procedure of "Use AWS IAM Identity Center" ("Token propagation is based on the following steps:" through the `sts assume-role` example: creating the IAM Identity Center application, the trusted token issuer, the application grant, access scope and authentication method, and the `CreateTokenWithIAM` and `AssumeRole` examples), because the source has no step that assigns users or groups to the new application (`CreateApplicationAssignment`), and adding one would be an editor-written step.
- Corrected from the official docs: the source says "New IAM Identity Center instances use the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html). They work with S3 Access Grants without any extra setup. With the simplified experience, IAM Identity Center adds the user's identity to each AWS session. If you have an existing IAM Identity Center instance that isn't opted in yet, associate it with your S3 Access Grants instance until you opt in."; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) states for `CreateAccessGrantsInstance` `IdentityCenterArn` "IAM Identity Center instances, including new ones, use the legacy experience until you turn on the simplified experience for trusted identity propagation. Instances that use the simplified experience don't need an association." and for `CreateAccessGrant` `Grantee` "If your instance uses the legacy experience, associate it with your S3 Access Grants instance."; the replacement text is taken from those sentences.
- Corrected from the official docs: the source says "New IAM Identity Center instances are opted in. If you have an existing IAM Identity Center instance that isn't opted in yet, associate it with your S3 Access Grants instance until you opt in."; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) states for `CreateAccessGrantsInstance` `IdentityCenterArn` "IAM Identity Center instances, including new ones, use the legacy experience until you turn on the simplified experience for trusted identity propagation. Instances that use the simplified experience don't need an association." and for `CreateAccessGrant` `Grantee` "If your instance uses the legacy experience, associate it with your S3 Access Grants instance."; the replacement text is taken from those sentences.
- Corrected from the official docs: the source says "the credentials are limited to the most restrictive grant."; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) states for `GetDataAccess` "If more than one grant matches, S3 Access Grants returns credentials for the grant whose location most closely matches the requested target. If two grants match the target equally closely, a user grant takes priority over a group grant. A group grant takes priority over an attribute grant, and an attribute grant over an IAM grant."
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Distance: this page uses IAM Identity Center and a trusted token issuer for an external identity provider; for GitHub OIDC see github-docs, for Anthropic organization administration see anthropic-admin-platform, and for OpenAI organization administration see openai-platform-ops.
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD051 -->

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [S3 Access Grants concepts](./access-grants-concepts.md)
- [Getting started with S3 Access Grants](./access-grants-get-started.md)
- [Create an S3 Access Grants instance](./access-grants-instance-create.md)
- [Get the details of an S3 Access Grants instance](./access-grants-instance-view.md)
