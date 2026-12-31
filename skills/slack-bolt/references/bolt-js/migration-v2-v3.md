---
source:
  - https://docs.slack.dev/tools/bolt-js/migration/migration-v2
  - https://docs.slack.dev/tools/bolt-js/migration/migration-v3
---

# Migrating to v2 and v3

Upgrade notes for apps still on `@slack/bolt` 1.x or 2.x.

## Signature / Usage

v2: listeners and middleware become `async`.

```javascript
app.action('some-action-id', async ({ action, ack, say }) => {
  await ack();
  await say('hello world');
});
```

v3: one installation store handles org installs.

```javascript
installationStore: {
    storeInstallation: async (installation) => {
      if (installation.isEnterpriseInstall && installation.enterprise !== undefined) {
        // support for org wide app installation
        return await database.set(installation.enterprise.id, installation);
      }
      if (installation.team !== undefined) {
        // single team app installation
        return await database.set(installation.team.id, installation);
      }
      throw new Error('Failed saving installation data to installationStore');
    },
    fetchInstallation: async (installQuery) => {
      // replace database.get so it fetches from your database
      if (installQuery.isEnterpriseInstall && installQuery.enterpriseId !== undefined) {
        // org wide app installation lookup
        return await database.get(installQuery.enterpriseId);
      }
      if (installQuery.teamId !== undefined) {
        // single team app installation lookup
        return await database.get(installQuery.teamId);
      }
      throw new Error('Failed fetching installation');
    },
  },
```

## Options / Props

| Version | Change |
| --- | --- |
| v2 | `await` `ack()`, `say()`, `respond()` and `next()`; post-processing goes after `await next()` |
| v2 | Message shortcuts use `shortcut()`, not `action()` |
| v2 | A missed 3-second `ack` is logged, not thrown; several listener errors become `ErrorCode.MultipleListenerError` with `originals` |
| v2 | TypeScript 3.7+ |
| v3 | `fetchOrgInstallation` / `storeOrgInstallation` removed |
| v3 | `orgAuthorize` removed; `authorize` gets `isEnterpriseInstall` |
| v3 | `HTTPReceiver` replaces `ExpressReceiver` as default |
| v3 | Node 12.13.0+, npm 6.12.0+, TypeScript 4.1+ |

## Notes

- End of life: 1.x on April 30, 2021; 2.x on May 31, 2021.
- The v3 guide recommends `ExpressReceiver` for custom routes; since v3.7.0 `customRoutes` also works.

## Related

- [Migrating to v4](./migration-v4.md)
- [Custom routes](./custom-routes.md)
