---
source: https://docs.grok.com/build/agents-window/api
---

# Grok Build API Overview

Grok Build provides multiple APIs for programmatic access to your team's data, AI-powered coding agents, and analytics. This page covers the API list, authentication, API keys, caching, error responses and best practices.

## Signature / Usage

```bash
curl https://api.cursor.com/teams/members \
  -u YOUR_API_KEY:
```

```bash
Authorization: Basic {base64_encode('YOUR_API_KEY:')}
```

```bash
curl https://api.cursor.com/v1/me \
  -H "Authorization: Bearer YOUR_API_KEY"
```

### Caching with ETags

Adapted (not in the official docs): the Analytics API requests use Basic authentication (`-u YOUR_API_KEY:`) instead of a Bearer header, matching the authentication this page and the Analytics API page give for that API.

```bash
# Initial request
curl -X GET "https://api.cursor.com/analytics/team/dau" \
  -u YOUR_API_KEY: \
  -D headers.txt

# Response includes: ETag: "abc123xyz"

# Subsequent request with ETag
curl -X GET "https://api.cursor.com/analytics/team/dau" \
  -u YOUR_API_KEY: \
  -H "If-None-Match: \"abc123xyz\""

# Returns 304 Not Modified if data hasn't changed
```

### Exponential backoff

```python
import time
import requests

def make_request_with_backoff(url, headers, max_retries=5):
    for attempt in range(max_retries):
        response = requests.get(url, headers=headers)
        
        if response.status_code == 429:
            # Exponential backoff: 1s, 2s, 4s, 8s, 16s
            wait_time = 2 ** attempt
            print(f"Rate limited. Waiting {wait_time}s before retry...")
            time.sleep(wait_time)
            continue
            
        return response
    
    raise Exception("Max retries exceeded")
```

### Error handling

