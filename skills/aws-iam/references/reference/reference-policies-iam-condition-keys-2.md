---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html
---

# IAM and AWS STS condition context keys (part 2 of 2)

## Signature / Usage

### Available keys for AWS OIDC federation

#### GitLab.com

This tab explains how GitLab.com CI/CD maps OIDC claims to AWS STS condition context keys in AWS. You can use these keys to control access to a role. To do that, compare the **AWS STS condition keys** to the values in the **IdP JWT claim** column.

> [!NOTE]
> These custom condition keys are only supported when using the GitLab.com multi-tenant SaaS instance as an OIDC identity provider. You cannot use these condition keys with GitLab Dedicated or GitLab Self-Managed instances.

| AWS STS condition key | IdP JWT claim | Available in session | 
| --- | --- | --- | 
| namespace\_id | namespace\_id | No | 
| project\_id | project\_id | No | 
| user\_id | user\_id | No | 
| user\_login | user\_login | No | 
| user\_email | user\_email | No | 
| user\_access\_level | user\_access\_level | No | 
| ref\_protected | ref\_protected | No | 
| pipeline\_source | pipeline\_source | No | 
| runner\_environment | runner\_environment | No | 

**namespace\_id**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `gitlab.com:namespace_id`  
This key identifies the namespace (group) ID of the project running the CI/CD job. The namespace ID is a stable, unique identifier that does not change if the group is renamed.

**project\_id**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `gitlab.com:project_id`  
This key identifies the ID of the project running the CI/CD job. The project ID is a stable, unique identifier that does not change if the project is renamed or moved.

**user\_id**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `gitlab.com:user_id`  
This key identifies the ID of the user executing the CI/CD job. The user ID is a stable, unique identifier.

**user\_login**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `gitlab.com:user_login`  
This key identifies the username of the user executing the CI/CD job. Usernames can be changed; for a stable identifier, use `user_id` instead.

**user\_email**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `gitlab.com:user_email`  
This key identifies the email address of the user executing the CI/CD job. The value of this claim might change over time; for a stable identifier, use `user_id` instead.

**user\_access\_level**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `gitlab.com:user_access_level`  
This key identifies the access level of the user within the project (for example, `maintainer`, `developer`, `owner`).

**ref\_protected**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `gitlab.com:ref_protected`  
This key indicates whether the Git ref that triggered the job is protected. The value is `true` if protected, `false` otherwise.

**pipeline\_source**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `gitlab.com:pipeline_source`  
This key identifies the source that triggered the pipeline (for example, `push`, `web`, `schedule`, `api`, `merge_request_event`).

**runner\_environment**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `gitlab.com:runner_environment`  
This key identifies the type of runner used by the CI/CD job.

> [!IMPORTANT]
> On GitLab.com SaaS, deleted group or project paths could previously be recreated by different users, which could cause policies relying solely on path-based claims (such as `sub`) to grant access to unintended identities. As of June 1, 2026, GitLab has deployed a platform-side update that prevents new CI ID tokens from being issued for project paths that previously issued tokens, reducing this risk going forward. As an additional layer of protection, AWS and GitLab recommend including conditions on stable, unique identifiers — such as `namespace_id` or `project_id` — in your role trust policies or resource control policies.

