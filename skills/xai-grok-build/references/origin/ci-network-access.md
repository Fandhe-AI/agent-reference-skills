---
source: https://docs.grok.com/build/agents-window/origin/ci/network-access
---

# Network access

A job's `egress` setting controls what its sandbox may connect to:

## Signature / Usage

| `egress`                              | Behavior                                                        |
| ------------------------------------- | --------------------------------------------------------------- |
| omitted                               | Any host is reachable. Every route the job uses is reported.    |
| `{ allow: ["registry.npmjs.org"] }`   | Only the listed hosts are reachable. Other attempts are denied. |
| `{ allow: [...], mode: "alert" }`     | Unlisted hosts are reachable, and reported as new routes.       |
| `{ allow: [] }`                       | No network.                                                     |

List each host by its exact lowercase name, without a scheme, port, path, or
wildcard. In block mode, Origin CI refuses a job whose list has anything
else. The checkout happens before the job's policy applies, so you never need
to allow Origin's own hosts.

A job that downloads packages needs those hosts. This example allows only the
npm registry, because `corepack prepare` and `pnpm install` fetch from it:

```typescript
egress: { allow: ["registry.npmjs.org"] },
```

The action cache only accepts a closed network, or an allow list that the job
marks `reproducible: true` (see
[Action caching](./ci-caching-and-outputs.md#action-caching)).

## Options / Props

### Raw TCP to a database

`allow` covers HTTP and HTTPS. To reach a database or another service on its
own port, list it in `tcp` as `host:port`:

```typescript
migrate: {
  egress: {
    allow: ["api.vercel.com"],
    tcp: ["db.example.com:5432"],
  },
  steps: ["pnpm db:migrate"],
},
```

When the run is prepared, Origin looks up each host's IPv4 addresses with its
own resolver and with public ones, and the job can open TCP connections to
those addresses on that port and nowhere else. Each host must resolve to
public addresses only, so a typo, a host with no IPv4 address, or one that
names a private address fails the run before any job starts. A job can reach
at most 32 addresses once its hosts resolve. Ports 80 and 443 always go
through the HTTP proxy, so put those hosts in `allow`.

`tcp` needs block mode, can't be marked `reproducible`, and keeps the job out
of the action cache. The addresses are fixed for the run: if the provider
moves the host while the run waits or runs, its connections fail until you
start a new run.

Repos that share one `origin.ci.ts` often need no per-repo host at all. A
managed Postgres provider usually serves every project in a region from a few
shared pooler hosts and tells projects apart by user name, such as
`postgres.<project-ref>` on Supabase. List the region's pooler hosts once and
the same file works in every repo. The job still needs the project's
credentials to log in.

```typescript
tcp: [
  "aws-0-us-east-1.pooler.supabase.com:5432",
  "aws-1-us-east-1.pooler.supabase.com:5432",
],
```

When the hosts do differ, key a list on `ctx.repo`, the `owner/name` of the
repository the run is for. A repo missing from the list gets no `tcp`, so its
connections fail rather than open:

```typescript
const DB_TCP: Record<string, string[]> = {
  "example-org/orders": ["orders-db.example.com:5432"],
  "example-org/billing": ["billing-db.example.com:5432"],
};

origin((ctx) => ({
  jobs: {
    migrate: {
      egress: { allow: ["api.vercel.com"], tcp: DB_TCP[ctx.repo ?? ""] ?? [] },
      steps: ["pnpm db:migrate"],
    },
  },
}));
```

Jobs reach IPv4 addresses only. Some providers give each project a direct
host with only an IPv6 address, such as Supabase's
`db.abcdefghijklmnopqrst.supabase.co`, and listing one fails the run. Run
migrations through the provider's session-pooler URL instead, which on
Supabase is the shared pooler host on port 5432.

Wildcards such as `*.example.com:5432` fail the run too. The sandbox allows
raw TCP by address and port, not by name, so Origin must turn every host into
addresses when the run is prepared, and no lookup can list the hosts a
wildcard covers.

## Notes

- Source: https://docs.grok.com/build/agents-window/origin/ci/network-access (retrieved 2026-12-23)

## Related

- [origin index](./README.md)
