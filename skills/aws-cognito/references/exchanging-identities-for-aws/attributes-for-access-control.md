---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.html
---

# Using attributes for access control

## Signature / Usage

Attributes for access control is the Amazon Cognito identity pools implementation of attribute-based access control (ABAC). You can use IAM policies to control access to AWS resources through Amazon Cognito identity pools based on user attributes. These attributes can be drawn from social and corporate identity providers. You can map attributes within providers’ access and ID tokens or SAML assertions to tags that can be referenced in the IAM permissions policies.

You can choose default mappings or create your own custom mappings in Amazon Cognito identity pools. The default mappings allow you to write IAM policies based on a fixed set of user attributes. Custom mappings allow you to select a custom set of user attributes that are referenced in the IAM permissions policies. The **Attribute names** in the Amazon Cognito console are mapped to **Tag key for principal**, which are the tags that are referenced in the IAM permissions policy.

For example, let's say that you own a media streaming service with a free and a paid membership. You store the media files in Amazon S3 and tag them with free or premium tags. You can use attributes for access control to allow access to free and paid content based on user membership level, which is part of the user's profile. You can map the membership attribute to a tag key for principal to be passed on to the IAM permissions policy. This way you can create a single permissions policy and conditionally allow access to premium content based on the value of membership level and tag on the content files.