The following example trust policy uses the `namespace_id` claim together with `sub` to limit access to a specific GitLab.com project and branch.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Federated": "arn:aws:iam::123456789012:oidc-provider/gitlab.com"
      },
      "Action": "sts:AssumeRoleWithWebIdentity",
      "Condition": {
        "StringEquals": {
          "gitlab.com:sub": "project_path:mygroup/myproject:ref_type:branch:ref:main",
          "gitlab.com:namespace_id": "12345"
        }
      }
    }
  ]
}
```

#### Buildkite

This tab explains how Buildkite maps OIDC claims to AWS STS condition context keys in AWS. You can use these keys to control access to a role. To do that, compare the **AWS STS condition keys** to the values in the **IdP JWT claim** column.

| AWS STS condition key | IdP JWT claim | Available in session | 
| --- | --- | --- | 
| organization\_slug | organization\_slug | No | 
| organization\_id | organization\_id | No | 
| pipeline\_slug | pipeline\_slug | No | 
| pipeline\_id | pipeline\_id | No | 
| cluster\_name | cluster\_name | No | 
| cluster\_id | cluster\_id | No | 
| build\_branch | build\_branch | No | 

**organization\_slug**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `agent.buildkite.com:organization_slug`  
This key identifies the Buildkite organization from which the job is running. Use this to restrict access to specific organizations.

**organization\_id**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `agent.buildkite.com:organization_id`  
This key verifies the ID of the Buildkite organization from which the job is running. Organization IDs are generated by Buildkite and are immutable.

**pipeline\_slug**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `agent.buildkite.com:pipeline_slug`  
This key identifies the pipeline in which the job is running. Use this to restrict access to specific Buildkite pipelines.

**pipeline\_id**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `agent.buildkite.com:pipeline_id`  
This key verifies the ID of the pipeline in which the job is running. Pipeline IDs are generated by Buildkite and are immutable.

**cluster\_name**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `agent.buildkite.com:cluster_name`  
This key identifies the cluster on which the job is running. Use this to restrict access to specific Buildkite clusters.

**cluster\_id**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `agent.buildkite.com:cluster_id`  
This key verifies the ID of the cluster on which the job is running. Cluster IDs are generated by Buildkite and are immutable.

**build\_branch**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
**Example** – `agent.buildkite.com:build_branch`  
This key identifies the git branch that triggered the build. Use this to limit access based on specific branches, such as allowing only `main` or `production` branches.

**Use immutable identifiers, not slugs**  
On Buildkite, a deleted organization or pipeline slug can be immediately re-registered by a different organization or pipeline. Buildkite issues OIDC tokens for these slugs from the same issuer (`agent.buildkite.com`). As a result, policies that rely solely on slug-based claims (such as `organization_slug` or `pipeline_slug`) could grant access to unintended identities. To help protect against this, use stable, immutable identifiers, such as `organization_id` or `pipeline_id`, in your role trust policies or resource control policies.

The following example trust policy uses custom claims in the Buildkite OIDC token to limit access to a role.

```json
{
    "Version": "2012-10-17",
    "Statement": [
    {
        "Effect": "Allow",
        "Principal": {
            "Federated": "arn:aws:iam::123456789012:oidc-provider/agent.buildkite.com"
        },
        "Action": "sts:AssumeRoleWithWebIdentity",
        "Condition": {
            "StringEquals": {
                "agent.buildkite.com:aud": "sts.amazonaws.com",
                "agent.buildkite.com:organization_id": "0191e7a0-1234-7abc-def0-123456789abc",
                "agent.buildkite.com:pipeline_id": "0191e7a1-5678-7abc-def0-123456789abc",
                "agent.buildkite.com:build_branch": "main"
            }
        }
    }
    ]
}
```

#### More information about OIDC federation

- [Amazon Cognito User Guide](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-identity.html)
- [OIDC federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.html)

### Available keys for SAML-based AWS STS federation

If you are working with [SAML-based federation](https://docs.aws.amazon.com/STS/latest/UsingSTS/CreatingSAML.html) using AWS Security Token Service (AWS STS), you can include additional condition keys in the policy. 

#### SAML role trust policies

In the trust policy of a role, you can include the following keys, which help you establish whether the caller is allowed to assume the role. Except for `saml:doc`, all the values are derived from the SAML assertion. All items in the list are available in the IAM console visual editor when you create or edit a policy with conditions. Items marked with `[]` *can* have a value that is a list of the specified type.

**saml:aud**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
An endpoint URL to which SAML assertions are presented. The value for this key comes from the `SAML Recipient` field in the assertion, *not* the `Audience` field.

**saml:commonName[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is a `commonName` attribute.

**saml:cn[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduOrg` attribute.

**saml:doc**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This represents the principal that was used to assume the role. The format is {{account-ID}}/{{provider-friendly-name}}, such as `123456789012/SAMLProviderName`. The *account-ID* value refers to the account that owns the [SAML provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml.html). 

