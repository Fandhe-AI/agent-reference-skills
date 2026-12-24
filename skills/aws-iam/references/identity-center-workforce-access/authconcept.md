---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html
---

# Understanding authentication sessions in IAM Identity Center

## Signature / Usage

When a user signs in to the [AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/userguide/using-the-portal.html), IAM Identity Center creates an authentication session that represents the user’s verified identity.

Once authenticated, the user can access all their assigned AWS accounts, [AWS managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html), and [customer managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps.html) that administrators have granted them permission to use, without additional sign ins.

### Types of authentication sessions

#### User interactive sessions

After a user signs in to the AWS access portal, IAM Identity Center creates a user interactive session. This session represents the user's authenticated state within IAM Identity Center and serves as the foundation for creating other session types. User interactive sessions can last for the duration configured in IAM Identity Center, which can be up to 90 days.

User interactive sessions are the primary authentication mechanism. They end when the user signs out or when an administrator ends their session. The duration of these sessions should be carefully configured based on your organization's security requirements.

For information about configuring user interactive session duration, see [Configure the session duration in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-user-session.html).

#### Application sessions

Application sessions are the authenticated connections between users and AWS managed applications (such as Kiro or AWS Quick) that IAM Identity Center establishes through single sign-on.

By default, application sessions have a one hour lifetime, but they're automatically refreshed as long as the underlying user interactive session remains valid. This refresh mechanism provides a seamless experience for users while maintaining security controls. When a user interactive session ends, either through user sign-out or administrator action, the application sessions will end at their next refresh attempt, typically within 30 minutes.

If you use [account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html) for access to AWS accounts, its user portal is available as the AWS account access application in the AWS access portal. The session of the AWS account access application is managed by IAM Identity Center as an application session.

#### User background sessions

