# Responsible AI guidelines

Recommended responsible-development practices for building generative AI features on Windows with the Windows AI APIs, following Microsoft's Responsible AI Standard and the NIST AI Risk Management Framework pillars: govern, map, measure, manage.

## Signature / Usage

No API surface — this is a set of process recommendations to apply alongside `ContentFilterOptions` and other Windows AI API safety controls.

## Options / Props

| Pillar | Key practices |
|------|-------------|
| Govern | Build the Microsoft Responsible AI Standard's six principles into your dev lifecycle; document capabilities/limitations; provide user notice, consent, and data-handling disclosures; keep agents under human control (below). |
| Map | Red-team the system (formal third-party red teaming for high-risk generative systems, internal red teaming at minimum for lower-risk systems); evaluate models via model cards, manual testing, and automated testing before shipping. |
| Measure | Apply content safety filters, meta-prompts, and blocklists; understand model provenance; use a single standardized moderation pipeline; apply UI mitigations (allow editing outputs, highlight inaccuracies, disclose AI's role, cite sources, limit input/output length); collect user feedback. |
| Manage | Monitor for abuse; roll out features in phases; maintain an incident response plan; provide a way to disable the feature; provide independently enforceable agent intervention; audit consequential activity; test control failures; support user blocking; collect telemetry (within privacy policy) to detect regressions. |

Keep agents under human control (applies whether the model runs on the device or in a cloud service; separate the model's ability to propose an action from the authority to perform it):

| Practice | Details |
|------|-------------|
| Identify and authorize the agent | Distinct agent identity and explicit, least-privilege permissions; enforce access to data, tools, and credentials in application or service code outside the model; recheck authorization for each operation and don't treat a model-generated request as permission. |
| Treat content as untrusted | Validate user input, retrieved documents, tool responses, and model-generated arguments. Content filters, system prompts, and prompt delimiters aren't authorization boundaries and don't prevent every prompt-injection attempt. |
| Require meaningful approval | For consequential actions (deleting files, sending sensitive information), show the action and its scope to an authorized person before execution; bind approval to that operation and its arguments and request it again if they change. Resource-access consent isn't blanket approval for subsequent actions. |
| Limit delegated authority | Give only the resources and capabilities needed; don't let an agent grant itself permissions or bypass application policy because a prompt or tool result says so. |

Controls over a running agent:

| Control | Details |
|------|-------------|
| Independently enforceable intervention | Authorized operators can pause, constrain, isolate, or stop agent activity outside the model's control; for high-consequence systems design this safety brake as a backstop. Don't rely on asking the model to stop or on closing its UI. Define how in-flight operations are handled; cancellation doesn't necessarily reverse a completed action. |
| Audit consequential activity | Record the acting identity, authorization and approval decisions, affected resources, tool operations, outcomes, and interventions; protect records against unauthorized changes with access controls, data minimization, and retention limits. Don't record credentials or unnecessary sensitive prompt and response content. |
| Test control failures | In a non-production environment, test denied permissions, revoked access, prompt-injection attempts, canceled approvals, and unavailable services; verify that intervention stops further unauthorized actions (including queued or retried operations) and that failures don't silently broaden permissions. Repeat when models, tools, permissions, or workflows change. |

## Notes

- On-device Windows AI API models include local content safety classification and a default blocklist via `ContentFilterOptions`; this is a baseline, not a substitute for the practices above.
- For Windows-specific agent boundaries see [MCP containment](../mcp-app-actions/mcp-containment.md) and [App Actions responsible AI](../mcp-app-actions/actions-rai-safety.md).
- The official page states that the public-policy proposals in the December 2026 AI safety announcement it cites aren't newly enacted legal requirements; determine applicable obligations with your legal and compliance teams.
- Apply Content Credentials (C2PA standard) to AI-generated/modified images to support provenance transparency.
- See Microsoft's public **AI Application and Platform Cards** (e.g. for Paint, Click to Do, Windows Studio Effects) as examples for documenting your own feature's capabilities and limitations.
- LoRA-fine-tuned Phi Silica models carry additional risks (data quality, regurgitation, reduced generalization, reduced transparency) — see the fine-tuning guidance for mitigations.
- Source: https://learn.microsoft.com/en-us/windows/ai/rai (retrieved 2026-12-23; page updated 2026-12-08)

## Related

- [Content moderation](./content-moderation.md)
- [Phi Silica LoRA fine-tuning](./phi-silica-lora.md)
