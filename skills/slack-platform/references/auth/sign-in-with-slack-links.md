---
source:
  - https://docs.slack.dev/authentication/sign-in-with-slack/setting-up-sign-in-with-slack-links
  - https://docs.slack.dev/authentication/sign-in-with-slack/using-auth0-for-sign-in-with-slack-links
---

# Sign in with Slack links

Paid feature that sends you a user's Slack identity (OIDC) when they click your link in Slack, even without the app being installed. Ask partnersupport@slack-corp.com for access.

## Signature / Usage

On click, Slack calls your login initiation endpoint with `iss=https://slack.com` and `login_hint` (a JWT). Start an OIDC request including that hint:

```
  GET /siws/authorize?
    response_type=id_token
    &client_id=6371490080.1055357699042
    &redirect_uri=https%3A%2F%2Fid.test.net%2Fsiws%2Fauth
    &scope=openid%20email%20profile
    &login_hint=T5J4Q04QG-W1H5Z2EHE-bjzess81jq7ehbvq6ewta90pllihsqor
    &response_mode=form_post
    &state=af0ifjsldkj
    &nonce=n-0S6_WzA2Mj HTTP/1.1
  Host: slack.com
```

- Slack skips user consent; a `login_hint` that matches no stored link click makes the request fail.
- Your endpoint receives a POST with `id_token`, `expires_in` (300) and `state`.
- Before logging anyone in or redirecting, validate the `id_token` with an OIDC library: signature (against Slack's JWKS), `iss`, `aud`, `exp` and `nonce`. Also check `state`. Reject the request if any check fails.
- The claim `https://slack.com/target_uri` holds the clicked URL; redirect there.

Report every OIDC identity exchange (link clicks and social login) to `links.accountLinkedResult`:

Adapted (not in the official docs): the trailing comma that made the JSON body invalid is removed.

```bash
curl -X POST \
      https://slack.com/api/links.accountLinkedResult \
      -H 'Authorization: Bearer xoxp-....' \
      -H 'Content-Type: application/json;charset=utf-8' \
      -d '{
            "team_id":"T123ABC456",
            "user_id":"U123ABC456",
            "result": "NEW_ACCOUNT_CREATED",
            "source": "IDENTITY_LINKS"
     }'
```

## Options / Props

| `result` value | Meaning |
| --- | --- |
| `NEW_ACCOUNT_CREATED` | New account created, linked and logged in |
| `UNLINKED_ACCOUNT_LINKED` | Existing account linked for the first time |
| `LINKED_ACCOUNT_LOGGED_IN` | Already-linked account logged in |
| `IGNORED_DUE_TO_EXISTING_SESSION` | Session existed; nothing done |
| `ERROR_DETECTED` | Any detectable failure from Slack or your service |

| Field | Values |
| --- | --- |
| `source` | `SOCIAL_LOGIN`, `IDENTITY_LINKS` |
| `user_id`, `team_id` | The IDs returned during OIDC |

| `apps.links.toggle` argument (POST) | Description |
| --- | --- |
| `token` | App-level token with [`app_configurations:write`](https://docs.slack.dev/reference/scopes/app_configurations.write); may be sent as Bearer |
| `status` | `enable` or `disable` (kill switch for the feature) |

| Error | Action |
| --- | --- |
| `invalid_app_icon`, `invalid_app_icon_background`, `invalid_app_privacy_link`, `invalid_app_tos` | Check the app setup below |
| `uri_not_handled_by_app` | Contact Slack |

## Notes

### Setup

- Prerequisites: granular-permission app, OIDC Sign in with Slack implemented, legacy `identity.*` migrated, and (Auth0 guide) automatic provisioning and account linking.
- Give Slack: a test domain (not your production domain), the dev `app_id`, the app's team name or ID, test teams, and the dev destination URL.
- User scopes `openid`, `email`, `profile`; enable public distribution (no need to actually distribute); add background color and icon, privacy URL, and a ToS URL (**Submit to Slack Marketplace** > Security & Compliance > General).
- Domain verification: request enablement from partnersupport, add the domain under **Settings** > **Domain Verification**, then confirm with partnersupport.
- Auth0 (or any OIDC client): add a redirect URL (e.g. `https://slacktest.us.auth0.com/login/callback`), create an OpenID Connect enterprise connection with issuer `https://slack.com/.well-known/openid-configuration`; Front and Back Channel work (Back Channel needs the client secret). Front Channel: Chrome does not send cookies on the `form_post` by default (SameSite). If the token endpoint is blank, enter `https://slack.com/api/openid.connect.token`.

### Behaviour

- Entry points: clicking a link in Slack (identity arrives in the URL), or pasting your domain's link in the composer and activating the unfurl preview.
- Declining redirects to the clicked link; after three declines the prompt stops. **Skip** also redirects.
- A link-flow `login_hint` JWT is signed `RS256`; verify it before reading any claim. Its `sub` can be an email, and the Slack ID is in `https://slack.com/user_id`.
- Store at least `email`, `sub` or `user_id`, `name` and `access_token`; the token unlocks some pre-install features.
- If no modal and no error appear, the user may have declined; reset the choice through Slack's connected-account preferences.

### Source defects

- The Auth0 guide asks to add `identity.*` scopes although the prerequisites of this feature require migrating away from them.
- It names `/openid/connect/authorize` but its sample uses `/siws/authorize` with `response_type=id_token`, while the discovery document lists only `code`.
- Corrected from the official docs: the source's `links.accountLinkedResult` curl body has a trailing comma, so it is not valid JSON.
- Corrected from the official docs: the source words signature verification as a recommendation; an unverified token must not be trusted, since it arrives through the user's browser.

## Related

- [Sign in with Slack](./sign-in-with-slack.md)
