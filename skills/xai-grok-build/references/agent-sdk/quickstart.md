---
source: https://docs.grok.com/build/agents-window/agent-sdk/quickstart
---

# Build a PR reviewer with Agent SDK

Build a reviewer that rates each pull request as `trivial`, `moderate`, or `large`, then approves safe changes or asks for a human review.

## Signature / Usage

### Build it with a coding agent

Paste this prompt into your coding agent to build the reviewer from this page.

```text
Build the PR reviewer from https://docs.grok.com/build/agents-window/agent-sdk/quickstart.md
in ./pr-reviewer. Fetch that page and follow each step in order.

- If agent-sdk isn't on PATH, install it with
  npm install --global @grok/agent-sdk. Wait while I finish agent-sdk login.
- Use the code from the page as written. Ask me for a GitHub repository and
  a pull request I didn't author, and use them in place of acme/checkout#42.
- Run both tool-call checks, and confirm the complexity each one reports.
- Ask me before any step that posts a review on GitHub. Skip the deploy step.

Finish with agent-sdk validate --dir . and the project's TypeScript check,
then tell me what passed.
```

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

### Add the inspect tool

Create `bot/tools/inspect_pr.ts`. It skips patches on a large pull request and caps the rest at 3,000 characters.

Adapted (not in the official docs): the result also carries the inspected `headSha`, whether every changed file was listed, and which patches are missing or cut at 3,000 characters, so the model can tell what it did not see.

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
    const complexity = rateComplexity(pr.additions + pr.deletions, pr.changed_files);

    return {
      title: pr.title,
      draft: pr.draft ?? false,
      complexity,
      headSha: pr.head.sha,
      allFilesListed: files.length === pr.changed_files,
      files: files.map((file) => ({
        path: file.filename,
        additions: file.additions,
        deletions: file.deletions,
        patch: complexity === "large" ? undefined : file.patch?.slice(0, 3000),
        patchMissing: file.patch === undefined,
        patchTruncated: (file.patch?.length ?? 0) > 3000,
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

Adapted (not in the official docs): the host fixes where and what the review approves. A channel-triggered session posts only on its own pull request (`parseGitHubPrContinuationKey`, as in the GitHub guide), and a manual run only on repositories in `REVIEW_REPOS`. The review is pinned to the `headSha` that `inspect_pr` returned and is refused if the pull request moved since then. An approval is turned into a human-review comment when the pull request is a draft, is rated `large`, or has unlisted files or missing or truncated patches.

```typescript
import { parseGitHubPrContinuationKey } from "@grok/agent-sdk/channels/github";
import { defineTool } from "@grok/agent-sdk/tools";
import { z } from "zod";
import { parsePrUrl } from "../lib/github.js";

// Repositories a manual run may post to (the same list as the GitHub channel).
const REVIEW_REPOS = new Set(["acme/checkout"]);

export default defineTool({
  description: "Approve the pull request, or comment asking for a human review.",
  inputSchema: z.object({
    prUrl: z.string().describe("GitHub pull request URL"),
    headSha: z.string().describe("The headSha that inspect_pr returned"),
    verdict: z.enum(["approve", "request_human_review"]),
    summary: z.string().describe("One or two sentences on why."),
  }),
  async execute({ prUrl, headSha, verdict, summary }, ctx) {
    const pull = parsePrUrl(prUrl);
    const session = parseGitHubPrContinuationKey(ctx.session.continuationKey ?? "");
    if (session !== undefined) {
      if (session.owner !== pull.owner || session.repo !== pull.repo || session.number !== pull.pull_number) {
        throw new Error("submit_review can only post on this session's pull request");
      }
    } else if (!REVIEW_REPOS.has(`${pull.owner}/${pull.repo}`)) {
      throw new Error(`submit_review is not allowed for ${pull.owner}/${pull.repo}`);
    }

    const octokit = await ctx.host.github.getOctokit();
    const { data: pr } = await octokit.rest.pulls.get(pull);
    if (pr.head.sha !== headSha) {
      return { posted: false, reason: "The pull request changed after inspect_pr. Inspect it again." };
    }

    let approve = verdict === "approve";
    if (approve) {
      const { data: files } = await octokit.rest.pulls.listFiles({ ...pull, per_page: 100 });
      // Same limits as the "large" rating in inspect_pr.
      const large = pr.additions + pr.deletions > 400 || pr.changed_files > 15;
      const fullyShown =
        files.length === pr.changed_files &&
        files.every((file) => file.patch !== undefined && file.patch.length <= 3000);
      approve = !(pr.draft ?? false) && !large && fullyShown;
    }

    await octokit.rest.pulls.createReview({
      ...pull,
      commit_id: headSha,
      event: approve ? "APPROVE" : "COMMENT",
      body: approve ? summary : `Human review needed. ${summary}`,
    });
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
- Adapted from the official docs: the source `submit_review` posts on whatever `prUrl` the model passes, with the shared GitHub credential, and approves without checking what `inspect_pr` showed. A pull request whose diff tells the model to approve another repository could therefore get an approval posted outside the watched repositories, an approval could land on commits pushed after the inspection, and a `trivial` or `moderate` pull request whose patches were cut at 3,000 characters (or omitted by GitHub) could be approved unseen. The examples fix the target on the host (the session's pull request from `parseGitHubPrContinuationKey`, as in the GitHub guide, or `REVIEW_REPOS` for manual runs), pin the review to the inspected `headSha` with `commit_id` and refuse when the head moved, and post a human-review comment instead of an approval for a draft, a `large` pull request, unlisted files, or missing or truncated patches.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/quickstart (retrieved 2026-12-07)

## Related

- [Overview](./overview.md)
- [Deployment](./deployment.md)
- [Evals](./evals.md)
- [Tools](./reference-tools.md)