User background sessions are extended-duration sessions for jobs that run for hours or days without the user remaining signed in. The following AWS services support user background sessions:
- Amazon SageMaker Studio. See [User background sessions](https://docs.aws.amazon.com/sagemaker/latest/dg/trustedidentitypropagation-user-background-sessions.html) in the *Amazon SageMaker AI Developer Guide*.
- Amazon EMR. See [User background sessions](https://docs.aws.amazon.com/emr/latest/ManagementGuide/user-background-sessions.html) in the *Amazon EMR Management Guide*, and [User background sessions](https://docs.aws.amazon.com/emr/latest/EMR-Serverless-UserGuide/security-iam-service-trusted-prop-user-background.html) in the *Amazon EMR Serverless User Guide*.
- AWS Glue. See [User background sessions for AWS Glue ETL](https://docs.aws.amazon.com/glue/latest/dg/user-background-sessions.html) in the *AWS Glue Developer Guide*.
- AWS Transform. See [AWS Transform connectors](https://docs.aws.amazon.com/transform/latest/userguide/transform-user-connectors.html) in the *AWS Transform User Guide*.
- Amazon Managed Workflows for Apache Airflow Serverless (Amazon MWAA Serverless). See [Trusted identity propagation with Amazon MWAA Serverless](https://docs.aws.amazon.com/mwaa/latest/mwaa-serverless-userguide/security-iam-trusted-identity-propagation.html) in the *Amazon MWAA Serverless User Guide*.

A job that runs as a user background session acts on the user's behalf for the configured user background session duration, up to 90 days. Your IAM Identity Center instance must be available in the AWS Region where the job runs.

When you end the user's session, or disable or delete the user, the job can't start new IAM role sessions with the user's identity context. Existing IAM role sessions that the job already started continue until they expire, within 12 hours or less. Duration depends on the IAM role session expiry duration. For details, see [What happens to user access when you end a session](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html#session-behavior-tables).

For information about configuring user background session duration, see [User background sessions](https://docs.aws.amazon.com/singlesignon/latest/userguide/user-background-sessions.html).

#### Kiro sessions

You can extend Kiro sessions to allow developers using Kiro in IDEs to maintain authentication for up to 90 days. This feature reduces login interruptions while you work on code.

These sessions are independent of other session types and don't affect user interactive sessions or other AWS managed applications. Depending on when you enabled IAM Identity Center, this feature might be enabled by default.

For information about configuring extended Kiro sessions, see [Extended sessions for Kiro](https://docs.aws.amazon.com/singlesignon/latest/userguide/90-day-extended-session-duration.html).

#### IAM role sessions

**Permission set-based IAM role sessions**

IAM Identity Center creates a different type of session when users access the AWS Management Console or AWS CLI. In these cases, IAM Identity Center uses the sign-in session to obtain an IAM session by assuming an IAM role specified in the user's permission set.

**Account access manager-created IAM role sessions**

If you use account access manager for access to AWS accounts, account access manager assumes assigned IAM roles and thus initiates IAM role sessions.

> [!IMPORTANT]
> Unlike application sessions, IAM role sessions operate independently once established. They persist for the duration configured in the permission set (or IAM role when using account access manager), which can be up to 12 hours, regardless of the status of the original sign-in session. This behavior ensures that long-running CLI operations or console sessions aren't unexpectedly ended.

### Ways to end user sessions in IAM Identity Center

#### User-initiated

When a user signs out of the AWS access portal, the sign-in session ends, preventing the user from accessing any new resources.

Existing application sessions, however, don't end instantly. Instead, they will end within approximately 30 minutes, when they attempt their next refresh and find the sign-in session is no longer valid. Existing IAM role sessions continue until they expire based on the permission set configuration (or IAM role configuration when using account access manager), which could be up to 12 hours later.

#### Administrator-initiated

 Anyone with IAM Identity Center administrative permissions in your organization, typically IT administrators or security teams, can [end a user's session](https://docs.aws.amazon.com/singlesignon/latest/userguide/end-active-sessions.html). This action works the same way as if users signed out themselves, allowing administrators to require users to sign in again when needed. This capability is useful when security policies change or when suspicious activity is detected.

When an IAM Identity Center administrator [deletes a user](https://docs.aws.amazon.com/singlesignon/latest/userguide/deleteusers.html) or [disables a user’s access](https://docs.aws.amazon.com/singlesignon/latest/userguide/disableuser.html), the user loses access to the AWS access portal and is prevented from signing back in to start a new application or IAM role session. The user will lose access to existing application sessions within 30 minutes. Any existing IAM role sessions will continue based on the session duration configured in the IAM Identity Center permission set (or IAM role when using account access manager). The maximum session duration can be 12 hours.

### What happens to user access when you end a session

This reference provides detailed information about how IAM Identity Center sessions behave when administrative actions are taken. The tables in this section show the duration and effects of user management actions and permission changes on access to the AWS access portal, applications, and AWS account sessions.

### Single logout

IAM Identity Center doesn't support SAML Single Logout (a protocol that automatically signs users out of all connected applications when they sign out of one) initiated by an identity provider that acts as your [identity source](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source.html). Additionally, it doesn't send SAML Single Logout to [SAML 2.0 applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html) that use IAM Identity Center as an identity provider.

### Best practices for session management

Effective session management requires thoughtful configuration and monitoring. Organizations should configure session durations appropriate to their security requirements, generally using shorter durations for sensitive applications and environments.

Implementing processes to end sessions when users change roles or leave the organization is essential for maintaining security boundaries. Regular review of active sessions should be incorporated into security monitoring practices to detect anomalous behavior that might indicate security issues, such as unusual access patterns, unexpected login times or locations, or access to resources outside normal job functions.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept-revoke-access.html

```json
{
    "Version":"2012-10-17",
    "Statement" : [
        {
            "Effect": "Deny",
            "Action": "*",
            "Resource": "*",
            "Condition": {
                 "StringLike": {
                    "aws:UserId": "*:{{deleteduser@domain.com}}"
                }
            }
        }
    ]
}
```

## Options / Props

### User management

This table summarizes how user management changes affect access to AWS resources, application sessions, and AWS account sessions.

| Action | User loses IAM Identity Center access | User can't create new application sessions | User can't access existing application sessions | User loses access to existing AWS account sessions |
| --- | --- | --- | --- | --- |
| User's access disabled | Effective immediately | Effective immediately | Within 30 minutes | Within 12 hours or less. Duration depends on IAM role session expiry duration configured for the permission set (or IAM role when using account access manager). |
| User deleted | Effective immediately | Effective immediately | Within 30 minutes | Within 12 hours or less. Duration depends on IAM role session expiry duration configured for the permission set (or IAM role when using account access manager). |
| User session revoked | User must sign in again to regain access | Effective immediately | Within 30 minutes | Within 12 hours or less. Duration depends on IAM role session expiry duration configured for the permission set (or IAM role when using account access manager). |
| User signs out | User must sign in again to regain access | Effective immediately | Within 30 minutes | Within 12 hours or less. Duration depends on IAM role session expiry duration configured for the permission set (or IAM role when using account access manager). |

### Group membership

This table summarizes how changes to user permissions and group memberships affect access to AWS resources, application sessions, and AWS account sessions.

| Action | User loses IAM Identity Center access  | User can't create new application sessions | User can't access existing application sessions | User loses access to existing AWS account sessions |
| --- | --- | --- | --- | --- |
| Application or AWS account access removed from user | No - User can continue accessing IAM Identity Center | Effective immediately | Within 30 minutes | Within 12 hours or less. Duration depends on IAM role session expiry duration configured for the permission set (or IAM role when using account access manager). |
| User removed from group that had an assigned application or AWS account | No - User can continue accessing IAM Identity Center | Effective immediately | Within 30 minutes | Within 12 hours or less. Duration depends on IAM role session expiry duration configured for the permission set (or IAM role when using account access manager). |
| Application or AWS account access removed from group | No - User can continue accessing IAM Identity Center | Effective immediately | Within 30 minutes | Within 12 hours or less. Duration depends on IAM role session expiry duration configured for the permission set (or IAM role when using account access manager). |

> [!NOTE]
> The AWS access portal and AWS CLI will reflect updated user permissions immediately after you add or remove a user from that group. If you use an external identity provider, changes take effect after your provider syncs the update to IAM Identity Center.

**Understanding timing differences**
- **Effective immediately** – IAM Identity Center evaluates group membership and permission changes in real time. The next time a user attempts to create a new session, the change is enforced.
- **Within 30 minutes** – Existing application sessions end at their next refresh attempt, typically within 30 minutes.
- **Within 12 hours or less** – IAM role sessions operate independently and only end when their configured duration expires. For jobs that run as a user background session, existing IAM role sessions also continue until they expire, but the job can't start new IAM role sessions with the user's identity context.

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept-revoke-access.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; disabled or deleted users' IAM role sessions can last up to 12 hours, and the borrowed SCP shows how to deny such a user immediately.
- Caution: the SCP is a `Deny` statement with `"Action": "*"` and `"Resource": "*"` whose scope is set only by its `Condition` on one user; it is an intentionally broad official example, so replace the `{{...}}` placeholder with the target user and check the identities it applies to before real use.

## Related

- [identity-center-workforce-access](./README.md)
- [User background sessions](./user-background-sessions.md)
- [View and end active sessions for your workforce users](./end-active-sessions.md)
- [Disable user access to AWS accounts and applications in IAM Identity Center](./disableuser.md)
