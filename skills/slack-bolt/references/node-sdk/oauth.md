---
source: https://docs.slack.dev/tools/node-slack-sdk/oauth
---

# @slack/oauth: InstallProvider

Handles install URL generation, `state` verification and code exchange for apps installed in multiple workspaces or Enterprise Grid.

## Signature / Usage

```shell
npm install @slack/oauth
```

```javascript
const { InstallProvider } = require('@slack/oauth');

// initialize the installProvider
const installer = new InstallProvider({
  clientId: process.env.SLACK_CLIENT_ID,
  clientSecret: process.env.SLACK_CLIENT_SECRET,
  stateSecret: process.env.SLACK_STATE_SECRET,
});
```

Install page and redirect routes (Express):

```javascript
app.get('/slack/install', async (req, res) => {
  await installer.handleInstallPath(req, res, {
    scopes: ['chat:write'],
    userScopes: ['channels:read'],
    metadata: 'some_metadata',
  });
});
```

```javascript
app.get('/slack/oauth_redirect', (req, res) => {
  installer.handleCallback(req, res);
});
```

Gate the flow with hooks:

```javascript
    await installer.handleCallback(req, res, {
      beforeInstallation: async (opts, req, res) => {
        if (checkCookieForInstallElibility(req)) {
          // the user is allowed to install the app
          return true;
        } else {
          // user is not allowed to install! end the http response and return false
          // to stop the installation
          res.end();
          return false;
        }
      }
    });
```

## Options / Props

| Constructor option | Description |
| --- | --- |
| `clientId`, `clientSecret` | Required; from **Basic Information** |
| `stateSecret` | Signs and verifies `state`; not needed with a custom `stateStore` |
| `authVersion` | `'v1'` for classic apps (default flow is V2) |
| `renderHtmlForInstallPath` | `(url) => html` for a custom install page |
| `directInstall` | `true` for Direct Install URL in the Slack Marketplace |
| `installationStore` | Token persistence, see [installation store](./oauth-store.md) |
| `stateStore` | Custom `state` handling |
| `stateVerification` | `false` disables `state` checking |
| `logLevel`, `logger` | Same `LogLevel` and `Logger` interface as `WebClient` |

| Method or hook | Description |
| --- | --- |
| `handleInstallPath(req, res, options)` | Renders the "Add to Slack" page; options include `scopes`, `userScopes`, `metadata`, `teamId`, `redirectUri` |
| `generateInstallUrl(options)` | Returns the URL; `scopes` required |
| `handleCallback(req, res, options)` | Completes installation at the redirect URL |
| `beforeRedirection` | Hook before redirecting; return `true` to continue |
| `beforeInstallation` | Hook before installing; return `false` to stop |
| `success(installation, installOptions, req, res)` | Custom success response |
| `failure(error, installOptions, req, res)` | Custom failure response |

## Notes

- Set the redirect URL under **OAuth and Permissions** or pass `redirectUri`.
- By default success redirects to App Home (classic apps: last open workspace); failure shows an error page.
- `metadata` is visible to the user: put no secrets in it. Tampering is detected on return; use a custom state store to hide it.
- Org-wide installs started from an admin page send no `state`; disabling `stateVerification` allows them but removes the CSRF protection that is otherwise strongly recommended.
- Sign in with Slack is not supported; use [`@slack/web-api`](./web-api-modals-auth.md).

## Related

- [Installation store and state store](./oauth-store.md)
- [OAuth installation](https://docs.slack.dev/authentication/installing-with-oauth)
