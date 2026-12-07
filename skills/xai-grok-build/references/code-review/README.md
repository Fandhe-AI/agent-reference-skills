# code-review

| Name | Description | Path |
| --- | --- | --- |
| Bugbot overview | Bugbot reviewing pull requests for bugs, security issues, and quality problems, with limits and setup | [bugbot-overview.md](./bugbot-overview.md) |
| Bugbot configuration | Individual, team, and enterprise Bugbot settings and the optional `.cursor/config/bugbot.yaml` file | [bugbot-configuration.md](./bugbot-configuration.md) |
| Bugbot review options | Effort levels, incremental reviews, PR summaries, and the `/review-bugbot` skill | [bugbot-review-options.md](./bugbot-review-options.md) |
| Bugbot rules | Team, repository, learned, and manual rules, including `BUGBOT.md`, and rule analytics | [bugbot-rules.md](./bugbot-rules.md) |
| Bugbot Autofix | Automatically spawning a Cloud Agent to fix bugs found in PR reviews, and its requirements | [bugbot-autofix.md](./bugbot-autofix.md) |
| Bugbot API | Triggering reviews and retrieving per-review analytics for enterprise teams | [bugbot-api.md](./bugbot-api.md) |
| Bugbot Admin Configuration API | Managing Bugbot repositories and which users can use Bugbot | [bugbot-admin-api.md](./bugbot-admin-api.md) |
| Bugbot pricing | Usage-based Bugbot billing | [bugbot-pricing.md](./bugbot-pricing.md) |
| Bugbot legacy pricing | Bugbot pricing before the May 2026 pricing update | [bugbot-legacy-pricing.md](./bugbot-legacy-pricing.md) |
| Bugbot troubleshooting and FAQ | Steps for diagnosing Bugbot problems and answers to common questions | [bugbot-troubleshooting-faq.md](./bugbot-troubleshooting-faq.md) |
| Security review | Checking pull requests for security bugs, risky patterns, and vulnerabilities before merge | [security-review.md](./security-review.md) |
| Security review custom threat models | Describing trust boundaries and untrusted inputs in `.grok_build/SECURITY_REVIEW.md` files | [security-review-threat-models.md](./security-review-threat-models.md) |
| Security review in your agent | Running Security Review from your agent with `/review-security` or `/review` before pushing | [security-review-run-in-agent.md](./security-review-run-in-agent.md) |
| Vulnerability remediation (Vulnerability Scanner) | Scanning merged code on a schedule for existing vulnerabilities and fixing them | [vulnerability-remediation.md](./vulnerability-remediation.md) |
| Remediation agents | Verifying scanner findings and opening fix PRs, including findings from other sources | [vulnerability-remediation-agents.md](./vulnerability-remediation-agents.md) |
| Vulnerability Remediation API | Listing findings, requesting verifications and fixes, and tracking progress over REST | [vulnerability-remediation-api.md](./vulnerability-remediation-api.md) |
| PR routing and approval | Routing pull requests to reviewers and approving low-risk changes | [approval-agents.md](./approval-agents.md) |
| Run Grok Build in your evals | Running Grok Build's agent loop inside your own eval harness with the SDK | [evals-sdk.md](./evals-sdk.md) |
| Rollouts overview | Monitoring each pull request from review to production and reporting its health | [rollouts-overview.md](./rollouts-overview.md) |
| Rollouts setup and deployment events | Enabling Rollouts in Automations and sending deployment events from CI | [rollouts-setup.md](./rollouts-setup.md) |
| Rollouts settings | Rollouts settings for code access, deployment events, data sources, notifications, and monitored changes | [rollouts-settings.md](./rollouts-settings.md) |
