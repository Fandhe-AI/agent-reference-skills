---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html
---

# Logging TIP activity with AWS CloudTrail

## Signature / Usage

AWS CloudTrail supports TIP context logging for [AWS services that support TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html). The recorded context helps customers identify the human user or workload that initiated a request.

This page explains how CloudTrail records TIP identity context, where that context appears within a CloudTrail event, and whether the caller account or target account receives the resulting event. The page also explains how logging changes when TIP context first enters a role session, when that session assumes another role, when an AWS service assumes a role on a customer's behalf, and when requests cross account boundaries.

### Before you enable TIP

> [!NOTE]
> For requests to AWS services that support TIP context logging, AWS CloudTrail records the configured Subject and any runtime claims present in the TIP context. These values can contain personally identifying, confidential, or sensitive information. The context keys do not constitute your content. AWS recommends that you do not include personally identifying, confidential, or sensitive information in the configured Subject or runtime claims.

Review these logging implications before you enable TIP:
- **Choose the appropriate context:** Configure one Subject source and the optional runtime mappings required by your use case.
- **Review CloudTrail access:** Control who can view Event History, trail log files, and CloudTrail Lake event data stores.
- **Review cross-account disclosure:** TIP context can appear in CloudTrail records owned by another AWS organization. When a TIP session assumes a role across the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation), the target account's successful `AssumeRole` event records the caller's TIP context even though AWS STS drops that context from the resulting role session. When TIP session credentials are used to directly access a cross-organization resource, a [supported AWS service](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html) event in the target account can also record the TIP context.
- **Apply authorization controls:** AWS STS automatically enforces the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation) for role assumptions. Use [applicable IAM policies and AWS Organizations guardrails](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_policies.html) to restrict role assumptions within that boundary and to apply controls for direct cross-account resource access.

### Find TIP identity context in a CloudTrail event

CloudTrail records TIP identity context in sections within the `userIdentity` element of a CloudTrail event. For the IAM federation path, CloudTrail records customer-configured runtime claims only when those claims are attached to the TIP session. The following table shows the complete CloudTrail JSON path for each IAM federation context category.

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

For a role session that carries an agent or workload identity, `userIdentity.onBehalfOf` contains `subject`, `subjectType`, `issuer` (the ARN of the workload identity provider), `workloadIdentityTemplateArn`, and, for an organization-level template, `issuedFor`. It doesn't contain `federatedProviderArn`, `identityProviderAccount`, or `identityProviderOrgID`. For more information, see [Logging and monitoring agent and workload identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-logging-monitoring.html).

#### Identify when AWS STS drops TIP context

When a TIP session assumes another role in a different AWS organization, AWS STS drops TIP context from the new role session. The calling TIP session retains its TIP context. AWS STS also drops TIP context from the new role session when the role assumption crosses between an AWS organization and a standalone account, or between different standalone accounts. For more information, see [Understand where TIP context propagates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation).

When AWS STS drops TIP context, the target account's CloudTrail event for the successful `AssumeRole` request includes `additionalEventData.trustedIdentityPropagationSuppressed` with the Boolean value `true`. The target account is the account that owns the role being assumed. The field is absent when AWS STS does not drop TIP context.