**saml:edupersonaffiliation[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduPerson` attribute.

**saml:edupersonassurance[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduPerson` attribute.

**saml:edupersonentitlement[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduPerson` attribute.

**saml:edupersonnickname[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduPerson` attribute.

**saml:edupersonorgdn**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduPerson` attribute.

**saml:edupersonorgunitdn[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduPerson` attribute.

**saml:edupersonprimaryaffiliation**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduPerson` attribute.

**saml:edupersonprimaryorgunitdn**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduPerson` attribute.

**saml:edupersonprincipalname**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduPerson` attribute.

**saml:edupersonscopedaffiliation[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduPerson` attribute.

**saml:edupersontargetedid[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduPerson` attribute.

**saml:eduorghomepageuri[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduOrg` attribute.

**saml:eduorgidentityauthnpolicyuri[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduOrg` attribute.

**saml:eduorglegalname[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduOrg` attribute.

**saml:eduorgsuperioruri[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduOrg` attribute.

**saml:eduorgwhitepagesuri[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `eduOrg` attribute.

**saml:givenName[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is a `givenName` attribute.

**saml:iss**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
The issuer, which is represented by a URN. 

**saml:mail[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is a `mail` attribute.

**saml:name[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is a `name` attribute.

**saml:namequalifier**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
A hash value based on the friendly name of the SAML provider. The value is `Base64 ( SHA1 ( Issuer + AccountID + "/" + ProviderName ) )`, where `+` indicates concatenation. The inputs, in order, are:  

1. The `Issuer` response value (`saml:iss`)

1. The `AWS` account ID

1. The friendly name (the last part of the ARN) of the SAML provider in IAM 

Only the account ID and the provider name are separated by a '/' character (for example `"https://example.com/saml" + "123456789012" + "/MySAMLIdP"`); no separator is placed between the `Issuer` value and the account ID. 

The concatenation of the account ID and friendly name of the SAML provider is available to IAM policies as the key `saml:doc`. For more information, see [Uniquely identifying users in SAML-based federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html#CreatingSAML-userid).

**saml:organizationStatus[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `organizationStatus` attribute.

**saml:primaryGroupSID[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is a `primaryGroupSID` attribute.

**saml:sub**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is the subject of the claim, which includes a value that uniquely identifies an individual user within an organization (for example, `_cbb88bf52c2510eabe00c1642d4643f41430fe25e3`). 

**saml:sub\_type**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This key can have the value `persistent`, `transient`, or consist of the full `Format` URI from the `Subject` and `NameID` elements used in your SAML assertion. A value of `persistent` indicates that the value in `saml:sub` is the same for a user between sessions. If the value is `transient`, the user has a different `saml:sub` value for each session. For information about the `NameID` element's `Format` attribute, see [Configure SAML assertions for the authentication response](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_assertions.html).

**saml:surname[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is a `surnameuid` attribute.

**saml:uid[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is a `uid` attribute.

**saml:x500UniqueIdentifier[]**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is an `x500UniqueIdentifier` attribute.

For general information about `eduPerson` and `eduOrg` attributes, see the [REFEDS Wiki website](https://wiki.refeds.org/display/STAN/eduPerson). For a list of `eduPerson` attributes, see [eduPerson Object Class Specification (201602)](https://software.internet2.edu/eduperson/internet2-mace-dir-eduperson-201602.html). 

Condition keys whose type is a list can include multiple values. To create conditions in the policy for list values, you can use [set operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-single-vs-multi-valued-context-keys.html#reference_policies_condition-multi-valued-context-keys) (`ForAllValues`, `ForAnyValue`). For example, to allow any user whose affiliation is "faculty" or "staff" (but not "student"), you might use a condition like the following: 

Adapted (not in the official docs): added a `Null` condition with the value `false` for `saml:edupersonaffiliation`, because `ForAllValues` is also true when the key is missing from the request context.

```json
"Condition": {
   "ForAllValues:StringLike": {
     "saml:edupersonaffiliation":[ "faculty", "staff"] 
   },
   "Null": {
     "saml:edupersonaffiliation": "false"
   }
}
```

### Cross-service SAML-based AWS STS federation context keys

Some SAML-based federation condition keys can be used in subsequent requests to authorize AWS operations in other services and `AssumeRole` calls. These are the following condition keys that can be used in role trust policies when federated principals assume another role, and in resource policies from other AWS services to authorize resource access by federated principals. For more information about using these keys, see [About SAML 2.0-based federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html#CreatingSAML-userid). 

Select a condition key to see the description.
- [saml:namequalifier](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_saml-namequalifier)
- [saml:sub](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_saml-sub)
- [saml:sub_type](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_saml-subtype)

> [!NOTE]
> No other SAML-based federation condition keys are available for use after the initial external identity provider (IdP) authentication response.

### Available keys for AWS STS

You can use the following condition keys in IAM role trust policies for roles that are assumed using AWS Security Token Service (AWS STS) operations. 

**saml:sub**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
This is the subject of the claim, which includes a value that uniquely identifies an individual user within an organization (for example, `_cbb88bf52c2510eabe00c1642d4643f41430fe25e3`). 

**sts:AWSServiceName**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
Use this key to specify a service where a bearer token can be used. When you use this condition key in a policy, specify the service using a service principal. A service principal is the name of a service that can be specified in the `Principal` element of a policy. For example, `codeartifact.amazonaws.com` is the AWS CodeArtifact service principal.  
**Availability** – This key is present in requests that get a bearer token. You cannot make a direct call to AWS STS to get a bearer token. When you perform some operations in other services, the service requests the bearer token on your behalf.  
Some AWS services require that you have permission to get an AWS STS service bearer token before you can access their resources programmatically. For example, AWS CodeArtifact requires principals to use bearer tokens to perform some operations. The `aws codeartifact get-authorization-token` command returns a bearer token. You can then use the bearer token to perform AWS CodeArtifact operations. For more information about bearer tokens, see [Service bearer tokens](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_bearer.html).   
You can use this condition key to allow principals to get a bearer token for use with a specific service.

**sts:DurationSeconds**  
Works with [numeric operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_Numeric).  
Use this key to specify the duration (in seconds) that a principal can use when getting an AWS AWS STS bearer token or a JSON Web Token from the [GetWebIdentityToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetWebIdentityToken.html) API.  
**Availability** – This key is present in requests that get a bearer token or a JSON Web Token from the GetWebIdentityToken API. You cannot make a direct call to AWS STS to get a bearer token. When you perform some operations in other services, the service requests the bearer token on your behalf. The key is not applicable for AWS STS assume-role operations.  
Some AWS services require that you have permission to get an AWS STS service bearer token before you can access their resources programmatically. For example, AWS CodeArtifact requires principals to use bearer tokens to perform some operations. The `aws codeartifact get-authorization-token` command returns a bearer token. You can then use the bearer token to perform AWS CodeArtifact operations. For more information about bearer tokens, see [Service bearer tokens](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_bearer.html). 

**sts:IdentityTokenAudience**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
Use this key to specify the audiences for which an IAM principal can request JSON Web Tokens (JWTs) using the [GetWebIdentityToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetWebIdentityToken.html) API. External services validate the audience ("aud") claim in the JSON Web Token to make sure the token was intended for them.  
**Availability** – This key is present in requests to the GetWebIdentityToken API which is used to obtain JSON Web Tokens (JWTs) for authentication with external services.  
When you use this condition key in a policy, specify the audience value that matches the intended recipient's identifier (for example, https://api.example.com).  
This key is multivalued. In an `Allow` statement, use `ForAllValues:StringEquals` to require every requested audience to match an allowed value. Include a `Null` condition with `false` to require the key to be present and nonempty. For more information, see [Set operators for multivalued context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-single-vs-multi-valued-context-keys.html#reference_policies_condition-multi-valued-context-keys).  
The following example policy allows a principal to request tokens for the specified external services:  

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "sts:GetWebIdentityToken",
            "Resource": "*",
            "Condition": {
                "ForAllValues:StringEquals": {
                    "sts:IdentityTokenAudience": [
                        "https://api2.example.com",
                        "https://api1.example.com"
                    ]
                },
                "Null": {
                    "sts:IdentityTokenAudience": "false"
                }
            }
        }
    ]
}
```

**sts:IdentityTokenScope**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
Use this key to compare the scope values in a `GetWebIdentityToken` request with the values that you specify in the policy. AWS STS adds the requested scope values to the JSON Web Token (JWT) that it issues.  
**Availability** – This key is present in `GetWebIdentityToken` requests that include the `Scope` parameter. It is always present when AWS STS evaluates the `sts:SetWebIdentityTokenScope` action. A `GetWebIdentityToken` request that omits the `Scope` parameter does not include this key. A request can include the `Scope` parameter only when the effective `SubjectMode` is `OriginIdentity`, the request specifies exactly one audience, and the request does not include the `TokenType` parameter. AWS STS evaluates this key for the `sts:GetWebIdentityToken`, `sts:TagGetWebIdentityToken`, and `sts:SetWebIdentityTokenScope` actions.  
This key is multivalued. AWS STS represents each requested scope as a separate value. A request that repeats a scope value is rejected. Use a multivalued condition operator such as `ForAllValues:StringEquals` to restrict the allowed values. Add a `Null` condition only when the policy must deny `GetWebIdentityToken` requests that omit the `Scope` parameter. Values in the `Scope` parameter are case-sensitive when you use case-sensitive string operators.

**sts:SigningAlgorithm**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
Use this key to specify the cryptographic algorithm AWS AWS STS uses to sign JSON Web Tokens (JWTs) generated by the [GetWebIdentityToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetWebIdentityToken.html) API. When you use this condition key in a policy, specify either ES384 (ECDSA with P-384 curve and SHA-384) or RS256 (RSA with SHA-256).  
**Availability** – This key is present in requests to the GetWebIdentityToken API which is used to obtain JSON Web Tokens (JWTs) for authentication with external services.  
You can use this condition key to enforce that IAM principals request tokens using signing algorithms compatible with your security requirements or the external services you integrate with. ES384 provides optimal security and performance, while RS256 offers broader compatibility with systems that do not support ECDSA.  
The following example policy requires principals to use the ES384 signing algorithm:  

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "sts:GetWebIdentityToken",
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "sts:SigningAlgorithm": "ES384"
                }
            }
        }
    ]
}
```

**sts:ExternalId**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
Use this key to require that a principal provide a specific identifier when assuming an IAM role.  
**Availability** – This key is present in the request when the principal provides an external ID while assuming a role using the AWS CLI or AWS API.   
A unique identifier that might be required when you assume a role in another account. If the administrator of the account to which the role belongs provided you with an external ID, then provide that value in the `ExternalId` parameter. This value can be any string, such as a passphrase or account number. The primary function of the external ID is to address and prevent the confused deputy problem. For more information about the external ID and the confused deputy problem, see [Access to AWS accounts owned by third parties](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html).  
The `ExternalId` value must have a minimum of 2 characters and a maximum of 1,224 characters. The value must be alphanumeric without white space. It can also include the following symbols: plus (\+), equal (=), comma (,), period (.), at (@), colon (:), forward slash (/), and hyphen (-).

**sts:RequestContext/*context-key***  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
Use this key to compare context values that AWS STS evaluates while attaching context to a role session with the values specified in the role trust policy.  
**Availability** – This key is present when an `AssumeRole` request carries a context assertion through the `ProvidedContexts` parameter. It is also present when AWS STS attaches TIP context during supported federation operations.  
This context key is formatted as `"sts:RequestContext/context-key":"context-value"` where `context-key` and `context-value` are a context key-value pair. When multiple context keys are embedded in the signed context assertion passed in the request, there is one context key for each key-value pair. To learn more about the supported IAM Identity Center context keys that can be used with this key, see [AWS STS condition keys for IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/condition-context-keys-sts-idc.html) in the *AWS IAM Identity Center User Guide*.  
When an `AssumeRole` request carries eligible TIP context, AWS STS implicitly authorizes the `sts:SetContext` action. You do not need to grant `sts:SetContext`. An explicit `Deny` still prevents the context from being attached. `ProvidedContexts` that are not eligible TIP context retain the existing customer-authored `Allow` behavior.  
For TIP role sessions, AWS CloudTrail records the originating identity in `userIdentity.onBehalfOf`. For event structure and request-path behavior, see [Logging TIP activity with AWS CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html).

**iam:CertificateAuthorityAccount**  
**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
The account that owns the signer's AWS Private Certificate Authority (AWS Private CA). Available on `CreateWorkloadIdentityProviderOutboundSigner`, `UpdateWorkloadIdentityProviderOutboundSigner`, and `DeleteWorkloadIdentityProviderOutboundSigner`. For more information, see [Condition keys for agent and workload identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-condition-keys.html).

**iam:WorkloadIdentityPathPrefix**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
The template's path prefix, without leading or trailing slashes. Available on workload identity template actions except `ListWorkloadIdentityTemplates`. On `CreateWorkloadIdentityTemplate`, this is the path prefix in the request. For more information, see [Condition keys for agent and workload identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-condition-keys.html).

**iam:WorkloadIdentityPathPattern**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
The template's path pattern. Available on `CreateWorkloadIdentityTemplate`, `AssociateWorkloadIdentityTemplate`, and `DisassociateWorkloadIdentityTemplate`.

**iam:WorkloadIdentityProviderScope**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
The scope of the workload identity provider, either `ACCOUNT` or `ORGANIZATION`. Available on workload identity provider actions, including `ListWorkloadIdentityProviders`.

**iam:WorkloadIdentityProviderDomain**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
The provider's trust domain. Available on workload identity provider actions, including resource policy, tag, and outbound signer actions, but not on `ListWorkloadIdentityProviders` or `GetWorkloadIdentityProviderDeletionStatus`. On `CreateWorkloadIdentityProvider`, this is the domain in the request.

**iam:WorkloadIdentityResourceScope**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
The resource scope of a workload identity template action, either `ACCOUNT` or `ORGANIZATION`. Available on workload identity template actions. Present even when the request omits it.

**sts:RequestContextProviders**  
Works with [ARN operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN).  
Use this key to identify the context provider whose context AWS STS is evaluating for attachment to a role session.  
**Availability** – This key is present when an `AssumeRole` request supplies a context assertion through the `ProvidedContexts` parameter. It is also present for `AssumeRoleWithSAML` and `AssumeRoleWithWebIdentity` requests when the IAM identity provider has TIP configured. This key is multivalued. On an `AssumeRole` request, it contains the context provider ARN of each assertion in the `ProvidedContexts` parameter that names one, for example `arn:aws:iam::aws:contextProvider/IdentityCenter`.  
For federation requests, AWS STS uses these AWS-owned context-provider ARN formats:  

```
arn:<partition>:iam::aws:contextProvider/SAMLProvider
arn:<partition>:iam::aws:contextProvider/OIDCProvider
```
Use `sts:RequestContextProviders` in an explicit `Deny` statement to block initial federation requests that attach a selected context-provider type. During initial SAML or OIDC federation, this key identifies the type of TIP context that AWS STS attaches.  
The following role trust policy allows OIDC federation into the role and denies requests that attach OIDC provider context:  

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowOIDCFederation",
      "Effect": "Allow",
      "Principal": {
        "Federated": "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
      },
      "Action": "sts:AssumeRoleWithWebIdentity",
      "Condition": {
        "StringEquals": {
          "idp.example.com:aud": "example-client-id"
        }
      }
    },
    {
      "Sid": "DenyOIDCProviderContext",
      "Effect": "Deny",
      "Principal": {
        "Federated": "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
      },
      "Action": "sts:SetContext",
      "Condition": {
        "ForAnyValue:ArnEquals": {
          "sts:RequestContextProviders": "arn:aws:iam::aws:contextProvider/OIDCProvider"
        }
      }
    }
  ]
}
```
This condition matches only during initial OIDC federation. It does not match later propagation because `sts:RequestContextProviders` is absent during direct role chaining and contains an empty list when a supported AWS service reattaches context extracted from the initiating session.  
To restrict downstream access based on the originating identity issuer, use the applicable `aws:OriginIdentity` condition keys. For complete policy evaluation behavior and additional examples, see [Control TIP for IAM federation with IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_policies.html).  
When AWS STS attaches an agent or workload identity to a role session, this key contains the ARN of the workload identity provider. Because the key can also carry the providers of trusted identity propagation contexts, use string condition operators, such as `ForAllValues:StringEquals`, with a Null check. For details, see [Condition keys for agent and workload identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-condition-keys.html).

