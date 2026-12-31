---
source: https://docs.slack.dev/tools/bolt-js/concepts/authenticating-oauth
---

# OAuth installation

Bolt serves the install and redirect routes through `@slack/oauth`; you supply credentials, scopes and an installation store.

## Signature / Usage

```javascript
const app = new App({
  signingSecret: process.env.SLACK_SIGNING_SECRET,
  clientId: process.env.SLACK_CLIENT_ID,
  clientSecret: process.env.SLACK_CLIENT_SECRET,
  stateSecret: process.env.SLACK_STATE_SECRET,
  scopes: ['chat:write', 'commands'],
  installationStore: {
    storeInstallation: async (installation) => {
      if (installation.isEnterpriseInstall && installation.enterprise !== undefined) {
        return await database.set(installation.enterprise.id, installation);
      }
      if (installation.team !== undefined) {
        return await database.set(installation.team.id, installation);
      }
      throw new Error('Failed to save installation data to installationStore');
    },
    fetchInstallation: async (installQuery) => {
      if (installQuery.isEnterpriseInstall && installQuery.enterpriseId !== undefined) {
        return await database.get(installQuery.enterpriseId);
      }
      if (installQuery.teamId !== undefined) {
        return await database.get(installQuery.teamId);
      }
      throw new Error('Failed to fetch installation');
    },
    deleteInstallation: async (installQuery) => {
      if (installQuery.isEnterpriseInstall && installQuery.enterpriseId !== undefined) {
        return await database.delete(installQuery.enterpriseId);
      }
      if (installQuery.teamId !== undefined) {
        return await database.delete(installQuery.teamId);
      }
      throw new Error('Failed to delete installation');
    },
  },
});
```

Custom redirect URL (both values must agree):

```javascript
const app = new App({
  // ...
  redirectUri: 'https://example.com/slack/redirect',
  installerOptions: {
    redirectUriPath: '/slack/redirect',
  },
});
```

User scopes and direct install:

```javascript
const app = new App({
  // ...
  installerOptions: {
    userScopes: ['chat:write'],
    directInstall: true,
    installPath: '/slack/installations', // www.example.com/slack/installations
  },
});
```

## Options / Props

App options:

| Name | Type | Description |
| --- | --- | --- |
| `clientId` | `string` | From **Basic Information** |
| `clientSecret` | `string` | From **Basic Information** |
| `stateSecret` | `string` | Generates and verifies `state` |
| `scopes` | `string[]` | Bot scopes |
| `installationStore` | `InstallationStore` | Optional; strongly recommended in production |

`installerOptions`:

| Name | Default | Description |
| --- | --- | --- |
| `authVersion` | `v2` | `v1` is for classic apps |
| `directInstall` | `false` | Skip the install page and redirect to authorization |
| `installPath` | `/slack/install` | Start URL |
| `redirectUriPath` | `/slack/oauth_redirect` | Callback path |
| `metadata` | — | Static data carried between requests |
| `stateVerification` | `true` | Set `false` only for special internal cases |
| `userScopes` | `[]` | User token scopes |
| `callbackOptions` | built-in callbacks | `success` / `failure` pages |
| `stateStore` | `ClearStateStore` | Custom `generateStateParam` / `verifyStateParam` |
| `renderHtmlForInstallPath` | default button page | Custom install page HTML |

## Notes

- `FileInstallationStore` (from `@slack/bolt`) is for development only.
- `fetchInstallation` results surface as `context.botToken` and, when user scopes were granted, `context.userToken`.
- `installQuery` holds `userId`, `isEnterpriseInstall`, `teamId`, `enterpriseId`, `conversationId`.
- The `installation` object holds `team`, `enterprise`, `user`, `tokenType`, `isEnterpriseInstall`, `appId`, `authVersion`, `bot`. `tokenType` stays `"bot"` when bot scopes are requested.
- Org-wide installs need Bolt 3.0.0+ and **Org Level Apps** enabled. They arrive with `isEnterpriseInstall: true` and `team: undefined`.
- Installing an org-wide app from admin pages sends no `state`; that case needs `stateVerification: false`. It removes CSRF protection from the install flow and is not recommended otherwise.
- Custom receivers get no OAuth support; use `@slack/oauth` directly.
- Extra scopes need a new install URL: instantiate `ExpressReceiver` as `receiver` and call `receiver.installer.generateInstallUrl()`. That call only returns a URL: it does not set the browser cookie that the callback compares with `state` by default ([SDK source](https://github.com/slackapi/node-slack-sdk/blob/main/packages/oauth/src/install-provider.ts)), so set that cookie in your own route or send users through the built-in install path.
- Sign in with Slack is not built in; use `@slack/web-api` (OpenID Connect).
- One source example passes `stateVerification: 'true'` as a string although the option is a boolean.

## Related

- [Authorization](./authorization.md)
- [Custom routes](./custom-routes.md)
- [OAuth errors](https://docs.slack.dev/authentication/installing-with-oauth)
