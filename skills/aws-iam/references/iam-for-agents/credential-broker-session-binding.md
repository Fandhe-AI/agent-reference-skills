---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-session-binding.html
---

# Understand session binding

## Signature / Usage

> [!NOTE]
> This is prerelease documentation for a service in preview release. It is subject to change.

Session binding is a security step that is unique to the brokered authorization code grant. It confirms that the identity that completes the consent is the same identity that started the flow. This topic explains why the step exists and what your application must implement.

### Why session binding exists

In a browser-based OAuth flow, a browser starts the flow, and standard protections such as PKCE and the state parameter bind the authorization code to that browser. In the brokered flow, a server-side API call starts the flow instead of a browser. Because no initiating browser session exists at the broker, PKCE and the state parameter alone cannot bind the code to the consenting person.

Without an additional check, an attacker could start a flow, send the resulting authorization URL to a victim, and have the victim consent. The attacker would then receive a token that represents the victim. This is a confused-deputy attack, where a trusted component is tricked into acting for the wrong identity. For background on confused-deputy attacks, see [The confused deputy problem](https://docs.aws.amazon.com/IAM/latest/UserGuide/confused-deputy.html).

Session binding closes this gap. It reconciles the identity that started the flow with the identity that completes it. Credential Broker carries the identity that completes the flow in your application's own login session, through the redirect to your session binding URL. If the two identities do not match, Credential Broker denies the request and discards the token.

### What you must implement

To use the authorization code grant safely, implement a handler for your session binding URL. This handler receives the browser after the broker processes the identity provider's callback. In this handler, do the following:
- Require that the request runs behind your application's own authenticated login session, so that the request carries the same end-user identity that started the flow.
- Call `CompleteOAuthSessionBinding` with the session handle, over a session that carries that end-user identity.
- Validate the custom state value that you passed when you started the flow, to protect against cross-site request forgery.

Use only a session binding URL that is in the allowed list on the credential provider. Credential Broker rejects any other URL. For more information, see [Complete setup for the authorization code grant](https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-3lo.html#credential-broker-setup-3lo).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-3lo.html

```text
https://credentialbroker.<region>.api.aws/oauth2/callback/<poolId>/<providerId>
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-session-binding.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-session-binding.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-3lo.html (retrieved 2026-12-02): the authorization code grant (3LO) page, the grant that requires session binding; the text shows the broker callback URL.

## Related

- [iam-for-agents](./README.md)
- [Obtain a token with the token exchange grant](./credential-broker-obo.md)
- [Control access to AWS IAM Credential Broker](./credential-broker-permissions.md)