```javascript
async function fetchAnalytics(endpoint) {
  try {
    const response = await fetch(`https://api.cursor.com${endpoint}`, {
      headers: {
        'Authorization': `Basic ${btoa(API_KEY + ':')}`
      }
    });
    
    if (response.status === 429) {
      // Rate limited - implement backoff
      throw new Error('Rate limit exceeded');
    }
    
    if (response.status === 401) {
      // Invalid API key
      throw new Error('Authentication failed');
    }
    
    if (response.status === 403) {
      // Insufficient permissions
      throw new Error('Enterprise access required');
    }
    
    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }
    
    return await response.json();
  } catch (error) {
    console.error('API request failed:', error);
    throw error;
  }
}
```

### Common error responses

```json
{
  "error": "Bad Request",
  "message": "Some users are not in the team"
}
```

```json
{
  "error": "Unauthorized",
  "message": "Invalid API key"
}
```

```json
{
  "error": "Forbidden",
  "message": "Enterprise access required"
}
```

```json
{
  "error": "Not Found",
  "message": "Resource not found"
}
```

```json
{
  "error": "Too Many Requests",
  "message": "Rate limit exceeded. Please try again later."
}
```

```json
{
  "error": "Internal Server Error",
  "message": "An unexpected error occurred"
}
```

## Options / Props

### Available APIs

| API | Description | Availability |
|-----|-------------|--------------|
| [Admin API](https://docs.grok.com/build/agents-window/account/teams/admin-api) | Manage team members, settings, usage data, spending, and model access. Build custom dashboards and monitoring tools. | Enterprise teams |
| [Analytics API](https://docs.grok.com/build/agents-window/account/teams/analytics-api) | Comprehensive insights into team's Grok Build usage, AI metrics, active users, and model usage. | Enterprise teams |
| [AI Code Tracking API](https://docs.grok.com/build/agents-window/account/teams/ai-code-tracking-api) | Track AI-generated code contributions at commit and change levels for attribution and analytics. | Enterprise teams |
| [Bugbot API](https://docs.grok.com/build/agents-window/bugbot#api) | Trigger Bugbot reviews and retrieve per-review analytics. | Enterprise teams |
| [Cloud Agents API](https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints) | Programmatically create and manage AI-powered coding agents for automated workflows and code generation. | Beta (plans with Cloud Agents) |
| [Origin API](https://docs.grok.com/build/agents-window/api/origin) | Work with Origin repositories, commits, checks, pull requests, and app installations. | Early Beta |
| [TypeScript SDK](https://docs.grok.com/build/agents-window/sdk/typescript) | Run Grok Build agents from TypeScript with one interface for local and cloud runtimes. | All users |
| [Python SDK](https://docs.grok.com/build/agents-window/sdk/python) | Run Grok Build agents from Python with sync and async clients for local and cloud runtimes. | All users |
| [SDK Bridge](https://docs.grok.com/build/agents-window/sdk/bridge) | Build agent SDKs in other languages on the open bridge protocol and standalone binaries. | All users |

## Notes

- The Cloud Agents API and SDKs run Grok Build agent workflows (workspace context, tools, commands, and edits). They are not a standalone model-inference or chat-completions API. Grok Build Router selects models for those agent runs when you use Auto / `auto-smart`. This is unrelated to the Grok API in the xai-grok-api skill.
- Authentication: the Admin, Analytics, AI Code Tracking, and Bugbot APIs accept Basic Authentication (API key as username, empty password). The Cloud Agents API accepts Basic or Bearer authentication, which behave identically. The Origin API uses Bearer credentials through the Origin CLI or an Origin App.
- Creating API keys: team administrators create and manage keys from the API Keys page in the dashboard. Admin API and AI Code Tracking API: grok.com/dashboard → API Keys → New API Key, give it a descriptive name, copy the key immediately (it is not shown again). Key format: `crsr_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`. Required scope on a legacy key: `read:*` for most reads, `admin:*` for writes (each route's reference names its scope); a fine-grained key needs the permission each route names, such as View members for `GET /teams/members`. Analytics API: generate a key from Grok Dashboard → API Keys. Cloud Agents API: a user API key from Grok Dashboard → API Keys, or a service account API key from team settings.
- API keys are tied to your organization and viewable by all admins; keys are unaffected by the original creator's account status.
- Origin API: for user-authenticated requests, sign in with the Origin CLI or provide it a personal user API key; the CLI exchanges the key for a short-lived access token. Team Admin API keys with the `admin:*` scope do not authenticate to Origin. Apps use app JWTs and installation access tokens.
- Caching: Analytics API (all endpoints) and AI Code Tracking API endpoints support HTTP caching with ETags. Cache duration is 15 minutes (`Cache-Control: public, max-age=900`); responses include an `ETag` header; send it back in `If-None-Match` to receive `304 Not Modified` with no body. 304 responses don't count against rate limits.
- Best practices: implement exponential backoff on 429; distribute requests over time (stagger batch jobs, add delays, use queues); use caching and date shortcuts (`7d`, `30d`) for the Analytics API; monitor usage (log timestamps and codes, alert on 429); batch wisely (appropriate page sizes, `users` filter on Analytics by-user endpoints, CSV endpoints for large extractions); poll at appropriate intervals (Admin API `/teams/daily-usage-data`, `/teams/filtered-usage-events`, `/organizations/pooled-usage` and `/organizations/filtered-usage-events` at most once per hour; AI Code Tracking data is near real-time but polling every few minutes is sufficient); handle errors gracefully.
- Rate limits are documented on a separate page. Source includes `hi@cursor.com` as a contact in the v0 rate-limit message.
- Adapted from the official docs: the ETag example sends `Authorization: Bearer YOUR_API_KEY` to the Analytics API, while the same page lists the Analytics API under Basic Authentication (API key as username, empty password) and only the Cloud Agents API as accepting Bearer; the example uses `-u YOUR_API_KEY:`.
- Source: https://docs.grok.com/build/agents-window/api (retrieved 2026-12-24)

## Related

- [API rate limits](./api-rate-limits.md)
- [Overview](./overview.md)
- [SDK Bridge](./sdk-bridge.md)