**sts:RequestContext/WorkloadIdentifier**  
**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
The identifier in the context being attached. Available in role trust policies. For more information, see [Condition keys for agent and workload identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-condition-keys.html).

**sts:RequestContext/SubjectType**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
The subject type in the context being attached, either `workload` or `user`. Available in role trust policies.

**sts:RequestContext/WorkloadIdentityTemplateArn**  
Works with [ARN operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN).  
The template in the context being attached. Available in role trust policies.

**sts:SubjectMode**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
Use this key to control which identity AWS STS places in the `sub` claim of a JSON Web Token (JWT) that `GetWebIdentityToken` issues. The value `AWSIdentity` selects the ARN of the requesting IAM principal. The value `OriginIdentity` selects the TIP Subject that the calling session carries.  
**Availability** – This key is present in every `GetWebIdentityToken` request except a request that sets the `TokenType` parameter to `JWT_SVID`. A JWT-SVID request can't set a subject mode. If you omit the `SubjectMode` parameter, AWS STS sets the `sts:SubjectMode` condition key to `AWSIdentity` for policy evaluation.  
An `Allow` statement that requires `OriginIdentity` does not match a request that omits the `SubjectMode` parameter because the `sts:SubjectMode` value is `AWSIdentity`.

**sts:TokenType**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
The requested token type on `GetWebIdentityToken`, either `AWSIdentity` or `JWT_SVID`. Use it to allow or deny JWT-SVID requests. For more information, see [Condition keys for agent and workload identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-condition-keys.html).

