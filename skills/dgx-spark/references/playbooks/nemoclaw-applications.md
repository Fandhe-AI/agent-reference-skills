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

Create `news-sources.yaml` (news digest source allowlist). `tls: skip` does not disable certificate verification; it makes the OpenShell proxy relay the encrypted connection without inspecting it:

```yaml
preset:
  name: news-sources
  description: "Daily news digest source allowlist"

network_policies:
  news-sources:
    name: news-sources
    endpoints:
      - host: developer.nvidia.com
        port: 443
        access: full
        tls: skip
      - host: blogs.nvidia.com
        port: 443
        access: full
        tls: skip
      - host: news.ycombinator.com
        port: 443
        access: full
        tls: skip
    binaries:
      - { path: /usr/local/bin/openclaw }
      - { path: /usr/local/bin/node }
      - { path: /usr/bin/node }
      - { path: /usr/bin/curl }
```

Apply the network preset:

Adapted (not in the official docs): shell variables are double-quoted in the commands on this page.

```bash
nemoclaw "$SANDBOX_NAME" policy-add --from-file ./news-sources.yaml --yes
```

Register the schedule after verifying a first briefing. Set your topics, source URLs, voice, length, city, VIPs, and exclusions in `digest_prompt` before registering the job:

```bash
digest_prompt=$(cat <<'DIGEST_PROMPT'
Topics: AI developer tools and open-source software.
Sources: https://news.ycombinator.com/, https://blogs.nvidia.com/, and https://developer.nvidia.com/blog/.
Voice: plain language. Length: five minutes. City: San Jose, California.
VIPs: none. Exclusions: none.

On US public holidays in the schedule timezone, return only NO_REPLY unless a major breaking story is unfolding.
For a normal briefing, use these sections in order:
1. Top 3: three stories and why each matters.
2. Headlines by topic: short headlines grouped by topic.
3. Deep dive: explain the most important story and what to watch next.
4. Skip the noise: explain which stories I can safely skip.
5. On my radar: relevant events or deadlines in the next seven days.
6. Local: a short weather and local news summary if the permitted sources support one.
Cite every claim with the source name and a working URL. Mark unavailable information and list sources you could not reach.
Never invent quotes, numbers, dates, or events. If you cannot verify a detail, omit it or label it clearly as "unconfirmed".
On Fridays in the schedule timezone, ask at the end of the briefing: "Want me to adjust your topics, length, sources, or delivery time?"
Return the briefing as your final response.
DIGEST_PROMPT
)

nemoclaw "$SANDBOX_NAME" exec -- openclaw cron add \
  --name news-digest --cron "0 8 * * 1-5" --tz America/Los_Angeles \
  --agent main --session isolated \
  --message "$digest_prompt" \
  --no-deliver --token ""
```

Software Development Agent: make a working copy first, because the agent modifies the files (Warning: do not use your only working tree; commit or back up before granting write access):

```bash
mkdir -p ~/nemoclaw-projects
cp -r ~/projects/my-app ~/nemoclaw-projects/my-app
```

Push the copy into the sandbox:

```bash
tar czf - -C ~/nemoclaw-projects/my-app . \
  | nemoclaw "$SANDBOX_NAME" exec --stdin -- bash -lc 'mkdir -p /sandbox/project && tar xzf - -C /sandbox/project'
```

After the agent finishes, pull the results into a new directory and compare them with the host copy before you replace it.

Adapted (not in the official docs): the README extracts over `~/nemoclaw-projects/my-app`, which overwrites files there and keeps files that the agent deleted or renamed; a new directory and a `diff` step were added.

```bash
mkdir ~/nemoclaw-projects/my-app-result && \
  nemoclaw "$SANDBOX_NAME" exec -- bash -lc 'cd /sandbox/project && tar czf - .' | tar xzf - -C ~/nemoclaw-projects/my-app-result
```

```bash
diff -r ~/nemoclaw-projects/my-app ~/nemoclaw-projects/my-app-result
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
- The development agent keeps the network access granted by its policy, including package and model hosts allowed by the default Balanced tier; remove presets you can do without (`nemoclaw "$SANDBOX_NAME" policy remove <preset>`)
- `tls: skip` does not turn off certificate verification: the OpenShell proxy relays the encrypted connection without terminating TLS, so the client in the sandbox still verifies the server. The cost is that OpenShell cannot inspect or filter the requests (https://docs.nvidia.com/openshell/latest/security/best-practices.md); keep the host and `binaries` lists minimal
- Each custom preset endpoint needs an access mode and a `binaries` allow-list, otherwise the egress proxy answers `403`
- `cron add` may report `scope upgrade pending approval`: find the request with `openclaw devices list`, approve it with `openclaw devices approve <request-id>`, and rerun. Cancel a job with `openclaw cron list --all` and `openclaw cron rm <job-id>` (run through `nemoclaw "$SANDBOX_NAME" exec --`)
- Sandbox `chmod` only prevents accidental writes: the `sandbox` user owns the files and can change the mode. A kernel-enforced write boundary requires a custom OpenShell `filesystem_policy` at sandbox creation
- Coordinate with other sandbox operators so the policy does not change between preview and apply
- The `--stdin` flag of `nemoclaw exec` forwards the tar archive from the host into the sandbox
- The playbook uses both `policy-add` and `policy add` for the same operation
- Adapted from the official docs: results are pulled into a new directory and compared with `diff -r` instead of being extracted over the host copy.
- Adapted from the official docs: shell variables in the commands were double-quoted to prevent word splitting and globbing.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-nemoclaw-applications/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Run NemoClaw with a Local LLM](./nemoclaw.md)
