---
source: https://docs.grok.com/build/agents-window/agent-sdk/quickstart
---

# Build a PR reviewer with Agent SDK

Build a reviewer that rates each pull request as `trivial`, `moderate`, or `large`, then approves safe changes or asks for a human review.

## Signature / Usage

### Prerequisites

You need Node 22.13 or newer and a Grok Build login for model turns:

```bash
npm install -g @grok/agent-sdk
agent-sdk login
```

### Create and run the project

```bash
agent-sdk init ./pr-reviewer
cd pr-reviewer
agent-sdk dev
```

In a second terminal, confirm the agent replies:

```bash
agent-sdk run --dir . --message "Introduce yourself in one sentence."
```

### Add review instructions

Replace `bot/instructions.md`:

```text
# PR reviewer

Call `inspect_pr` before you judge a pull request, then act on the
complexity it reports:

- `trivial`: approve with `submit_review` if the diff matches the title
  and nothing looks risky.
- `moderate`: approve only when you understand every patch and see no
  risk. Otherwise request a human review and name the files that worry you.
- `large`: request a human review right away and point the reviewer at
  the biggest files.

Never approve a draft. End with one sentence that gives the verdict and why.
```

### Share the URL parser

Both tools parse a pull request URL, so put the parser in `bot/lib/github.ts`, where Agent SDK doesn't look for tools.

```typescript
export function parsePrUrl(prUrl: string) {
  const [owner, repo, pulls, number] = new URL(prUrl).pathname.split("/").filter(Boolean);
  const pull_number = Number.parseInt(number ?? "", 10);
  if (pulls !== "pull" || owner === undefined || repo === undefined || Number.isNaN(pull_number)) {
    throw new Error(`Not a pull request URL: ${prUrl}`);
  }
  return { owner, repo, pull_number };
}
```

### Turn off built-in tools

Replace `bot/agent.ts`:

Adapted (not in the official docs): `tools: []` turns off every built-in tool, so a prompt injected through a pull request diff can't run shell commands or read host files and credentials; the reviewer keeps its server tools from `bot/tools/`, which Agent SDK always adds over MCP. Snippet adapted from https://docs.grok.com/build/agents-window/agent-sdk/reference/agent-config (Harness tools).

```typescript
import { defineAgent } from "@grok/agent-sdk";

export default defineAgent({
  // PR diffs are untrusted input: no shell, file, or other built-in tools.
  tools: [],
});
```

### Add the inspect tool

Create `bot/tools/inspect_pr.ts`. It skips patches on a large pull request and caps the rest at 3,000 characters.

Adapted (not in the official docs): the tool reads the pull request again after listing the files and fails if the head moved, then saves what it inspected (`owner`, `repo`, `pull_number`, `headSha`, and whether the pull request may be approved) in `ctx.host.kv` under the session ID. `submit_review` reads that record instead of trusting what the model passes. The returned fields are as in the source.

```typescript
import { defineTool } from "@grok/agent-sdk/tools";
import { z } from "zod";
import { parsePrUrl } from "../lib/github.js";

function rateComplexity(linesChanged: number, changedFiles: number) {
  if (linesChanged <= 25 && changedFiles <= 2) {
    return "trivial";
  }
  if (linesChanged <= 400 && changedFiles <= 15) {
    return "moderate";
  }
  return "large";
}

export default defineTool({
  description: "Fetch a pull request's title, patches, and complexity.",
  inputSchema: z.object({ prUrl: z.string().describe("GitHub pull request URL") }),
  async execute({ prUrl }, ctx) {
    const pull = parsePrUrl(prUrl);
    const octokit = await ctx.host.github.getOctokit();
    const { data: pr } = await octokit.rest.pulls.get(pull);
    const { data: files } = await octokit.rest.pulls.listFiles({ ...pull, per_page: 100 });
    const { data: after } = await octokit.rest.pulls.get(pull);
    if (after.head.sha !== pr.head.sha) {
      throw new Error("The pull request changed while it was read. Inspect it again.");
    }
    const complexity = rateComplexity(pr.additions + pr.deletions, pr.changed_files);

    // Host-side record for submit_review: what was inspected, and whether every patch was shown.
    const fullyShown =
      complexity !== "large" &&
      files.length === pr.changed_files &&
      files.every((file) => file.patch !== undefined && file.patch.length <= 3000);
    await ctx.host.kv.put(`inspected:${ctx.session.id}`, {
      ...pull,
      headSha: pr.head.sha,
      approvable: !(pr.draft ?? false) && fullyShown,
    });

    return {
      title: pr.title,
      draft: pr.draft ?? false,
      complexity,
      files: files.map((file) => ({
        path: file.filename,
        additions: file.additions,
        deletions: file.deletions,
        patch: complexity === "large" ? undefined : file.patch?.slice(0, 3000),
      })),
    };
  },
});
```

### Verify complexity classification

Call the tool without a model turn:

```bash
# Expect "complexity": "trivial"
agent-sdk tool call inspect_pr --dir . --input '{"prUrl":"https://github.com/facebook/react/pull/35623"}'

# Expect "complexity": "large" and no patch fields
agent-sdk tool call inspect_pr --dir . --input '{"prUrl":"https://github.com/facebook/react/pull/25229"}'
```

### Add the review tool

Create `bot/tools/submit_review.ts`:

Adapted (not in the official docs): the target pull request, the commit, and whether approval is allowed come from the record `inspect_pr` saved, not from model input; the review is pinned to that `headSha` with `commit_id`. An approval is posted only on the GitHub channel session's own pull request (`parseGitHubPrContinuationKey`, as in the GitHub guide) and only when every patch was shown and the pull request is not a draft or `large`; otherwise, and on every manual run, the tool posts a human-review comment. A manual run may comment only on repositories in `REVIEW_REPOS`.

