# Set Up Example NemoClaw Agents

Deploy four ready-to-run NemoClaw sandbox applications: daily news digest, software development agent, deck reviewer, and calendar negotiator.

## Signature / Usage

```bash
export SANDBOX_NAME=my-assistant   # the name you chose at NemoClaw onboard
```

```bash
nemoclaw list
nemoclaw my-assistant status
```

Apply a network preset (news digest):

```bash
nemoclaw $SANDBOX_NAME policy-add --from-file ./news-sources.yaml --yes
```

Register the schedule after verifying a first briefing (`digest_prompt` holds the briefing instructions):

```bash
nemoclaw $SANDBOX_NAME exec -- openclaw cron add \
  --name news-digest --cron "0 8 * * 1-5" --tz America/Los_Angeles \
  --agent main --session isolated \
  --message "$digest_prompt" \
  --no-deliver --token ""
```

Push a project copy into the sandbox and pull the results back:

```bash
tar czf - -C ~/nemoclaw-projects/my-app . \
  | nemoclaw $SANDBOX_NAME exec --stdin -- bash -lc 'mkdir -p /sandbox/project && tar xzf - -C /sandbox/project'
```

```bash
nemoclaw $SANDBOX_NAME exec -- bash -lc 'cd /sandbox/project && tar czf - .' | tar xzf - -C ~/nemoclaw-projects/my-app
```

Remove a custom endpoint: preview with `--dry-run`, then apply:

```bash
openshell policy get "$SANDBOX_NAME" --base
openshell policy update "$SANDBOX_NAME" --remove-endpoint "<host>:<port>" --dry-run
```

```bash
openshell policy update "$SANDBOX_NAME" --remove-endpoint "<host>:<port>" --wait
openshell policy get "$SANDBOX_NAME" --full
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Daily Personal News Digest | agent | scheduled news summary delivered to Telegram or the web UI |
| Software Development Agent | agent | reads one project directory, implements features, writes `develop-and-review.md` |
| Deck Reviewer | agent | red-teams presentations and documents for inconsistencies |
| Calendar Negotiator | agent | proposes meeting times respecting focus blocks and time zones |
| `--remove-rule <rule-name>` | `openshell policy update` flag | remove an entire custom rule (preview with `--dry-run`) |
| `--remove-endpoint <host>:<port>` | `openshell policy update` flag | remove one endpoint from every matching rule in the base policy |

## Notes

- For an existing NemoClaw Classic (`v0`) sandbox with a running OpenShell gateway
- The development agent keeps the network access granted by its policy, including package and model hosts allowed by the default Balanced tier; remove presets you can do without (`nemoclaw $SANDBOX_NAME policy remove <preset>`)
- Each custom preset endpoint needs an access mode and a `binaries` allow-list, otherwise the egress proxy answers `403`
- `cron add` may report `scope upgrade pending approval`: find the request with `openclaw devices list`, approve it with `openclaw devices approve <request-id>`, and rerun. Cancel a job with `openclaw cron list --all` and `openclaw cron rm <job-id>` (run through `nemoclaw $SANDBOX_NAME exec --`)
- Sandbox `chmod` only prevents accidental writes: the `sandbox` user owns the files and can change the mode. A kernel-enforced write boundary requires a custom OpenShell `filesystem_policy` at sandbox creation
- Coordinate with other sandbox operators so the policy does not change between preview and apply
- The `--stdin` flag of `nemoclaw exec` forwards the tar archive from the host into the sandbox
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-nemoclaw-applications/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Run NemoClaw with a Local LLM](./nemoclaw.md)
