---
source: https://docs.grok.com/build/agents-window/rollouts
---

# Rollouts overview

Rollouts monitors each pull request from review to production. It writes a rollout plan when the pull request opens, checks the change against your telemetry after it deploys, and reports its health in every environment. Configure it in Automations (https://cursor.com/automations/rollouts).

## Signature / Usage

Rollouts is configured in Automations; there is no command. Snippet taken from https://docs.grok.com/build/agents-window/rollouts (Send deployment events, exchange the API key for a token)

Adapted (not in the official docs): `curl -sf` makes HTTP errors fail the call, `set -o pipefail` and `jq -e` (inside the command substitution) make a failed call or a missing field fail the assignment, and `|| echo ... >&2` turns a failed report into a warning so it cannot stop a deploy job that exits on errors.

```bash
TOKEN=$(set -o pipefail; curl -sf -X POST https://api2.cursor.sh/auth/exchange_user_api_key \
  -H "Authorization: Bearer $CURSOR_API_KEY" -H "Content-Type: application/json" -d '{}' \
  | jq -er .accessToken) || echo "warning: Rollouts token exchange failed; continuing the deploy" >&2
```

## Options / Props

### Change groups on the Rollouts page

| Group | Meaning |
| :---- | :------ |
| **Attention** | A change with an open issue or a failed deploy. |
| **Monitoring** | Changes being monitored. |
| **Pending** | Changes pending checks. |
| **Verified** | Once every issue on the change is closed, it counts as Verified. Reopening an issue moves it back to **Attention**. |

## Notes

- Available on Teams and Enterprise plans.
- Rollout plans: when a pull request opens, Rollouts reads the diff and the systems it touches, then writes a plan listing the risks it found, the effect the change should have, the signals it will check, and any gaps in instrumentation that would make the change hard to verify. On GitHub, GitLab.com, and Bitbucket Cloud it posts the plan as a PR comment; on Origin, the plan appears on the pull request page. To change the plan, mention the handle the Rollouts comment names in a PR comment and say what to watch or ignore; Rollouts revises the plan and replies. Only people with write access to the repository can change the plan.
- Deploy tracking: Rollouts wakes on deploy events for the change's commit and runs the plan against your logs, metrics, and traces. It tracks each environment separately. It checks a deploy when it happens, then again after 20 minutes, 1 hour, 1 day, and 3 days. If a merged change goes live without a recorded deployment, select **Run checks** on the change's page (to the right of the environment tabs); choose the environment and services, then start the checks. Rollouts treats the change's version as live in that environment and checks it on the same schedule.
- Regressions: when Rollouts detects a regression, it names the change it suspects, opens an issue, and notifies the author. It does the same when a change causes no regression but doesn't work as intended (new code path ran but its effect is missing, it errors, or its behavior is wrong). On the issue's page, select **Fix issue** to start a cloud agent on it, or **Close** it. Closing asks for a reason (**Fixed**, **Not a Real Issue**, **Expected**, **Duplicate**, or **Other**) and a note, and both stay on the issue's history. After a fix starts, **View fix** takes the place of **Fix issue** and reopens that agent. Rollouts doesn't merge, revert, or roll back changes on its own.
- Track changes: the Rollouts page lists merged pull requests. **Mine** lists the changes you're subscribed to, and **Team** lists every change on the team. Team admins land on **Team**, and everyone else lands on **Mine**. Each environment a change deploys to shows its own status, such as **Deploying**, **Monitoring**, **Verified**, **Deploy failed**, or **Issues found**.
- Services: select **Services** at the top of the Rollouts page to see each service your deployment pipeline reports. To hide a service, open it and select **Archive**; its deployments stay in history. The service moves under **Archived**, where **Restore** brings it back.
- Grok Build Rollouts is unrelated to Codex or Claude Code features and to Kubernetes/Argo "rollouts".
- Adapted from the official docs: the source says "A failed report must never fail the deploy", but its command uses `curl -s` with no failure handling, so in a CI shell that stops on errors a network or HTTP error from the report would stop the deploy job; the example uses `curl -sf`, `set -o pipefail` with `jq -er` and `|| echo "warning: ..." >&2` so the deploy continues.
- Source: https://docs.grok.com/build/agents-window/rollouts (retrieved 2026-12-07)

## Related

- [rollouts-setup.md](./rollouts-setup.md)
- [rollouts-settings.md](./rollouts-settings.md)
- [security-review.md](./security-review.md)