**sts:RoleAuthorizedByIdp**  
Works with [Boolean operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_Boolean).  
Use this key to verify that the identity provider (IdP) explicitly authorized the requested role through the `https://aws.amazon.com/roles` claim in the OIDC token. The roles claim contains the IAM role ARNs that the token is allowed to assume. AWS STS supports two formats for the claim value:  
**JSON array (recommended):**  

```
"https://aws.amazon.com/roles": [
  "arn:aws:iam::111122223333:role/RoleA",
  "arn:aws:iam::111122223333:role/RoleB"
]
```
**Semicolon-delimited string:**  

```
"https://aws.amazon.com/roles": "arn:aws:iam::111122223333:role/RoleA;arn:aws:iam::111122223333:role/RoleB"
```
**Availability** – This key is present in requests that use the `AssumeRoleWithWebIdentity` operation. The value is `true` when the token includes the `https://aws.amazon.com/roles` claim and the requested role ARN matches a value in the claim. The value is `false` when the token does not include the claim. Because the key is always present in `AssumeRoleWithWebIdentity` requests, use the `Bool` condition operator rather than `BoolIfExists`.  
When the token includes the claim but the requested role ARN does not match a value in the claim, the `AssumeRoleWithWebIdentity` call returns an `InvalidIdentityToken` error.  
You can use this condition key in role trust policies, resource control policies (RCPs), and VPC endpoint policies to require that an IdP authorize the role before it can be assumed.  
The following role trust policy allows `AssumeRoleWithWebIdentity` only when the IdP authorized the requested role in the token.  