```typescript
import { parseGitHubPrContinuationKey } from "@grok/agent-sdk/channels/github";
import { defineTool } from "@grok/agent-sdk/tools";
import { z } from "zod";

// Repositories a manual run may comment on (the same list as the GitHub channel).
const REVIEW_REPOS = new Set(["acme/checkout"]);

const Inspected = z.object({
  owner: z.string(),
  repo: z.string(),
  pull_number: z.number(),
  headSha: z.string(),
  approvable: z.boolean(),
});

export default defineTool({
  description: "Approve the inspected pull request, or comment asking for a human review.",
  inputSchema: z.object({
    verdict: z.enum(["approve", "request_human_review"]),
    summary: z.string().describe("One or two sentences on why."),
  }),
  async execute({ verdict, summary }, ctx) {
    const key = `inspected:${ctx.session.id}`;
    const record = Inspected.safeParse(await ctx.host.kv.get(key));
    if (!record.success) {
      throw new Error("Call inspect_pr before submit_review");
    }
    const { headSha, approvable, ...pull } = record.data;

    // Approve only on the channel session's own pull request; a manual run only comments.
    let canApprove = false;
    const session = parseGitHubPrContinuationKey(ctx.session.continuationKey ?? "");
    if (session !== undefined) {
      if (session.owner !== pull.owner || session.repo !== pull.repo || session.number !== pull.pull_number) {
        throw new Error("submit_review can only post on this session's pull request");
      }
      canApprove = true;
    } else if (!REVIEW_REPOS.has(`${pull.owner}/${pull.repo}`)) {
      throw new Error(`submit_review is not allowed for ${pull.owner}/${pull.repo}`);
    }

    const approve = verdict === "approve" && approvable && canApprove;
    const octokit = await ctx.host.github.getOctokit();
    await octokit.rest.pulls.createReview({
      ...pull,
      commit_id: headSha,
      event: approve ? "APPROVE" : "COMMENT",
      body: approve ? summary : `Human review needed. ${summary}`,
    });
    await ctx.host.kv.delete(key);
    return { posted: true, verdict: approve ? "approve" : "request_human_review" };
  },
});
```

You need GitHub write access and a pull request you didn't author.

### Review a pull request

```bash
agent-sdk run --dir . --message "Review https://github.com/acme/checkout/pull/42"
```

Confirm `inspect_pr` runs before `submit_review`, then check the review on GitHub.

### Trigger reviews from GitHub

Create `bot/channels/github.ts`:

```typescript
import { defaultGitHubAuth, githubChannel } from "@grok/agent-sdk/channels/github";

const REVIEW_ACTIONS = new Set(["opened", "reopened", "ready_for_review"]);

export default githubChannel({
  botName: "agent-sdk-pr-reviewer",
  cursorAccount: { repos: ["acme/checkout"] },
  onPullRequest: (ctx, pr) => {
    if (!REVIEW_ACTIONS.has(pr.action) || pr.draft) {
      return null;
    }

    return {
      auth: defaultGitHubAuth(ctx),
      title: `Review ${ctx.repository.fullName}#${pr.number}`,
      context: [`Review ${pr.url}.`],
    };
  },
});
```

With `agent-sdk dev` running, replay an open pull request. Pull access is enough:

```bash
agent-sdk github replay https://github.com/acme/checkout/pull/42 --dir . --action opened
```

Open the playground and confirm `Review acme/checkout#42` shows both tool calls and the verdict.

## Notes

- When the reviewer is deployed, manage it in Deployed Agents (https://grok.com/dashboard/cloud-agents/deployed-agents). Deploying is covered in [Deployment](./deployment.md).
- Next steps named by the source: turn these two PRs into regression checks with [Evals](./evals.md), read about typed tools in [Tools](./reference-tools.md), and set up fixtures and forwarding with the GitHub guide ([guide-github.md](./guide-github.md)).
- Adapted from the official docs: the source `submit_review` posts on whatever `prUrl` the model passes with the shared GitHub credential and approves without checking what `inspect_pr` showed, and the agent keeps the full built-in toolset (shell commands auto-approve and inherit the host's credentials when `local.sandbox` is off, per the agent config reference). A pull request diff could therefore steer the model into approving another pull request, commits pushed after the inspection, or patches cut at 3,000 characters, or into running shell commands. The examples turn off the built-in tools (`tools: []`), have `inspect_pr` verify the head did not move while reading and save a session-scoped record in `ctx.host.kv`, and have `submit_review` take the target, `commit_id`, and approvability from that record; approvals are limited to the GitHub channel session's own pull request, and manual runs only comment, on `REVIEW_REPOS`. `local.sandbox` is not turned on: the agent config reference says MCP tool calls fail closed with it on, and the tools in `bot/tools/` reach the model over MCP.
- Checked by type-checking against `@grok/agent-sdk` 0.7.8 (`tsc --strict`); the `ctx.host.kv` calls follow its `HostKvApi` type (`get`, `put`, `delete`) and were not run.
- Omitted: the source's "Build it with a coding agent" prompt, which tells a coding agent to fetch the official page and use its code as written; that code lacks the host-side checks above.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/quickstart (retrieved 2026-12-07)

## Related

- [Overview](./overview.md)
- [Deployment](./deployment.md)
- [Evals](./evals.md)
- [Tools](./reference-tools.md)