**Topics**
- [Using attributes for access control with Amazon Cognito identity pools](https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.html#using-afac-with-cognito-identity-pools)
- [Using attributes for access control policy example](https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.html#using-attributes-for-access-control-policy-example)
- [Turn off attributes for access control (console)](https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.html#disable-afac)
- [Default provider mappings](https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.html#provider-mappings)

Using attributes to control access has several benefits:
- Permissions management is more efficient when you use attributes for access control. You can create a basic permissions policy that uses user attributes instead of creating multiple policies for different job functions.
- You don't need to update your policies whenever you add or remove resources or users for your application. The permissions policy only grants the access to users with the matching user attributes. For example, you might need to control the access to certain S3 buckets based on the job title of users. In that case, you can create a permissions policy to allow access to these files only for users within the defined job title. For more information, see [IAM Tutorial: Use SAML session tags for ABAC](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_abac-saml.html).
- Attributes can be passed as principal tags to a policy that allows or denies permissions based on the values of those attributes.

### Using attributes for access control with Amazon Cognito identity pools

Before you can use attributes for access control, ensure that you meet the following prerequisites:
- [An AWS account](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-identity-pools.html#aws-sign-up-identity-pools)
- [User pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-as-user-directory.html)
- [Identity pool](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-identity-pools.html#create-identity-pools)
- [Set up an SDK](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-identity-pools.html#install-the-mobile-or-javascript-sdk)
- [Integrated identity providers](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-identity-pools.html##integrate-the-identity-providers)
- [Credentials](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-identity-pools.html#get-credentials)

To use attributes for access control, the **Claim** that you set as the source of data sets the value of the **Tag Key** that you choose. Amazon Cognito applies the tag key and value to your user's session. Your IAM policies can evaluate your user's access from the `${aws:PrincipalTag/{{tagkey}}}` condition. IAM evaluates the value of your user's tag against the policy.

You must prepare IAM roles whose credentials you want to pass to your users. The trust policy of these roles must permit Amazon Cognito to assume the role for your user. For attributes for access control, you must also allow Amazon Cognito to apply principal tags to your user's temporary session. Grant permission to assume the role with the action [AssumeRoleWithWebIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html). Grant permission to tag users' sessions with the [permission-only action](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awssecuritytokenservice.html#awssecuritytokenservice-actions-as-permissions) `sts:TagSession`. For more information, see [Passing session tags in AWS Security Token Service](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html) in the *AWS Identity and Access Management User Guide*. For an example trust policy that grants `sts:AssumeRoleWithWebIdentity` and `sts:TagSession` permissions to the Amazon Cognito service principal `cognito-identity.amazonaws.com`, see [Using attributes for access control policy example](https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.html#using-attributes-for-access-control-policy-example).

> [!IMPORTANT]
> If you map custom attributes from a Amazon Cognito user pool to principal tags, ensure that end users cannot modify those attributes. An attribute that a user can change through `UpdateUserAttributes` should not serve as a security boundary in your IAM policies. To prevent user modification, do one of the following:
> Remove the attribute from the [WriteAttributes](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPoolClient.html#CognitoUserPools-CreateUserPoolClient-request-WriteAttributes) of every app client in your user pool, not only the app client that you configured in your identity pool.
> Define the attribute as `Mutable: false` when you add it to your user pool schema.
> User attributes are shared by all app clients in a user pool. If a user changes an attribute through any app client, the new value appears in that user's ID tokens from every app client.
> When you don't specify `WriteAttributes` for an app client, the app client has write access to all standard and custom attributes. Specify `WriteAttributes` for each app client that you create, including app clients that you add later.
> Users can't change an immutable attribute after their user profile is created. However, they can set its value when they sign up. If your user pool allows self-service sign-up, remove the attribute from the `WriteAttributes` of every app client. Then do one of the following:
> Set the value when you create users with `AdminCreateUser`.
> Reject sign-up requests that contain unexpected values. For more information, see [Pre sign-up Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-sign-up.html).
> Additionally, ensure that attribute values mapped to principal tags do not contain characters that have special meaning in IAM policy evaluation, such as `*` (asterisk) or `?` (question mark). In IAM policy `Resource` elements and `StringLike` condition operators, these characters function as wildcards. If you set an attribute value to `*` and map it to a principal tag, the `${aws:PrincipalTag/{{tagkey}}}` evaluation might match more resources than intended. This can grant access to resources belonging to other tenants or projects. Validate attribute values in your application logic. Alternatively, use a [pre token generation Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html) to reject or sanitize values that contain these characters before your application passes them as principal tags.
> If your application requires the attribute to remain user-writable for other purposes, use a [pre token generation Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html) to validate or override the claim before it is included in the ID token.

**To configure attributes for access control in the console**

1. Sign in to the [Amazon Cognito console](https://console.aws.amazon.com/cognito/home) and select **Identity pools**. Select an identity pool.

1. Choose the **User access** tab.

1. Locate **Identity providers**. Choose the identity provider that you want to edit. If you want to add a new IdP, select **Add identity provider**.

1. To change the principal tags that Amazon Cognito assigns when it issues credentials to users who have authenticated with this provider, choose **Edit** in **Attributes for access control**.

   1. To apply no principal tags, choose **Inactive**.

   1. To apply principal tags based on `sub` and `aud` claims, choose **Use default mappings**.

   1. To create your own custom schema of attributes to principal tags, choose **Use custom mappings**. Then enter a **Tag key** that you want to source from each **Claim** that you want to represent in a tag.

1. Select **Save changes**.

### Using attributes for access control policy example

Consider a scenario where an employee from the legal department of a company needs to list all files in buckets that belong to their department and are classified with their security level. Assume the token that this employee gets from the identity provider contains the following claims.

**Claims**

```json
{
            "...": "other claims",
            "sub" : "57e7b692-4f66-480d-98b8-45a6729b4c88",
            "department" : "legal",
            "clearance" : "confidential",
            "...": "other claims"
        }
```

These attributes can be mapped to tags and referenced in IAM permissions policies as principal tags. You can now manage access by changing the user profile on the identity provider's end. Alternatively, you can change attributes on the resource side by using names or tags without changing the policy itself.

The following permissions policy does two things:
- Allows list access to all S3 buckets that end with a prefix that matches the user’s department name.
- Allows read access on files in these buckets as long as the clearance tag on the file matches user’s clearance attribute.

**Permissions policy**

#### JSON

```json
   {
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "s3:List*",
            "Resource": "arn:aws:s3:::*-${aws:PrincipalTag/department}"
        },
        {
            "Effect": "Allow",
            "Action": "s3:GetObject*",
            "Resource": "arn:aws:s3:::*-${aws:PrincipalTag/department}/*",
            "Condition": {
                "StringEquals": {
                    "s3:ExistingObjectTag/clearance": "${aws:PrincipalTag/clearance}"
                }
            }
        }
    ]
}
```

The trust policy determines who can assume this role. The trust relationship policy allows the use of `sts:AssumeRoleWithWebIdentity` and `sts:TagSession` to allow access. It adds conditions to restrict the policy to the identity pool that you created and it makes sure that it’s for an authenticated role.

**Trust policy**

#### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Federated": "cognito-identity.amazonaws.com"
      },
      "Action": [
        "sts:AssumeRoleWithWebIdentity",
        "sts:TagSession"
      ],
      "Condition": {
        "StringEquals": {
          "cognito-identity.amazonaws.com:aud": "IDENTITY-POOL-ID"
        },
        "ForAnyValue:StringLike": {
          "cognito-identity.amazonaws.com:amr": "authenticated"
        }
      }
    }
  ]
}
```

### Turn off attributes for access control (console)

Follow this procedure to deactivate attributes for access control.

**To deactivate attributes for access control in the console**

1. Sign in to the [Amazon Cognito console](https://console.aws.amazon.com/cognito/home) and select **Identity pools**. Select an identity pool.

1. Choose the **User access** tab.

1. Locate **Identity providers**. Choose the identity provider that you want to edit.

1. Choose **Edit** in **Attributes for access control**.

1. To apply no principal tags, choose **Inactive**.

1. Select **Save changes**.

### Default provider mappings

The following table has the default mapping information for the authentication providers that Amazon Cognito supports.

| Provider | Token type | Principal tag values | Example |
| --- | --- | --- | --- |
| Amazon Cognito user pool | ID token | aud(client ID) and sub(user ID) | "6jk8ltokc7ac9es6jrtg9q572f", "57e7b692-4f66-480d-98b8-45a6729b4c88"  |
| Facebook | Access token | aud(app\_id), sub(user\_id) | "492844718097981", "112177216992379" |
| Google | ID token | aud(client ID) and sub(user ID) | "620493171733-eebk7c0hcp5lj3e1tlqp1gntt3k0rncv.apps.googleusercontent.com", "109220063452404746097" |
| SAML | Assertions | "http://schemas.xmlsoap.org/ws/2005/05/identity/claims/nameidentifier" , "http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name"  | "auth0\|5e28d196f8f55a0eaaa95de3", "user123@gmail.com" |
| Apple | ID token | aud(client ID) and sub (user ID) | "com.amazonaws.ec2-54-80-172-243.compute-1.client", "001968.a6ca34e9c1e742458a26cf8005854be9.0733" |
| Amazon | Access token | aud (Client ID on Amzn Dev Ac), user\_id(user ID) | "amzn1.application-oa2-client.9d70d9382d3446108aaee3dd763a0fa6", "amzn1.account.AGHNIFJQMFSBG3G6XCPVB35ORQAA" |
| Standard OIDC providers | ID and access tokens | aud (as client\_id), sub (as user ID) | "620493171733-eebk7c0hcp5lj3e1tlqp1gntt3k0rncv.apps.googleusercontent.com", "109220063452404746097" |
| Twitter | Access token | aud (app ID; app Secret), sub (user ID) | "DfwifTtKEX1FiIBRnOTlR0CFK;Xgj5xb8xIrIVCPjXgLIdkW7fXmwcJJrFvnoK9gwZkLexo1y5z1", "1269003884292222976" |
| DevAuth | Map | Not applicable | "tag1", "tag2" |

> [!NOTE]
> The default attribute mappings option is automatically populated for the **Tag Key for Principal** and **Attribute** names. You can't change default mappings.

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; tabs are written as sub-headings; callouts are written as GitHub alerts; list markers `+` are written as `-`; links to anchors on the same page are written as absolute URLs; the wording is unchanged.
- Distinction: this page describes Amazon Cognito identity pools, which exchange user identities for temporary AWS credentials. For IAM roles and policies and AWS STS see the `aws-iam` skill.

## Related

- [README](./README.md)
- [Using role-based access control](./role-based-access-control.md)
- [IAM roles](./iam-roles.md)
