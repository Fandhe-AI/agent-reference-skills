---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getscopedcredentials.html
---

# Permissions for GetScopedCredentials

## Signature / Usage

The `GetScopedCredentials` operation is called with existing temporary security credentials and returns a new set of temporary security credentials for the same session. You can use it to give a workload, agent, or process fewer permissions than the session it runs in, without assuming another role. The resulting credentials keep the identity of the calling session, including the session ARN, role session name, and session tags, but have reduced permissions, a shorter session duration, or both.

The permissions for the temporary security credentials that are returned by `GetScopedCredentials` are determined by the intersection of the following:
- The effective permissions of the calling session (which itself may already be constrained by identity policies, session policies, permissions boundaries, SCPs, RCPs, and VPC endpoint policies).
- The scope down policy you pass in the `GetScopedCredentials` request.
- Any scope down policies applied by prior `GetScopedCredentials` calls in the chain (if called recursively).

The resulting credentials can never have more permissions than the calling session. The scope down policy can only restrict permissions further and cannot grant new permissions.

### How policy evaluation works

`GetScopedCredentials` adds the scope down policy you provide as a new scope down layer on the resulting session. This layer intersects with all existing policies that apply to the session. An action is allowed only if every layer permits it.

`GetScopedCredentials` scope down policies differ from `AssumeRole` session policies in two ways:

1. Each time you call `AssumeRole` with a session policy, the new session policies replace the ones on the calling session. However, with `GetScopedCredentials`, each call's scope down policy is added as an independent layer that intersects with all prior layers. Prior restrictions are never removed.

1. When you scope down permissions by re-assuming a role with a session policy, role chaining caps the resulting session duration to a maximum of one hour. `GetScopedCredentials` does not impose this cap. When you do not specify a duration, the scoped down credentials keep the calling session's remaining duration. You can also request a shorter session duration, but it cannot exceed the remaining duration of the calling session.

You can add up to three scope down policy layers to a session. This number is an upper bound, not a guarantee that every session can accept three policies. If adding another policy would cause the resulting session token to exceed its maximum allowed size, `GetScopedCredentials` returns `PackedPolicyTooLarge`. Monitor `SessionTokenUtilization` in successful responses as you add layers.

### Calling GetScopedCredentials requires explicit permission

To call `GetScopedCredentials`, the calling principal must have the `sts:GetScopedCredentials` action allowed in its effective permissions. This follows the standard IAM implicit-deny model. If no policy grants this action, the call is denied.

The following is an example of an identity-based policy granting permission to `GetScopedCredentials`:

**Example**

```json
{
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": "sts:GetScopedCredentials",
                "Resource": "*"
            }
        ]
    }
```

### Condition keys for GetScopedCredentials

You can use the `sts:DurationSeconds` condition key to restrict the lifetime of scoped down credentials. For example, an SCP could enforce that scoped down credentials can never be valid for more than 15 minutes.

**Example SCP restricting scoped down credential duration to 900 seconds (15 minutes)**

```json
{
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Deny",
                "Action": "sts:GetScopedCredentials",
                "Resource": "*",
                "Condition": {
                    "NumericGreaterThan": {
                        "sts:DurationSeconds": "900"
                    }
                }
            }
        ]
    }
```

### Identity preservation

`GetScopedCredentials` does not change the identity of the session. The following properties are preserved on the resulting credentials:
- Principal ARN
- Role session name
- Session tags (including transitive tag keys)
- Source identity
- Context keys (including `aws:SourceIp` and Trusted Identity Propagation context)

### Restrictions on the resulting credentials
- Permissions can only decrease, never increase.
- Session lifetime can only decrease, never increase.
- Session tags cannot be added or modified.
- Source identity cannot be set or changed.

Scope down policies apply to the scoped down credentials, but they are not carried into a new role session. If the scoped down credentials allow `sts:AssumeRole`, they can be used to create a role session that does not inherit the scope down policies. The new role session's permissions are determined by the policies that apply to the target role and the new session. That role session might allow actions or resources that the scope down policies do not allow. Review which roles the scoped down credentials can assume if you broker credentials or orchestrate agents. Do not allow role-assumption actions in a scope down policy unless they are required.