Although AWS STS drops TIP context from the new role session, the target-account CloudTrail event records the TIP context that AWS STS evaluated for the `AssumeRole` request. The event includes `userIdentity.onBehalfOf` and any evaluated `userIdentity.transactionContext` values. Requests made with the new role session do not record the dropped TIP context. For an example, see [Cross-boundary role assumption](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html#id_roles_providers_tip_cloudtrail-cross-boundary-role-assumption).

#### Identify the background job for a role assumption

When a supported AWS service uses a context assertion that is bound to a background job to assume a role, the CloudTrail event for the successful `AssumeRole` request includes `additionalEventData.backgroundJobResource`. The value is the job resource that AWS STS evaluated as `aws:BackgroundJobResource` during the request. The field is absent when the context assertion has no background-job binding. For TIP context from IAM federation or IAM Roles Anywhere, and for IAM Identity Center context that carries `aws:OriginIdentity/Subject`, the field is also absent when AWS STS drops the assertion's TIP context at the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation). For IAM Identity Center context that identifies the user only by `identitystore:UserId`, the field remains present outside the boundary.

AWS STS does not add `aws:BackgroundJobResource` to the resulting role session. Events for requests made with the resulting credentials do not include the job resource. For more information, see [Control background role sessions](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_background).

### Understand logging by request path

The request path determines whether the caller account or target account receives the CloudTrail event and which sections of the event record TIP context. The following table shows what you configure, which event you inspect, and where TIP context appears in the event.

For context categories and field definitions that apply to IAM federation, see [TIP context keys and runtime claims for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html). For current AWS service support, see [AWS services that support TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html).

#### Understand denied federation requests

When authorization denies an initial `AssumeRoleWithSAML` or `AssumeRoleWithWebIdentity` request, CloudTrail records an `AccessDenied` event in the account that owns the IAM identity provider and target role. The event includes `userIdentity.onBehalfOf` and any `userIdentity.transactionContext` values that AWS STS evaluated. This applies, for example, when the role trust policy does not allow the request or an applicable policy explicitly denies `sts:SetContext`.

When AWS STS rejects the assertion or token with `InvalidIdentityToken` because a required or mapped claim is invalid, CloudTrail does not record an event for the rejected federation request.

#### Understand denied cross-account requests

A successful cross-boundary `AssumeRole` request with suppressed TIP context is not a denied request. The request completes without an `errorCode`, and the target-account CloudTrail event sets `additionalEventData.trustedIdentityPropagationSuppressed` to `true`. The resulting role session does not contain TIP context.

When authorization denies a cross-account `AssumeRole` request, CloudTrail records an `AccessDenied` event in the caller account but not in the target account that owns the role. The target account therefore receives neither a CloudTrail copy of the denied request nor TIP context from that request.

For a denied direct cross-account resource request, CloudTrail records the denied request in the caller account. The target account does not receive TIP context from the denied request.

### Control access to TIP context

You can use different controls to limit which identity context is propagated, who can read recorded context, and which destinations can receive it. The following table shows the control for each customer use case and its effect.

For complete policy examples and evaluation behavior, see [Control TIP for IAM federation with IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_policies.html).

### IAM-specific logging examples

The following shortened examples show IAM-specific request paths and account-copy behavior. For canonical complete CloudTrail event examples, see [Understanding CloudTrail events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-events.html).

Each example includes only the fields needed to explain its IAM-specific request path. A complete CloudTrail event contains additional fields.

#### Initial IAM federation

The following example represents the initial SAML federation event. The equivalent OIDC event uses `AssumeRoleWithWebIdentity` and the OIDC Issuer and provider ARN.

```json
{
  "eventSource": "sts.amazonaws.com",
  "eventName": "AssumeRoleWithSAML",
  "recipientAccountId": "111122223333",
  "userIdentity": {
    "onBehalfOf": {
      "subject": "user@example.com",
      "subjectType": "user",
      "issuer": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
      "federatedProviderArn": "arn:aws:iam::111122223333:saml-provider/ExampleProvider"
    },
    "transactionContext": {
      "IdentityProvider": {
        "department": "Engineering"
      }
    }
  }
}
```

#### Same-account AWS service request

The following example represents an Amazon S3 request made with credentials that carry TIP context in the same account.

```json
{
  "eventSource": "s3.amazonaws.com",
  "eventName": "GetObject",
  "recipientAccountId": "111122223333",
  "userIdentity": {
    "onBehalfOf": {
      "subject": "user@example.com",
      "subjectType": "user",
      "issuer": "idp.example.com",
      "federatedProviderArn": "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
    },
    "transactionContext": {
      "IdentityProvider": {
        "department": "Engineering"
      }
    }
  }
}
```

#### Later role assumption

The following example represents a TIP session directly assuming another role in the same account.

```json
{
  "eventSource": "sts.amazonaws.com",
  "eventName": "AssumeRole",
  "recipientAccountId": "111122223333",
  "userIdentity": {
    "onBehalfOf": {
      "subject": "user@example.com",
      "subjectType": "user",
      "issuer": "idp.example.com",
      "federatedProviderArn": "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
    },
    "transactionContext": {
      "IdentityProvider": {
        "department": "Engineering"
      }
    }
  }
}
```

#### Same-organization cross-account role assumption

The following caller-account copy represents a TIP session in account `111122223333` assuming a role in account `444455556666`. Both accounts belong to the same AWS organization, so AWS STS carries TIP context into the resulting role session.

```json
{
  "eventSource": "sts.amazonaws.com",
  "eventName": "AssumeRole",
  "recipientAccountId": "111122223333",
  "userIdentity": {
    "onBehalfOf": {
      "subject": "user@example.com",
      "subjectType": "user",
      "issuer": "idp.example.com",
      "federatedProviderArn": "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
    },
    "transactionContext": {
      "IdentityProvider": {
        "department": "Engineering"
      }
    }
  }
}
```

The following target-account copy represents the same successful `AssumeRole` request.

```json
{
  "eventSource": "sts.amazonaws.com",
  "eventName": "AssumeRole",
  "recipientAccountId": "444455556666",
  "userIdentity": {
    "onBehalfOf": {
      "subject": "user@example.com",
      "subjectType": "user",
      "issuer": "idp.example.com",
      "federatedProviderArn": "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
    },
    "transactionContext": {
      "IdentityProvider": {
        "department": "Engineering"
      }
    }
  }
}
```

`additionalEventData.trustedIdentityPropagationSuppressed` is absent because AWS STS carried TIP context into the resulting role session.

#### Cross-boundary role assumption

The following CloudTrail event is the target-account copy of a successful `AssumeRole` request. CloudTrail records this event in account `777788889999`, which owns the role being assumed. The caller uses a TIP session from account `111122223333`. The two accounts belong to different AWS organizations, so AWS STS drops TIP context when it creates the new role session.

```json
{
  "eventSource": "sts.amazonaws.com",
  "eventName": "AssumeRole",
  "recipientAccountId": "777788889999",
  "userIdentity": {
    "onBehalfOf": {
      "subject": "user@example.com",
      "subjectType": "user",
      "issuer": "idp.example.com",
      "federatedProviderArn": "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
    },
    "transactionContext": {
      "IdentityProvider": {
        "department": "Engineering"
      }
    }
  },
  "additionalEventData": {
    "trustedIdentityPropagationSuppressed": true
  }
}
```

The event records the TIP context evaluated during the role assumption. The resulting role session does not contain TIP context, so subsequent requests made with its credentials do not record this origin identity or runtime context.

#### Direct cross-account resource access

The following example represents direct access from account `111122223333` to an Amazon S3 resource owned by account `444455556666`. The accounts belong to different AWS organizations. The caller uses the TIP session credentials to access the resource, so no new role session is created. The CloudTrail event in the target account can record the TIP context carried by those credentials.

```json
{
  "eventSource": "s3.amazonaws.com",
  "eventName": "GetObject",
  "recipientAccountId": "444455556666",
  "userIdentity": {
    "onBehalfOf": {
      "subject": "user@example.com",
      "subjectType": "user",
      "issuer": "idp.example.com",
      "federatedProviderArn": "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
    },
    "transactionContext": {
      "IdentityProvider": {
        "department": "Engineering"
      }
    }
  }
}
```

#### Denied cross-account role assumption

The following example represents the caller-account copy of a cross-account `AssumeRole` request that fails with `AccessDenied`. The denied request does not create a role session. This differs from a successful cross-boundary role assumption, where AWS STS completes the request and drops TIP context from the resulting role session. CloudTrail does not deliver a copy of the denied request to the target account.

```json
{
  "eventSource": "sts.amazonaws.com",
  "eventName": "AssumeRole",
  "recipientAccountId": "111122223333",
  "errorCode": "AccessDenied",
  "userIdentity": {
    "onBehalfOf": {
      "subject": "user@example.com",
      "subjectType": "user",
      "issuer": "idp.example.com",
      "federatedProviderArn": "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
    },
    "transactionContext": {
      "IdentityProvider": {
        "department": "Engineering"
      }
    }
  }
}
```

#### Denied direct cross-account resource access

The following example represents the caller-account event for a denied request from account `111122223333` to an Amazon S3 resource owned by account `444455556666`. The target account does not receive TIP context from the denied request.

```json
{
  "eventSource": "s3.amazonaws.com",
  "eventName": "GetObject",
  "recipientAccountId": "111122223333",
  "errorCode": "AccessDenied",
  "userIdentity": {
    "onBehalfOf": {
      "subject": "user@example.com",
      "subjectType": "user",
      "issuer": "idp.example.com",
      "federatedProviderArn": "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
    },
    "transactionContext": {
      "IdentityProvider": {
        "department": "Engineering"
      }
    }
  }
}
```

## Options / Props

### Find TIP identity context in a CloudTrail event

| TIP context | Location within `userIdentity` in the CloudTrail event | What it identifies | 
| --- | --- | --- | 
| [Core origin identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html#id_roles_providers_tip_federation_context_keys_identify_the_originator_and_identity_provider) | `userIdentity.onBehalfOf` | The human user or workload represented by the TIP session and the external identity provider used for federation. | 
| [Identity provider runtime context](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html#id_roles_providers_tip_federation_context_keys_map_identity_provider_runtime_claims) | `userIdentity.transactionContext.IdentityProvider` | For IAM federation only, the applicable runtime claims that the customer configured and that were attached to the TIP session, such as department, team, or cost center. This section is absent when no applicable runtime claims are attached. | 

### Understand logging by request path

| Request path | What you configure | CloudTrail event to inspect | TIP context in the CloudTrail event | 
| --- | --- | --- | --- | 
| Initial IAM federation | Enable TIP for [IAM SAML federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_saml.html) or [IAM OIDC federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_oidc.html). Configure the [core origin identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html#id_roles_providers_tip_federation_context_keys_identify_the_originator_and_identity_provider) and any optional [identity provider runtime context](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html#id_roles_providers_tip_federation_context_keys_map_identity_provider_runtime_claims). | A successful `AssumeRoleWithSAML` or `AssumeRoleWithWebIdentity` event in the target account | The `userIdentity.onBehalfOf` section records the core origin identity. If configured runtime claims were present in the SAML assertion or OIDC token and attached to the TIP session, `userIdentity.transactionContext.IdentityProvider` records those claims. | 
| Caller invokes an AWS service API in the same account | Use credentials that carry TIP context to call an [AWS service that supports TIP context logging](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html). | The AWS service event in the caller account | The `userIdentity.onBehalfOf` section records the core origin identity carried by the credentials. For an IAM federation session, `userIdentity.transactionContext.IdentityProvider` records configured runtime claims only when those claims are attached to the TIP session. | 
| Later role assumption within the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation) | Allow the TIP session to call `sts:AssumeRole`. No new TIP source configuration is required. | The successful `AssumeRole` event and subsequent supported events in the target account | The new role session carries TIP context. The `AssumeRole` event and subsequent supported events record the core origin identity in `userIdentity.onBehalfOf`. For IAM federation, configured runtime claims appear in `userIdentity.transactionContext.IdentityProvider` when they are attached to the TIP session. `additionalEventData.trustedIdentityPropagationSuppressed` is absent. | 
| AWS service assumes an IAM service role | Use an AWS service workflow that carries TIP context into an [IAM service role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html). Review policies that govern `sts:SetContext` and the primary AWS STS operation. | The target-account copy of the successful `AssumeRole` event and subsequent events made with the service role credentials | The `userIdentity.onBehalfOf` section in the target-account copy records the core origin identity attached to the service role credentials. For the IAM federation path, `userIdentity.transactionContext.IdentityProvider` records configured runtime claims only when those claims are reattached. | 
| Direct role assumption across the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation) | Configure the target role's trust policy to allow `sts:AssumeRole`. No customer configuration can carry TIP context across this boundary at launch. | The successful `AssumeRole` event in the caller account and the target account. Also inspect subsequent supported events made with the resulting credentials in the target account. | The caller-account event records the TIP context from the caller's TIP session. The target-account event records the TIP context evaluated during the request and sets `additionalEventData.trustedIdentityPropagationSuppressed` to `true`. The resulting role session and subsequent events made with its credentials do not contain TIP context. | 
| Direct cross-account resource access | Configure the target resource policy and any TIP conditions. | The successful AWS service event in the target account | No new role session is created. The `userIdentity.onBehalfOf` section in the target-account copy records the core origin identity carried by the TIP session credentials. For the IAM federation path, `userIdentity.transactionContext.IdentityProvider` records configured runtime claims only when those claims are attached to the TIP session. | 

### Control access to TIP context

| Customer use case | Control | Effect | 
| --- | --- | --- | 
| Avoid propagating unnecessary identity context | Configure only the Subject and optional runtime context required for authorization or audit. | Role sessions and CloudTrail events do not contain additional customer-selected context that was not configured. | 
| Limit who can read TIP context in CloudTrail | Use IAM permissions to control access to Event History, Amazon S3 access policies to control trail log files, and event data store resource policies to control CloudTrail Lake. For examples, see [Identity-based policy examples for AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_id-based-policy-examples.html), [Sharing CloudTrail log files between AWS accounts](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-sharing-logs.html), and [AWS CloudTrail resource-based policy examples](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.html). | Only authorized principals can read the recorded TIP context. | 
| Prevent TIP context from entering a new role session outside the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation) | No customer configuration is required. AWS STS applies the boundary when it creates the new role session. | AWS STS drops TIP context. The role assumption can still succeed if `sts:AssumeRole` is otherwise authorized. The successful target-account CloudTrail event sets `additionalEventData.trustedIdentityPropagationSuppressed` to `true`. | 
| Block context attachment within the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation) | Use an applicable policy to deny `sts:AssumeRole` or explicitly deny `sts:SetContext`. | The complete role-assumption request fails. AWS STS does not create the new role session. | 
| Restrict direct cross-account access to a resource | Scope the resource-policy `Principal` and use applicable TIP context conditions, such as Subject and Issuer. | The resource accepts requests only from the intended principal and TIP identity context. No new role session is created. | 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-01)

## Related

- [identities](./README.md)
- [Trusted identity propagation with IAM](./id-roles-providers-tip.md)
- [TIP for IAM federation](./id-roles-providers-tip-federation.md)
- [Getting started with TIP for IAM federation](./id-roles-providers-tip-federation-getting-started.md)
- [Configure TIP for an IAM identity provider](./id-roles-providers-tip-federation-configure.md)
- [Configure TIP for a SAML provider](./id-roles-providers-tip-federation-configure-saml.md)
- [Configure TIP for an OIDC provider](./id-roles-providers-tip-federation-configure-oidc.md)
- [Configure group-based access for TIP](./id-roles-providers-tip-federation-configure-group-access.md)
- [TIP context keys and runtime claims for IAM federation](./id-roles-providers-tip-federation-context-keys.md)
- [Control TIP for IAM federation with IAM policies](./id-roles-providers-tip-federation-policies.md)
- [AWS services that support TIP](./id-roles-providers-tip-services.md)
