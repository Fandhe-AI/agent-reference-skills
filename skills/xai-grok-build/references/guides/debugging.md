---
source: https://docs.grok.com/build/agents-window/guides/debugging
---

# Debugging with Grok Build

Debug Mode, starting from errors and logs, support-ticket investigation, the run-and-fix loop, browser-based frontend debugging, and a debugging knowledge base.

## Signature / Usage

Switch to Debug Mode with `Shift+Tab` and select Debug. A debugging knowledge base can live in `.cursor/rules/debugging.mdc`:

```text
# Debugging Context

## Common issues
- Null user.profile: Usually means the user was deleted but sessions weren't cleared
- Payment timeout errors: Check the payment gateway status page first
- Slow API responses: Often caused by N+1 queries, check the query logs

## Useful commands
- npm run debug:payments - Runs payment service with verbose logging
- docker logs worker -f - Follow worker logs for background job issues
- npm run db:query-log - Shows recent slow queries

## Known flaky tests
- tests/integration/checkout.test.ts - Race condition in cart clearing, fix in progress
- tests/e2e/notifications.test.ts - Timing dependent on email service mock

## Debugging tips
- Always check if the issue reproduces locally before diving in
- The staging database resets nightly; check if data-dependent bugs are timing related
- Payment sandbox credentials expire monthly; check if payment tests suddenly fail
```

A support-oriented rules file from the same guide:

```text
# Support Debugging Context

## Common issue categories
- "Can't log in" -> Check auth provider status, then session/token issues
- "Missing data" -> Check permissions first, then sync status, then data integrity
- "Slow performance" -> Get timestamp range, check for N+1 queries or missing indexes

## Useful queries
- Find user by email: SELECT * FROM users WHERE email = ?
- Check org membership: SELECT * FROM org_members WHERE user_id = ?
- Recent errors for user: Check error_logs table with user_id filter

## Access notes
- Production logs in Datadog, filter by user_id tag
- Admin panel at /internal/admin for account lookups
- Feature flags checked via LaunchDarkly dashboard
```

## Notes

- Debug Mode workflow: describe the bug; the agent explores and hypothesizes; adds instrumentation (logging); you reproduce the bug; the agent analyzes and fixes (often a few lines); you verify. Best for reproducible, hard-to-explain bugs, performance problems, and memory leaks; plain Agent mode is faster for clear stack traces.
- Starting from an error: give stack traces, timestamped logs, and reproduction steps; the root cause is often upstream of the failing line.
- Iterative loop: run a test, fix, rerun; write a failing test that reproduces the scenario first.
- Frontend: the browser tool sees rendered UI, console errors, network requests, and application state.
- Long-running investigations (flaky tests): give clear success criteria such as the test passing consistently 20 times in a row.
- Use Ask mode to understand code before fixing; after a fix, ask for root cause and other places with the same pattern.
- The source keeps `.cursor/rules/` paths verbatim; the relationship to Grok Build is not stated.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; Debug Mode here is a Grok Build agent mode.
- Source: https://docs.grok.com/build/agents-window/guides/debugging (retrieved 2026-12-07)

## Related

- [Code review](./code-review.md)
- [Understanding unfamiliar code](./code-understanding.md)
- [Finding and fixing bugs (Learn)](../learn/finding-fixing-bugs.md)
