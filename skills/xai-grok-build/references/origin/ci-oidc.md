---
source: https://docs.grok.com/build/agents-window/origin/ci/oidc
---

# Cloud credentials with OIDC

A job can trade a signed identity token for short-lived cloud credentials instead of storing keys.

## Signature / Usage

### Audiences and pull requests

A job can request a token for any audience, such as `sts.amazonaws.com`.
Origin refuses an audience on a Grok Build domain, such as `api.cursor.com`.

Tokens are minted for branch pushes. Pull-request runs don't get them, since
anyone who can push a branch can open a pull request that edits the job.

### Request a token in a job

For AWS, set the role the job assumes:

```typescript
deploy: {
  oidc: {
    audience: "sts.amazonaws.com",
    aws: { roleArn: "arn:aws:iam::123456789012:role/web-deploy", sessionTags: true },
  },
  steps: ["./scripts/publish-assets.sh"],
},
```

The token is written to `/run/origin/oidc/token`, and with `aws` set the job
also gets `AWS_ROLE_ARN`, `AWS_WEB_IDENTITY_TOKEN_FILE`, and
`AWS_ROLE_SESSION_NAME`, so the AWS CLI and SDKs assume the role with no
further setup. Each token lasts at most 15 minutes, and Origin rewrites the
file every 5 minutes while the job runs, so read it when you need it, not
once at the start. For another audience, such as Vault beside AWS, add
`tokens: { vault: { audience: "vault" } }`, which writes
`/run/origin/oidc/vault`. A job may request up to 8 extra tokens. A job that sets `oidc` is never cached,
and its own id, without the config directory prefix, may not contain `.` or `/`.

The token's issuer is `https://api.cursor.com`, and its `sub` pins the
repository, the event, and the job:

- a branch push: `repo:<repository_id>:ref:refs/heads/main:job:deploy`

`<repository_id>` is the `r_...` id that
`origin repo view <owner>/<name> --json repoUuid` prints. The job part is the
full job id, such as `apps/web.deploy` for a nested config, and any `:` inside
a part is written as `%3A`. The token also carries `repository`
(`owner/name`), `repository_id`, `event`, `ref`, `sha`, `job`, and
`config_path` claims.

## Options / Props

### Set up the AWS role

In IAM, add an OpenID Connect identity provider with the provider URL
`https://api.cursor.com` and the audience `sts.amazonaws.com`. Then give the
role a trust policy that names that provider and matches the exact `sub` of
the job allowed to assume it:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Federated": "arn:aws:iam::123456789012:oidc-provider/api.cursor.com"
      },
      "Action": ["sts:AssumeRoleWithWebIdentity", "sts:TagSession"],
      "Condition": {
        "StringEquals": {
          "api.cursor.com:aud": "sts.amazonaws.com",
          "api.cursor.com:sub": "repo:r_01m7k2x9q4e8p3v6t5w0abcdef:ref:refs/heads/main:job:deploy"
        }
      }
    }
  ]
}
```

Always match `sub`. Cloud Agents' identity tokens come from the same issuer,
so a policy that checks only `aud` trusts tokens that aren't from your
repository's CI. To let every job on `main` assume the role, use
`StringLike` with `repo:<repository_id>:ref:refs/heads/main:job:*`.

`sessionTags: true` copies `repository_id`, `repository`, `event`, `ref`, and
`job` into AWS session tags, which a permissions policy can match with
`aws:PrincipalTag`. The trust policy must then allow `sts:TagSession`, as the
one above does. Without `sessionTags`, you can drop that action.

## Notes

- Source: https://docs.grok.com/build/agents-window/origin/ci/oidc (retrieved 2026-12-23)

## Related

- [origin index](./README.md)