```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Federated": "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
            },
            "Action": "sts:AssumeRoleWithWebIdentity",
            "Condition": {
                "StringEquals": { "idp.example.com:aud": "my-app-id" },
                "Bool": { "sts:RoleAuthorizedByIdp": "true" }
            }
        }
    ]
}
```
**Region availability** – This condition key is available in the AWS Regions (`aws`), the China Regions (`aws-cn`), the AWS GovCloud (US) Regions (`aws-us-gov`), and the AWS European Sovereign Cloud (`aws-eusc`).

**sts:RoleSessionName**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
Use this key to compare the session name that a principal specifies when assuming a role with the value that is specified in the policy.  
**Availability** – This key is present in the request when the principal assumes the role using the AWS Management Console, any assume-role CLI command, or any AWS STS `AssumeRole` API operation.  
For [AssumeRoleWithWebIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html) requests, the session name can also come from the identity provider. When the identity token includes the `https://aws.amazon.com/role_session_name` claim, the claim value names the session. When the token omits the claim, the `RoleSessionName` request parameter names it. If the request supplies both, the values must be identical, including letter case. This key compares the policy value against the resulting session name.  
You can use this key in a role trust policy to require that your users provide a specific session name when they assume a role. For example, you can require that IAM users specify their own user name as their session name. After the IAM user assumes the role, activity appears in [AWS CloudTrail logs](https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-integration.html#cloudtrail-integration_signin-tempcreds) with the session name that matches their user name. This makes it easier for administrators to differentiate between role sessions when a role is used by different principals.  
The following role trust policy requires that IAM users in account `111122223333` provide their IAM user name as the session name when they assume the role. This requirement is enforced using the `aws:username` [condition variable](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_variables.html) in the condition key. This policy allows IAM users to assume the role to which the policy is attached. This policy does not allow anyone using temporary credentials to assume the role because the `username` variable is present for only IAM users.  
You can use any single-valued condition key as a [variable](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_variables.html). You can't use a multivalued condition key as a variable.  
```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "RoleTrustPolicyRequireUsernameForSessionName",
            "Effect": "Allow",
            "Action": "sts:AssumeRole",
            "Principal": {"AWS": "arn:aws:iam::{{111122223333}}:root"},
            "Condition": {
                "StringLike": {"sts:RoleSessionName": "prefix-${aws:username}"}
            }
        }
    ]
}
```
When an administrator views the AWS CloudTrail log for an action, they can compare the session name to the user names in their account. In the following example, the user named `matjac` performed the operation using the role named `MateoRole`. The administrator can then contact Mateo Jackson, who has the user named `matjac`.  

```json
    "assumedRoleUser": {
        "assumedRoleId": "AROACQRSTUVWRAOEXAMPLE:{{matjac}}",
        "arn": "arn:aws:sts::111122223333:assumed-role/{{MateoRole}}/{{matjac}}"
    }
```
If you allow [cross-account access using roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html), then users in one account can assume a role in another account. The ARN of the assumed role user listed in CloudTrail includes the account *where the role exists*. It does not include the account of the user that assumed the role. Users are unique only within an account. Therefore, we recommend that you use this method for checking CloudTrail logs only for roles that are assumed by users in accounts that you administer. Your users might use the same user name in multiple accounts.

**sts:SourceIdentity**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
Use this key to compare the source identity that a principal specifies when assuming a role with the value that is specified in the policy.  
**Availability** – This key is present in the request when the principal provides a source identity while assuming a role using any AWS STS assume-role CLI command, or AWS STS `AssumeRole` API operation.  
You can use this key in a role trust policy to require that your users set a specific source identity when they assume a role. For example, you can require your workforce or federated identities to specify a value for source identity. You can configure your identity provider (IdP) to use one of the attributes that are associated with your users, like a user name or email as the source identity. The IdP then passes the source identity as an attribute in the assertions or claims that it sends to AWS. The value of the source identity attribute identifies the user or application who is assuming the role.  
After the user assumes the role, activity appears in [AWS CloudTrail logs](https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-integration.html#cloudtrail-integration_signin-tempcreds) with the source identity value that was set. This makes it easier for administrators to determine who or what performed actions with a role in AWS. You must grant permissions for the `sts:SetSourceIdentity` action to allow an identity to set a source identity.   
Unlike [`sts:RoleSessionName`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_rolesessionname), after the source identity is set, the value cannot be changed. It is present in the request context for all actions taken with the role by the source identity. The value persists into subsequent role sessions when you use the session credentials to assume another role. Assuming one role from another is called [role chaining](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-role-chaining).   
You can use the [`aws:SourceIdentity`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourceidentity) global condition key to further control access to AWS resources based on the value of source identity in subsequent requests.   
The following role trust policy allows the IAM user `AdminUser` to assume a role in account `111122223333`. It also grants permission to the `AdminUser` to set a source identity, as long as the source identity set is `DiegoRamirez`.    
Adapted (not in the official docs): removed the leading space inside the `Principal` ARN string.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowAdminUserAssumeRole",
            "Effect": "Allow",
            "Principal": {"AWS": "arn:aws:iam::111122223333:user/AdminUser"},
            "Action": [
                "sts:AssumeRole",
                "sts:SetSourceIdentity"
            ],
            "Condition": {
                "StringEquals": {"sts:SourceIdentity": "DiegoRamirez"}
            }
        }
    ]
}
```
To learn more about using source identity information, see [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html).

**sts:TaskPolicyArn**  
Works with [ARN operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_ARN).  
Use this key to compare the policy ARN in an [sts:AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) request with the policy ARN specified in the policy.  
**Availability** – This key is present in the request when you make a request using [sts:AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html).  
Administrators can use this condition key in IAM policies to restrict specific roles or users within the management account or delegated administrator account from performing certain actions when assuming root credentials. For more information, see [Perform a privileged task on an AWS Organizations member account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html).

**sts:TransitiveTagKeys**  
Works with [string operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_String).  
Use this key to compare the transitive session tag keys in the request with those specified in the policy. This is a multivalued key.   
**Availability** – This key is present only in role-assumption requests (AssumeRole-family operations) that specify transitive session tags. It is not present in every request made with temporary security credentials, and `GetFederationToken` does not set transitive session tags.  
When you make a request using temporary security credentials, the [request context](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition.html#AccessPolicyLanguage_RequestContext) includes the `aws:PrincipalTag` context key. This key includes a list of [session tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html), [transitive session tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html#id_session-tags_role-chaining), and role tags. Transitive session tags are tags that persist into all subsequent sessions when you use the session credentials to assume another role. Assuming one role from another is called [role chaining](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-role-chaining).   
You can use this condition key in a policy to require setting specific session tags as transitive when assuming a role.

## Notes

- Corrected from the official docs: the source says the `saml:namequalifier` inputs are all "separated by a '/' character"; `identities/id-roles-providers-saml.md` shows the calculation `Base64 ( SHA1 ( "https://example.com/saml" + "123456789012" + "/MySAMLIdP" ) )`, so only the account ID and provider name are separated by '/'.
- Corrected from the official docs: `sts:TransitiveTagKeys` is a multivalued key that applies to role-assumption requests only; the source says it is present for any request using temporary credentials including `GetFederationToken`, which does not set transitive session tags. Aligned with `identities/id-session-tags.md`.

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-01)
- Part 2 of 2 of https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html (input lines 1292-1953 of the twin).
- Corrected from the official docs: the source says "not *the"; the stray space before the closing italic marker was moved after it so that the Markdown renders and passes lint.
- Some example policies are intentionally broad (for example a wildcard `Resource`, `Principal` or `Action`) and must be narrowed for real use.
- Mechanical change (MD051): in-page fragment links were made absolute URLs of this page; the wording is unchanged.
- Distance: GitHub Actions workflow setup is covered by the `github-docs` skill, and Claude Console / OpenAI organization administration by `anthropic-admin-platform` / `openai-platform-ops`; this page covers only the AWS IAM side.
- Adapted (not in the official docs): the `saml:edupersonaffiliation` example adds `"Null": {"saml:edupersonaffiliation": "false"}`; the source example uses only `ForAllValues:StringLike`, which also matches when the key is absent (see the `ForAllValues` caution in the single-valued vs multivalued context keys page of this skill), so a user without the attribute would match.
- Corrected from the official docs: the source says " arn:aws:iam::111122223333:user/AdminUser"; the leading space makes the `Principal` ARN invalid, so the space was removed (ARN format: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns, retrieved 2026-12-04).

## Related

- [IAM and AWS STS condition context keys (part 1 of 2)](./reference-policies-iam-condition-keys-1.md)
- [IAM JSON policy elements: Condition operators](./reference-policies-elements-condition-operators.md)
- [Single-valued vs. multivalued context keys](./reference-policies-condition-single-vs-multi-valued-context-keys.md)
- [IAM JSON policy elements: Condition](./reference-policies-elements-condition.md)
- [IAM policy elements: Variables and tags](./reference-policies-variables.md)
- [AWS global condition context keys (part 1 of 3)](./reference-policies-condition-keys-1.md)
- [Reference](./README.md)