### Revoking scoped credentials

Temporary security credentials returned by `GetScopedCredentials` inherit the `aws:TokenIssueTime` context key of the original temporary credentials since `GetScopedCredentials` scopes down an existing session rather than creating a new one. This is also true for credentials returned by recursive `GetScopedCredentials` calls.

You can revoke scoped down credentials together with the parent session since they share the same creation time. When you choose **Revoke active sessions** for a role in the IAM console, IAM attaches the `AWSRevokeOlderSessions` inline policy to the role. This policy uses the `aws:TokenIssueTime` condition key to deny requests made with credentials issued before the time that you revoke the sessions. It applies to every set of scoped down credentials created from those sessions, including credentials from recursive calls. You cannot use `aws:TokenIssueTime` to revoke scoped down credentials separately from the session that they were created from. For more information, see [Revoke IAM role temporary security credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html).

The `creationDate` field in your CloudTrail events is mapped from this context key. In the following sample CloudTrail event, the `creationDate` field in `userIdentity.sessionContext.attributes` shows the time when the role session was created, while `eventTime` shows when `GetScopedCredentials` was called.

```json
{
    "eventVersion": "1.11",
    "userIdentity": {
        "type": "AssumedRole",
        "principalId": "AROARXXILGLBL5EXAMPLE:jane",
        "arn": "arn:aws:sts::111122223333:assumed-role/Developer/jane",
        "accessKeyId": "ASIAI44QH8DHBEXAMPLE",
        ...,
        "sessionContext": {
            ...,
            "attributes": {
                "creationDate": "2026-10-12T00:00:00Z",
                "mfaAuthenticated": "false"
            }
        }
    },
    "eventTime": "2026-10-12T02:55:00Z",
    "eventSource": "sts.amazonaws.com",
    "eventName": "GetScopedCredentials",
    "awsRegion": "us-west-2",
    ...
    "requestParameters": {
        "policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Action\":\"s3:GetObject\",\"Resource\":\"arn:aws:s3:::amzn-s3-demo-bucket/*\"}]}",
        "scopedSessionDescription": "report-status-job",
        "durationSeconds": 300
    },
    "responseElements": {
        "credentials": {
            "accessKeyId": "ASIAIOSFODNN7EXAMPLE",
            "sessionToken": "IQoJb3JpZ2luX2VjEHMaCXVzL...",
            "expiration": "2026-10-12T03:00:00Z"
        },
        "sessionInfo": {
            "scopedSessionId": "AROARXXILGLBL5EXAMPLE:jane",
            "arn": "arn:aws:sts::111122223333:assumed-role/Developer/jane"
        },
        "sessionTokenUtilization": 17,
        "sessionTokenSize": 724,
        "scopedPoliciesCount": 1
    },
    "readOnly": false,
    ...
}
```

### Auditing scoped credential activity

Because `GetScopedCredentials` preserves the calling session's identity, downstream CloudTrail events contain the parent session's principal ARN, principal ID, session issuer, creation date, and source identity when present. These identity fields do not distinguish activity performed with the parent credentials from activity performed with scoped down credentials.

To correlate activity, match the `accessKeyId` in `responseElements.credentials` of the `GetScopedCredentials` issuance event to `userIdentity.accessKeyId` in downstream events. The `userIdentity.accessKeyId` in the issuance event identifies the parent credentials. For recursively scoped credentials, repeat this join for each issuance event to follow the credential chain.

The `scopedSessionId` identifies the calling session and can have the same value for multiple sets of scoped down credentials created from that session. Do not use it as a unique identifier for an individual set of credentials. To attribute activity to a specific agent, workload, or task, provide a non-sensitive `ScopedSessionDescription` value when you request the credentials, and retain the issuance events or a mapping between each issued access key ID and the agent, workload, or task that received it.

### Using scope down policies with encrypted resources

