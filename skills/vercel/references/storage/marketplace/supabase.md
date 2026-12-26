# Supabase

Open source Postgres development platform on the Vercel Marketplace: a Postgres database with Auth, Storage, Realtime, Edge Functions, and auto-generated APIs.

## Signature / Usage

```bash
vercel install supabase
```

Or open [Supabase on the Vercel Marketplace](https://vercel.com/marketplace/supabase) and click **Install**.

Client for code that reaches a user's device (publishable key):

```ts
import { createClient } from '@supabase/supabase-js'

export const supabase = createClient(
  process.env.NEXT_PUBLIC_SUPABASE_URL!,
  process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY!
)
```

Client for server-only code (secret key):

```ts
import { createClient } from '@supabase/supabase-js'

export const supabaseAdmin = createClient(
  process.env.SUPABASE_URL!,
  process.env.SUPABASE_SECRET_KEY!
)
```

## Options / Props

Environment variables synced to connected Vercel projects by the Marketplace integration:

```text
POSTGRES_URL
POSTGRES_PRISMA_URL
POSTGRES_URL_NON_POOLING
POSTGRES_USER
POSTGRES_HOST
POSTGRES_POOLER_HOST
POSTGRES_PASSWORD
POSTGRES_DATABASE
SUPABASE_SECRET_KEY
SUPABASE_PUBLISHABLE_KEY
SUPABASE_URL
SUPABASE_PROJECT_REF
SUPABASE_JWT_SECRET
NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY
NEXT_PUBLIC_SUPABASE_URL
```

## Notes

- The secret key bypasses Row Level Security: never put it in a browser, a shipped application, or source control. Enable Row Level Security on every table reachable with the publishable key
- Supabase is deprecating the legacy `anon` and `service_role` keys in early 2027; use the publishable (`sb_publishable_...`) and secret (`sb_secret_...`) keys
- Through the Marketplace, Vercel bills the Supabase usage (pricing is identical to Supabase direct), you sign in with your Vercel account, and Vercel team roles carry over to the Supabase organization
- The Supabase guide says Marketplace projects can be created only from the Vercel dashboard, while the Vercel docs show `vercel install supabase`. Custom domains are not supported
- Connecting a project turns on SSL enforcement and database token access; Vercel Functions can then connect with a short-lived Vercel-issued token instead of the database password (see the Supabase guide)
- Separate integration for preview branches (installed from the Supabase dashboard, for projects that use Supabase Branching with GitHub): it updates the Vercel project with each preview branch's variables, including the legacy `SUPABASE_ANON_KEY` / `SUPABASE_SERVICE_ROLE_KEY` / `NEXT_PUBLIC_SUPABASE_ANON_KEY` while those keys are enabled. Add a wildcard pattern for Vercel preview URLs to the Auth redirect allowlist yourself
- Database browser in the Vercel dashboard: project > **Storage** tab > the database > **Database** section (**Query**, **Data Editor**, **Schema** tabs). Requires **Owner** permissions
- Source: https://supabase.com/docs/guides/integrations/vercel-marketplace (fetched 2026-12-26)
- Source: https://supabase.com/docs/guides/integrations/vercel-preview-branches (fetched 2026-12-26)
- Source: https://supabase.com/docs/guides/getting-started/api-keys (fetched 2026-12-26)
- Source: https://supabase.com/index.md (fetched 2026-12-26)
- Source: https://vercel.com/docs/marketplace-storage (fetched 2026-12-26; `vercel install supabase`, database browser)

## Related

- [Marketplace Overview](./overview.md)
- [Neon Postgres](./neon.md)
- [Upstash](./upstash.md)
