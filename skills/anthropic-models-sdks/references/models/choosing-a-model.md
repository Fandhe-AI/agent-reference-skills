<!-- source: https://platform.claude.com/docs/en/about-claude/models/choosing-a-model / last verified: 2026-12-23 -->

# Choosing the right model

Choosing a Claude model means balancing capabilities, speed, and cost. This guide covers the questions to ask, two ways to pick a starting model, and how to test the choice.

## Signature / Usage

Key criteria to evaluate first:

- **Capabilities:** what specific features or capabilities does the model need?
- **Speed:** how quickly must the model respond? Fast mode delivers up to 2.5x higher output speed at premium pricing on supported models (see Notes).
- **Cost:** budget for development and production usage.
- **Effort:** several Claude models support an `effort` parameter that trades intelligence for latency and cost within a single model. Tuning effort is often a better lever than switching models. Start at your model's recommended effort level, then adjust it based on your evals (the default is `high` on Claude Fable 5.2 and `medium` on Claude Opus 5.6, Claude Sonnet 5.6, and Claude Haiku 5.5).

Two general approaches to start testing:

- **Option 1 — efficiency-first:** begin implementation with Claude Haiku 5.5, test your use case thoroughly, evaluate whether performance meets requirements, upgrade only if necessary for specific capability gaps. Best for initial prototyping and development, tight latency requirements, cost-sensitive implementations, high-volume straightforward tasks.
- **Option 2 — capability-first:**
  1. Implement with Claude Opus 5.6.
  2. Optimize your prompts with the guidance for prompting Claude Opus 5.6.
  3. Evaluate if performance meets your requirements.
  4. As you refine your workflow, try a lower effort level or a more efficient model.
  5. If your evals at `xhigh` or `max` effort still fall short on demanding reasoning or long-horizon agentic work, move to Claude Fable 5.2.

  Best for complex reasoning tasks, scientific or mathematical applications, tasks requiring nuanced understanding, applications where accuracy outweighs cost, advanced coding and high-autonomy agentic work.

**Claude Opus 5.6** (`claude-opus-5-6`) is built for long-running agentic coding and knowledge work.

**Claude Fable 5.2** (`claude-fable-5-2`) is Anthropic's most capable model open to all customers. It's built for demanding reasoning and long-horizon agentic work. **Claude Mythos 5.2** (`claude-mythos-5-2`) offers the same capabilities only to organizations verified through Anthropic's verification programs, such as the Cyber Verification Program. All three models have adaptive thinking always on. Before you move existing code to one of these models, check the migration guides (`migration-guide.md`) for its breaking changes. If your organization has a zero data retention (ZDR) arrangement, check the model's data retention requirements before you use it.

Model IDs for the starting points above:

```text
claude-haiku-5-5   # efficiency-first
claude-opus-5-6    # capability-first
claude-fable-5-2   # highest capability
```

For context windows, output limits, and prices, see the model comparison table in `overview.md`.

## Options / Props

Model selection matrix (most workloads start with Claude Opus 5.6):

| When you need... | Consider starting with... | Example use cases |
| --- | --- | --- |
| The highest available capability | Claude Fable 5.2 | Agent sessions that run for hours, multistep deep research, analysis carried through to a finished document, spreadsheet, or deck |
| Complex agentic coding and enterprise work | Claude Opus 5.6 | Multihour autonomous coding agents, large-scale refactoring, complex systems engineering, vision-heavy workflows, computer use |
| Speed and capability for well-scoped coding, agent, and enterprise workloads | Claude Sonnet 5.6 | Bug fixes, targeted code generation, data analysis, content creation, visual understanding, agentic tool use |
| The lowest latency and price | Claude Haiku 5.5 | Real-time applications, high-volume intelligent processing, cost-sensitive deployments needing strong reasoning, subagent tasks |

## Notes

- Fast mode delivers up to 2.5x higher output speed at premium pricing on supported models (official fast-mode guide). Availability differs by model and platform; see the fast mode section of `../pricing-lifecycle/pricing.md`.
- To decide whether to upgrade or change models: create benchmark tests specific to the use case (a good evaluation set is the most important step), test with actual prompts and data, compare accuracy, response quality, and edge-case handling, then weigh performance and cost tradeoffs.
- Combine models: multi-model strategies pair a lower-cost model with a frontier model so that most tokens are billed at the lower rate. The two common patterns are an executor that escalates hard decisions to an advisor, and an orchestrator that delegates bulk work to lower-cost workers. See `optimizing-for-cost-and-intelligence.md` for both strategies, measured examples, and implementation options.
- Earlier guidance that started from Claude Fable 5 / Claude Opus 5 / Claude Haiku 4.5 is superseded; those models are legacy.

## Related

- [Models overview](./overview.md)
- [What's new in Claude Opus 5.6](./whats-new-opus-5-6.md)
- [What's new in Claude Sonnet 5.6](./whats-new-sonnet-5-6.md)
- [Optimizing for cost and intelligence](./optimizing-for-cost-and-intelligence.md)
