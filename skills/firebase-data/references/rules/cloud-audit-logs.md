---
source: https://firebase.google.com/docs/rules/cloud-audit-logs
---

# Cloud Audit Logs for Security Rules

Firebase Security Rules writes audit logs for calls to its management API. They record who changed or read rulesets and releases, not individual client requests.

## Signature / Usage

Query in the Logs Explorer:

```text
protoPayload.serviceName="firebaserules.googleapis.com"
```

One method:

```text
protoPayload.methodName="google.firebase.rules.v1.FirebaseRulesService.CreateRelease"
```

## Options / Props

All method names start with `google.firebase.rules.v1.FirebaseRulesService.`.

| Method | Log type | Permission |
| --- | --- | --- |
| `CreateRelease` | Admin Activity | `firebaserules.releases.create` (`ADMIN_WRITE`) |
| `CreateRuleset` | Admin Activity | `firebaserules.rulesets.create` (`ADMIN_WRITE`) |
| `DeleteRelease` | Admin Activity | `firebaserules.releases.delete` (`ADMIN_WRITE`) |
| `DeleteRuleset` | Admin Activity | `firebaserules.rulesets.delete` (`ADMIN_WRITE`) |
| `UpdateRelease` | Admin Activity | `firebaserules.releases.update` (`ADMIN_WRITE`) |
| `GetRelease` | Data Access | `firebaserules.releases.get` (`ADMIN_READ`) |
| `GetRuleset` | Data Access | `firebaserules.rulesets.get` (`ADMIN_READ`) |
| `ListReleases` | Data Access | `firebaserules.releases.list` (`ADMIN_READ`) |
| `ListRulesets` | Data Access | `firebaserules.rulesets.list` (`ADMIN_READ`) |
| `TestRuleset` | Data Access | `firebaserules.rulesets.test` (`ADMIN_READ`) |

## Notes

- Permissions of type `ADMIN_WRITE` produce Admin Activity logs. `DATA_READ`, `DATA_WRITE` and `ADMIN_READ` produce Data Access logs.
- `GetReleaseExecutable` does not produce audit logs.
- No method in the list is a long-running or streaming operation.
- To see an unexpected rules deployment, watch for `CreateRelease` and `UpdateRelease`.
- Source: https://firebase.google.com/docs/rules/cloud-audit-logs (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Manage and deploy](./manage-deploy.md)