Some AWS services cache AWS Key Management Service (AWS KMS) data keys using a cache lookup key that doesn't include session-specific context, so a scope down policy that removes AWS KMS permissions might not prevent access to data that the calling session's role accessed recently. For more information, see [Using session-specific context with AWS services that cache data keys](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-aws.html#conditions-aws-session-data-key-caching) in the *AWS Key Management Service Developer Guide*.

### Services not supported by GetScopedCredentials

Scoped down credentials vended by `GetScopedCredentials` cannot be used with the following services. Calls made to these services may be denied.
- Amazon MemoryDB
- AWS Quick
- Amazon CloudSearch
- Amazon Neptune Database, on engine versions earlier than 1.2.0.0
- Amazon OpenSearch Service for the following engine and software versions:
  - Elasticsearch 7.9 through OpenSearch 3.7 on software release earlier than R20260929
  - Elasticsearch 6.2 through 7.8 on software release earlier than R20260720
  - All Elasticsearch versions below 6.2 on software release earlier than R20260626

### Example: Removing specific permissions using a deny list

A common use case for `GetScopedCredentials` is to keep most of the calling session's permissions while removing a few sensitive actions. This approach is called a deny list. For example, you might give an agent credentials that keep the developer's permissions, except terminating instances, deleting resources, or assuming other roles. Because a scope down policy can only reduce permissions, the resulting credentials never have more access than the calling session.

To create a deny list, use a scope down policy with an `Allow` statement that uses the `NotAction` element.

**Example scope down policy that uses Allow with NotAction**

```json
{
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "NotAction": [
                    "ec2:TerminateInstances",
                    "rds:DeleteDBInstance",
                    "s3:DeleteObject",
                    "sts:AssumeRole*"
                ],
                "Resource": "*"
            }
        ]
    }
```

When you pass this policy to `GetScopedCredentials`, the resulting credentials keep the calling session's permissions, except for the listed actions. The effective permissions are:

```
effective permissions = caller's existing permissions ∩ (all actions EXCEPT the excluded ones)
```

This policy has the same effect as an `Allow` statement for all actions combined with a `Deny` statement for the listed actions.

### Same-account resource-based policies

> [!NOTE]
> For scoped down credentials, the normal policy evaluation and every scope down policy must allow the request. A same-account resource-based policy that uses a wildcard principal, such as `"Principal": "*"`, or names the session principal directly can supply the permission during the normal policy evaluation even when no identity-based policy allows the action. However, the resource-based policy cannot satisfy or bypass a scope down policy. Every scope down policy must explicitly allow the requested action and resource.
> This differs from an `AssumeRole` session policy. Permissions granted by a same-account resource-based policy directly to the session principal are not limited by the session policy. For more information, see [Session policies vs Scope down policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_scope-down_vs-session).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getscopedcredentials.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getscopedcredentials.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: `sts:GetScopedCredentials` has no resource types in `references/iam-actions/sts.md`, so `"Resource": "*"` is required in its `Allow` and `Deny` statements; the other `Allow` example (scope down policy) is intentionally broad, so narrow `Action` and `Resource` before using it outside a sandbox account.
- The diagram of the recursive call and its overlapping permissions is not reproduced.

## Related

- [identities](./README.md)
- [Temporary security credentials in IAM](./id-credentials-temp.md)
- [Request temporary security credentials](./id-credentials-temp-request.md)
- [Permissions for AssumeRole, AssumeRoleWithSAML, and AssumeRoleWithWebIdentity](./id-credentials-temp-control-access-assumerole.md)
- [Monitor and control actions taken with assumed roles](./id-credentials-temp-control-access-monitor.md)
- [Permissions for GetFederationToken](./id-credentials-temp-control-access-getfederationtoken.md)
- [Permissions for GetSessionToken](./id-credentials-temp-control-access-getsessiontoken.md)
- [Disabling permissions for temporary security credentials](./id-credentials-temp-control-access-disable-perms.md)
- [Granting permissions to create temporary security credentials](./id-credentials-temp-control-access-enable-create.md)
- [Granting permissions to use identity-enhanced console sessions](./id-credentials-temp-control-access-sts-setcontext.md)
