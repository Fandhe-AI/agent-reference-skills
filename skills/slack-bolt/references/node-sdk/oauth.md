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

Install page and redirect routes (excerpt: `app` is an Express application created elsewhere):

Adapted (not in the official docs): the install options are passed as the fourth argument.

```javascript
app.get('/slack/install', async (req, res) => {
  await installer.handleInstallPath(req, res, {}, {
    scopes: ['chat:write'],
    userScopes: ['channels:read'],
    metadata: 'some_metadata',
  });
});
```

Adapted (not in the official docs): the callback is awaited.

```javascript
app.get('/slack/oauth_redirect', async (req, res) => {
  await installer.handleCallback(req, res);
});
```

Gate the flow with hooks (excerpt: `installer`, `req`, `res` and `checkCookieForInstallElibility` are defined elsewhere):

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
| `logLevel`, `logger` | Same `LogLevel` and `Logger` interface as `WebClient`, including `getLevel()` |
| `installUrlOptions` | Default install options (`scopes` and others) for `handleInstallPath` |

| Method or hook | Description |
| --- | --- |
| `handleInstallPath(req, res, pathOptions, installOptions)` | Renders the "Add to Slack" page; `pathOptions` holds hooks such as `beforeRedirection`, `installOptions` holds `scopes`, `userScopes`, `metadata`, `teamId`, `redirectUri` |
| `generateInstallUrl(options)` | Returns the URL only and sets no state cookie; `scopes` required |
| `handleCallback(req, res, options)` | Completes installation at the redirect URL |
| `beforeRedirection` | Hook before redirecting; return `true` to continue |
| `beforeInstallation` | Hook before installing; return `false` to stop |
| `success(installation, installOptions, req, res)` | Custom success response |
| `failure(error, installOptions, req, res)` | Custom failure response |

## Notes

- Corrected from the official docs: the source calls `handleCallback()` without `await`, so a rejected promise would go unhandled.
- Set the redirect URL under **OAuth and Permissions** or set `redirectUri` in the install options.
- By default success redirects to App Home (classic apps: last open workspace); failure shows an error page.
- `metadata` is visible to the user: put no secrets in it. Tampering is detected on return; use a custom state store to hide it.
- Org-wide installs started from an admin page send no `state`; disabling `stateVerification` allows them but removes the CSRF protection that is otherwise strongly recommended.
- Sign in with Slack is not supported; use [`@slack/web-api`](./web-api-modals-auth.md).
- Corrected from the official docs: the source passes `scopes` as the third argument of `handleInstallPath()`, but the [SDK source](https://github.com/slackapi/node-slack-sdk/blob/main/packages/oauth/src/install-provider.ts) takes install options fourth (or from `installUrlOptions`) and throws `GenerateInstallUrlError` when it has neither.
- Corrected from the official docs: by default `handleCallback()` compares `state` with a browser cookie that `generateInstallUrl()` never sets ([SDK source](https://github.com/slackapi/node-slack-sdk/blob/main/packages/oauth/src/install-provider.ts)), so a link built that way fails verification; prefer `handleInstallPath()`.

## Related

- [Installation store and state store](./oauth-store.md)
- [OAuth installation](https://docs.slack.dev/authentication/installing-with-oauth)
