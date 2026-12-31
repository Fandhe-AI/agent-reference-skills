---
source:
  - https://docs.slack.dev/tools/bolt-js/concepts/authorization
  - https://docs.slack.dev/tools/bolt-js/concepts/token-rotation
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/AuthorizeSourceData
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/AuthorizeResult
---

# Authorization and token rotation

Authorization picks the credentials used for each incoming request: a fixed `token` for one workspace, or an `authorize` function for several.

## Signature / Usage

Adapted (not in the official docs): the two samples are reordered so `authorizeFn` exists before `App` reads it.

```javascript
const authorizeFn = async ({ teamId, enterpriseId }) => {
  // Fetch team info from database
  for (const team of installations) {
    // Check for matching teamId and enterpriseId in the installations array
    if (team.teamId === teamId && team.enterpriseId === enterpriseId) {
      // This is a match. Use these installation credentials.
      return {
        // You could also set userToken instead
        botToken: team.botToken,
        botId: team.botId,
        botUserId: team.botUserId,
      };
    }
  }

  throw new Error('No matching authorizations');
};
```

```javascript
const app = new App({ authorize: authorizeFn, signingSecret: process.env.SLACK_SIGNING_SECRET });
```

Rotating on your own schedule with `@slack/oauth` (excerpt: also pass your `installationStore` to `InstallProvider`):

Adapted (not in the official docs): the query forwards `isEnterpriseInstall`.

```js
import { InstallProvider } from '@slack/oauth';

const installer = new InstallProvider({
  clientId: process.env.SLACK_CLIENT_ID,
  clientSecret: process.env.SLACK_CLIENT_SECRET,
  stateSecret: process.env.SLACK_STATE_SECRET,
});

async function rotateTokenBeforeUsing(query) {
  return await installer.authorize({
    enterpriseId: query.enterpriseId,
    teamId: query.teamId,
    isEnterpriseInstall: query.isEnterpriseInstall,
    // User tokens can also be rotated if needed
    // userId: query.userId,
  });
}
```

## Options / Props

| Source field (`AuthorizeSourceData`) | Type |
| --- | --- |
| `teamId` | `string` (may be `undefined` for enterprise installs) |
| `enterpriseId` | `string` (may be `undefined` for non-enterprise installs) |
| `userId`, `conversationId` | `string`, optional |
| `isEnterpriseInstall` | `boolean` |

| Result field (`AuthorizeResult`) | Description |
| --- | --- |
| `botToken`, `userToken` | Provide at least one; `botToken` wins if both |
| `botId` | Needed to ignore the app's own messages |
| `botUserId` | Bot user ID |
| `teamId`, `enterpriseId`, `userId` | Optional |
| other keys | Added to `context` |

## Notes

- Built-in OAuth supplies `authorize` for you.
- Without a token in the result, helpers such as `say()` cannot work.
- The authorization page says `teamId` is always available, while the `AuthorizeSourceData` type allows `undefined` for enterprise installs.
- Token rotation (v3.5.0+): access tokens expire and a long-lived refresh token renews them. Built-in OAuth rotates automatically as events arrive; a manual rotation also needs an installation store.
- Corrected from the official docs: the rotation sample omitted `isEnterpriseInstall`, which the installation query needs to pick org-wide installs.
- Corrected from the official docs: `authorizeFn` is declared before the `App` that uses it; the source order throws at runtime.

## Related

- [OAuth](./authenticating-oauth.md)
- [Token rotation](https://docs.slack.dev/authentication/using-token-rotation)
