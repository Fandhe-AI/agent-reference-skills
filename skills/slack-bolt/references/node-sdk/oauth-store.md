---
source: https://docs.slack.dev/tools/node-slack-sdk/oauth
---

# OAuth installation and state stores

Pluggable persistence for tokens (`installationStore`) and the OAuth `state` value (`stateStore`).

## Signature / Usage

An `installationStore` has `storeInstallation`, `fetchInstallation` and `deleteInstallation`, passed to `InstallProvider` (excerpt: one property of that object; `myDB` is your database client, defined elsewhere):

```javascript
    fetchInstallation: async (installQuery) => {
      // replace myDB.get with your own database or OEM getter
      if (installQuery.isEnterpriseInstall && installQuery.enterpriseId !== undefined) {
        // org wide app installation lookup
        return await myDB.get(installQuery.enterpriseId);
      }
      if (installQuery.teamId !== undefined) {
        // single team app installation lookup
        return await myDB.get(installQuery.teamId);
      }
      throw new Error('Failed fetching installation');
    },
```

Saving (excerpt: the body of `storeInstallation`; `installation` is its argument):

```javascript
      if (installation.isEnterpriseInstall) {
        // support for org wide app installation
        return myDB.set(installation.enterprise.id, installation);
      } else {
        // single team app installation
        return myDB.set(installation.team.id, installation);
      }
```

Read back the full stored record (excerpt: `installer` is an `InstallProvider` created elsewhere):

```javascript
const result = await installer.installationStore.fetchInstallation({teamId:'my-team-ID', enterpriseId:'my-enterprise-ID'});
```

## Options / Props

| Store | Description |
| --- | --- |
| `MemoryInstallationStore` | Default; tokens are lost on restart, not for production |
| `FileInstallationStore` | Development only; options `baseDir`, `clientId`, `historicalDataEnabled` |
| `FileStateStore` | Development only |
| `ClearStateStore` | Default state store; no storage, signs the options into `state` with `stateSecret` |
| Custom `stateStore` | `generateStateParam(installUrlOptions, date)` returns the state string; `verifyStateParam(date, state)` returns the options |

| `installQuery` field | Type |
| --- | --- |
| `teamId`, `enterpriseId`, `userId`, `conversationId` | `string` |
| `isEnterpriseInstall` | `boolean` |

## Notes

- `installer.authorize(installQuery)` returns only a subset (`botToken`, `userToken`, `botId`, `botUserId`, `teamId`, `enterpriseId`).
- Supply your own `installationStore` in production.
- Source issues: the sample `verifyStateParam` looks up `randomState` although its argument is `state`; the `authorize` sample does not await the result.

## Related

- [InstallProvider](./oauth.md)
