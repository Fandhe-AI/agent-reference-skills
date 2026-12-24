---
source: https://firebase.google.com/docs/remote-config/automate-rc
---

# Remote Config commands

Read and roll back templates, and manage experiments and rollouts with the Firebase CLI.

## Signature / Usage

### Read

```bash
firebase remoteconfig:versions:list --limit 5
```

```bash
firebase remoteconfig:get
```

```bash
firebase remoteconfig:get -v 12 -o remote_config_v12.json
```

```bash
firebase remoteconfig:experiments:list
```

```bash
firebase remoteconfig:experiments:get exp_promo_discount_2026
```

```bash
firebase remoteconfig:rollouts:list
```

```bash
firebase remoteconfig:rollouts:get rollout_new_checkout_flow
```

### Change

Publish an older version again. This reaches all apps immediately:

```bash
firebase remoteconfig:rollback -v VERSION_NUMBER
```

Delete for good:

```bash
firebase remoteconfig:experiments:delete EXPERIMENT_ID
```

```bash
firebase remoteconfig:rollouts:delete ROLLOUT_ID
```

## Notes

- Without `-v`, `rollback` uses the version before the current one.
- Rolling back can stop running experiments and rollouts that the older version does not contain.
- `rollback` and the delete commands ask for confirmation. `rollback --force` skips it.
- Save the current template with `remoteconfig:get -o` before a change.
- The commands were compared with the `firebase-tools` 16.0.1 source but not run.
- Source: https://firebase.google.com/docs/remote-config/automate-rc (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Automate Remote Config](../references/remote-config/automate-rc.md)
- [Update a template safely](../samples/remote-config-safe-update.md)
